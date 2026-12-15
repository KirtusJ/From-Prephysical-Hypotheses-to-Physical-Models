"""Private Ethernet peer for a single QEMU stream. IPv4/UDP, static /30, no forwarding."""
import socket, struct, zlib, time
from vault import need,Failure

GMAC=b"\x02\0\0\0\0\x01"
PMAC=b"\x02\0\0\0\0\x02"
GIP=bytes((10,72,0,2))
PIP=bytes((10,72,0,1))
GPORT,PPORT=49166,49167
PART=1024
MESSAGE=struct.Struct("!4s16sBBHHHI")
ARP=struct.Struct("!HHBBH6s4s6s4s")

def check(b):
    pad=b+(b"\0" if len(b)&1 else b"")
    val=sum(struct.unpack(f"!{len(pad)//2}H",pad))
    while val>65535: val=(val>>16)+(val&65535)
    return 65535-val

def ipframe(payload,index,*,from_guest=False):
    src,dst,s,d,sp,dp=(GMAC,PMAC,GIP,PIP,GPORT,PPORT) if from_guest else (PMAC,GMAC,PIP,GIP,PPORT,GPORT)
    n=8+len(payload)
    udp=struct.pack("!4H",sp,dp,n,0)+payload
    ucheck=check(s+d+struct.pack("!HH",17,n)+udp) or 65535
    udp=udp[:6]+struct.pack("!H",ucheck)+udp[8:]
    ip=struct.pack("!BBHHHBBH4s4s",0x45,0,20+n,index,0x4000,64,17,0,s,d)
    ip=ip[:10]+struct.pack("!H",check(ip))+ip[12:]
    return dst+src+b"\x08\x00"+ip+udp

def unframe(f):
    need(74<=len(f)<=74+PART and f[:14]==PMAC+GMAC+b"\x08\x00","Ethernet frame refused")
    ip,u=f[14:34],f[34:]
    need(ip[0]==0x45 and ip[12:]==GIP+PIP and ip[9]==17 and ip[8] and check(ip)==0 and
         struct.unpack_from("!H",ip,2)[0]==len(f)-14 and struct.unpack_from("!H",ip,6)[0]&0xbfff==0,
         "IPv4 header refused")
    sp,dp,n,c=struct.unpack_from("!4H",u)
    need((sp,dp,n)==(GPORT,PPORT,len(u)) and c and check(GIP+PIP+struct.pack("!HH",17,n)+u)==0,
         "UDP datagram refused")
    return u[8:]

def body(nonce,op,pos,total,crc,b=b""):
    need(len(nonce)==16 and 0<=pos<=total<=32768 and len(b)<=min(PART,total-pos),"Invalid packet construction")
    return MESSAGE.pack(b"PGM1",nonce,op,0,pos,total,len(b),crc)+b

def verify(b,nonce,op,pos,total,crc,expected=b""):
    need(len(b)>=MESSAGE.size,"Short message")
    need(MESSAGE.unpack_from(b)==(b"PGM1",nonce,op,0,pos,total,len(expected),crc)
         and b[MESSAGE.size:]==expected,"Unexpected session, sequence or payload")

class Peer:
    def __init__(self,conn,session):
        self.conn=conn
        self.conn.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
        self.session=session
        self.rx=0
        self.tx=0
        self.deadline=time.monotonic()+110

    def read(self,n):
        buf=bytearray()
        while len(buf)<n:
            self.conn.settimeout(max(0.05,min(30,self.deadline-time.monotonic())))
            part=self.conn.recv(n-len(buf))
            need(part and time.monotonic()<self.deadline,"Virtual cable closed or deadline exceeded")
            buf.extend(part)
        return bytes(buf)

    def frame(self):
        n=struct.unpack("!I",self.read(4))[0]
        need(14<=n<=1514,"Invalid Ethernet record size")
        self.rx+=1
        return self.read(n)

    def write(self,f):
        self.conn.sendall(struct.pack("!I",len(f))+f)
        self.tx+=1

    def arp(self):
        expected=b"\xff"*6+GMAC+b"\x08\x06"+ARP.pack(1,2048,6,4,1,GMAC,GIP,b"\0"*6,PIP)
        # UEFI may have sent discovery packets before our client started.
        # The peer ignores them and never forwards or answers boot traffic.
        for count in range(33):
            f=self.frame()
            if f==expected.ljust(60,b"\0"):
                self.boot_frames=count
                break
        else:
            raise Failure("Missing guest ARP request")
        reply=GMAC+PMAC+b"\x08\x06"+ARP.pack(1,2048,6,4,2,PMAC,PIP,GMAC,GIP)
        self.write(reply.ljust(60,b"\0"))

    def collect(self,op,expected):
        n=len(expected)
        crc=zlib.crc32(expected)
        data=bytearray()
        for off in range(0,n,PART):
            b=unframe(self.frame())
            verify(b,self.session,op,off,n,crc,expected[off:off+PART])
            data.extend(b[MESSAGE.size:])
            self.write(ipframe(body(self.session,op+1,len(data),n,crc),self.tx))
        need(bytes(data)==expected and zlib.crc32(data)==crc,"Unmatched guest data")
        return bytes(data)

    def answer(self,data,adverse=None):
        self.deadline=time.monotonic()+60
        n=len(data)
        need(0<n<=32768,"Reply too long")
        crc=zlib.crc32(data) ^ int(adverse=="crc")
        session=self.session
        if adverse=="nonce": session=bytes([session[0]^1])+session[1:]
        for off in range(0,n,PART):
            chunk=data[off:off+PART]
            f=ipframe(body(session,3,off,n,crc,chunk),self.tx)
            if adverse=="udp": f=f[:-1]+bytes([f[-1]^1])
            self.write(f)
            if adverse: return
            verify(unframe(self.frame()),self.session,4,off+len(chunk),n,crc)

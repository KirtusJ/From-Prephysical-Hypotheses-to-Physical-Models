"""Optional Windows front end. One question, an explicit cost choice and no conversation history."""
import json, queue, sys, threading
from pathlib import Path
import tkinter as tk
from tkinter import ttk
from tkinter.scrolledtext import ScrolledText
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import provider as api, vault, bridge

class Console:
    def __init__(self,window,route):
        self.window=window
        self.working=False
        self.tasks=queue.Queue()
        self.route=route
        self.name="PCP-OS guest" if route=="guest" else "Windows parent"
        window.title(self.name+"   /   Gemini 4 Neon")
        window.minsize(645,545)
        window.geometry("830x680")
        pane=ttk.Frame(window,padding=20)
        pane.pack(fill="both",expand=True)
        pane.columnconfigure(0,weight=1)
        pane.rowconfigure(3,weight=2)
        pane.rowconfigure(6,weight=3)
        ttk.Label(pane,text=self.name,font=("Segoe UI",20,"bold")).grid(row=0,column=0,sticky="w")
        caption="PCP-OS boots with a private Ethernet peer. Windows holds the credential." if route=="guest" else "Windows sends one text request directly to Google."
        ttk.Label(pane,text=caption).grid(row=1,column=0,sticky="w",pady=(1,12))
        self.counter=tk.StringVar(window,"Question")
        ttk.Label(pane,textvariable=self.counter).grid(row=2,column=0,sticky="w",pady=(0,4))
        self.input=ScrolledText(pane,height=6,width=50,wrap="word",font=("Segoe UI",11),padx=10,pady=8,undo=True,relief="solid",borderwidth=1)
        self.input.grid(row=3,column=0,sticky="nsew")
        self.input.bind("<<Modified>>",self.count)
        line=ttk.Frame(pane)
        line.grid(row=4,column=0,sticky="ew",pady=12)
        line.columnconfigure(4,weight=1)
        self.depth=tk.StringVar(window,"low")
        self.cap=tk.StringVar(window,"2048")
        ttk.Label(line,text="Reasoning").grid(column=0,row=0,sticky="w")
        self.depthbox=ttk.Combobox(line,textvariable=self.depth,state="readonly",width=8,values=("low","medium","high"))
        self.depthbox.grid(column=1,row=0,padx=(5,16))
        ttk.Label(line,text="Token cap").grid(column=2,row=0)
        self.capbox=ttk.Combobox(line,textvariable=self.cap,state="readonly",width=7,values=("512","1024","2048","4096","8192"))
        self.capbox.grid(column=3,row=0,padx=5)
        self.off=ttk.Button(line,text="Offline echo",command=lambda:self.get(False))
        self.off.grid(column=5,row=0,padx=8)
        self.live=ttk.Button(line,text="Send to Neon   ·   Paid",command=lambda:self.get(True))
        self.live.grid(column=6,row=0)
        ttk.Label(pane,text="Response   /   plain text").grid(row=5,column=0,sticky="w",pady=(2,4))
        self.response=ScrolledText(pane,height=8,width=50,wrap="word",font=("Segoe UI",11),padx=10,pady=8,relief="solid",borderwidth=1,state="disabled")
        self.response.grid(row=6,column=0,sticky="nsew")
        self.status=tk.StringVar(window,"A new question starts a fresh interaction. The token cap includes reasoning.")
        self.info=ttk.Label(pane,textvariable=self.status,wraplength=590)
        self.info.grid(row=7,column=0,sticky="ew",pady=(10,0))
        self.input.focus()
        window.protocol("WM_DELETE_WINDOW",self.close)

    def count(self,event=None):
        if self.input.edit_modified():
            n=len(self.input.get("1.0","end-1c").encode())
            self.counter.set(f"Question   /   {n:,} of {api.MAX_INPUT:,} bytes")
            self.input.edit_modified(False)

    def display(self,s):
        self.response.configure(state="normal")
        self.response.delete("1.0","end")
        self.response.insert("1.0",s)
        self.response.configure(state="disabled")

    def lock(self,locked):
        self.working=locked
        for b in (self.off,self.live,self.input):
            b.configure(state="disabled" if locked else "normal")
        for b in (self.depthbox,self.capbox):
            b.configure(state="disabled" if locked else "readonly")
    def close(self):
        if self.working:
            self.status.set("Waiting for the current call to finish and the guest to close. No further request is queued.")
        else: self.window.destroy()

    def get(self,paid):
        if self.working:return
        try:
            question=api.plain(self.input.get("1.0","end-1c"),api.MAX_INPUT)
            level=self.depth.get()
            cap=int(self.cap.get())
            api.options(level,cap)
            if paid: vault.get()
        except vault.Failure as exc:
            self.status.set(str(exc));return
        except Exception:
            self.status.set("Credential unavailable. Use Configure Gemini.cmd.");return
        self.lock(True)
        self.display("")
        self.status.set(("Booting the networked guest. " if self.route=="guest" else "")+
                        ("Waiting for one Gemini response…" if paid else "Offline verification in progress…"))
        def work():
            held=[]
            try:
                def answer(q):
                    if paid:
                        outcome=api.live(q,self.route,level,cap)
                        held.append(outcome[0])
                        return outcome
                    return "Offline echo • "+q,{}
                if self.route=="guest":
                    response,receipt=bridge.run(ROOT.parent,question,answer)
                else: response,receipt=answer(question)
                label=("Neon returned "+str(receipt.get("usage",{}).get("total_tokens","unreported"))+" total tokens." if paid
                       else "Offline echo complete. No API request.")
                if self.route=="guest":
                    label+=" PCP-OS verified "+str(receipt["ethernet"]["reply_bytes"])+" bytes."
                self.tasks.put((response,label))
            except Exception as exc:
                msg=str(exc) if isinstance(exc,vault.Failure) else "Stopped safely ("+type(exc).__name__+"). No automatic retry."
                if held:
                    self.tasks.put((held[0],"Unverified provider response. Guest readback failed. "+msg))
                else:
                    self.tasks.put(("",msg))
        threading.Thread(target=work,daemon=False).start()
        self.window.after(75,self.check)
    def check(self):
        try:text,status=self.tasks.get_nowait()
        except queue.Empty:
            self.window.after(75,self.check);return
        self.display(text)
        self.status.set(status)
        self.lock(False)

if __name__=="__main__":
    if len(sys.argv)!=2 or sys.argv[1] not in ("parent","guest"): raise SystemExit("Choose parent or guest")
    w=tk.Tk()
    Console(w,sys.argv[1])
    w.mainloop()

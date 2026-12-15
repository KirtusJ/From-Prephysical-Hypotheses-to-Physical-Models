"""One explicit question per launch. Network fixtures by default. Use --live for an API call."""
import argparse, json, os, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import vault,provider as api
from vault import need,Failure

def ask_local():
    import tkinter as tk
    from tkinter import ttk
    root=tk.Tk()
    root.title("PCP-OS   /   Gemini   ·   Setup 2")
    root.resizable(False,False)
    frame=ttk.Frame(root,padding=22)
    frame.grid()
    ttk.Label(frame,text="Gemini Developer API",font=("Segoe UI",15,"bold")).grid(row=0,column=0,columnspan=2,sticky="w")
    ttk.Label(frame,text="Paste your API key here. Windows will protect it for this account.\nThis checks model access with Google. It sends no prompt.").grid(row=1,column=0,columnspan=2,sticky="w",pady=10)
    box=ttk.Entry(frame,show="•",width=52)
    box.grid(row=2,column=0,columnspan=2,sticky="ew")
    box.focus()
    msg=tk.StringVar(root,"")
    ttk.Label(frame,textvariable=msg,wraplength=410).grid(row=3,column=0,columnspan=2,sticky="w",pady=10)
    def save():
        msg.set("Checking with Google…")
        root.update_idletasks()
        value=box.get()
        box.delete(0,"end")
        try:
            value=vault.valid(value)
            names=api.catalog(value)
            vault.save(value,replace=True)
            if api.MODEL in names:
                msg.set("Google accepted the key. Saved for this account. Gemini 4 Neon is listed.")
            else:
                msg.set("Google accepted the key. Saved for this account. Neon is absent from the returned catalog. Check access before sending a question.")
            action.configure(state="disabled")
            box.configure(state="disabled")
            root.unbind("<Return>")
        except Failure as e: msg.set(str(e)); box.focus()
        except Exception: msg.set("Validation failed. Nothing was displayed or logged.")
    ttk.Button(frame,text="Close",command=root.destroy).grid(row=4,column=0,sticky="w")
    action=ttk.Button(frame,text="Validate and replace" if vault.target().exists() else "Validate and save",command=save)
    action.grid(row=4,column=1,sticky="e")
    root.bind("<Return>",lambda _:save())
    root.bind("<Escape>",lambda _: root.destroy())
    root.mainloop()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("route",choices=["configure","status","usage","models","parent","guest","verify"])
    parser.add_argument("--live",action="store_true",help="one paid model invocation for parent or guest")
    parser.add_argument("--level",default="low",choices=["low","medium","high"])
    parser.add_argument("--tokens",type=int,default=1024)
    parser.add_argument("--input",type=Path,help="UTF-8 text file, otherwise standard input")
    parser.add_argument("--output",type=Path,help="write plain answer to a new file only")
    parser.add_argument("--work",type=Path,default=ROOT.parent)
    a=parser.parse_args()
    if a.route=="configure": return ask_local()
    if a.route=="usage":
        print(json.dumps(api.tally(),indent=2))
        return
    if a.route=="status":
        print("Windows credential file present" if vault.target().is_file() else "No Windows credential file")
        print("Session credential present" if os.environ.get("GEMINI_API_KEY") else "No session credential")
        print("Ethernet image", "installed" if (a.work/"gemini-kernel/ethernet.elf32").is_file() else "missing")
        return
    if a.route=="models":
        names=api.catalog(vault.get())
        print(len(names),"Gemini model IDs retrieved")
        print(api.MODEL,"available" if api.MODEL in names else "absent")
        if api.MODEL not in names: raise Failure("Check model availability. No silent substitution.")
        return
    if a.route=="verify":
        need(not a.live,"Verification is offline only")
        from tests_local import verify
        return verify(a.work)
    if a.input:
        with a.input.open("rb") as f: raw=f.read(api.MAX_INPUT+1)
        msg=raw.decode("utf-8-sig")
    elif sys.stdin.isatty(): msg=input("Question> ")
    else: msg=sys.stdin.buffer.read(api.MAX_INPUT+1).decode("utf-8-sig")
    msg=api.plain(msg,api.MAX_INPUT)
    api.options(a.level,a.tokens)
    if a.output: need(not a.output.exists() and a.output.parent.is_dir(),"Pick a new answer file in an existing folder")
    if a.live:
        vault.get() # fail before boot if there is no credential
        def resolve(q): return api.live(q,a.route,a.level,a.tokens)
    else:
        def resolve(q):
            return "Offline echo • "+q,{"source":a.route,"network_provider":False}
    if a.route=="parent":
        answer,metadata=resolve(msg)
    else:
        from bridge import run
        held=[]
        def track(q):
            result=resolve(q)
            if a.live: held.append(result)
            return result
        try:
            answer,metadata=run(a.work,msg,track)
        except (Failure,OSError,RuntimeError):
            if held and a.output:
                fallback=a.output.with_name(a.output.name+".unverified")
                with fallback.open("x",encoding="utf8",newline="") as f:
                    f.write(held[0][0])
                print("Provider answered. Saved with .unverified suffix because guest verification failed.",file=sys.stderr)
            raise
    print(json.dumps(metadata,sort_keys=True),file=sys.stderr)
    if a.output:
        with a.output.open("x",encoding="utf8",newline="") as f: f.write(answer)
    else: print(answer)
if __name__=="__main__":
    try: main()
    except Failure as err: print(str(err),file=sys.stderr);sys.exit(2)
    except KeyboardInterrupt: print("Cancelled.",file=sys.stderr);sys.exit(130)
    except Exception as err:
        print("Operation failed safely ("+type(err).__name__+"). No automatic retry.",file=sys.stderr)
        sys.exit(1)

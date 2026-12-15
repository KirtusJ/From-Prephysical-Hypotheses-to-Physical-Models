"""Exercise both graphical controls with withdrawn windows and no model access."""
import sys, time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from console import Console, tk
from unittest.mock import patch
from vault import need

def verify():
    root=tk.Tk()
    root.withdraw()
    try:
        with patch("provider.send",side_effect=RuntimeError("No API in these tests")) as fake:
            for route in ("parent","guest"):
                w=tk.Toplevel(root)
                w.withdraw()
                app=Console(w,route)
                app.off.invoke()
                need(not app.working,"Missing input check")
                app.input.insert("1.0","4 × χ\nℓ")
                root.update()
                app.off.invoke()
                need(app.working,"Offline control")
                app.live.invoke()
                deadline=time.monotonic()+135
                while app.working:
                    root.update()
                    need(time.monotonic()<deadline,"GUI test timed out")
                    time.sleep(.05)
                need(app.response.get("1.0","end-1c")=="Offline echo • 4 × χ\nℓ",app.status.get())
                need("Offline" in app.status.get(),"Incorrect result type")
                print(route,app.status.get(),flush=True)
                app.close()
            need(fake.call_count==0,"Unexpected API call")
    finally: root.destroy()
if __name__=="__main__":verify()

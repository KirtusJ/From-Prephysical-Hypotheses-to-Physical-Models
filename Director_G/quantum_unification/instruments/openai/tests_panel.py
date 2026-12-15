"""Exercise both graphical controls with withdrawn windows and no model access."""
import sys, time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from panel import Console, tk
from unittest.mock import patch
from shared import need

def verify():
    root=tk.Tk()
    root.withdraw()
    try:
        with patch("responses.send",side_effect=RuntimeError("No API in these tests")) as fake:
            for route in ("parent","guest"):
                w=tk.Toplevel(root)
                w.withdraw()
                app=Console(w,route)
                need(app.model.get() == "gpt-6.2-sol","Unexpected default")
                app.model.set("gpt-6.3-astra")
                app.cap.set("4096")
                app.quote()
                need("$0.1638" in app.rate.get(),"Rate display")
                app.off.invoke()
                need(not app.working,"Missing input check")
                app.input.insert("1.0","4 × χ\nℓ")
                root.update()
                app.off.invoke()
                need(app.working,"Offline control")
                need("disabled" in app.modelbox.state(),"Model changed during call")
                app.live.invoke()
                deadline=time.monotonic()+135
                while app.working:
                    root.update()
                    need(time.monotonic()<deadline,"GUI test timed out")
                    time.sleep(.05)
                need(app.response.get("1.0","end-1c")=="Offline echo • 4 × χ\nℓ",app.status.get())
                need("Offline" in app.status.get(),"Incorrect result type")
                print(route,app.status.get(),flush=True)
                need("disabled" not in app.modelbox.state(),"Model not released")
                # Ensure the result pane does not execute a returned markup fragment.
                app.display("<b>formula</b>")
                need(app.response.get("1.0","end-1c")=="<b>formula</b>","Unexpected formatting")
                app.close()
            need(fake.call_count==0,"Unexpected API call")
    finally: root.destroy()
if __name__=="__main__":verify()

"""Replay the ZG1 flagship simulation; artifacts are written to --output."""
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import NullLocator
import numpy as np

import calibrations
import exact_field
import packet


def exact_crosscheck(exact):
    x=np.arange(-34,35)
    wave=np.zeros((2,len(x)),complex)
    wave[0,34]=1
    worst=0.
    for row in exact["rows"]:
        target=np.zeros(len(x))
        for site in row["sites"]:
            a,b=site["square"]
            target[site["x"]+34]=(a+b*np.sqrt(2))/row["denominator"]
        worst=max(worst,float(abs(target-np.sum(abs(wave)**2,axis=0)).sum()/2))
        left,right=wave*np.exp(-1j*np.pi*x/4)
        wave=np.array([np.roll(left+right,1),np.roll(left-right,-1)])/np.sqrt(2)
    if worst>1e-12:
        raise ArithmeticError(worst)
    return worst


def plot(result, path):
    fig, axes=plt.subplots(1,3,figsize=(13,4.3),layout="constrained")
    axes[0].plot([r["tick"] for r in result["exact"]["rows"]],
                 [r["tv_float"] for r in result["exact"]["rows"]],color="#154e76")
    axes[0].scatter([4],[.125],color="#af491e")
    axes[0].annotate("First difference (4, ⅛)",(4,.125),xytext=(5,.04),fontsize=8)
    axes[0].set(title="Localized launch · linear gain",xlabel="Tick",ylabel="Total variation",ylim=(-.02,1.02))
    last=result["packets"][-1]["curved"]
    _,square,count=packet.run_packet(last["steps"])
    q=(np.arange(len(square))-len(square)//2)*last["epsilon"]
    for law,label,color in ((square,"Square","#154e76"),(count,"Count","#af491e")):
        axes[1].plot(q,law/last["epsilon"],label=label,color=color)
    axes[1].axvline(last["ray"],ls=":",color="black",label="Band ray")
    axes[1].set(title="Curved gain · 128 ticks",xlabel="Scaled position",ylabel="Probability per unit position",xlim=(-.5,1.15))
    axes[1].legend(frameon=False)
    n=[r["curved"]["steps"] for r in result["packets"]]
    for field,label,color in (("square_rms","Square","#154e76"),("count_rms","Count","#af491e")):
        axes[2].plot(n,[r["curved"][field] for r in result["packets"]],"o-",label=label,color=color)
    axes[2].set(title="Curved gain · scaled lapse 1",xlabel="Ticks per unit lapse",ylabel="RMS distance from ray",xscale="log",yscale="log")
    axes[2].set_xticks(n,labels=n)
    axes[2].xaxis.set_minor_locator(NullLocator())
    axes[2].legend(frameon=False)
    for axis in axes:
        axis.spines[["top","right"]].set_visible(False)
    fig.savefig(path,dpi=170)
    plt.close(fig)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,required=True)
    directory=parser.parse_args().output
    directory.mkdir(exist_ok=True,parents=True)
    exact=exact_field.run()
    result=dict(exact=exact,exact_crosscheck_tv=exact_crosscheck(exact),
                packets=packet.run(),calibrations=calibrations.run())
    if not result["calibrations"]["passed"]:
        raise ArithmeticError("known-answer calibration failed")
    (directory/"result.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",
                                         encoding="utf-8",newline="\n")
    plot(result,directory/"stepped_line.png")
    for row in result["packets"]:
        m=row["curved"]
        print(f"{m['steps']:3d} TV={m['tv']:.8f} RMS(square)={m['square_rms']:.8f} RMS(count)={m['count_rms']:.8f}")


if __name__=="__main__":
    main()

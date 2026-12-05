"""Render the ZG1 exact localized launch from its archived probabilities."""
import argparse
import csv
import json
from pathlib import Path

import av
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pyvista as pv


def main():
    args=argparse.ArgumentParser()
    args.add_argument("result",type=Path)
    args.add_argument("directory",type=Path)
    args.add_argument("--guest-csv",type=Path,help="Render the PCP OS export after exact comparison with the release.")
    args.add_argument("--reader-cut",action="store_true",help="Hold and label the two distinguishing position records.")
    options=args.parse_args()
    options.directory.mkdir(parents=True,exist_ok=True)
    rows=json.loads(options.result.read_text(encoding="utf-8"))["exact"]["rows"]
    sites=np.arange(-32,33)
    fields=np.zeros((len(rows),len(sites),2))
    records={}
    if options.guest_csv:
        with options.guest_csv.open(encoding="utf-8-sig",newline="") as handle:
            for record in csv.DictReader(handle):
                key=int(record["tick"]),int(record["position"])
                if key in records:
                    raise ValueError("duplicate PCP OS position")
                records[key]=tuple(int(record[k]) for k in ("square_a","square_b","count_numerator","denominator"))
    for t,row in enumerate(rows):
        for site in row["sites"]:
            a,b=site["square"]
            entry=a,b,site["count"],row["denominator"]
            if options.guest_csv:
                source=records.pop((t,site["x"]))
                if source!=entry:
                    raise ValueError("guest and release disagree")
                a,b,count,_=source
            else:
                count=site["count"]
            fields[t,site["x"]+32]=[a+b*np.sqrt(2),count]
        fields[t]/=row["denominator"]
    if records or not np.allclose(fields.sum(axis=1),1):
        raise ValueError("unnormalized position laws")

    # Shared fixed axes keep changes in height comparable across ticks.
    blue,orange="#154E76","#B34B1D"
    fig,ax=plt.subplots(figsize=(12,6.75),dpi=160)
    reader=options.reader_cut
    fig.subplots_adjust(left=.105,right=.955,bottom=.23 if reader else .14,top=.79)
    fig.text(.105,.925,"Reading position on the ideal line" if reader else "Stepped Line",fontsize=26,weight="bold",color="#142536")
    fig.text(.105,.861,"Ideal start vertex (0, +1)   ·   Field π/4 per site" if reader else "Position probabilities for one localized launch   ·   Field π/4 per site",
             fontsize=14,color="#415061")
    tick_text=fig.text(.955,.93,"",ha="right",fontsize=19,weight="bold")
    tv_text=fig.text(.955,.863,"",ha="right",fontsize=13)
    square=ax.bar(sites-.2,fields[0,:,0],width=.4,color=blue,label="Stipulated square rule" if reader else "Square")
    count=ax.bar(sites+.2,fields[0,:,1],width=.4,color=orange,label="Counting alternative" if reader else "Count")
    ax.set(xlim=(-33,33),ylim=(0,1.04),xlabel="Lattice site",ylabel="Probability")
    ax.set_xticks(range(-32,33,8))
    ax.grid(axis="y",alpha=.2)
    ax.spines[["top","right"]].set_visible(False)
    ax.legend(frameon=False,loc="upper left")
    caption=fig.text(.105,.085,"",fontsize=13,color="#142536")
    detail=fig.text(.105,.037,"",fontsize=10,color="#415061")
    holds={0:96,4:144,8:144,32:72} if reader else {}
    highlights={4:-2,8:0}
    marker=None
    movie=options.directory/("Ideal_Line_1080p.mp4" if reader else "Stepped_Line_1080p.mp4")
    with av.open(str(movie),"w",options={"movflags":"+faststart"}) as media:
        stream=media.add_stream("libx264",rate=24)
        stream.width,stream.height=1920,1080
        stream.pix_fmt="yuv420p"
        stream.options={"crf":"17","preset":"medium"}
        for t,row in enumerate(rows):
            for bars,values in ((square,fields[t,:,0]),(count,fields[t,:,1])):
                for bar,value in zip(bars,values):
                    bar.set_height(value)
            tick_text.set_text(f"Tick {t:02d}")
            tv_text.set_text(f"Total variation   {row['tv_float']:.4f}")
            if reader:
                if marker is not None:
                    marker.remove()
                    marker=None
                if t in highlights:
                    site=highlights[t]
                    record=next(s for s in row["sites"] if s["x"]==site)
                    if record["square"][1]:
                        raise ValueError("rational marker caption requires a rational weight")
                    marker=ax.axvspan(site-.65,site+.65,color="#d8d3b8",alpha=.45,zorder=0)
                    title="First difference at site −2" if t==4 else "Return to the origin"
                    den=row["denominator"]
                    caption.set_text(f"{title}     ·     Square  {record['square'][0]}/{den}     ·     Count  {record['count']}/{den}")
                    detail.set_text("At this field the two rules agree at every site through tick 3." if t==4 else "A return detector could distinguish these ideal predictions without reading either rail.")
                elif t==0:
                    caption.set_text("Both rules start with the same localized input.")
                    detail.set_text("Square combines signed amplitudes at each terminal rail. Count adds path weights.")
                else:
                    caption.set_text("Each tick shows the complete terminal position distribution.")
                    detail.set_text("Physical applicability unresolved. Preparation, noise and readout require separate calibration.")
            fig.canvas.draw()
            pixels=np.ascontiguousarray(np.asarray(fig.canvas.buffer_rgba())[:,:,:3])
            # Each displayed distribution is an actual discrete tick.
            for _ in range(holds.get(t,12)):
                for packet in stream.encode(av.VideoFrame.from_ndarray(pixels,format="rgb24")):
                    media.mux(packet)
        for packet in stream.encode():
            media.mux(packet)
    plt.close(fig)

    verify_movie(movie,sum(holds.get(t,12) for t in range(len(rows))))
    if reader:
        return
    # A flat VTK cell mesh shows the entire joint site/tick grid without
    # interpolating across inaccessible parity sites.
    mesh=pv.ImageData(dimensions=(len(sites)+1,len(rows)+1,1),origin=(-32.5,-.5,0))
    mesh.cell_data["Square probability"]=fields[:,:,0].ravel()
    plot=pv.Plotter(off_screen=True,window_size=(1920,1080))
    plot.set_background("white")
    plot.add_mesh(mesh,scalars="Square probability",cmap="cividis",clim=(0,1),
                  lighting=False,scalar_bar_args={"title":"P","color":"black","vertical":True,
                  "position_x":.90,"position_y":.19,"width":.06,"height":.59,"fmt":"%.2f"})
    plot.view_xy()
    plot.enable_parallel_projection()
    plot.camera.zoom(1.45)
    plot.show_bounds(xtitle="Site",ytitle="Tick",show_zaxis=False,show_zlabels=False,
                     color="black",location="outer")
    plot.add_text("Stepped Line   |   Square position law",font_size=18,color="black")
    plot.show(screenshot=str(options.directory/"Stepped_Line_VTK.png"),auto_close=True)


def verify_movie(movie,expected):
    with av.open(str(movie)) as media:
        stream=media.streams.video[0]
        frames=sum(1 for _ in media.decode(stream))
        if (stream.width,stream.height,frames)!=(1920,1080,expected):
            raise RuntimeError("video readback mismatch")
        print(f"{stream.codec_context.name} {stream.width}x{stream.height}, {frames} decoded frames")


if __name__=="__main__":
    main()

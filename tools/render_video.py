"""Render recorded DDS telemetry, never fabricate responses."""
import json,subprocess,hashlib,shutil
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def draw(ax,payload,result):
    w,h=payload["size"];blocked={tuple(c) for c in payload["blocked"]}
    for x in range(w):
        for y in range(h):
            ax.add_patch(plt.Rectangle((x-.48,y-.48),.96,.96,color="#0b1522" if (x,y) in blocked else "#263c52"))
    for name,(x,y) in payload["landmarks"]:
        ax.scatter(x,y,marker="s",s=85,color="#e4a95c",zorder=3)
        ax.text(x,y+.27,name,ha="center",color="#edf5ff",fontsize=9,zorder=4)
    path=result["path"];partial=path[:result.get("show_steps",len(path))]
    ax.plot([p[0] for p in path],[p[1] for p in path],color="#597c9f",lw=2,ls="--")
    ax.plot([p[0] for p in partial],[p[1] for p in partial],color="#54e1ba",lw=3)
    ax.scatter(*partial[-1],s=130,color="#54e1ba",edgecolor="white",zorder=5)
    ax.set(xlim=(-.5,w-.5),ylim=(-.5,h-.5),aspect="equal",xlabel="Grid x",ylabel="Grid y")
    return [("Decision","Accepted"),("Path length",str(result["steps"])),("Route preview",str(len(partial)-1))]

def expand(frames):
    out=[]
    for f in frames:
        if not f["reply"]["ok"]:
            out.extend([f]*6)
        else:
            r=f["reply"]["result"]
            for i in range(1,len(r["path"])+1):
                out.append({**f,"reply":{**f["reply"],"result":{**r,"show_steps":i}}})
            out.extend([out[-1]]*2)
    return out

def main():
    root=Path("results/demo");data=json.loads((root/"telemetry.json").read_text())
    frames=expand(data["frames"]);dest=root/"frames";dest.mkdir(exist_ok=True)
    for i,f in enumerate(frames):
        fig=plt.figure(figsize=(12.8,7.2),dpi=100,facecolor="#101d2e")
        fig.text(.055,.91,"Neural Navigator",fontsize=31,fontweight="bold",color="#edf5ff")
        fig.text(.057,.855,"Guarded language-to-route planning",fontsize=16,color="#a4c7df")
        fig.text(.75,.92,"ROS 2 JAZZY  /  DDS",fontsize=12,fontweight="bold",color="#54e1ba")
        ax=fig.add_axes([.09,.20,.63,.58],facecolor="#172b42")
        ax.tick_params(colors="#b9cddd",labelsize=10)
        for spine in ax.spines.values():spine.set_color("#597c9f")
        ax.xaxis.label.set_color("#b9cddd");ax.yaxis.label.set_color("#b9cddd")
        ax.grid(axis="y",color="#526a82",alpha=.25)
        if f["reply"]["ok"]:metrics=draw(ax,f["payload"],f["reply"]["result"])
        else:
            ax.axis("off");ax.text(.5,.5,f["reply"].get("error","Rejected"),ha="center",va="center",color="#e4a95c",transform=ax.transAxes,wrap=True,fontsize=15)
            metrics=[("Decision","Rejected")]
        for j,(label,val) in enumerate(metrics[:4]):
            fig.text(.76,.70-j*.125,label.upper(),fontsize=10,color="#a4c7df")
            fig.text(.76,.66-j*.125,str(val),fontsize=19,color="#edf5ff",fontweight="bold")
        fig.text(.055,.12,f["label"],fontsize=14,color="#edf5ff")
        fig.text(.055,.07,"Recorded ROS 2 replies • synthetic inputs • algorithm visualization (not camera footage)",fontsize=10,color="#a4c7df")
        fig.text(.80,.07,f"{i+1:02d}/{len(frames):02d}  |  {f['roundtrip_ms']:.1f} ms (reply)",fontsize=10,color="#a4c7df")
        fig.savefig(dest/f"{i:04d}.png",dpi=100,facecolor=fig.get_facecolor());plt.close(fig)
    shutil.copyfile(dest/f"{len(frames)//2:04d}.png",root/"preview.png")
    subprocess.run(["ffmpeg","-y","-v","error","-framerate","3","-i",str(dest/"%04d.png"),"-c:v","libx264","-pix_fmt","yuv420p","-r","24","-movflags","+faststart",str(root/"demo.mp4")],check=True)
    subprocess.run(["ffmpeg","-v","error","-i",str(root/"demo.mp4"),"-f","null","-"],check=True)
    meta=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-show_format","-of","json",str(root/"demo.mp4")]))
    (root/"video_metadata.json").write_text(json.dumps(meta,indent=2)+"\n")
    (root/"SHA256SUMS").write_text("".join(f"{hashlib.sha256((root/n).read_bytes()).hexdigest()}  {n}\n" for n in ("telemetry.json","preview.png","demo.mp4","video_metadata.json")))
    print("Decoded and verified MP4:",meta["format"]["duration"],"seconds")
if __name__=="__main__":main()

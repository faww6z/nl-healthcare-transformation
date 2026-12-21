"""Create presentation-ready conceptual architecture and pilot timeline."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = Path(__file__).resolve().parents[1] / "figures"
DARK = "#173236"
GREEN = "#247B4C"
MUTED = "#64797B"
LIGHT = "#EAF4EE"

def pill(ax, x, y, w, h, title, sub, fc="white", ec=GREEN, title_color=DARK):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.015,rounding_size=0.035",linewidth=1.3,edgecolor=ec,facecolor=fc))
    ax.text(x+w/2,y+h*.65,title,ha="center",va="center",fontsize=12,fontweight="bold",color=title_color)
    ax.text(x+w/2,y+h*.28,sub,ha="center",va="center",fontsize=9,color=MUTED,linespacing=1.3)

def arrow(ax,x1,y1,x2,y2,style="-"):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle="-|>",mutation_scale=12,linewidth=1.2,color=MUTED,linestyle=style))

def architecture():
    fig,ax=plt.subplots(figsize=(12,7.3))
    ax.set(xlim=(0,12),ylim=(0,7.3)); ax.axis("off")
    ax.text(.3,7.0,"Build on existing discharge workflows, not a parallel system",fontsize=20,fontweight="bold",color=DARK)
    ax.text(.3,6.55,"Proposed read-only data flow; actual interfaces and missing capabilities require discovery.",fontsize=11,color=MUTED)
    xs=[.45,4.26,8.07]
    for x,title,sub in zip(xs,["CorCare","DischargeHUB","Community services"],["Shared clinical record\nClinical decisions remain here","Existing referrals / tasks\nNo duplicate work queue","Availability and response\nApproved aggregates only"]):
        pill(ax,x,5.08,3.46,1.0,title,sub,fc="#F3F6F5",ec="#91A6A2")
        arrow(ax,x+1.73,5.08,6,4.63)
    pill(ax,3.15,3.85,5.7,.78,"Approved data preparation","Read-only • validate quality • reconcile • aggregate",fc=LIGHT)
    arrow(ax,6,3.85,3.3,3.47);arrow(ax,6,3.85,8.7,3.47)
    pill(ax,1.05,2.56,4.5,.91,"Rules and operational reporting","Backlog, overdue counts, service gaps\nUse existing functionality first",fc=LIGHT)
    pill(ax,6.45,2.56,4.5,.91,"Optional aggregate forecast","Next-week referral volumes and intervals\nShadow test against simple baseline",fc="white",ec="#91A6A2")
    arrow(ax,3.3,2.56,6,2.12);arrow(ax,8.7,2.56,6,2.12,style="--")
    pill(ax,3.28,1.30,5.44,.82,"Human review and planning","Coordinators act in existing workflows; no automated patient decisions",fc=LIGHT)
    arrow(ax,6,1.30,6,.98)
    pill(ax,3.28,.27,5.44,.70,"Audit and outcome monitoring","Data quality • equity • workload • safety • incremental value",fc="#F3F6F5",ec="#91A6A2")
    fig.subplots_adjust(0.02,.02,.98,.98)
    fig.savefig(OUT/"07_solution_architecture.png",dpi=180,bbox_inches="tight",facecolor="white");plt.close(fig)

def roadmap():
    fig,ax=plt.subplots(figsize=(11,5.5))
    labels=["Discovery and governance","Baseline and rules","Shadow forecast","Supervised comparison","Evaluate and decide"]
    starts=[1,5,13,17,23]; widths=[4,8,4,6,2]; y=list(range(5))
    ax.barh(y,widths,left=starts,color=["#A4B7B1",GREEN,"#67A487",GREEN,"#173236"],height=.6)
    for yi,s,w in zip(y,starts,widths):
        ax.text(s+w/2,yi,f"W{s}–{s+w-1}",ha="center",va="center",color=(DARK if yi in (0,2) else "white"),fontsize=10,fontweight="bold")
    ax.set_yticks(y,labels=labels);ax.invert_yaxis();ax.set_xlim(1,25)
    ax.set_xticks([1,5,9,13,17,21,25],labels=["1","5","9","13","17","21","24+"])
    ax.set_xlabel("Indicative week (not committed timeline)")
    ax.set_title("Stage gates determine whether an AI pilot proceeds",loc="left",fontsize=17,fontweight="bold",pad=18,color=DARK)
    ax.grid(axis="x",alpha=.2); ax.spines[["top","right","left"]].set_visible(False); ax.tick_params(axis="y",length=0)
    fig.text(.02,.02,"At each gate: verify authorization, actionability, safety, comparative value and implementation readiness. Extend or stop as required.",color=MUTED,fontsize=9)
    fig.tight_layout(rect=(.015,.07,.99,.99))
    fig.savefig(OUT/"08_pilot_roadmap.png",dpi=180,bbox_inches="tight",facecolor="white");plt.close(fig)

if __name__=="__main__":
    architecture(); roadmap()

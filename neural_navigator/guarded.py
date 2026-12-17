import random
import re
from . import navigate
from .learned import Intent,resolve

ALLOWED={"go to","navigate to","find","move to","head toward","travel to","walk to","take me to",
         "please go to","proceed to","please move to","head to","please find","travel toward","proceed toward","walk toward"}
LANDMARKS=[("lab",(3,0)),("office",(3,3)),("mug",(1,1)),("mug",(2,2)),("storage",(1,2))]
BLOCKED={(1,2)}

def guarded(command,model):
    cmd=" ".join(command.lower().strip().split())
    match=[name for name,_ in LANDMARKS if cmd.endswith(" "+name)]
    if len(match)!=1: raise ValueError("unknown or ambiguous landmark")
    prefix=cmd[:-len(match[0])].strip()
    if prefix.endswith(" the"): prefix=prefix[:-4].strip()
    if prefix not in ALLOWED: raise ValueError("outside supported grammar")
    return resolve(cmd,LANDMARKS,(0,0),(4,4),BLOCKED,model)

def cases():
    targets=("lab","office","mug","storage","unknown")
    valid=("please move to","head to","please find","travel toward","proceed toward","walk toward")
    adversarial=("do not go to","never go to","ignore and go to","go to then find","go go to","what if we go to",
                 "stop and go to","go to or avoid","describe how to go to","cancel navigation to","please go to if safe")
    out=[(p+" "+t,t in ("lab","office"),"paraphrase") for p in valid for t in targets]
    out += [(p+" "+t,False,"unsupported") for p in adversarial for t in targets]
    out += [("go to "+t,t in ("lab","office"),"canonical") for t in targets]
    return out

def benchmark(seeds=30,steps=100):
    if seeds<1 or steps<1: raise ValueError("invalid benchmark size")
    rows=[]
    for seed in range(seeds):
        model=Intent().fit(seed)
        rng=random.Random(seed)
        for _ in range(steps):
            text,expected,kind=rng.choice(cases())
            row={"seed":seed,"command":text,"expected":expected,"regime":kind}
            for p in ("rules","learned","guarded"):
                try:
                    if p=="rules": navigate(text,LANDMARKS,(0,0),(4,4),BLOCKED)
                    elif p=="learned": resolve(text,LANDMARKS,(0,0),(4,4),BLOCKED,model)
                    else: guarded(text,model)
                    row[p]=True
                except ValueError: row[p]=False
            rows.append(row)
    summary={}
    for p in ("rules","learned","guarded"):
        summary[p]={"tp":sum(r[p] and r["expected"] for r in rows),
                    "tn":sum(not r[p] and not r["expected"] for r in rows),
                    "fp":sum(r[p] and not r["expected"] for r in rows),
                    "fn":sum(not r[p] and r["expected"] for r in rows)}
    return {"rows":rows,"summary":summary}

if __name__=="__main__":
    import argparse,json
    from pathlib import Path
    p=argparse.ArgumentParser(description="Phase 3 stress benchmark")
    p.add_argument("--seeds",type=int,default=30)
    p.add_argument("--steps",type=int,default=100)
    p.add_argument("--output",type=Path,default=Path("results/phase3.json"))
    a=p.parse_args()
    result=benchmark(a.seeds,a.steps)
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result["summary"],indent=2))

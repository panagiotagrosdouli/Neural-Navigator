import math
import random
import re
from statistics import mean
from . import route, navigate

TRAIN={
 "navigate":["go to","navigate to","find","move to","head toward","travel to","walk to","take me to","please go to","proceed to"],
 "unsupported":["stop","do not go to","avoid","stay away from","describe","where is","look at","ignore","do not visit","cancel navigation to"]}
TEST={
 "navigate":["please move to","head to","please find","travel toward","proceed toward","walk toward"],
 "unsupported":["do not move to","never go to","please avoid","do not find","tell me about","stop near"]}
def tokens(text):
    return re.findall(r"[a-z]+",text.lower())

class Intent:
    def __init__(self):
        self.vocab=sorted(set(w for examples in TRAIN.values() for phrase in examples for w in tokens(phrase)))
        self.w=[0.]*(len(self.vocab)+1)
    def features(self,text):
        words=set(tokens(text))
        return [float(w in words) for w in self.vocab]+[1.]
    def predict(self,text):
        z=sum(a*b for a,b in zip(self.w,self.features(text)))
        return 1/(1+math.exp(-max(-60,min(60,z))))
    def fit(self,seed=0,epochs=200):
        rng=random.Random(seed)
        rows=[(s,float(k=="navigate")) for k,phrases in TRAIN.items() for s in phrases]
        for _ in range(epochs):
            rng.shuffle(rows)
            for s,y in rows:
                d=y-self.predict(s)
                self.w=[w+0.15*d*x-0.001*w for w,x in zip(self.w,self.features(s))]
        return self

def resolve(command,landmarks,start,size,blocked=(),model=None,threshold=0.8):
    if not 0.5<=threshold<1: raise ValueError("invalid threshold")
    cmd=" ".join(command.lower().strip().split())
    matched=[(name,p) for name,p in landmarks if cmd.endswith(" "+name.lower())]
    if len(matched)!=1: raise ValueError("unknown or ambiguous landmark")
    name,goal=matched[0]
    prefix=cmd[:-len(name)].strip()
    if prefix.endswith(" the"): prefix=prefix[:-4].strip()
    words=set(tokens(prefix))
    # Conservative guard: negation/avoidance always abstains, not delegated to model.
    if words&{"not","never","avoid","stop","cancel","ignore","away","don't","dont"}:
        raise ValueError("unsupported or negative instruction")
    if not words or any(w not in (model or Intent()).vocab for w in words):
        raise ValueError("out-of-vocabulary instruction")
    if (model or Intent().fit()).predict(prefix)<threshold: raise ValueError("low confidence")
    path=route(start,goal,size,blocked)
    if path is None: raise ValueError("unreachable")
    return path

def trial(seed,steps=100):
    if steps<1: raise ValueError("invalid size")
    rng=random.Random(seed)
    model=Intent().fit(seed)
    landmarks=[("lab",(3,0)),("office",(3,3)),("mug",(1,1)),("mug",(2,2)),("storage",(1,2))]
    blocked={(1,2)}
    cases=[(phrase+" "+target,kind=="navigate" and target in ("lab","office"))
           for kind,phrases in TEST.items() for phrase in phrases for target in ("lab","office","mug","storage","unknown")]
    result={p:{"tp":0,"tn":0,"fp":0,"fn":0} for p in ("rules","learned")}
    for _ in range(steps):
        command,expected=rng.choice(cases)
        for p in result:
            try:
                if p=="rules": navigate(command,landmarks,(0,0),(4,4),blocked)
                else: resolve(command,landmarks,(0,0),(4,4),blocked,model)
                actual=True
            except ValueError: actual=False
            result[p]["tp" if expected and actual else "tn" if not expected and not actual else "fp" if actual else "fn"]+=1
    return result

def benchmark(seeds=30,steps=100):
    if seeds<1: raise ValueError("invalid seed count")
    rows=[{"seed":s,"metrics":trial(s,steps)} for s in range(seeds)]
    summary={p:{k:sum(r["metrics"][p][k] for r in rows) for k in ("tp","tn","fp","fn")}
             for p in ("rules","learned")}
    return {"rows":rows,"summary":summary}

if __name__=="__main__":
    import argparse
    import json
    from pathlib import Path
    parser=argparse.ArgumentParser(description="Multi-seed synthetic benchmark")
    parser.add_argument("--seeds",type=int,default=30)
    parser.add_argument("--steps",type=int,default=100)
    parser.add_argument("--output",type=Path,default=Path("results/advanced.json"))
    args=parser.parse_args()
    result=benchmark(args.seeds,args.steps)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result["summary"],indent=2))

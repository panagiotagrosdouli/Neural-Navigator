import argparse,hashlib,json,re,urllib.request
from pathlib import Path
from .guarded import ALLOWED
URL="https://www.dropbox.com/s/p6hlckr70a07wka/R2R_val_unseen.json?dl=1"
def evaluate(rows):
    n=prefix=single=0;words=0;scans=set()
    prefixes=sorted(ALLOWED,key=lambda p:-len(p))
    for row in rows:
        scans.add(row["scan"])
        for instr in row["instructions"]:
            cmd=" ".join(instr.lower().strip().split())
            n+=1;words+=len(cmd.split())
            match=next((p for p in prefixes if cmd.startswith(p+" ")),None)
            if match:
                prefix+=1
                suffix=cmd[len(match):].strip()
                if suffix.startswith("the "):suffix=suffix[4:]
                if re.fullmatch(r"[a-z0-9_-]+",suffix):single+=1
    if not n:raise ValueError("empty dataset")
    return {"paths":len(rows),"scans":len(scans),"instructions":n,"supported_prefix":prefix,
            "single_token_target_syntax":single,"mean_words":words/n,"prefix_coverage":prefix/n,
            "single_token_syntax_coverage":single/n}
def run():
    with urllib.request.urlopen(URL,timeout=90) as f:data=f.read(20000001)
    if len(data)>20000000:raise ValueError("file too large")
    rows=json.loads(data)
    if not isinstance(rows,list):raise ValueError("expected R2R list")
    return {"scope":"R2R val_unseen language syntax coverage only; no navigation or grounding score",
            "source":URL,"sha256":hashlib.sha256(data).hexdigest(),"metrics":evaluate(rows)}

def main():
    parser=argparse.ArgumentParser(description="R2R instruction coverage audit")
    parser.add_argument("--output",type=Path,default=Path("results/external.json"))
    a=parser.parse_args();r=run();a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(r,indent=2,allow_nan=False)+"\n")
    print(json.dumps({**r,"metrics":{k:v for k,v in r.get("metrics",{}).items() if k!="rows"}} if "metrics" in r else r,indent=2,allow_nan=False))
if __name__=="__main__":main()

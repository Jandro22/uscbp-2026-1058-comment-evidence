import re,sys,glob
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
def corpus(n):
    cid=f"USCBP-2026-1058-{n}"; fs=[ROOT/f"data/inline/{cid}.txt"]+sorted(Path(p) for p in glob.glob(str(ROOT/f"data/text/{cid}_attachment_*.txt")))
    return re.sub(r'\s+',' '," ".join(f.read_text(encoding='utf-8',errors='replace') for f in fs if f.exists()))
if __name__=="__main__":
    n,pat=sys.argv[1],sys.argv[2]; k=int(sys.argv[3]) if len(sys.argv)>3 else 4; w=int(sys.argv[4]) if len(sys.argv)>4 else 260
    t=corpus(n); ms=list(re.finditer(pat,t,flags=re.I)); print(f"[{n}] {len(t)} chars, {len(ms)} hits")
    last=-9999
    for m in ms:
        if m.start()-last<w: continue
        last=m.start(); print(' >>',t[max(0,m.start()-w//2):m.start()+w].encode('ascii','ignore').decode()); k-=1
        if k<=0: break

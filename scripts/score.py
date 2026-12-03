import json, collections
rows=json.load(open("djj.json",encoding="utf-8"))
print(collections.Counter(r["sex"] for r in rows))
kw=["불안","우울","외로","고립","스트레스","번아웃","지친","지쳐","위축","자존감","걱정","압박","막막","좌절","혼자","무기력","예민","소진","눈치","답답","초조","부담","두려","방황","공허","상실","갈등","취업 준비","공백"]
for r in rows:
    t=" ".join(str(r[k]) for k in r if isinstance(r[k],str))
    hits=[k for k in kw if k in t]
    r["_hits"]=hits; r["_score"]=sum(t.count(k) for k in kw)
c=sorted(rows,key=lambda r:-r["_score"])
print("score>=3:",sum(1 for r in rows if r["_score"]>=3))
for r in c[:40]:
    print(r["_score"],r["sex"],r["age"],r["occupation"],r["marital_status"],r["family_type"],r["education_level"],"|",",".join(r["_hits"][:6]))
    print("   ",r["persona"][:110])
json.dump(c,open("scored.json","w",encoding="utf-8"),ensure_ascii=False)

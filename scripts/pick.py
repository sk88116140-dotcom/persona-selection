import json
c=[r for r in json.load(open("scored.json",encoding="utf-8")) if r["age"]<=34]  # 청년기본법 기준 19~34세
names=["김은아","김미르","유혜선","이혜지","백가은","박병찬","오덕환","김준영","박상혁","김다현"]
out=[]
for n in names:
    r=next(r for r in c if r["persona"].startswith(n))
    out.append({k:r[k] for k in ["uuid","sex","age","occupation","marital_status","family_type","housing_type","education_level","persona","cultural_background","career_goals_and_ambitions","hobbies_and_interests","_score","_hits"]})
    print(n,r["uuid"],r["sex"],r["age"],r["occupation"],r["housing_type"],r["_score"]); print("  ",r["career_goals_and_ambitions"][:150])
json.dump(out,open("../data/selected_10.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)

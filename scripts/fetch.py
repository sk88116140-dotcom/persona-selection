import json, urllib.request, urllib.parse, sys
rows=[]; off=0
while True:
    q=urllib.parse.urlencode({"dataset":"nvidia/Nemotron-Personas-Korea","config":"default","split":"train",
      "where":"\"district\"='대전-중구' AND \"age\">=19 AND \"age\"<=39","offset":off,"length":100})
    d=json.load(urllib.request.urlopen("https://datasets-server.huggingface.co/filter?"+q))
    rows+= [r["row"] for r in d.get("rows",[])]
    tot=d.get("num_rows_total",0); off+=100
    if off>=tot: break
print("total",tot)
json.dump(rows,open("djj.json","w",encoding="utf-8"),ensure_ascii=False)

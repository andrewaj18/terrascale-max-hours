import json,sys
# usage: build.py data.txt meta.json out.html ; data lines: name|client|role|12 values ('-' = blank)
rows=[l.rstrip("\n").split("|") for l in open(sys.argv[1]) if l.strip()]
meta=json.load(open(sys.argv[2]))
data=[{"n":r[0],"c":r[1],"r":r[2],"v":[None if x=="-" else float(x) for x in r[3].split()]} for r in rows]
t=open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"template.html")).read()
for k,v in {"__MONTHS__":meta["months"],"__DATA__":data,"__UPDATED__":meta["updated"],"__SOURCES__":meta["sources"],"__FIXED__":meta["fixed"]}.items():
    t=t.replace(k,json.dumps(v,ensure_ascii=False,separators=(",",":")))
open(sys.argv[3],"w").write(t)

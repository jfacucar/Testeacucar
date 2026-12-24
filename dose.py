import json
best=None
for l in open('/root/.claude/projects/-home-user/cd8e9eae-475e-5ba8-95bc-252d4341744c.jsonl'):
    if 'poForm=f=>' not in l: continue
    o=json.loads(l)
    for b in (o.get('message') or {}).get('content',[]) or []:
        if isinstance(b,dict) and b.get('type')=='tool_use':
            q=b['input'].get('command','')
            if 'const UNS={' in q and 'poForm=f=>/^(WG' in q: best=q
p=best.split("python3 - <<'EOF'\n",1)[1].split("\nEOF\n",1)[0]
a='''r('"   Produto: "+fd(num("dose")*pos.a)+" "+u,','"   Produto: "+fd(doseB()*pos.a)+" "+unB()[0],')'''
assert a in p
p=p.replace(a,'''r('+fd(num("dose")*pos.a)+" "+u,','+fd(doseB()*pos.a)+" "+unB()[0],')''').replace('let EQP={};','let MEQ={};')
open('dose.py','w').write(p)
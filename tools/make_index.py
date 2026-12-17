import json,glob,os,html
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ses={'m':('Feb/March','Series 1'),'s':('May/June','Series 2'),'w':('Oct/Nov','Series 3')}
P=[]
for f in glob.glob(root+'/data/*.json'):
    pid=os.path.basename(f)[:-5]
    if pid.startswith(('gloss','practice')): continue
    d=json.load(open(f)); P.append((pid,d))
by={}
for pid,d in P:
    yr=2000+int(pid[1:3]); by.setdefault(yr,[]).append((pid,d))
order={'w':0,'s':1,'m':2}
out=[]
for yr in sorted(by,reverse=True):
    cards=''
    for pid,d in sorted(by[yr],key=lambda x:(order[x[0][0]],x[0])):
        sname=ses[pid[0]][0]; pap=pid.split('_')[1]
        nq=len(d['q']) if hasattr(d['q'],'__len__') else ''
        cards+=f'<div class="card"><span class="s s{pid[0]}">{sname}</span><b>Paper {pap}</b><small>{html.escape(d["code"])}</small><span class="go"><a href="index.html?p={pid}">Open paper ▸</a> · <a href="practice.html?p={pid}">🔁 Synonym practice</a></span></div>'
    out.append(f'<section><h2>{yr}</h2><div class="grid">{cards}</div></section>')
n=len(P)
page=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>IGCSE French Listening · all papers · Learn French with Haresh Sir</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#f3f5f8;color:#1b2430}}
header{{background:#14213d;color:#fff;padding:18px 20px}}header h1{{margin:0;font-size:20px}}header p{{margin:4px 0 0;opacity:.8;font-size:14px}}
main{{max-width:980px;margin:0 auto;padding:16px}}section{{margin:0 0 22px}}h2{{margin:0 0 8px;font-size:22px;color:#14213d}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:10px}}
.card{{display:flex;flex-direction:column;gap:3px;background:#fff;border-radius:12px;padding:12px 14px;text-decoration:none;color:inherit;box-shadow:0 1px 3px #0002;border-left:5px solid #0f8b8d}}
.card:hover{{box-shadow:0 3px 10px #0003}}.card b{{font-size:17px}}.card small{{color:#667}}.go{{margin-top:4px;color:#0f8b8d;font-weight:600;font-size:14px}}.go a{{color:#0f8b8d;text-decoration:none}}.go a:hover{{text-decoration:underline}}
.s{{font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.04em}}.sm{{color:#7a4fd0}}.ss{{color:#d97706}}.sw{{color:#0f8b8d}}
.sm{{}}.card:has(.sm){{border-left-color:#7a4fd0}}.card:has(.ss){{border-left-color:#d97706}}
footer{{text-align:center;color:#778;font-size:13px;padding:10px 0 24px}}
</style></head><body>
<header><h1>🎧 IGCSE French Listening · 0520 Paper 1</h1><p>{n} past papers, newest first. Real exam audio, hints, English help and the transcript.</p></header>
<main>{''.join(out)}</main>
<footer>Learn French with Haresh Sir</footer></body></html>'''
open(root+'/papers.html','w').write(page); print(n,'papers')

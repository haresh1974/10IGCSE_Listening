# -*- coding: utf-8 -*-
"""build.py <pid>: cut clips + write data/practice_<pid>.json from /tmp/gen_<pid>.json"""
import json,sys,os,subprocess,re
R='/home/claude/10igcse_listening'; pid=sys.argv[1]
g=json.load(open(f'/tmp/gen_{pid}.json')); d=json.load(open(f'{R}/data/{pid}.json'))
ov_over=json.load(open(f'{R}/tools/practice/overrides.json')).get(pid,{}) if os.path.exists(f'{R}/tools/practice/overrides.json') else {}
drop=set(ov_over.get('drop',[])); keep=set(ov_over.get('keep',[]))
SRC=f"/home/claude/{d['audio'].split('/')[-2].lower()}/{pid}.mp3"
items=[]
for it in g['items']:
    key=f"{it['n']}{it['L']}"
    if key in drop: continue
    if it['ov']>=0.99 and key not in keep: continue
    items.append(it)
od=f'{R}/practice/{pid}'; os.makedirs(od,exist_ok=True)
for f in os.listdir(od): os.remove(f'{od}/{f}')
CH={a:b for a,b in d.get('phr',[])}
def cap(t): return t[:1].upper()+t[1:]
syn=[]
for it in items:
    fn=f"q{it['n']}{it['L'].lower()}.mp3"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f"{it['start']}",'-to',f"{it['end']}",'-i',SRC,'-ac','1','-b:a','48k',f'{od}/{fn}'],check=True)
    stem=it['stem'] or 'Une phrase vraie :'; stem_en=it['stem_en'] or 'A true statement:'
    x=dict(id=f"{it['n']}{it['L']}",q=f"Q{it['n']}",stem=stem,stem_en=stem_en,ans=it['ans'],wrong=[w[0] for w in it['wrong']],wrong_en=[w[1] for w in it['wrong']],
        ans_en=it['ans_en'],hl=it['hq'],hq_en=it['hq_en'],clip=f'practice/{pid}/{fn}',text=it['clip_text'],ov=it['ov'])
    x['eq']=f"You heard « {it['hq']} » ({it['hq_en']}). The paper says « {it['ans']} » ({it['ans_en']})."
    CH.setdefault(stem,stem_en); CH[it['ans']]=it['ans_en']; CH[it['hq']]=it['hq_en']
    for w in it['wrong']: CH[w[0]]=w[1]
    syn.append(x)
# idea = hardest (lowest overlap), 5..12
srt=sorted(syn,key=lambda x:(x['ov'],-len(x['hl'])))
nI=min(14,max(6,round(len(syn)*0.5))) if len(syn)>=5 else 0
idea=[]
for x in srt[:nI]:
    y=dict(x); se=x['stem_en'] if x['stem']!='Une phrase vraie :' else ''
    y['gist']=(se+' '+x['ans_en']).strip(); y['gw']=[(se+' '+w).strip() for w in x['wrong_en']]
    idea.append(y)
# pairs
pairs=[];seen=set()
for x in srt:
    a,b=x['hl'],x['ans']
    if a in seen or b in seen or len(a)>70 or len(b)>70: continue
    seen.add(a);seen.add(b);pairs.append([a,b])
pairs=pairs[:36]; pairs=pairs[:len(pairs)//6*6]
PM={}
for a,b in pairs: PM[a]=CH.get(a,''); PM[b]=CH.get(b,'')
out=dict(pid=pid,title=d.get('title',''),code=d.get('code',''),syn=syn,idea=idea,pairs=pairs,CH=CH,PM=PM)
json.dump(out,open(f'{R}/data/practice_{pid}.json','w'),ensure_ascii=False)
print(pid,'syn',len(syn),'idea',len(idea),'pairs',len(pairs),'clips',len(os.listdir(od)),'KB',sum(os.path.getsize(f'{od}/{f}') for f in os.listdir(od))//1024)

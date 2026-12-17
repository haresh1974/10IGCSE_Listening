# -*- coding: utf-8 -*-
"""Generate synonym-practice data + clips for one paper.  usage: gen.py <pid> [--report]"""
import json,re,os,subprocess,sys,unicodedata,hashlib
R='/home/claude/10igcse_listening'; MD='/home/claude/mes-devoirs/testbank'
pid=sys.argv[1]
d=json.load(open(f'{R}/data/{pid}.json'))
ans=json.load(open(f"{MD}/igcse-listening-{pid.replace('_','-')}.answers.json"))
auto=json.load(open(f'{R}/work/{pid}/auto.json'))
aud=d['audio'].split('/')[-2].lower().replace('10igcse_listening_','10igcse_listening_')
SRC=f"/home/claude/{d['audio'].split('/')[-2].lower()}/{pid}.mp3"
assert os.path.exists(SRC),SRC
cache=f'/tmp/segs_{pid}.json'
if not os.path.exists(cache):
    out=subprocess.run(['ffmpeg','-v','info','-i',SRC,'-af','silencedetect=noise=-38dB:d=0.3','-f','null','-'],capture_output=True,text=True).stderr
    s=[];e=[]
    for m in re.finditer(r'silence_(start|end): ([\d.]+)',out): (s if m[1]=='start' else e).append(float(m[2]))
    segs=[];prev=0.0
    for a,b in zip(s,e):
        if a>prev: segs.append((prev,a))
        prev=b
    json.dump(segs,open(cache,'w'))
segs=json.load(open(cache)); gaps=[(segs[i][1],segs[i+1][0]) for i in range(len(segs)-1)]
sil=auto['sil']
def norm(t): return t.replace('’',"'").lower()
def split_units(lines):
    u=[]
    for l in lines:
        if 't' in l:
            for s in re.split(r'(?<=[.!?…])\s+',l['t'].strip()):
                if s: u.append(s)
    return u
def align(us,w0,w1):
    cand=[g for g in gaps if w0<g[0]<w1 and g[1]-g[0]>=0.25 and g[1]<=w1+0.01]
    inw=[s for s in segs if s[1]>w0 and s[0]<w1]
    if not inw or not us: return None
    st=max(inw[0][0],w0); en=min(inw[-1][1],w1)
    n=len(us); tot=sum(len(x) for x in us); k=(en-st)/tot; G=len(cand)
    layers=[{-1:(0.0,None)}]
    for i in range(n):
        L={}; last=(i==n-1)
        for j in ([ 'E' ] if last else range(G)):
            tend=en if last else cand[j][0]
            for pj,(c,_) in layers[-1].items():
                tst=st if pj==-1 else cand[pj][1]
                if tend<=tst: continue
                if not last and pj!=-1 and j<=pj: continue
                cost=c+((tend-tst)-k*len(us[i]))**2
                if j not in L or cost<L[j][0]: L[j]=(cost,pj)
        if not L: return None
        layers.append(L)
    key='E'; res=[]
    for i in range(n,0,-1):
        c,pj=layers[i][key]; res.append((pj,key)); key=pj
    res=res[::-1]; out=[]
    for pj,key in res:
        out.append((st if pj==-1 else cand[pj][1], en if key=='E' else cand[key][0]))
    return out
def pause_secs(t):
    m=re.match(r'Pause (\d+) (second|minute)',t); 
    return None if not m else int(m[1])*(60 if m[2]=='minute' else 1)
# ---- units per chapter
EARLY=('c1','c2','c3','c4','c5','c6','c7','c8')
chs=d['chapters']; U={}; warn=[]; ptr=0
for ci,c in enumerate(chs):
    ch=c['id']; lines=d['tr'][ch]
    groups=[]; bigs=[]; cur=None
    for i,l in enumerate(lines):
        if 'p' in l:
            txt=l['p']
            if txt.startswith('Repeat'): break
            ps=pause_secs(txt)
            if ps is not None and ps>=10: bigs.append((i,ps)); cur=[]; groups.append(cur)
            continue
        if l.get('t') and l.get('s')=='N' and 'deuxième fois' in l['t']: break
        if cur is not None: cur.append(l)
    has_pre=bool(bigs) and bigs[0][0]>0 and any(l.get('s')!='N' for l in lines[:bigs[0][0]] if 't' in l)
    mp=[]
    for k,(bi,ps) in enumerate(bigs):
        j=ptr
        while j<len(sil) and (abs(sil[j][2]-ps)>(1.2 if ps<=10 else 2.5) or (k==0 and has_pre and sil[j][1]<=c['t']+0.5)): j+=1
        if j>=len(sil): warn.append(f'{ch}: pause {k} ({ps}s) not matched'); break
        mp.append(sil[j]); ptr=j+1
    if ch in EARLY:
        if not mp: warn.append(f'{ch}: no pause'); continue
        first=[]
        for l in lines:
            if 'p' in l:
                ps=pause_secs(l['p'])
                if ps is not None and ps>=10: break
                continue
            first.append(l)
        w0=chs[ci]['t']
        if ch=='c1':
            first=[]; seen=False
            for l in lines:
                if 'p' in l:
                    ps=pause_secs(l['p'])
                    if ps is not None and ps>=10: break
                    seen=True; continue
                if seen: first.append(l)
        us=split_units(first)
        al=align(us,w0,mp[0][0]) if us else None
        if al: U.setdefault(ch,[]).extend(zip(us,al))
        else: warn.append(f'{ch}: align fail')
        continue
    if len(mp)<len(bigs): continue
    if has_pre:
        pre=[l for l in lines[:bigs[0][0]] if 't' in l]
        if any(l.get('s')!='N' for l in pre) and not any(l.get('s')!='N' for l in groups[0] if False):
            us=split_units(pre); al=align(us,c['t'],mp[0][0]) if us else None
            if not al: warn.append(f'{ch}: pre-align fail w=({c["t"]},{mp[0][0]}) n={len(us)}')
            if al: U.setdefault(ch,[]).extend(zip(us,al))
    if groups and not groups[-1]: groups.pop()
    if groups and len(mp)==len(groups) and mp:
        nxt=next((x for x in sil[ptr:] if x[0]>mp[-1][1] and 9<=x[2]<=16.5),None)
        if nxt: mp.append(nxt)
    for k,g in enumerate(groups):
        if k+1>=len(mp): break
        us=split_units(g)
        if not us: continue
        al=align(us,mp[k][1],mp[k+1][0])
        if not al: warn.append(f'{ch}: align fail group {k}'); continue
        U.setdefault(ch,[]).extend(zip(us,al))
# ---- items
SHORT=set('les des une son sur par que qui est pas aux ses mes tes nos vos ils elle sont dit ont fait'.split())
def toks(t):
    t=unicodedata.normalize('NFD',norm(t)); t=''.join(c for c in t if unicodedata.category(c)!='Mn')
    return [w for w in re.findall(r"[a-z0-9]+",t) if (len(w)>=3 and w not in SHORT) or w.isdigit()]
STOP=set('avec dans pour cette cette dont mais plus tres tout tous sont etre elle elles leur leurs nous vous ceci cela ainsi alors aussi'.split())
def stem(w):
    for suf in ('ment','tion','ent','er','es','e','s','ant','ait','ais','era'): 
        if w.endswith(suf) and len(w)-len(suf)>=4: return w[:-len(suf)]
    return w
def overlap(ans_t,quote):
    a=[stem(w) for w in toks(ans_t) if w not in STOP]; q=[stem(w) for w in toks(quote)]
    if not a: return 1.0
    return sum(1 for w in a if any(w==x or w.startswith(x) or x.startswith(w) for x in q))/len(a)
def find_units(quote):
    nq=norm(quote)
    for ch,us in U.items():
        pos=0; txt=''
        spans=[]
        for i,(u,_) in enumerate(us):
            spans.append((len(txt),len(txt)+len(u),i)); txt+=norm(u)+' '
        j=txt.find(nq)
        if j>=0:
            a=[i for s,e,i in spans if s<=j<e][0]; b=[i for s,e,i in spans if s<j+len(nq)<=e or (s<=j+len(nq)-1<e)][0]
            return ch,a,max(a,b)
    return None
qs={q['n']:q for q in d['q']}
items=[]; skipped=[]
for n,q in sorted(qs.items()):
    if n<=8: continue
    a=ans[str(n)]
    for L in a['a']:
        opt=next(o for o in q['opts'] if o['L']==L)
        hv=q['heard'].get(L) or []
        if not hv: skipped.append((n,L,'no heard quote')); continue
        # choose the quote that can be located
        pick=None
        for h in hv:
            r=find_units(h['fr'])
            if r: pick=(h,r); break
        if not pick: skipped.append((n,L,'quote not located: '+hv[0]['fr'])); continue
        h,(ch,ia,ib)=pick
        ov=overlap(opt['fr'],h['fr'])
        us=U[ch]; s=us[ia][1][0]-0.2; e=us[ib][1][1]+0.35
        if e-s<2.0 and ia>0: s=us[ia-1][1][0]-0.2
        # wrong options
        clip_txt=norm(' '.join(u for u,_ in us[ia:ib+1]))
        wrong=[]
        xs=a.get('x',{}); dxk={o['L']:o for o in q['opts']}
        for o in q['opts']:
            if o['L'] in a['a']: continue
            k=(xs.get(o['L']) or {}).get('k','none')
            if k=='none': wrong.append((0,o))
        for o in q['opts']:
            if o['L'] in a['a'] or any(o is w[1] for w in wrong): continue
            qt=(xs.get(o['L']) or {}).get('quote','')
            if not qt or norm(qt) not in clip_txt: wrong.append((1,o))
        wrong=[o for _,o in sorted(wrong,key=lambda x:x[0])][:2]
        items.append(dict(n=n,L=L,ov=round(ov,2),ch=ch,start=round(s,2),end=round(e,2),stem=q['stem'],stem_en=q.get('stem_en',''),kind=q['kind'],
            ans=opt['fr'],ans_en=opt['en'],hq=h['fr'],hq_en=h['en'],wrong=[(o['fr'],o['en']) for o in wrong],clip_text=' '.join(u for u,_ in us[ia:ib+1])))
json.dump(dict(items=items,skipped=skipped,warn=warn),open(f'/tmp/gen_{pid}.json','w'),ensure_ascii=False,indent=1)
print(pid,'items',len(items),'skipped',len(skipped),'warn',warn)
if '--report' in sys.argv:
    for it in items: print(f"Q{it['n']}{it['L']} ov={it['ov']} {it['end']-it['start']:.1f}s | {it['hq']} -> {it['ans']} | wrong={len(it['wrong'])}")
    for s in skipped: print('SKIP',s)

import os
# -*- coding: utf-8 -*-
"""build.py <pid> : builds data/<pid>.json, data/gloss_<pid>.js and img/<pid>/ from the QP/MS/QR/audio plus tools/content/<pid>.py.
   Teacher codes come from the environment (L_CODE_PAPER_<pid> or L_CODE_PAPER, and L_CODE_MASTER); they are never written to the repo."""
import sys, os, re, json, importlib, subprocess, secrets, base64
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path[:0] = [HERE, os.path.join(HERE, '..', 'content'), os.path.join(HERE, '..')]
import pymupdf, extract as E
from lbq import N
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
pid = sys.argv[1]; C = importlib.import_module(pid)
P = E.paths(pid); A = json.load(open(f'{ROOT}/work/{pid}/auto.json'))
W, H = 595.276, 841.89
nz = lambda s: re.sub(r'\s+', ' ', s.replace('’', "'")).lower()
CH_OF = lambda n: 'c1' if n == 1 else f'c{n}' if n <= 8 else 'c9' if n <= 14 else 'c15' if n <= 19 else 'c20' if n <= 24 else 'c25' if n <= 28 else 'c29' if n <= 34 else 'c35'
qpd = pymupdf.open(P['qp'])
def words(pg): return qpd[pg - 1].get_text('words')
# ---------- answers
MS = {int(k): v for k, v in A['ms'].items()}
if hasattr(C, 'MS_FIX'): MS.update(C.MS_FIX)
miss_ms = [n for n in range(1, 38) if n not in MS]
assert not miss_ms, ('mark scheme answers missing for', miss_ms, '- set MS_FIX in the content file')
# ---------- questions
qs = []; PICS = []; STM = None
byn = {q['n']: q for q in C.Q}
assert sorted(byn) == list(range(1, 38)), ('content must have all 37 questions', sorted(set(range(1, 38)) - set(byn)))
LET = getattr(C, 'LETTER', None)
for n in range(1, 38):
    c = byn[n]; a = A['q'][str(n)]; ans = MS[n].split('/')
    if c['kind'] == 'letter':
        L = sorted(LET['opts']); opts = [dict(L=l, fr=LET['opts'][l][0], en=LET['opts'][l][1]) for l in L]
        me = LET['who'][ans[0]]; stem = me + '…'; stem_en = stem; used = {MS[k] for k in range(15, 20)}
        extra = [l for l in L if l not in used]
        oe, of_ = LET.get('other', ('another former pupil', 'un autre ancien élève')); ae, af = LET.get('all', ('the former pupils', 'aucun des anciens élèves'))
        q_ = (lambda t: f'“{t}”') if LET.get('quote_me') else (lambda t: t)
        x = {}
        for l in L:
            if l == ans[0]: continue
            if l in extra: x[l] = ('none', f'Not said about any of {ae}.', f'Jamais dit à propos d’{af}.', '')
            else: x[l] = ('heard', f'This belongs to {oe} ({LET["who"][l]}), not to {q_(me)}.', f'Cela appartient à {of_} ({LET["who"][l]}), pas à {q_(me)}.', '')
        dx = [(extra[0], f'This statement is never said about any of {ae}: it is the extra one.', f'Cet énoncé n’est jamais dit à propos d’{af} : c’est l’énoncé en trop.', '')] if extra else []
        heard = LET['heard']
        c = dict(c, stem=stem, stem_en=stem_en, opts=None, x=x, dx=dx, heard=heard, pic=False)
    else:
        L = sorted(c['opts']); opts = [dict(L=l, fr=c['opts'][l][0], en=c['opts'][l][1]) for l in L]; stem, stem_en = c['stem'], c['stem_en']
    assert '/'.join(ans) == MS[n]
    for l in ans: assert l in L, ('answer letter not among options', n, l)
    o = dict(n=n, ch=CH_OF(n), kind=c['kind'], stem=stem, stem_en=stem_en, ans=ans, pic=c['pic'], opts=opts)
    xx = {}
    for l in L:
        if l in ans: continue
        v = c['x'].get(l, N)
        xx[l] = dict(k=v[0], note=v[1], fr=v[2], quote=v[3])
    o['x'] = xx; o['ev'] = c['ev']; o['_dx'] = c['dx']; o['_heard'] = c['heard']
    pg = a['page']; o['page'] = pg
    if c['kind'] == 'letter':
        dw = [w for w in words(pg) if w[4].startswith('....') and abs(w[1] - a['y']) < 12]
        dx0 = dw[0][0] if dw else 178.0
        py = a['pill'] if a['pill'] else a['y']
        o['boxes'] = [dict(L='_', x=round(dx0 - 2, 1), y=round(py - 2, 1), w=70, h=17)]
    else:
        bx = sorted(a['boxes'], key=lambda b: (round(b[1] / 8), b[0]))
        if len(bx) > len(opts):  # stray squares inside pictures: keep the row (or column) of tick boxes that has the right count
            rows = {}
            for b in bx: rows.setdefault(round(b[1]), []).append(b)
            cols = {}
            for b in bx: cols.setdefault(round(b[0]), []).append(b)
            pick = [g for g in list(rows.values()) + list(cols.values()) if len(g) == len(opts)]
            if pick: bx = sorted(pick[0], key=lambda b: (round(b[1] / 8), b[0]))
        assert len(bx) == len(opts), ('box count != option count', n, len(bx), len(opts))
        o['boxes'] = [dict(L=l, x=b[0], y=b[1], w=23, h=23) for l, b in zip(L, bx)]
        if c['pic']:
            for l, b, op in zip(L, bx, opts): PICS.append(dict(n=n, L=l, x=round(b[0] - 31.2, 1), y=round(b[1] - 116.8, 1), w=85, h=85, fr=op['fr'], en=op['en'], p=pg))
    py = round((a['pill'] or a['y']) - 2, 1)
    for b in o['boxes']:  # the helper buttons sit left of the [1]/[2] mark: keep them clear of tick boxes that are far right
        if b['x'] + b['w'] > 443 and b['y'] < py + 22 and b['y'] + b['h'] > py: py = round(b['y'] + b['h'] + 3, 1)
    o['pill'] = dict(x=526, y=py)
    qs.append(o)
# ---------- match-statement rectangles for letter questions (page of Q15)
lp = A['q']['15']['page']
rects = sorted({(round(dr['rect'].y0, 1), round(dr['rect'].x0, 1), round(dr['rect'].width, 1), round(dr['rect'].height, 1)) for dr in qpd[lp - 1].get_drawings() if 100 < dr["rect"].width < 480 and 18 < dr["rect"].height < 32})
if LET and not rects:  # boxes drawn as separate horizontal strokes: pair them up (top, bottom)
    ls = sorted({(round(dr['rect'].y0, 1), round(dr['rect'].x0, 1), round(dr['rect'].width, 1)) for dr in qpd[lp - 1].get_drawings() if 100 < dr['rect'].width < 480 and dr['rect'].height < 1.5})
    rects = [(a[0], a[1], a[2], round(b[0] - a[0], 1)) for a, b in zip(ls[0::2], ls[1::2]) if 18 < b[0] - a[0] < 32]
if LET:
    assert len(rects) == len(LET['opts']), ('statement boxes', rects)
    STM = {l: [r[1], r[0], r[2], r[3]] for l, r in zip(sorted(LET['opts']), rects)}
# ---------- transcript
ent = []
for l in A['tr']:
    m = re.match(r'^([MF]\d)\s+(.*)$', l)
    if m: ent.append(['S', m[1], m[2].strip()])
    elif re.match(r'^Question \d+\s*$', l.strip()): ent.append(['S', 'M1', l.strip()])
    elif l.startswith('('): ent.append(['P', l.strip()])
    elif ent and ent[-1][0] == 'S': ent[-1][2] += ' ' + l.strip()
cut = [('c1', None)] + [(f'c{i}', f'Question {i}') for i in range(2, 9)] + [('c9', 'Questions 9'), ('c15', 'Questions 15'), ('c20', 'Questions 20'), ('c25', 'Deuxième partie'), ('c29', 'Questions 29'), ('c35', 'Questions 35')]
secs = {k: [] for k, _ in cut}; cur = 'c1'; seen = {'c1'}
for e in ent:
    if e[0] == 'S':
        t = e[2]
        for k, mk in cut:
            if mk and t.startswith(mk): cur = k; seen.add(k)
        if t.startswith('Vous avez maintenant six minutes'): break
    secs[cur].append(e)
assert len(seen) == len(cut), ('transcript sections not found', [k for k, _ in cut if k not in seen])
clean = lambda t: re.sub(r'\s*\*+\s*', ' ', t).strip()
tr = {}
for k, es in secs.items():
    narr = next((e[1] for e in es if e[0] == 'S'), 'M1'); out = []
    for e in es:
        if e[0] == 'P': out.append(dict(p=e[1].strip('()')))
        else:
            t = clean(e[2])
            if t: out.append(dict(s='N' if e[1] == narr else e[1], t=t))
    tr[k] = out
def find(ch, quote):
    for li, ln in enumerate(tr[ch]):
        if 't' in ln:
            i = nz(ln['t']).find(nz(quote))
            if i >= 0: return [li, i, i + len(quote)]
    return None
miss = []
for q in qs:
    q['hl'] = []
    for ev in q['ev']:
        h = find(q['ch'], ev)
        if h: q['hl'].append(h)
        else: miss.append((q['n'], 'EV', ev))
    for l, x in q['x'].items():
        x['hl'] = None
        if x['quote']:
            x['hl'] = find(q['ch'], x['quote'])
            if x['hl'] is None: miss.append((q['n'], 'XQUOTE', x['quote']))
    q['dx'] = []
    for (L, en, fr, quote) in q['_dx']:
        hl = find(q['ch'], quote) if quote else None
        if quote and hl is None: miss.append((q['n'], 'DX', quote))
        q['dx'].append(dict(L=L, kind='heard', note=en, fr=fr, quote=quote, hl=hl))
    q['heard'] = {l: [dict(fr=a, en=e) for a, e in v] for l, v in q['_heard'].items()}
    txt = nz(' '.join(x.get('t', '') for x in tr[q['ch']]))
    for l, v in q['heard'].items():
        for e in v:
            if nz(e['fr']) not in txt: miss.append((q['n'], 'HEARD', e['fr']))
    assert set(q['heard']) <= {o['L'] for o in q['opts']}, ('bad heard letter', q['n'])
# 'not mentioned' flags while at least answers+1 options stay unflagged
for q in qs:
    if q['kind'] == 'letter': continue
    fl = {d['L'] for d in q['dx'] if d['L']}; cap = len(q['opts']) - len(q['ans']) - 1 - len(fl)
    for L in sorted(q['x']):
        if cap <= 0: break
        if q['x'][L]['k'] == 'none' and L not in fl:
            q['dx'].append(dict(L=L, kind='none', note='Not mentioned anywhere in the recording.', fr='Jamais mentionné dans l’enregistrement.', quote='', hl=None)); cap -= 1; fl.add(L)
    assert len(q['opts']) - len(fl) >= len(q['ans']) + 1 and not (fl & set(q['ans'])), ('hints would reveal the answer', q['n'])
for q in qs:
    for k in ('ans', 'ev', '_dx', '_heard'): pass
print('PROBLEMS in evidence/quotes:', miss)
if miss: sys.exit(1)
# ---------- chapters from the silences in the recording
S = [x for i, x in enumerate(A['sil']) if i not in getattr(C, 'SIL_DROP', ())]; D = A['dur']
def sil_all(mp3):
    o = subprocess.run(['ffmpeg', '-i', mp3, '-af', 'silencedetect=noise=-38dB:d=2.5', '-f', 'null', '-'], capture_output=True, text=True).stderr
    r = []; st = None
    for a, b in re.findall(r'silence_start: ([\d.]+)|silence_end: ([\d.]+) \| silence_duration: [\d.]+', o):
        if a: st = float(a)
        else: r.append((st, float(b), round(float(b) - st, 1)))
    return r
SIL = sil_all(P['sf'] if os.path.exists(P['sf']) else next(f'/home/claude/10igcse_listening_audio_{k}/{pid}.mp3' for k in (1,2) if os.path.exists(f'/home/claude/10igcse_listening_audio_{k}/{pid}.mp3'))); BIG = [s for s in S]  # S holds silences >= 6 s
small = [s for s in SIL if 4.7 <= s[2] <= 5.6]; three = [s for s in SIL if 2.8 <= s[2] <= 4.0]
exp = [10] * 8 + [30, 10, 10, 30, 10, 10, 30, 15, 15, 30, 15, 15, 60, 15, 15, 15, 15]
got = [round(s[2]) for s in S[:len(exp)]]
assert len(got) == len(exp) and all((a >= b - 1) if hasattr(C, 'SIL_DROP') else abs(a - b) <= 1 for a, b in zip(got, exp)), ('recording structure differs from the standard layout', got)
t1 = three[getattr(C, 'T1_IDX', 0)][1]; small = [s for s in small if s[0] > t1]; starts = [t1] + [s[1] for s in small[:8]]
assert len(starts) == 9
ch_t = dict(zip(['c1'] + [f'c{i}' for i in range(2, 9)] + ['c9'], starts))
ch_t.update({'c15': S[10][1], 'c20': S[13][1], 'c25': S[16][1], 'c29': S[19][1], 'c35': S[24][1]})
if hasattr(C, 'C9_T'): ch_t['c9'] = A['sil'][C.C9_T][1]
labels = {f'c{i}': f'Q{i}' for i in range(1, 9)}; labels.update(C.CH_LABELS)
chs = [dict(id=i, label=labels[i], t=round(ch_t[i], 1)) for i in ['c1', 'c2', 'c3', 'c4', 'c5', 'c6', 'c7', 'c8', 'c9', 'c15', 'c20', 'c25', 'c29', 'c35']]
assert all(chs[i]['t'] < chs[i + 1]['t'] for i in range(len(chs) - 1)), chs
# ---------- words on the paper pages
PAGES = [1] + list(range(3, 16)); WORDS = {}
for p in PAGES[1:]:
    l = []
    for w in words(p):
        t_ = w[4].strip()
        if not t_ or re.fullmatch(r'[\d\[\]:./]+|[A-F]|©|UCLES|Turn|over\]?|\[Turn', t_): continue
        l.append([t_, round(w[0], 1), round(w[1], 1), round(w[2], 1), round(w[3], 1)])
    WORDS[p] = l
# ---------- chunks
try: base = importlib.import_module('phr_w25_11').RAW
except Exception: base = ''
PHR = []; seen_p = set()
for ln in (base + '\n' + getattr(C, 'PHR', '')).strip().split('\n'):
    if '|' not in ln: continue
    fr, en = ln.split('|', 1); fr = fr.strip()
    if fr.lower() in seen_p: continue
    seen_p.add(fr.lower()); PHR.append([fr, en.strip()])
# ---------- encrypt the key
def b64(b): return base64.b64encode(b).decode()
def kdf(code, salt): return PBKDF2HMAC(hashes.SHA256(), 32, salt, 120000).derive(code.encode('utf8'))
def encrypt(obj, codes):
    salt = secrets.token_bytes(16); K = secrets.token_bytes(32); iv = secrets.token_bytes(12)
    ct = AESGCM(K).encrypt(iv, json.dumps(obj, ensure_ascii=False).encode('utf8'), None); w = []
    for c in codes:
        wiv = secrets.token_bytes(12); w.append(dict(iv=b64(wiv), ct=b64(AESGCM(kdf(c, salt)).encrypt(wiv, K, None))))
    return dict(salt=b64(salt), iv=b64(iv), ct=b64(ct), w=w)
KEY = {q['n']: dict(a=q['ans'], hl=q['hl'], x=q['x']) for q in qs}
import hashlib
MASTER = os.environ.get('L_CODE_MASTER') or open(f'{ROOT}/work/MASTER_CODE.txt').read().strip()  # kept outside git (work/ is ignored)
PCODE = os.environ.get('L_CODE_PAPER') or (pid.upper().replace('_', '-') + '-' + hashlib.sha256((MASTER + pid).encode()).hexdigest()[:4].upper())
with open(f'{ROOT}/work/paper_codes.txt', 'a') as f: f.write(f'{pid} {PCODE}\n')
codes = [PCODE, MASTER]
ENC = encrypt(KEY, codes)
for q in qs:
    for k in ('ans', 'ev', 'hl', 'x', '_dx', '_heard'): q.pop(k, None)
# ---------- audio location
aud = None
for r in (1, 2):
    if os.path.exists(f'/home/claude/10igcse_listening_audio_{r}/{pid}.mp3'): aud = f'https://haresh1974.github.io/10IGCSE_Listening_audio_{r}/{pid}.mp3'
assert aud, 'audio not found in the audio repos'
# ---------- statement boxes for letter questions are page 'lp'
data = dict(id=pid, title=C.TITLE, code=C.CODE, pages=PAGES, W=W, H=H, chapters=chs, q=qs, tr=tr, audio=aud, enc=ENC, stm=STM, helpMax=2, words=WORDS, pics=PICS, parts=[dict(src=aud, start=0)], dur=round(D, 2), phr=PHR)
OUT = ROOT
os.makedirs(f'{OUT}/img/{pid}', exist_ok=True); os.makedirs(f'{OUT}/data', exist_ok=True)
json.dump(data, open(f'{OUT}/data/{pid}.json', 'w'), ensure_ascii=False, separators=(',', ':'))
for p in PAGES: qpd[p - 1].get_pixmap(dpi=130).save(f'{OUT}/img/{pid}/p{p}.jpg', jpg_quality=72)
# ---------- gloss subset
t = open(f'{HERE}/gloss_base.js').read(); g = json.loads(t[t.index('{'):t.rindex('}') + 1])
from gloss_extra import EX
try: from gloss_more import MORE
except Exception: MORE = {}
tok = lambda s: [w for w in re.split(r"[^\wÀ-ÿœŒ]+", s.replace('’', ' ')) if w]
texts = [l['t'] for v in tr.values() for l in v if 't' in l]
for q in qs: texts += [q['stem']] + [o['fr'] for o in q['opts']]
for p, ws in WORDS.items(): texts += [w[0] for w in ws]
wset = set(w.lower() for s in texts for w in tok(s))
sub = {w: g[w] for w in wset if w in g}
for d in (EX, MORE):
    for w, v in d.items():
        if w in wset or w in ('c', 'aujourd’hui'): sub[w] = v
miss_g = sorted(w for w in wset if w not in sub and not w.isdigit())
print('gloss words', len(sub), 'MISSING:', miss_g)
open(f'{OUT}/data/gloss_{pid}.js', 'w').write('window.GLOSS=' + json.dumps(sub, ensure_ascii=False) + ';')
print('built', pid, 'audio', aud, 'chapters', [(c['id'], c['t']) for c in chs])

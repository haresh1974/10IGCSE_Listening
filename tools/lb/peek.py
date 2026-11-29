# -*- coding: utf-8 -*-
"""peek.py <pid> : prints question text, mark scheme answers and the transcript, and renders montages of pages 3-8 to work/<pid>/m*.png for viewing."""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extract as e, pymupdf
from PIL import Image
pid = sys.argv[1]; R = '/home/claude/10igcse_listening'
os.system(f'cd {R}/tools && python3 lb/extract.py {pid} | tail -2')
a = json.load(open(f'{R}/work/{pid}/auto.json'))
for n in range(1, 38):
    q = a['q'][str(n)]
    print(n, 'p', q['page'], 'b', len(q['boxes']), '|', ' / '.join(l[0] for l in q['lines'] if not l[0].startswith(('©', '[Turn', '[Total'))), '| ans', a['ms'][str(n)])
print('---- SILENCES', [round(s[2]) for s in a['sil'][:26]])
for i, l in enumerate(a['tr']):
    if l.startswith(('(Pause', '(Repeat')) or 'Permission to' in l: continue
    if i > 235: break
    print(i, l)
d = pymupdf.open(e.paths(pid)['qp']); os.makedirs(f'{R}/work/{pid}', exist_ok=True)
for k, (x, y) in enumerate([(3, 4), (5, 6), (7, 8)]):
    ims = []
    for p in (x, y):
        d[p - 1].get_pixmap(dpi=62).save(f'/tmp/_pg{p}.png'); ims.append(Image.open(f'/tmp/_pg{p}.png'))
    W = sum(i.width for i in ims); H = max(i.height for i in ims); m = Image.new('RGB', (W, H), 'white'); xo = 0
    for i in ims: m.paste(i, (xo, 0)); xo += i.width
    m.save(f'{R}/work/{pid}/m{k+1}.png')

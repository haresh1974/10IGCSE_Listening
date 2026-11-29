import os
# -*- coding: utf-8 -*-
"""extract.py <pid>  e.g. s24_11 : reads QP/MS/QR/audio and writes work/<pid>/auto.json (questions with geometry, answers, transcript, chapter times)."""
import sys, re, json, os, subprocess, pymupdf
SRC = '/mnt/user-data/uploads/0520 2'
def paths(pid):
    """Handles both naming styles: 0520_<s>_qp_<p>.pdf and the long 2026 names."""
    s, p = pid.split('_'); d = f'{SRC}/0520_{s}'; b = f'{d}/0520_{s}'
    mon = {'m': 'March', 's': 'June', 'w': 'November'}[s[0]]
    long = lambda k: f'{d}/0520 French - Foreign Language {mon} 20{s[1:]} {k}  {p}'
    pick = lambda short, lk, ext: short if os.path.exists(short) else long(lk) + ext
    return dict(qp=pick(f'{b}_qp_{p}.pdf', 'Question Paper', '.pdf'), ms=pick(f'{b}_ms_{p}.pdf', 'Mark Scheme', '.pdf'),
                qr=pick(f'{b}_qr_{p}.pdf', 'Transcript', '.pdf'), sf=pick(f'{b}_sf_{p}.mp3', 'Supporting File', '.mp3'))
def squares(page):
    out = []
    for dr in page.get_drawings():
        r = dr['rect']
        if 21.5 <= r.width <= 23.2 and 21.5 <= r.height <= 23.2 and abs(r.width - r.height) < 1.0: out.append((round(r.x0, 1), round(r.y0, 1), round(r.width, 1)))
    return sorted(set(out), key=lambda t: (t[1], t[0]))
def ms_answers(path):
    d = pymupdf.open(path); t = '\n'.join(p.get_text() for p in d)
    ans = {}
    for m in re.finditer(r'(?m)^\s*(\d{1,2})\s*\n\s*([A-F](?:\s*[/,]\s*[A-F])*)\s*\n', t): ans.setdefault(int(m[1]), re.sub(r'\s*,\s*', '/', m[2]).replace(' ', ''))
    return ans
def questions(pid):
    P = paths(pid); d = pymupdf.open(P['qp']); Q = {}
    order = []
    for pn in range(3, len(d) + 1):
        pg = d[pn - 1]; W = pg.get_text('words'); sq = squares(pg)
        starts = sorted([(w[1], int(w[4])) for w in W if w[0] < 62 and re.fullmatch(r'\d{1,2}', w[4]) and 1 <= int(w[4]) <= 37 and w[2] - w[0] < 20], key=lambda t: t[0])
        # a question number is followed on the same line by nothing else of the number kind; keep monotonic
        keep = []; last = max(order) if order else 0
        for y, n in starts:
            if n == last + 1: keep.append((y, n)); last = n; order.append(n)
        pills = sorted([w[1] for w in W if w[4] == '[1]' or w[4] == '[2]'])
        for i, (y, n) in enumerate(keep):
            y1 = keep[i + 1][0] if i + 1 < len(keep) else 800
            boxes = [s for s in sq if y - 6 <= s[1] < y1 - 6]
            pl = [p for p in pills if y <= p < y1]
            lines = {}
            for w in W:
                if y - 2 <= w[1] < y1 and not re.fullmatch(r'\[\d\]|[A-F]', w[4]):
                    lines.setdefault(round(w[1] / 4), []).append(w)
            txt = [(k, ' '.join(x[4] for x in sorted(v, key=lambda a: a[0])), min(x[0] for x in v), min(x[1] for x in v)) for k, v in sorted(lines.items())]
            Q[n] = dict(n=n, page=pn, y=y, y1=y1, boxes=boxes, pill=pl[0] if pl else None, lines=[(t[1], round(t[2]), round(t[3])) for t in txt])
    return Q
def transcript_lines(path):
    d = pymupdf.open(path); raw = []
    for i, p in enumerate(d):
        if i == 0: continue
        raw += p.get_text().split('\n')
    out = []
    for l in raw:
        l = l.replace('\t', ' ').rstrip()
        if not l.strip(): continue
        if re.match(r'^(©|\[Turn|0520/1\d|\d+$|E\s*$)', l.strip()) or l.startswith('Cambridge Assessment') or l.startswith('Paper 1, Listening'): continue
        out.append(l)
    return out
def silences(mp3):
    o = subprocess.run(['ffmpeg', '-i', mp3, '-af', 'silencedetect=noise=-38dB:d=6', '-f', 'null', '-'], capture_output=True, text=True).stderr
    res = []; st = None
    for a, b, c in re.findall(r'silence_start: ([\d.]+)|silence_end: ([\d.]+) \| silence_duration: ([\d.]+)', o):
        if a: st = float(a)
        else: res.append((round(st, 1), round(float(b), 1), round(float(c), 1)))
    dur = re.search(r'Duration: (\d+):(\d+):([\d.]+)', o); D = int(dur[1]) * 3600 + int(dur[2]) * 60 + float(dur[3])
    return res, D
if __name__ == '__main__':
    pid = sys.argv[1]; P = paths(pid); os.makedirs(f'/home/claude/10igcse_listening/work/{pid}', exist_ok=True)
    Q = questions(pid); A = ms_answers(P['ms']); T = transcript_lines(P['qr']); S, D = silences(P['sf'] if os.path.exists(P['sf']) else next(f'/home/claude/10igcse_listening_audio_{k}/{pid}.mp3' for k in (1,2) if os.path.exists(f'/home/claude/10igcse_listening_audio_{k}/{pid}.mp3')))
    json.dump(dict(pid=pid, q=Q, ms=A, tr=T, sil=S, dur=D), open(f'/home/claude/10igcse_listening/work/{pid}/auto.json', 'w'), ensure_ascii=False)
    print(pid, 'questions', len(Q), sorted(Q)[:3], '...', max(Q), 'ms answers', len(A), 'transcript lines', len(T), 'silences', len(S), 'dur', D)
    bad = [n for n in range(1, 38) if n not in Q or (not Q[n]['boxes'] and n not in range(15, 20)) or n not in A]
    print('problems:', bad)

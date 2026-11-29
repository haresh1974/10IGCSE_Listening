# -*- coding: utf-8 -*-
"""resources.py <pid> [<pid> ...]: lists built Listening papers in the French with Haresh site (seed/resources.json, group 'IGCSE Listening')."""
import json, sys
P = '/home/claude/mes-devoirs/seed/resources.json'
SES = {'m': 'March', 's': 'May/June', 'w': 'October/November'}
DESC = 'Cambridge IGCSE French 0520 Paper 1 Listening. Real exam audio, the question paper on screen, hints on request, English help, the transcript with tap-a-word meanings, and instant marking.'
r = json.load(open(P)); have = {x['id'] for x in r}
for pid in sys.argv[1:]:
    s, p = pid.split('_'); rid = f'igl-{s}-{p}'
    if rid in have: continue
    r.append({"id": rid, "title": f"{SES[s[0]]} 20{s[1:]} · Paper {p}", "desc": DESC, "group": "IGCSE Listening", "skill": "Listening", "boards": ["IGCSE"],
              "url": f"https://haresh1974.github.io/10IGCSE_Listening/?p={pid}", "access": "open"})
json.dump(r, open(P, 'w'), ensure_ascii=False, indent=1)
print('listed', sys.argv[1:])

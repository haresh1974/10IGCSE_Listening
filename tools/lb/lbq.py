# -*- coding: utf-8 -*-
"""Helpers for per-paper content files (tools/content/<pid>.py).
   Question builders: P (picture), T (text tick), TWO (choose two), LET (match a letter).
   x   = wrong-option explanations shown after the answer: {L: (kind, english, french, quote)}  kind: none | heard | opp.  Wrong options not listed are 'none' (never said).
   dx  = hints shown on request: [(L or None, english, french, quote)]
   heard = words in the recording that relate to each option: {L: [(french, english)]}
"""
N = ('none', 'Never mentioned in the recording.', 'Jamais mentionné dans l’enregistrement.', '')
def _q(n, stem, en, opts, x, ev, dx, heard, kind, pic):
    return dict(n=n, stem=stem, stem_en=en, opts=opts, x=x or {}, ev=ev if isinstance(ev, list) else [ev], dx=dx or [], heard=heard or {}, kind=kind, pic=pic)
def P(n, stem, en, opts, ev, x=None, dx=None, heard=None): return _q(n, stem, en, opts, x, ev, dx, heard, 'tick', True)
def T(n, stem, en, opts, ev, x=None, dx=None, heard=None): return _q(n, stem, en, opts, x, ev, dx, heard, 'tick', False)
def TWO(n, opts, ev, x=None, dx=None, heard=None): return _q(n, '', '', opts, x, ev, dx, heard, 'two', False)
def LET(n, who, ev): return dict(n=n, who=who, ev=ev if isinstance(ev, list) else [ev], kind='letter')

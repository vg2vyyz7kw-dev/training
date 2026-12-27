#!/usr/bin/env python3
"""Reconstruit l'index de la bibliothèque à partir des fichiers de veille.

Usage : python3 outils/bibliotheque.py [actu|energie|fond ...]
Sans argument, les trois index sont reconstruits.
Écrit veille/index.<source>.json : {"maj": "AAAA-MM-JJ", "items": [[date, rubrique, thème, genre, titre, minutes], ...]}
"""
import glob, json, os, re, sys

RACINE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'veille')
SOURCES = ['actu', 'energie', 'fond']
THEMES = {'energie', 'batiment', 'nature', 'histoire', 'politique', 'monde', 'sciences', 'corps', 'data', 'esprit', 'langue', 'culture'}


def theme(x):
    h = x.get('h')
    if isinstance(h, str) and h in THEMES:
        return h
    c = x.get('c') or ''
    g = (x.get('g') or '').lower()
    if c in ('energie', 'zoom'):
        return 'batiment'
    if c == 'travail':
        return 'data'
    if c in ('esprit', 'idees'):
        return 'esprit'
    if c == 'langue':
        return 'langue'
    if c == 'waw':
        return 'sciences'
    if c == 'actu':
        if 'france' in g or 'conomie' in g:
            return 'politique'
        if 'science' in g or 'tech' in g:
            return 'sciences'
        return 'monde'
    if c == 'fond':
        for mot, th in (('nergie', 'energie'), ('climat', 'energie'), ('financ', 'politique'), ('politi', 'politique'),
                        ('nature', 'nature'), ('techni', 'sciences'), ('num', 'sciences'), ('histoire', 'histoire'),
                        ('art', 'histoire'), ('corps', 'corps'), ('sant', 'corps')):
            if mot in g:
                return th
    return 'culture'


def minutes(x):
    mots = len(' '.join(str(x.get(k) or '') for k in ('x', 'r', 'p', 'm')).split())
    return max(1, round(mots / 3.3 / 60))


def construit(src):
    items = []
    for f in sorted(glob.glob(os.path.join(RACINE, '*.%s.json' % src))):
        d = os.path.basename(f)[:10]
        if not re.match(r'^\d{4}-\d\d-\d\d$', d):
            continue
        try:
            data = json.load(open(f, encoding='utf-8'))
        except Exception:
            continue
        vus = set()
        for x in data.get('items') or []:
            t = x.get('t') if isinstance(x, dict) else None
            if not isinstance(t, str) or not t or t in vus or x.get('c') == 'offres':
                continue
            vus.add(t)
            items.append([d, x.get('c') or 'actu', theme(x), (x.get('g') or '')[:40], t, minutes(x)])
    items.sort(key=lambda e: e[0], reverse=True)
    maj = items[0][0] if items else ''
    with open(os.path.join(RACINE, 'index.%s.json' % src), 'w', encoding='utf-8') as o:
        json.dump({'maj': maj, 'items': items}, o, ensure_ascii=False, separators=(',', ':'))
    return len(items)


if __name__ == '__main__':
    for s in (sys.argv[1:] or SOURCES):
        if s in SOURCES:
            print(s, construit(s))

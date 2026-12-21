#!/usr/bin/env python3
"""Scenariusz .md  ->  szablon JSON dla edytora.
Użycie: python3 md2template.py <plik.md> <nr odcinka> [folder_audio]
Przykład: python3 md2template.py ../02-scenariusze/modul0-odc01-05.md 1
Każda scena '**NN Nazwa** [opis wizualny] „tekst lektora”' -> plansza z tytułem, opisem
wizualnym (do zastąpienia grafiką/postacią w edytorze), tekstem lektora w polu 'lektor'
i szacowanym czasem. Jeśli podasz folder_audio z plikami NN.mp3, zostaną podpięte."""
import re, sys, json, os
md_path, ep = sys.argv[1], int(sys.argv[2]); adir = sys.argv[3] if len(sys.argv) > 3 else None
md = open(md_path, encoding='utf-8').read()
s = md.index(f'## Odcinek {ep}:'); e = md.find(f'## Odcinek {ep+1}:'); t = md[s:e if e > 0 else None]
title = re.match(r'## Odcinek \d+: ([^\n(]+)', t).group(1).strip()
t = t.replace('\\[', '[').replace('\\]', ']').replace('&#91;', '[').replace('\\\n', '\n')
scenes = []
for m in re.finditer(r'\*\*(\d\d) ([^*]+)\*\*(.*?)(?=\*\*\d\d |\Z)', t, re.S):
    num, name, body = m.group(1), m.group(2).strip(), m.group(3)
    code = re.search(r'```python\n(.*?)```', body, re.S); code = code.group(1).rstrip() if code else None
    body = re.sub(r'```python\n.*?```', '', body, flags=re.S)
    vis = ''; mv = re.match(r'\s*\[([^\]]*)\]', body)
    if mv: vis = mv.group(1); body = body[mv.end():]
    i, j = body.find('„'), body.rfind('”'); txt = re.sub(r'\s+', ' ', body[i+1:j]).strip() if i >= 0 else ''
    if not txt and not vis: continue
    dur = max(4.0, round(len(txt.split()) / 2.4 + 1.0, 1))
    L = [dict(type='text', text=name, x=960, y=110, size=64, color='#36e0ff', align='center', box=False, maxw=1700, src='', h=600, w=400, anim='up', start=0.2, dur=0.6, end=None)]
    if code:
        L.append(dict(type='code', text=code, x=960, y=580, size=40, color='#ffffff', align='left', box=False, maxw=1500, src='', h=600, w=400, anim='type', start=1.0, dur=max(2.0, dur - 2), end=None))
    elif vis:
        L.append(dict(type='text', text=vis, x=960, y=540, size=56, color='#ffffff', align='center', box=True, maxw=1300, src='', h=600, w=400, anim='pop', start=0.8, dur=0.6, end=None))
    audio = ''
    if adir:
        p = os.path.join(adir, f'{num}.mp3')
        if os.path.exists(p): audio = p.replace('\\', '/')
    scenes.append(dict(id=num, name=name, duration=dur, audio=audio, notes=txt, transition=dict(type='fade', dur=0.5), layers=L))
out = dict(name=f'odc{ep:02d}', title=title, width=1920, height=1080, fps=24, scenes=scenes)
dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'projekty', f'odc{ep:02d}.json')
json.dump(out, open(dst, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'{dst}: {len(scenes)} plansz, ok. {sum(s["duration"] for s in scenes):.0f} s')

#!/usr/bin/env python3
"""Pulpit Ignatech: serwer WWW (tylko biblioteka standardowa Pythona + ffmpeg/ffprobe).
Dane (projekty, assety, filmy) w folderze ROOT (domyślnie folder nad 06-edytor, w Dockerze /data).
Uruchom: python3 serve.py  ->  http://127.0.0.1:8765/ (w Dockerze nasłuchuje na 0.0.0.0, autoryzację robi Cosmos)."""
import http.server, json, os, re, shutil, sqlite3, subprocess, sys, threading, time, urllib.parse, webbrowser

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.environ.get('ROOT') or os.path.dirname(HERE))
HOST = os.environ.get('HOST', '127.0.0.1'); PORT = int(os.environ.get('PORT', 8765))
PROJ = os.path.join(ROOT, '06-edytor', 'projekty'); THUMBS = os.path.join(ROOT, '06-edytor', 'miniatury')
FILMS = os.path.join(ROOT, '07-filmy'); UPL = os.path.join(ROOT, '08-assety')
DB = os.path.join(ROOT, '06-edytor', 'assety.db')
for d in (PROJ, THUMBS, FILMS, UPL): os.makedirs(d, exist_ok=True)
KINDS = {'png': 'obraz', 'jpg': 'obraz', 'jpeg': 'obraz', 'webp': 'obraz', 'gif': 'obraz',
         'mp3': 'audio', 'wav': 'audio', 'ogg': 'audio', 'm4a': 'audio', 'mp4': 'wideo', 'webm': 'wideo'}
SKIP = {'zrodla-gemini', '__pycache__', 'miniatury', 'node_modules'}
R = {}; LOCK = threading.Lock()

def safe(rel):
    p = os.path.abspath(os.path.join(ROOT, rel.lstrip('/')))
    if not (p == ROOT or p.startswith(ROOT + os.sep)): raise ValueError('ścieżka poza folderem danych')
    return p
def rel(p): return os.path.relpath(p, ROOT).replace(os.sep, '/')
def clean(n): return re.sub(r'[^\w.\-]+', '_', os.path.basename(n)) or 'plik'

# ---------- baza assetów ----------
def db():
    c = sqlite3.connect(DB); c.row_factory = sqlite3.Row
    c.execute('''CREATE TABLE IF NOT EXISTS assets(id INTEGER PRIMARY KEY, path TEXT UNIQUE, name TEXT, kind TEXT,
      tags TEXT DEFAULT '', note TEXT DEFAULT '', size INTEGER, dur REAL, w INTEGER, h INTEGER, mtime REAL)''')
    return c
def probe(p):
    try:
        o = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=width,height',
                                                '-of', 'json', p], text=True, timeout=20))
        s = (o.get('streams') or [{}])[0]; return float(o['format'].get('duration') or 0) or None, s.get('width'), s.get('height')
    except Exception: return None, None, None
def thumb(aid, p, kind):
    out = os.path.join(THUMBS, f'{aid}.jpg')
    if kind == 'audio' or os.path.exists(out): return
    cmd = ['ffmpeg', '-y', '-loglevel', 'error'] + (['-ss', '1'] if kind == 'wideo' else []) + ['-i', p, '-frames:v', '1', '-vf', 'scale=320:-2', out]
    try: subprocess.run(cmd, timeout=30)
    except Exception: pass
def scan():
    c = db(); seen = set(); n = 0
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [x for x in dn if x not in SKIP and not x.startswith('.') and os.path.join(dp, x) != FILMS]
        for f in fn:
            k = KINDS.get(f.lower().rsplit('.', 1)[-1])
            if not k: continue
            p = os.path.join(dp, f); r = rel(p); seen.add(r); st = os.stat(p)
            row = c.execute('SELECT id,mtime FROM assets WHERE path=?', (r,)).fetchone()
            if row and abs(row['mtime'] - st.st_mtime) < 1: continue
            dur, w, h = probe(p)
            if row: c.execute('UPDATE assets SET size=?,dur=?,w=?,h=?,mtime=? WHERE id=?', (st.st_size, dur, w, h, st.st_mtime, row['id'])); aid = row['id']
            else:
                tags = ' '.join(x for x in re.split(r'[/\\]', os.path.dirname(r)) if x)
                aid = c.execute('INSERT INTO assets(path,name,kind,tags,size,dur,w,h,mtime) VALUES(?,?,?,?,?,?,?,?,?)', (r, f, k, tags, st.st_size, dur, w, h, st.st_mtime)).lastrowid
            thumb(aid, p, k); n += 1
    for row in c.execute('SELECT id,path FROM assets').fetchall():
        if row['path'] not in seen: c.execute('DELETE FROM assets WHERE id=?', (row['id'],))
    c.commit(); c.close(); return n

# ---------- scenariusze / projekty / filmy ----------
def scenarios():
    out = []
    d = os.path.join(ROOT, '02-scenariusze')
    if not os.path.isdir(d): return out
    for f in sorted(os.listdir(d)):
        if f.endswith('.md') and 'segment-kodu' not in f and 'kod-v3' not in f:
            t = open(os.path.join(d, f), encoding='utf-8').read()
            for m in re.finditer(r'^## Odcinek (\d+): ([^\n(]+)', t, re.M):
                out.append(dict(file='02-scenariusze/' + f, ep=int(m.group(1)), title=m.group(2).strip()))
    return out
def md2template(mdrel, ep):
    t = open(safe(mdrel), encoding='utf-8').read()
    s = t.index(f'## Odcinek {ep}:'); e = t.find(f'## Odcinek {ep+1}:'); t = t[s:e if e > 0 else None]
    title = re.match(r'## Odcinek \d+: ([^\n(]+)', t).group(1).strip()
    t = t.replace('\\[', '[').replace('\\]', ']').replace('&#91;', '[').replace('\\\n', '\n'); scenes = []
    for m in re.finditer(r'\*\*(\d\d) ([^*]+)\*\*(.*?)(?=\*\*\d\d |\Z)', t, re.S):
        num, name, body = m.group(1), m.group(2).strip(), m.group(3)
        code = re.search(r'```python\n(.*?)```', body, re.S); code = code.group(1).rstrip() if code else None
        body = re.sub(r'```python\n.*?```', '', body, flags=re.S); vis = ''
        mv = re.match(r'\s*\[([^\]]*)\]', body)
        if mv: vis = mv.group(1); body = body[mv.end():]
        i, j = body.find('„'), body.rfind('”'); txt = re.sub(r'\s+', ' ', body[i+1:j]).strip() if i >= 0 else ''
        if not txt and not vis: continue
        dur = max(4.0, round(len(txt.split()) / 2.4 + 1.0, 1))
        base = dict(type='text', text='', x=960, y=540, size=70, color='#ffffff', align='center', box=False, maxw=1500, src='', h=600, w=400, anim='fade', start=0.3, dur=0.6, end=None)
        L = [dict(base, text=name, y=110, size=64, color='#36e0ff', maxw=1700, anim='up', start=0.2)]
        if code: L.append(dict(base, type='code', text=code, y=580, size=40, align='left', anim='type', start=1.0, dur=max(2.0, dur - 2)))
        elif vis: L.append(dict(base, text=vis, size=56, box=True, maxw=1300, anim='pop', start=0.8))
        scenes.append(dict(id=num, name=name, duration=dur, audio='', notes=txt, transition=dict(type='fade', dur=0.5), layers=L))
    return dict(name=f'odc{ep:02d}', title=title, width=1920, height=1080, fps=24, scenes=scenes)
def projects():
    out = []
    for f in sorted(os.listdir(PROJ)):
        if f.endswith('.json'):
            try:
                p = json.load(open(os.path.join(PROJ, f), encoding='utf-8')); st = os.stat(os.path.join(PROJ, f))
                out.append(dict(file=f, name=p.get('name', f), title=p.get('title', ''), scenes=len(p['scenes']),
                                dur=round(sum(s['duration'] for s in p['scenes'])), mtime=st.st_mtime))
            except Exception: pass
    return out
def films():
    return sorted([dict(file='07-filmy/' + f, size=os.path.getsize(os.path.join(FILMS, f)), mtime=os.path.getmtime(os.path.join(FILMS, f)))
                   for f in os.listdir(FILMS) if f.lower().endswith(('.mp4', '.webm'))], key=lambda x: -x['mtime'])

class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def end_headers(self): self.send_header('Cache-Control', 'no-store'); super().end_headers()
    def translate_path(self, path):
        p = urllib.parse.unquote(urllib.parse.urlparse(path).path)
        if p in ('/', ''): return os.path.join(HERE, 'dashboard.html')
        if p.startswith('/06-edytor/'):
            f = os.path.join(HERE, p[len('/06-edytor/'):])
            if os.path.isfile(f) and not p.startswith('/06-edytor/projekty') and '..' not in p: return f
        f = os.path.abspath(os.path.join(ROOT, p.lstrip('/')))
        return f if (f == ROOT or f.startswith(ROOT + os.sep)) else os.path.join(HERE, 'nonexistent')
    def body(self): return self.rfile.read(int(self.headers.get('Content-Length', 0)))
    def send_json(self, o, code=200):
        b = json.dumps(o, ensure_ascii=False).encode()
        self.send_response(code); self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)

    def do_GET(self):
        u = urllib.parse.urlparse(self.path); q = {k: v[0] for k, v in urllib.parse.parse_qs(u.query).items()}
        try:
            if u.path == '/api/list': return self.send_json([p['file'] for p in projects()])
            if u.path == '/api/projects': return self.send_json(projects())
            if u.path == '/api/scenarios': return self.send_json(scenarios())
            if u.path == '/api/films': return self.send_json(films())
            if u.path == '/api/duration':
                d = probe(safe(q['path']))[0]; return self.send_json({'duration': d})
            if u.path == '/api/assets':
                c = db(); sql, a = 'SELECT * FROM assets WHERE 1=1', []
                if q.get('kind'): sql += ' AND kind=?'; a.append(q['kind'])
                for w in (q.get('q') or '').split():
                    sql += ' AND (name LIKE ? OR tags LIKE ? OR note LIKE ? OR path LIKE ?)'; a += [f'%{w}%'] * 4
                rows = [dict(r) for r in c.execute(sql + ' ORDER BY path LIMIT 2000', a)]; c.close()
                for r in rows: r['thumb'] = f"06-edytor/miniatury/{r['id']}.jpg" if r['kind'] != 'audio' else None
                return self.send_json(rows)
            if u.path == '/api/assets/scan': return self.send_json({'new': scan()})
        except Exception as e: return self.send_json({'error': str(e)}, 400)
        return super().do_GET()

    def do_POST(self):
        u = urllib.parse.urlparse(self.path); q = {k: v[0] for k, v in urllib.parse.parse_qs(u.query).items()}
        try:
            if u.path == '/api/save':
                name = clean(q['name']); name = name if name.endswith('.json') else name + '.json'; p = os.path.join(PROJ, name)
                if os.path.exists(p): shutil.copy(p, p + '.bak')
                open(p, 'wb').write(self.body()); return self.send_json({'ok': True, 'path': 'projekty/' + name})
            if u.path == '/api/project/new':   # z scenariusza: {file, ep} lub pusty
                d = json.loads(self.body() or '{}')
                P = md2template(d['file'], int(d['ep'])) if d.get('file') else dict(name=clean(d.get('name', 'nowy')), title='', width=1920, height=1080, fps=24,
                    scenes=[dict(id='01', name='Plansza 1', duration=6, audio='', notes='', transition=dict(type='fade', dur=.5), layers=[])])
                name = clean(d.get('name') or P['name']); P['name'] = name; p = os.path.join(PROJ, name + '.json')
                if os.path.exists(p): return self.send_json({'error': 'projekt już istnieje: ' + name}, 409)
                json.dump(P, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); return self.send_json({'ok': True, 'file': name + '.json'})
            if u.path == '/api/project/dup':
                src = os.path.join(PROJ, clean(q['file'])); dst = os.path.join(PROJ, clean(q['to']) + '.json'); assert os.path.exists(src) and not os.path.exists(dst)
                P = json.load(open(src, encoding='utf-8')); P['name'] = clean(q['to']); json.dump(P, open(dst, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
                return self.send_json({'ok': True})
            if u.path == '/api/project/delete':   # do kosza (.deleted), nie kasujemy na zawsze
                p = os.path.join(PROJ, clean(q['file'])); os.replace(p, p + '.deleted'); return self.send_json({'ok': True})
            if u.path == '/api/assets/upload':
                name = clean(q['name']); k = KINDS.get(name.lower().rsplit('.', 1)[-1])
                if not k: return self.send_json({'error': 'nieobsługiwany typ pliku'}, 400)
                d = os.path.join(UPL, k); os.makedirs(d, exist_ok=True); p = os.path.join(d, name)
                if os.path.exists(p): name = f'{int(time.time())}_{name}'; p = os.path.join(d, name)
                open(p, 'wb').write(self.body()); return self.send_json({'ok': True, 'path': rel(p), 'new': scan()})
            if u.path == '/api/assets/update':
                d = json.loads(self.body()); c = db(); c.execute('UPDATE assets SET tags=?, note=?, name=? WHERE id=?', (d.get('tags', ''), d.get('note', ''), d['name'], d['id'])); c.commit(); c.close()
                return self.send_json({'ok': True})
            if u.path == '/api/assets/delete':   # usuwa wpis i przenosi plik do 08-assety/kosz
                c = db(); row = c.execute('SELECT path FROM assets WHERE id=?', (q['id'],)).fetchone()
                if row:
                    k = os.path.join(UPL, 'kosz'); os.makedirs(k, exist_ok=True); shutil.move(safe(row['path']), os.path.join(k, os.path.basename(row['path'])))
                    c.execute('DELETE FROM assets WHERE id=?', (q['id'],)); c.commit()
                c.close(); return self.send_json({'ok': True})
            if u.path == '/api/render/begin':
                cfg = json.loads(self.body()); name = clean(cfg['name'])
                tmp = os.path.join(FILMS, name + '.video.tmp.mp4'); R.clear(); R.update(cfg=cfg, name=name, tmp=tmp, n=0)
                R['p'] = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(cfg['fps']), '-c:v', 'mjpeg', '-i', '-',
                                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
                return self.send_json({'ok': True})
            if u.path == '/api/render/frame': R['p'].stdin.write(self.body()); R['n'] += 1; return self.send_json({'n': R['n']})
            if u.path == '/api/render/finish':
                R['p'].stdin.close(); R['p'].wait(); cfg = R['cfg']; out = os.path.join(FILMS, R['name'] + '.mp4')
                tracks = [(safe(t['path']), t['start']) for t in cfg['audio'] if t.get('path')]
                if tracks:
                    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', R['tmp']]
                    for p, _ in tracks: cmd += ['-i', p]
                    fl = ''.join(f'[{i+1}:a]adelay={int(s*1000)}|{int(s*1000)}[a{i}];' for i, (_, s) in enumerate(tracks)) + ''.join(f'[a{i}]' for i in range(len(tracks))) + f'amix=inputs={len(tracks)}:normalize=0[a]'
                    subprocess.check_call(cmd + ['-filter_complex', fl, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out]); os.remove(R['tmp'])
                else: os.replace(R['tmp'], out)
                return self.send_json({'ok': True, 'file': '07-filmy/' + R['name'] + '.mp4', 'frames': R['n']})
        except Exception as e: return self.send_json({'error': str(e)}, 500)
        self.send_json({'error': 'nieznane'}, 404)

if __name__ == '__main__':
    threading.Thread(target=scan, daemon=True).start()
    srv = http.server.ThreadingHTTPServer((HOST, PORT), H); url = f'http://127.0.0.1:{PORT}/'
    print('=' * 60, '\n Serwer działa.\n Otwórz pulpit: ' + url + '\n (Ctrl+C kończy)\n' + '=' * 60, flush=True)
    if not os.environ.get('NO_BROWSER') and not os.path.exists('/.dockerenv'): threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try: srv.serve_forever()
    except KeyboardInterrupt: print('Serwer zatrzymany.')

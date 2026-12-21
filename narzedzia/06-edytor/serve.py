#!/usr/bin/env python3
"""Lokalny serwer edytora Ignatech: pliki statyczne + zapis szablonów + render do MP4 (ffmpeg).
Uruchom:  python3 serve.py   i otwórz  http://127.0.0.1:8765/06-edytor/editor.html
Wymaga tylko Pythona 3 i ffmpeg/ffprobe w PATH (Windows: ffmpeg.exe w PATH)."""
import http.server, json, os, subprocess, sys, threading, urllib.parse, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)            # folder Ignatech
PORT = int(os.environ.get('PORT', 8765))
R = {}                                  # stan bieżącego renderu
LOCK = threading.Lock()

def safe(rel):
    p = os.path.abspath(os.path.join(ROOT, rel))
    if not (p == ROOT or p.startswith(ROOT + os.sep)):
        raise ValueError('ścieżka poza folderem Ignatech')
    return p

class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(self, *a): pass
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store'); super().end_headers()
    def body(self):
        return self.rfile.read(int(self.headers.get('Content-Length', 0)))
    def send_json(self, o, code=200):
        b = json.dumps(o, ensure_ascii=False).encode()
        self.send_response(code); self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)

    def do_GET(self):
        u = urllib.parse.urlparse(self.path); q = urllib.parse.parse_qs(u.query)
        try:
            if u.path == '/api/list':
                d = os.path.join(HERE, 'projekty')
                return self.send_json(sorted(f for f in os.listdir(d) if f.endswith('.json')))
            if u.path == '/api/duration':
                p = safe(q['path'][0])
                out = subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                               '-of', 'csv=p=0', p], text=True).strip()
                return self.send_json({'duration': float(out)})
            if u.path == '/api/assets':   # lista obrazów i audio do wyboru w edytorze
                res = {'img': [], 'audio': []}
                for dp, dn, fn in os.walk(ROOT):
                    dn[:] = [x for x in dn if not x.startswith(('.', '__')) and x not in ('zrodla-gemini',)]
                    for f in fn:
                        rel = os.path.relpath(os.path.join(dp, f), ROOT).replace(os.sep, '/')
                        e = f.lower().rsplit('.', 1)[-1]
                        if e in ('png', 'jpg', 'jpeg', 'webp') and '01-branding' in rel: res['img'].append(rel)
                        elif e in ('mp3', 'wav') : res['audio'].append(rel)
                res['img'].sort(); res['audio'].sort()
                return self.send_json(res)
        except Exception as e:
            return self.send_json({'error': str(e)}, 400)
        return super().do_GET()

    def do_POST(self):
        u = urllib.parse.urlparse(self.path); q = urllib.parse.parse_qs(u.query)
        try:
            if u.path == '/api/save':
                name = os.path.basename(q['name'][0])
                if not name.endswith('.json'): name += '.json'
                p = os.path.join(HERE, 'projekty', name)
                if os.path.exists(p): shutil.copy(p, p + '.bak')
                open(p, 'wb').write(self.body())
                return self.send_json({'ok': True, 'path': 'projekty/' + name})
            if u.path == '/api/render/begin':
                cfg = json.loads(self.body())
                OUT = os.path.join(ROOT, '07-filmy'); os.makedirs(OUT, exist_ok=True)
                name = os.path.basename(cfg['name']) or 'film'
                tmp = os.path.join(OUT, name + '.video.tmp.mp4')
                R.clear(); R.update(cfg=cfg, name=name, tmp=tmp, n=0)
                R['p'] = subprocess.Popen(
                    ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(cfg['fps']),
                     '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                     '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
                return self.send_json({'ok': True})
            if u.path == '/api/render/frame':
                R['p'].stdin.write(self.body()); R['n'] += 1
                return self.send_json({'n': R['n']})
            if u.path == '/api/render/finish':
                R['p'].stdin.close(); R['p'].wait()
                cfg = R['cfg']; out = os.path.join(ROOT, '07-filmy', R['name'] + '.mp4')
                tracks = [(safe(t['path']), t['start']) for t in cfg['audio'] if t.get('path')]
                if tracks:
                    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', R['tmp']]
                    for p, _ in tracks: cmd += ['-i', p]
                    fl = ''.join(f'[{i+1}:a]adelay={int(s*1000)}|{int(s*1000)}[a{i}];' for i, (_, s) in enumerate(tracks))
                    fl += ''.join(f'[a{i}]' for i in range(len(tracks))) + f'amix=inputs={len(tracks)}:normalize=0[a]'
                    cmd += ['-filter_complex', fl, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac',
                            '-b:a', '192k', '-shortest', out]
                    subprocess.check_call(cmd); os.remove(R['tmp'])
                else:
                    os.replace(R['tmp'], out)
                return self.send_json({'ok': True, 'file': '07-filmy/' + R['name'] + '.mp4', 'frames': R['n']})
        except Exception as e:
            return self.send_json({'error': str(e)}, 500)
        self.send_json({'error': 'nieznane'}, 404)

if __name__ == '__main__':
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', PORT), H)
    url = f'http://127.0.0.1:{PORT}/06-edytor/editor.html'
    print('=' * 60)
    print(' Serwer działa.')
    print(' Otwórz edytor: ' + url)
    print(' (Ctrl+C kończy)')
    print('=' * 60, flush=True)
    if not os.environ.get('NO_BROWSER'):
        import webbrowser; threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try: srv.serve_forever()
    except KeyboardInterrupt: print('Serwer zatrzymany.')

# Edytor filmów Ignatech (plansza po planszy)
Start: `python3 serve.py` (Windows: start.bat), potem http://127.0.0.1:8765/06-edytor/editor.html
Wymaga: Python 3 i ffmpeg w PATH. Folder 06-edytor musi leżeć w folderze Ignatech.
1. Szablon ze scenariusza: `python3 md2template.py ../02-scenariusze/modul0-odc01-05.md 1` -> projekty/odc01.json
2. W edytorze: lista plansz (lewo), podgląd (środek), właściwości (prawo), oś czasu warstw (dół).
   Klik w podgląd zaznacza warstwę, przeciąganie przesuwa; paski na osi: przeciągnij = start, prawy brzeg = czas animacji.
3. Pole „audio” = ścieżka do mp3 względem Ignatech; przycisk ustawia czas planszy wg długości głosu.
4. Ctrl+S zapis, Ctrl+Z cofnij, spacja odtwarza. „Renderuj MP4” -> 07-filmy/<nazwa>.mp4 (ffmpeg, z dźwiękiem).
Warstwy: text, emoji, image (np. 01-branding/pozy/*.png), code (linia po linii), rect. Animacje: fade, up, left, right, pop, type.
Przejścia: fade, slide, wipe, zoom, flash.

# Pulpit Ignatech
Zakładki: Projekty (szablony), Scenariusze (-> projekt), Assety (baza z wyszukiwaniem, tagami, miniaturami, uploadem), Filmy (07-filmy). Edytor: /06-edytor/editor.html.
Foldery danych: 06-edytor/projekty (szablony JSON), 06-edytor/assety.db, 07-filmy (render), 08-assety (uploady; usunięte -> 08-assety/kosz).

## Lokalnie
`python3 serve.py` (Windows: start.bat). Wymaga Python 3 i ffmpeg. Otwiera przeglądarkę na http://127.0.0.1:8765/

## Docker + Cosmos Server
1. `cd 06-edytor && IGNATECH_DIR=/ścieżka/do/Ignatech docker compose up -d --build`
2. Sieć Dockera: compose dołącza kontener do istniejącej sieci Cosmosa (domyślnie `cosmos-network`, zmień zmienną COSMOS_NETWORK; nazwę sprawdzisz `docker network ls`).
3. W Cosmos: URLs -> New -> Reverse proxy do `http://ignatech-pulpit:8765`, włącz Authentication (Smart Shield + logowanie + 2FA po stronie Cosmosa). Aplikacja nie ma własnego logowania, więc NIE publikuj portu 8765 poza sieć Dockera.
4. Render MP4 robi przeglądarka (klatki -> serwer -> ffmpeg), więc kontener nie potrzebuje GPU ani przeglądarki.

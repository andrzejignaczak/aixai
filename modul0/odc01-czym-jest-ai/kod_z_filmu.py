"""Odc. 1: kod z segmentu "Zajrzyjmy do kodu" (dokładnie ten, który pisze się w filmie).

Komputer ma sam znaleźć granicę między "tanio" a "drogo", mając tylko przykłady.
Nikt nie podaje mu tej granicy: sprawdza wszystkie możliwe i wybiera najlepszą.

Uruchomienie:  python kod_z_filmu.py   (oczekiwany wynik: Próg: 55 zł)
"""

# Zmienna to pudełko z naklejką: po lewej nazwa, znak = wkłada do pudełka wartość.
# Lista to kilka liczb w nawiasach kwadratowych, oddzielonych przecinkami.
ceny = [10, 25, 40, 55, 80, 95, 120, 150]      # osiem cen w złotych
drogie = [0, 0, 0, 0, 1, 1, 1, 1]              # opinie klientów: 0 = tanio, 1 = drogo
najlepszy = 0                                   # tu zapamiętamy najlepszą granicę
najmniej_bledow = 8                             # start od najgorszego wyniku (8 cen = 8 błędów)

# Pętla for: powtórz wszystko, co jest wcięte pod spodem, dla każdej liczby z range.
# range(0, 200, 5) to liczby 0, 5, 10, ... 195. Aktualna granica ląduje w zmiennej prog.
for prog in range(0, 200, 5):
    bledy = 0                                   # dla każdej granicy liczymy błędy od zera
    # zip skleja dwie listy w pary: (10, 0), (25, 0), (40, 0), ...
    for cena, odp in zip(ceny, drogie):
        # (cena > prog) to nasze zgadywanie: powyżej granicy mówimy "drogo" (prawda = 1).
        # != znaczy "jest różne od". Jeśli zgadnięcie różni się od opinii klienta, to błąd.
        if (cena > prog) != odp:
            bledy = bledy + 1                   # weź bledy, dodaj 1, włóż z powrotem
    # Wcięcie cofnięte o jeden poziom: jesteśmy znów w dużej pętli, po sprawdzeniu wszystkich cen.
    if bledy < najmniej_bledow:                 # czy ta granica jest lepsza niż dotychczasowa?
        najmniej_bledow = bledy                 # zapamiętaj nowy rekord błędów
        najlepszy = prog                        # zapamiętaj granicę, która go ustanowiła
# Bez wcięcia: wykona się dopiero po zakończeniu wszystkich pętli.
print("Próg:", najlepszy, "zł")

"""Odc. 1: reguły kontra uczenie z przykładów.

Cel: pokazać różnicę między dwoma sposobami uczenia komputera decyzji.
  1) REGUŁA: człowiek wpisuje zasadę ręcznie ("powyżej 100 zł jest drogo").
  2) UCZENIE: komputer sam szuka najlepszej zasady, patrząc na przykłady.
To bardzo uproszczona wersja idei "uczenia maszynowego".

Uruchomienie:  python reguly_vs_uczenie.py

Mini-słowniczek Pythona z tego pliku:
  - zmienna      : pudełko z nazwą, np. cena = 80 (znak = wkłada wartość do pudełka)
  - lista        : kilka wartości w kolejności, w nawiasach kwadratowych [ ]
  - krotka       : para/trójka wartości w nawiasach okrągłych, np. (80, 1)
  - funkcja      : nazwany kawałek kodu, który definiujemy słowem def
  - pętla for    : powtarza kod dla każdego elementu (lub kolejnej liczby)
"""

# Przykłady uczące. Każdy przykład to krotka: (cena w zł, odpowiedź klienta).
# Odpowiedź: 1 = "drogo", 0 = "tanio". Cała lista to nasze "dane".
przyklady = [(10, 0), (25, 0), (40, 0), (55, 0), (80, 1), (95, 1), (120, 1), (150, 1)]


def regula_reczna(cena):
    """Reguła napisana przez człowieka.

    "def" tworzy funkcję. W nawiasie jest to, co funkcja dostaje (cena),
    a "return" oddaje wynik na zewnątrz.
    """
    # To jest "wyrażenie warunkowe": wartość 1, jeśli cena > 100, w przeciwnym razie 0.
    return 1 if cena > 100 else 0


def znajdz_prog(dane):
    """"Uczenie": sprawdza kolejne progi i wybiera ten z najmniejszą liczbą błędów."""
    # Na start nie mamy żadnego najlepszego progu (None = "nic, brak wartości").
    najlepszy = None
    # Zaczynamy od liczby większej niż możliwa, żeby każdy próg był lepszy na starcie.
    najmniej_bledow = len(dane) + 1  # len() zwraca liczbę elementów listy

    # range(0, 200, 5) daje liczby 0, 5, 10, ... 195 (od, do, co ile).
    for prog in range(0, 200, 5):
        # Liczymy błędy: dla każdej pary (cena, odp) z listy sprawdzamy,
        # czy nasza przepowiednia (1 gdy cena > prog) różni się od prawdziwej odpowiedzi.
        # "!=" znaczy "jest różne od". sum() dodaje True jako 1, a False jako 0.
        bledy = sum((1 if cena > prog else 0) != odp for cena, odp in dane)
        # Jeśli ten próg robi mniej błędów niż dotychczasowy rekordzista, zapamiętujemy go.
        if bledy < najmniej_bledow:
            najlepszy, najmniej_bledow = prog, bledy
    # Funkcja może oddać kilka wartości naraz (jako krotkę).
    return najlepszy, najmniej_bledow


# Ten warunek znaczy: "uruchom poniższy kod tylko, gdy plik odpalamy bezpośrednio"
# (a nie gdy ktoś go importuje do innego programu).
if __name__ == "__main__":
    bledy_reguly = sum(regula_reczna(c) != odp for c, odp in przyklady)
    # f"..." to napis, w którym {coś} zostaje zastąpione wartością zmiennej.
    print(f"Reguła ręczna (próg 100 zł): błędy = {bledy_reguly}")
    # Rozpakowanie krotki: dwie wartości z funkcji trafiają do dwóch zmiennych.
    prog, bledy = znajdz_prog(przyklady)
    print(f"Próg znaleziony z przykładów: {prog} zł, błędy = {bledy}")

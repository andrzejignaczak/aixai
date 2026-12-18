"""Odc. 4: cztery pomysły matematyki AI: wektor, iloczyn skalarny, macierz, gradient.

Uruchomienie:  python matematyka.py

Mini-słowniczek Pythona z tego pliku:
  - # komentarz         : linijka zaczynająca się od # jest dla ludzi, Python ją pomija
  - np.array([...])     : lista liczb z NumPy
  - a @ b               : mnożenie (iloczyn skalarny / macierz razy wektor)
  - round(x, 2)         : zaokrągla x do 2 miejsc po przecinku
  - def, return         : definiowanie funkcji i oddawanie wyniku
  - pętla for + range   : powtarza kod określoną liczbę razy
"""
import numpy as np  # NumPy: skrzynka z narzędziami do liczenia na listach i tabelach

# ---------------------------------------------------------------------------
# Pomysł 1. WEKTOR = lista liczb w ustalonej kolejności (jak lista zakupów)
# ---------------------------------------------------------------------------
zakupy = np.array([2, 1, 6])           # 2 mleka, 1 chleb, 6 jabłek
mieszkanie = np.array([52, 3, 4])      # 52 m2, 3 pokoje, 4 piętro: też wektor!

# ---------------------------------------------------------------------------
# Pomysł 2. ILOCZYN SKALARNY = rachunek w sklepie
# ---------------------------------------------------------------------------
ceny = np.array([4, 5, 1])             # cena mleka, chleba i jabłka w zł
# Znak @ mnoży liczby stojące na tych samych miejscach i dodaje wszystko:
# 2*4 + 1*5 + 6*1 = 19
print("Rachunek:", zakupy @ ceny, "zł")

# To samo robi Neo z odcinka 2: wejścia to "ilości", wagi to "ceny".
x = np.array([1, 1, 0])                # wejścia: pogoda, czas, ochota
w = np.array([0.6, 0.3, 0.2])          # wagi
# float() zamienia wynik na zwykłą liczbę, a round(..., 2) zaokrągla do 2 miejsc.
print("Neo, suma ważona:", round(float(x @ w), 2))  # 1*0.6 + 1*0.3 + 0*0.2 = 0.9

# ---------------------------------------------------------------------------
# Pomysł 3. MACIERZ = tabela liczb. Tu: wagi trzech kolegów, po jednym na wiersz.
# ---------------------------------------------------------------------------
# Lista list = tabela. Każdy wiersz to wagi jednego kolegi.
W = np.array([[0.6, 0.3, 0.2],
              [0.1, 0.2, 0.9],
              [0.5, 0.5, -0.2]])
# Tabela razy wektor = trzy rachunki ze sklepu naraz = cała warstwa sieci.
print("Warstwa:", W @ x)  # wynik: [0.9 0.3 1. ]


# ---------------------------------------------------------------------------
# Pomysł 4. GRADIENT = nachylenie ("wyczuwanie stopą stoku we mgle")
# ---------------------------------------------------------------------------
def f(t):
    """Nasza "góra": parabola, czyli liczba razy ona sama. ** to potęga."""
    return t ** 2


def pochodna_numeryczna(fun, t, h=1e-6):
    """Nachylenie funkcji w punkcie t.

    Robimy malutki krok w prawo i w lewo (h = 0,000001) i patrzymy, o ile zmienił się wynik.
    Zapis 1e-6 to skrót od 0,000001. Funkcję "fun" możemy przekazać jak każdą wartość.
    """
    return (fun(t + h) - fun(t - h)) / (2 * h)


# Dla paraboli t^2 nachylenie w punkcie t wynosi 2*t, czyli w t=3 jest 6.
print("Nachylenie paraboli w t=3:", round(pochodna_numeryczna(f, 3.0), 3))

# Góra we mgle: stoimy w t = 3 i chcemy zejść do doliny (najmniejszej wartości).
t, krok = 3.0, 0.1          # przypisanie dwóch zmiennych naraz: t = 3.0 oraz krok = 0.1
# range(1, 31) daje liczby od 1 do 30 (31 już nie wchodzi). Robimy 30 małych kroków.
for i in range(1, 31):
    # Idziemy w stronę PRZECIWNĄ do nachylenia (minus), bo szukamy dołu, nie góry.
    t = t - krok * pochodna_numeryczna(f, t)
    # "in (1, 5, 10, 30)" sprawdza, czy i jest jedną z tych liczb; wypisujemy tylko wtedy.
    if i in (1, 5, 10, 30):
        print(f"  krok {i:2d}: t = {t:.4f}")  # :2d = liczba całkowita na 2 znakach, :.4f = 4 miejsca po przecinku
print("Dolina (minimum) jest w t = 0")

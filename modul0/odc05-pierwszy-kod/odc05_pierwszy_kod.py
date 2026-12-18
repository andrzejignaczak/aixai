"""Odc. 5: pierwszy kod AI, czyli Neo w Pythonie.

To ten sam kod co w notatniku Colab (odc05-pierwszy-kod.ipynb), tylko w jednym pliku.
Każda linijka jest wytłumaczona w komentarzu, więc możesz czytać jak podręcznik.

Uruchomienie:  python odc05_pierwszy_kod.py
"""
# Linijka zaczynająca się od # to komentarz: Python ją pomija, jest tylko dla ludzi.

# "import" znaczy "przynieś skrzynkę z narzędziami" (bibliotekę).
# "as np" daje jej krótką nazwę, żeby mniej pisać. Takie skróty są w każdym kodzie AI.
import matplotlib  # biblioteka do rysowania wykresów
matplotlib.use("Agg")  # rysuj do pliku zamiast otwierać okno (w Colabie możesz usunąć)
import matplotlib.pyplot as plt  # część matplotliba odpowiedzialna za wykresy
import numpy as np  # NumPy: szybkie liczenie na listach i tabelach liczb

# --- 1. Pierwszy program ---
# print() wypisuje tekst na ekran. Tekst w cudzysłowie to "napis".
print("Cześć, AI!")

# --- 2. Zmienne: pudełka z naklejką ---
# Znak = w Pythonie NIE znaczy "równa się", tylko "wrzuć do pudełka".
# Poniżej tworzymy trzy pudełka (zmienne) z wejściami Neo: 1 = tak, 0 = nie.
pogoda = 1  # ładna pogoda
czas = 1    # jest wolny czas
ochota = 0  # brak ochoty

# --- 3. Neo "na piechotę" ---
# * to mnożenie, + dodawanie, - odejmowanie. Ułamki piszemy z KROPKĄ (0.6), nie z przecinkiem.
# -0.7 to bias, czyli "próg lenistwa" Neo.
suma = pogoda * 0.6 + czas * 0.3 + ochota * 0.2 - 0.7
print(suma)  # wyjdzie 0.19999999999999996, nie równe 0.2
# Dlaczego? Komputer zapisuje ułamki w przybliżeniu (jak 1/3 = 0,333...). To normalne i niegroźne.

# --- 4. Decyzja: if / else (funkcja aktywacji) ---
# if = "jeśli", else = "w przeciwnym razie". Dwukropek otwiera blok kodu.
# WCIĘCIE (4 spacje) jest w Pythonie ważne: pokazuje, co należy do którego "jeśli".
if suma > 0:                      # > znaczy "większe niż"
    print("Idę na spacer!")
else:
    print("Zostaję w domu.")

# --- 5. To samo w NumPy ---
# np.array([...]) robi z listy "wektor", na którym NumPy liczy bardzo szybko.
x = np.array([1, 1, 0])        # wejścia (pogoda, czas, ochota)
w = np.array([0.6, 0.3, 0.2])  # wagi
b = -0.7                       # bias
# Znak @ to iloczyn skalarny, czyli rachunek w sklepie: mnoży na tych samych miejscach i dodaje.
suma = x @ w + b
# (suma > 0) daje prawdę lub fałsz, a int() zamienia to na 1 lub 0.
print(suma, int(suma > 0))

# --- 6. Trzech kolegów naraz (cała warstwa) ---
# Lista list to tabela (macierz). Każdy wiersz to wagi jednego kolegi.
# Wielka litera W to tylko umowa: oznacza tabelę, a nie pojedynczą listę.
W = np.array([[0.6, 0.3, 0.2],
              [0.1, 0.2, 0.9],
              [0.5, 0.5, -0.2]])
# Tabela @ wektor = trzy wyniki naraz. Tak liczy się całą warstwę sieci jedną linijką.
print(W @ x)  # [0.9 0.3 1. ]

# --- 7. Rysujemy funkcje aktywacji ---
# linspace(-5, 5, 200) robi listę 200 liczb równo rozłożonych od -5 do 5 (oś pozioma).
t = np.linspace(-5, 5, 200)
# plt.plot(oś_pozioma, oś_pionowa, label=podpis) rysuje linię.
plt.plot(t, 1 / (1 + np.exp(-t)), label="sigmoid")  # gładkie S
plt.plot(t, np.maximum(0, t), label="ReLU")          # "kij hokejowy"
plt.plot(t, np.tanh(t), label="tanh")                # zadanie domowe: tanh
plt.legend()                  # pokaż legendę z podpisami
plt.savefig("aktywacje.png")  # w Colabie zamiast tego daj: plt.show()
print("Zapisano aktywacje.png")

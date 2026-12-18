"""Odc. 4: kod z segmentu "Matematyka w kodzie": wektor, iloczyn skalarny, macierz, gradient.

Uruchomienie:  python kod_z_filmu.py
Oczekiwane wyniki: 19, [0.9 0.3], 0.0037
"""
import numpy as np   # skrzynka z narzędziami do liczenia na listach i tabelach liczb

# Wektor = lista liczb. Tu: lista zakupów i ceny.
zakupy = np.array([2, 1, 6])       # 2 mleka, 1 chleb, 6 jabłek
ceny = np.array([4, 5, 1])         # ceny w zł: mleko, chleb, jabłko
# @ to iloczyn skalarny (rachunek w sklepie): 2*4 + 1*5 + 6*1
print(zakupy @ ceny)               # 19

# Macierz = tabela = lista list. Każdy wiersz to wagi jednego neuronu.
W = np.array([[0.6, 0.3, 0.2],
              [0.1, 0.2, 0.9]])
x = np.array([1, 1, 0])            # wejścia: pogoda, czas, ochota
print(W @ x)                       # tabela razy wektor = cała warstwa naraz: [0.9 0.3]

# Gradient: schodzimy w dół paraboli t**2 w 30 małych krokach.
t = 3.0                            # punkt startowy
for i in range(30):                # powtórz 30 razy
    # nachylenie paraboli w punkcie t wynosi 2*t; idziemy w przeciwną stronę (minus),
    # małymi krokami (0.1), a wynik wkładamy z powrotem do t.
    t = t - 0.1 * 2 * t
print(round(t, 4))                 # 0.0037: prawie zero, czyli dno doliny

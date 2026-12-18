"""Odc. 4: cztery pomysły: wektor, iloczyn skalarny, macierz, gradient."""
import numpy as np

# 1. Wektor = lista zakupów
zakupy = np.array([2, 1, 6])           # mleko, chleb, jabłka
mieszkanie = np.array([52, 3, 4])      # m2, pokoje, piętro

# 2. Iloczyn skalarny = rachunek w sklepie
ceny = np.array([4, 5, 1])
print("Rachunek:", zakupy @ ceny, "zł")  # 2*4 + 1*5 + 6*1 = 19

# ... i to samo robi Neo z odc. 2
x = np.array([1, 1, 0])
w = np.array([0.6, 0.3, 0.2])
print("Neo, suma ważona:", round(float(x @ w), 2))  # 0.9

# 3. Macierz = tabela wag trzech kolegów, cała warstwa naraz
W = np.array([[0.6, 0.3, 0.2],
              [0.1, 0.2, 0.9],
              [0.5, 0.5, -0.2]])
print("Warstwa:", W @ x)  # [0.9 0.3 1. ]


# 4. Gradient = nachylenie. Parabola f(t) = t^2, pochodna = 2t
def f(t):
    return t ** 2


def pochodna_numeryczna(fun, t, h=1e-6):
    return (fun(t + h) - fun(t - h)) / (2 * h)


print("Nachylenie paraboli w t=3:", round(pochodna_numeryczna(f, 3.0), 3))  # 6

# Góra we mgle: schodzimy w dolinę małymi krokami przeciwnie do nachylenia
t, krok = 3.0, 0.1
for i in range(1, 31):
    t = t - krok * pochodna_numeryczna(f, t)
    if i in (1, 5, 10, 30):
        print(f"  krok {i:2d}: t = {t:.4f}")
print("Dolina (minimum) jest w t = 0")

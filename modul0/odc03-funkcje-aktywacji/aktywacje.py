"""Odc. 3: funkcje aktywacji + dowód, że 100 warstw bez nich to jedna warstwa.

Uruchom:  python aktywacje.py          (wypisuje liczby)
          python aktywacje.py --wykres (dodatkowo zapisuje aktywacje.png)
"""
import sys

import numpy as np


def schodek(z):
    return (z > 0).astype(float)


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


def tanh(z):
    return np.tanh(z)


def relu(z):
    return np.maximum(0, z)


def leaky_relu(z, a=0.1):
    return np.where(z > 0, z, a * z)


def softmax(z):
    e = np.exp(z - np.max(z))  # odejmujemy max dla stabilności numerycznej
    return e / e.sum()


def demo_liczby():
    print("sigmoid(-4, 0, 4) =", np.round(sigmoid(np.array([-4.0, 0.0, 4.0])), 2))
    print("relu(-3, 5)       =", relu(np.array([-3, 5])))
    p = softmax(np.array([2.0, 1.0, 0.1]))
    print("softmax(2, 1, 0.1) [kot, pies, ptak] =", np.round(p * 100).astype(int), "%  suma =", round(p.sum(), 6))


def demo_100_warstw():
    """Bez aktywacji 100 warstw liniowych = jedna macierz. Z ReLU już nie."""
    rng = np.random.default_rng(0)
    warstwy = [rng.normal(size=(4, 4)) * 0.5 for _ in range(100)]
    x = rng.normal(size=4)

    wynik = x
    for W in warstwy:
        wynik = W @ wynik
    jedna = np.linalg.multi_dot(warstwy[::-1]) @ x   # jedna "zlana" macierz
    print("100 warstw bez aktywacji == jedna macierz:", np.allclose(wynik, jedna))


def wykres():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    t = np.linspace(-5, 5, 400)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(t, schodek(t), label="schodek")
    ax.plot(t, sigmoid(t), label="sigmoid")
    ax.plot(t, tanh(t), label="tanh")
    ax.plot(t, relu(t), label="ReLU")
    ax.plot(t, leaky_relu(t), "--", label="Leaky ReLU")
    ax.set_ylim(-1.5, 3)
    ax.grid(alpha=0.3)
    ax.legend()
    fig.savefig("aktywacje.png", dpi=120, bbox_inches="tight")
    print("Zapisano aktywacje.png")


if __name__ == "__main__":
    demo_liczby()
    demo_100_warstw()
    if "--wykres" in sys.argv:
        wykres()

"""Odc. 3: funkcje aktywacji + dowód, że 100 warstw bez nich to jedna warstwa.

Funkcja aktywacji to "zakręt" na prostej drodze: dzięki niej sieć potrafi
rysować krzywe, a nie tylko proste kreski.

Uruchomienie:  python aktywacje.py          (wypisuje liczby)
               python aktywacje.py --wykres (dodatkowo zapisuje aktywacje.png)

Mini-słowniczek Pythona i NumPy z tego pliku:
  - import numpy as np : przynosi "skrzynkę z narzędziami" NumPy pod krótką nazwą np
  - np.array([...])    : lista liczb, na której można liczyć wszystko naraz
  - z > 0 (na array)   : daje listę prawda/fałsz osobno dla każdej liczby
  - @                  : mnożenie macierzy (rachunek w sklepie, ale dla całej tabeli)
  - sys.argv           : lista słów, które wpisałeś po nazwie pliku w terminalu
"""
import sys  # moduł systemowy: pozwala odczytać opcje wpisane w terminalu (sys.argv)

import numpy as np  # NumPy: szybkie liczenie na całych listach liczb naraz


def schodek(z):
    """Schodek: poniżej zera 0, powyżej 1. Czysty włącznik."""
    # (z > 0) daje listę prawda/fałsz, a .astype(float) zamienia je na 1.0 i 0.0.
    return (z > 0).astype(float)


def sigmoid(z):
    """Sigmoid: wygładzony schodek w kształcie litery S. Wynik zawsze między 0 a 1."""
    # np.exp(x) to liczba e (2,718...) podniesiona do potęgi x. Działa na całej liście naraz.
    return 1 / (1 + np.exp(-z))


def tanh(z):
    """Tanh: jak sigmoid, ale wynik od -1 do 1."""
    return np.tanh(z)


def relu(z):
    """ReLU: ujemne zamień na 0, dodatnie zostaw. Król współczesnych sieci."""
    # np.maximum(0, z) bierze z każdej pary większą liczbę: z zerem lub z samą sobą.
    return np.maximum(0, z)


def leaky_relu(z, a=0.1):
    """Dziurawe ReLU: po lewej stronie lekko opada, więc neuron nie "umiera"."""
    # a=0.1 to wartość domyślna: jeśli jej nie podasz, funkcja użyje 0.1.
    # np.where(warunek, gdy_prawda, gdy_fałsz) wybiera osobno dla każdej liczby.
    return np.where(z > 0, z, a * z)


def softmax(z):
    """Softmax: zamienia listę wyników na procenty, które sumują się do 100%."""
    # Odejmujemy największą liczbę (max) tylko po to, by uniknąć zbyt wielkich liczb;
    # wynik końcowy jest dzięki temu taki sam.
    e = np.exp(z - np.max(z))
    # Dzielimy każdą liczbę przez sumę wszystkich, więc razem dają 1 (czyli 100%).
    return e / e.sum()


def demo_liczby():
    """Pokazuje wartości funkcji dla kilku liczb, takich jak w odcinku."""
    # Sigmoid dla -4, 0 i 4. Zapis 4.0 (z kropką) to liczba ułamkowa. np.round zaokrągla.
    print("sigmoid(-4, 0, 4) =", np.round(sigmoid(np.array([-4.0, 0.0, 4.0])), 2))
    print("relu(-3, 5)       =", relu(np.array([-3, 5])))
    # Surowe wyniki sieci: kot 2, pies 1, ptak 0,1.
    p = softmax(np.array([2.0, 1.0, 0.1]))
    # p * 100 to procenty; .astype(int) odcina część ułamkową.
    print("softmax(2, 1, 0.1) [kot, pies, ptak] =", np.round(p * 100).astype(int), "%  suma =", round(p.sum(), 6))


def demo_100_warstw():
    """Bez aktywacji 100 warstw liniowych = jedna macierz. Sprawdzamy to liczbami."""
    # Generator liczb losowych. Stałe ziarno (0) sprawia, że wynik jest zawsze ten sam.
    rng = np.random.default_rng(0)
    # 100 losowych tabel 4x4 (to nasze "warstwy"). To jest tzw. list comprehension:
    # skrócona pętla, która buduje listę. Znak _ znaczy "numer pętli nie jest mi potrzebny".
    warstwy = [rng.normal(size=(4, 4)) * 0.5 for _ in range(100)]
    x = rng.normal(size=4)  # losowe wejście: lista 4 liczb

    # Sposób 1: przepuszczamy wejście przez 100 warstw po kolei.
    wynik = x
    for W in warstwy:
        wynik = W @ wynik  # @ to mnożenie macierzy przez wektor
    # Sposób 2: najpierw mnożymy wszystkie 100 tabel w JEDNĄ tabelę, potem jeden raz przez x.
    # [::-1] odwraca listę (kolejność mnożenia ma znaczenie).
    jedna = np.linalg.multi_dot(warstwy[::-1]) @ x
    # allclose sprawdza, czy obie listy są równe z dokładnością do drobnych błędów zaokrągleń.
    print("100 warstw bez aktywacji == jedna macierz:", np.allclose(wynik, jedna))


def wykres():
    """Rysuje wszystkie funkcje na jednym wykresie i zapisuje go do pliku."""
    import matplotlib  # biblioteka do rysowania wykresów
    matplotlib.use("Agg")  # tryb "rysuj do pliku", bez otwierania okna (działa też na serwerze)
    import matplotlib.pyplot as plt

    # 400 liczb równo rozłożonych od -5 do 5: to oś pozioma wykresu.
    t = np.linspace(-5, 5, 400)
    fig, ax = plt.subplots(figsize=(7, 4))  # płótno i układ współrzędnych
    ax.plot(t, schodek(t), label="schodek")  # label = podpis w legendzie
    ax.plot(t, sigmoid(t), label="sigmoid")
    ax.plot(t, tanh(t), label="tanh")
    ax.plot(t, relu(t), label="ReLU")
    ax.plot(t, leaky_relu(t), "--", label="Leaky ReLU")  # "--" = linia przerywana
    ax.set_ylim(-1.5, 3)  # zakres osi pionowej
    ax.grid(alpha=0.3)    # delikatna siatka
    ax.legend()
    fig.savefig("aktywacje.png", dpi=120, bbox_inches="tight")
    print("Zapisano aktywacje.png")


if __name__ == "__main__":
    demo_liczby()
    demo_100_warstw()
    # Rysujemy tylko, jeśli po nazwie pliku wpisano --wykres.
    if "--wykres" in sys.argv:
        wykres()

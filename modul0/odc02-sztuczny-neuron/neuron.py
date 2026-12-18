"""Odc. 2: sztuczny neuron Neo, czyli czy iść na spacer.

Neuron robi cztery kroki:
  1. bierze wejścia (liczby: 1 = tak, 0 = nie),
  2. mnoży każde wejście przez jego wagę (jak ważne jest to wejście),
  3. dodaje wszystko razem i dodaje bias (charakter neuronu, "próg lenistwa"),
  4. przepuszcza wynik przez funkcję aktywacji (tu: schodek = tak albo nie).

Uruchomienie:  python neuron.py

Mini-słowniczek Pythona z tego pliku:
  - funkcja (def), return : nazwany kawałek kodu, który oddaje wynik
  - lista [a, b, c]       : kilka wartości w kolejności
  - zip(a, b)             : składa dwie listy w pary (pierwszy z pierwszym itd.)
  - f"...{x}..."          : napis, w którym {x} zamienia się na wartość zmiennej
"""


def schodek(z):
    """Funkcja aktywacji "schodek": 1 gdy z > 0, w przeciwnym razie 0."""
    # "jedno if w jednej linijce": wartość_dla_prawdy if warunek else wartość_dla_fałszu
    return 1 if z > 0 else 0


def neuron(wejscia, wagi, bias):
    """Liczy neuron. Zwraca dwie rzeczy: sumę oraz decyzję (0 lub 1)."""
    # zip(wejscia, wagi) daje pary: (wejście1, waga1), (wejście2, waga2), ...
    # Dla każdej pary mnożymy x * w, a sum() dodaje wszystkie iloczyny.
    # To właśnie "rachunek w sklepie" z odcinka 4 (iloczyn skalarny).
    suma = sum(x * w for x, w in zip(wejscia, wagi)) + bias
    # Dodajemy bias, a potem pytamy funkcję aktywacji o decyzję.
    return suma, schodek(suma)


# Wagi to lista liczb: jak ważna jest pogoda, czas i ochota (w tej kolejności!).
# Wielkie litery w nazwie to umowa: "to jest stała, nie zmieniamy jej w programie".
WAGI = [0.6, 0.3, 0.2]   # pogoda, czas, ochota
BIAS = -0.7              # "próg lenistwa": Neo trochę ciągnie na kanapę

if __name__ == "__main__":  # uruchom to tylko przy bezpośrednim odpaleniu pliku
    # Dziś: ładna pogoda (1), jest czas (1), brak ochoty (0).
    # Tu rozpakowujemy wynik funkcji (krotkę) do dwóch zmiennych naraz.
    suma, decyzja = neuron([1, 1, 0], WAGI, BIAS)
    # {suma:.1f} znaczy: pokaż liczbę z jednym miejscem po przecinku.
    # 'A if warunek else B' wybiera tekst zależnie od decyzji.
    print(f"Ładna pogoda: suma = {suma:.1f} -> {'Idę na spacer!' if decyzja else 'Zostaję w domu.'}")

    # Sprawdź sam: pada deszcz, więc pogoda = 0. Reszta bez zmian.
    suma, decyzja = neuron([0, 1, 0], WAGI, BIAS)
    print(f"Deszcz:       suma = {suma:.1f} -> {'Idę na spacer!' if decyzja else 'Zostaję w domu.'}")

    # Dwóch kolegów, te same wejścia, inny bias = inny charakter.
    # Pętla for przechodzi po liście par (nazwa, bias); każda para jest rozpakowana
    # do zmiennych "nazwa" i "b". Podkreślnik _ znaczy: "ta wartość nie jest mi potrzebna".
    for nazwa, b in [("Kanapowiec", -0.7), ("Biegacz", 0.5)]:
        _, d = neuron([0, 1, 0], WAGI, b)
        # {b:+.1f} pokazuje liczbę ze znakiem plus lub minus.
        print(f"{nazwa} (bias {b:+.1f}), deszcz: {'idzie' if d else 'zostaje'}")

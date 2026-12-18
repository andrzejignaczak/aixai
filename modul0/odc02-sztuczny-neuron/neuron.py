"""Odc. 2: sztuczny neuron Neo, czyli czy iść na spacer.

Cztery kroki: wejścia -> mnożymy przez wagi -> dodajemy bias -> funkcja aktywacji.
"""


def schodek(z):
    """Funkcja aktywacji: 1 gdy z > 0, w przeciwnym razie 0."""
    return 1 if z > 0 else 0


def neuron(wejscia, wagi, bias):
    suma = sum(x * w for x, w in zip(wejscia, wagi)) + bias
    return suma, schodek(suma)


WAGI = [0.6, 0.3, 0.2]   # pogoda, czas, ochota
BIAS = -0.7              # "próg lenistwa"

if __name__ == "__main__":
    # Dziś: ładna pogoda, jest czas, brak ochoty
    suma, decyzja = neuron([1, 1, 0], WAGI, BIAS)
    print(f"Ładna pogoda: suma = {suma:.1f} -> {'Idę na spacer!' if decyzja else 'Zostaję w domu.'}")

    # Sprawdź sam: pada deszcz (pogoda = 0)
    suma, decyzja = neuron([0, 1, 0], WAGI, BIAS)
    print(f"Deszcz:       suma = {suma:.1f} -> {'Idę na spacer!' if decyzja else 'Zostaję w domu.'}")

    # Dwóch kolegów, te same wejścia, inny bias = inny charakter
    for nazwa, b in [("Kanapowiec", -0.7), ("Biegacz", 0.5)]:
        _, d = neuron([0, 1, 0], WAGI, b)
        print(f"{nazwa} (bias {b:+.1f}), deszcz: {'idzie' if d else 'zostaje'}")

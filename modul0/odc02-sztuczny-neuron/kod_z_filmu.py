"""Odc. 2: kod z segmentu "Neo w kodzie": jeden neuron bez żadnych bibliotek.

Uruchomienie:  python kod_z_filmu.py
Oczekiwany wynik: Idę na spacer!   (potem zmień pogodę na 0 i uruchom ponownie)
"""

# Trzy wejścia neuronu (1 = tak, 0 = nie). Każda linijka to jedno pudełko z naklejką.
pogoda = 1       # ładna pogoda
czas = 1         # jest wolna chwila
ochota = 0       # dziś brak ochoty

# Wagi: jak ważne jest każde wejście. Ułamki piszemy z KROPKĄ (0.6), nie z przecinkiem.
# Podkreślnik zastępuje spację, bo nazwy zmiennych nie mogą jej mieć.
waga_pogody = 0.6
waga_czasu = 0.3
waga_ochoty = 0.2
bias = -0.7      # "próg lenistwa": kanapa ciągnie Neo do domu

# Serce neuronu: wejścia razy wagi, wszystko dodane, plus bias. * to mnożenie.
# Wynik wynosi 0.2 (w komputerze wychodzi 0.19999999999999996, bo ułamki są przybliżone).
suma = (pogoda * waga_pogody
        + czas * waga_czasu
        + ochota * waga_ochoty
        + bias)   # nawias pozwala zapisać jedno wyrażenie w kilku linijkach

# Funkcja aktywacji: decyzja tak albo nie.
if suma > 0:                       # jeśli suma jest większa od zera...
    print("Idę na spacer!")        # ...(wcięcie = ta linijka należy do if)
else:                              # w przeciwnym razie...
    print("Zostaję w domu.")

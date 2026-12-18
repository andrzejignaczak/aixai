"""Odc. 1: reguły kontra uczenie z przykładów.

Komputer ma odróżnić "dużą" cenę od "małej". Najpierw robimy to regułą
wpisaną ręcznie, potem pozwalamy komputerowi znaleźć próg samemu z przykładów.
To bardzo uproszczona wersja idei "uczenia maszynowego".
"""

# Przykłady: (cena w zł, czy klient uznał ją za drogą: 1 = tak, 0 = nie)
przyklady = [(10, 0), (25, 0), (40, 0), (55, 0), (80, 1), (95, 1), (120, 1), (150, 1)]


def regula_reczna(cena):
    """Reguła napisana przez człowieka."""
    return 1 if cena > 100 else 0


def znajdz_prog(dane):
    """"Uczenie": sprawdzamy kolejne progi i wybieramy ten z najmniejszą liczbą błędów."""
    najlepszy, najmniej_bledow = None, len(dane) + 1
    for prog in range(0, 200, 5):
        bledy = sum((1 if cena > prog else 0) != odp for cena, odp in dane)
        if bledy < najmniej_bledow:
            najlepszy, najmniej_bledow = prog, bledy
    return najlepszy, najmniej_bledow


if __name__ == "__main__":
    bledy_reguly = sum(regula_reczna(c) != odp for c, odp in przyklady)
    print(f"Reguła ręczna (próg 100 zł): błędy = {bledy_reguly}")
    prog, bledy = znajdz_prog(przyklady)
    print(f"Próg znaleziony z przykładów: {prog} zł, błędy = {bledy}")

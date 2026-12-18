"""Odc. 3: kod z segmentu "Policzmy to komputerem": sigmoid, ReLU i softmax w NumPy.

Uruchomienie:  python kod_z_filmu.py
Oczekiwane wyniki: [0.02 0.5  0.98], [0 5], [66. 24. 10.]
"""
# import = przynieś bibliotekę (skrzynkę z narzędziami); "as np" daje jej krótką nazwę.
import numpy as np

# np.array robi listę, na której NumPy liczy wszystko naraz.
z = np.array([-4, 0, 4])
# Sigmoid: wygładzony schodek w kształcie S. / to dzielenie, np.exp to e do potęgi (-z).
sigmoid = 1 / (1 + np.exp(-z))
print(np.round(sigmoid, 2))        # round(..., 2) = zaokrąglij do dwóch miejsc po przecinku

# ReLU: np.maximum bierze z każdej pary większą liczbę, więc ujemne zamienia na 0.
relu = np.maximum(0, np.array([-3, 5]))
print(relu)

# Softmax: surowe wyniki sieci (kot, pies, ptak) zamieniamy na procenty.
wyniki = np.array([2.0, 1.0, 0.1])
e = np.exp(wyniki)                 # każdy wynik na e do jego potęgi (wszystkie dodatnie)
procenty = e / e.sum() * 100       # dzielimy przez sumę wszystkich, razy 100
print(np.round(procenty))          # razem 100 procent

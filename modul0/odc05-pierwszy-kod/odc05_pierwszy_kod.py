"""Odc. 5: pierwszy kod AI, czyli Neo w Pythonie (ten sam kod co w notatniku Colab)."""
import matplotlib
matplotlib.use("Agg")  # w Colabie można usunąć te dwie linijki
import matplotlib.pyplot as plt
import numpy as np

print("Cześć, AI!")

# --- Neo "na piechotę" ---
pogoda = 1
czas = 1
ochota = 0
suma = pogoda * 0.6 + czas * 0.3 + ochota * 0.2 - 0.7
print(suma)  # 0.19999999999999996: komputer zapisuje ułamki w przybliżeniu

if suma > 0:
    print("Idę na spacer!")
else:
    print("Zostaję w domu.")

# --- To samo w NumPy ---
x = np.array([1, 1, 0])
w = np.array([0.6, 0.3, 0.2])
b = -0.7
suma = x @ w + b
print(suma, int(suma > 0))

# --- Trzech kolegów naraz (cała warstwa) ---
W = np.array([[0.6, 0.3, 0.2],
              [0.1, 0.2, 0.9],
              [0.5, 0.5, -0.2]])
print(W @ x)

# --- Rysujemy funkcje aktywacji ---
t = np.linspace(-5, 5, 200)
plt.plot(t, 1 / (1 + np.exp(-t)), label="sigmoid")
plt.plot(t, np.maximum(0, t), label="ReLU")
plt.plot(t, np.tanh(t), label="tanh")  # zadanie domowe
plt.legend()
plt.savefig("aktywacje.png")  # w Colabie: plt.show()
print("Zapisano aktywacje.png")

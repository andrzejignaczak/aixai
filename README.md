# AI od podstaw: kod do odcinków

Kod z serii filmów **„AI od podstaw”** na kanale [Ignatech na YouTube](https://www.youtube.com/@ignatech_pl).

> **AI o AI, po ludzku.**

Nazywam się Andrzej Ignaczak, w skrócie AI. Uczę sztucznej inteligencji od zera do eksperta: sieci neuronowe krok po kroku, z kodem w **PyTorch** i **TensorFlow** obok siebie.

## Jak uruchomić

Najprościej, bez instalowania czegokolwiek: otwórz notatnik w Google Colab (przycisk w folderze odcinka).

Na własnym komputerze (Python 3.10+):

```bash
git clone https://github.com/andrzejignaczak/aixai.git
cd aixai
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python modul0/odc01-czym-jest-ai/reguly_vs_uczenie.py
```

## Spis odcinków

### Moduł 0: Podstawy

| Odc. | Temat | Kod |
|---|---|---|
| 1 | Czym jest AI, ML, deep learning i LLM | [`modul0/odc01-czym-jest-ai`](modul0/odc01-czym-jest-ai) · [![Otwórz w Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/andrzejignaczak/aixai/blob/main/modul0/odc01-czym-jest-ai/odc01-kod-z-filmu.ipynb) |
| 2 | Sztuczny neuron | [`modul0/odc02-sztuczny-neuron`](modul0/odc02-sztuczny-neuron) · [![Otwórz w Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/andrzejignaczak/aixai/blob/main/modul0/odc02-sztuczny-neuron/odc02_neuron.ipynb) |
| 3 | Funkcje aktywacji | [`modul0/odc03-funkcje-aktywacji`](modul0/odc03-funkcje-aktywacji) · [![Otwórz w Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/andrzejignaczak/aixai/blob/main/modul0/odc03-funkcje-aktywacji/odc03_funkcje_aktywacji.ipynb) |
| 4 | Matematyka AI bez strachu | [`modul0/odc04-matematyka-ai`](modul0/odc04-matematyka-ai) · [![Otwórz w Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/andrzejignaczak/aixai/blob/main/modul0/odc04-matematyka-ai/odc04_matematyka_ai.ipynb) |
| 5 | Pierwszy kod w Pythonie | [`modul0/odc05-pierwszy-kod`](modul0/odc05-pierwszy-kod) · [![Otwórz w Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/andrzejignaczak/aixai/blob/main/modul0/odc05-pierwszy-kod/odc05_pierwszy_kod.ipynb) |
| 6 | 9 pojęć o ChatGPT (tokeny, temperatura) | [`modul0/odc06-pojecia-chatgpt`](modul0/odc06-pojecia-chatgpt) · [![Otwórz w Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/andrzejignaczak/aixai/blob/main/modul0/odc06-pojecia-chatgpt/odc06_pojecia_chatgpt.ipynb) |

Kolejne moduły (sieci wielowarstwowe, CNN, RNN/LSTM, transformery i dalej) dojdą razem z odcinkami.

## Struktura repozytorium

```
modulN/
  odcNN-temat/
    README.md          co jest w odcinku i jak uruchomić
    *.py, *.ipynb      kod z filmu
    pytorch/           od modułu 1: ta sama sieć w PyTorch
    tensorflow/        od modułu 1: ta sama sieć w TensorFlow/Keras
```

W module 0 używamy tylko NumPy, żeby zrozumieć mechanizm. Od modułu 1 każdy odcinek ma dwie implementacje (PyTorch i TensorFlow), żebyś mógł porównać oba światy.

## Zasada kodu w tym repo

Cały kod jest gęsto komentowany po polsku: każda linijka ma wyjaśnić, **co** robi i **jak**, a nowe elementy Pythona (zmienna, lista, pętla, funkcja, import) są tłumaczone przy pierwszym użyciu. Dzięki temu repo uczy też podstaw Pythona.

## Licencja

[MIT](LICENSE): używaj, zmieniaj, ucz się.

# Wczesna klasyfikacja szeregów czasowych

## Technologie i narzędzia

* **Język programowania:** Python
* **Środowisko:** Jupyter Notebook

## Uruchomienie 

Wskazane jest stworzenie środowiska `.venv` z Pythonem 3.10 i zainstalowanymi pakietami.

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

`aeon` automatycznie pobiera brakujące zbiory do `data/` przy ich pierwszym
wczytaniu. Pobranie wymaga połączenia z internetem. Kolejne uruchomienia
korzystają z lokalnych plików.
Notebook zapisuje zbiorcze `metrics.csv` w katalogu przebiegu w `results/`.
Przy domyślnych ustawieniach zastępuje CSV, z których korzysta raport.
Dołączone CSV pozwalają wygenerować raport bez trenowania modeli.

## Raport PDF

Po jednorazowej instalacji Quarto otwórz terminal w katalogu projektu i uruchom:

```powershell
quarto render Raport.ipynb --to pdf
```

Tekst i obliczenia są w `Raport.ipynb`, a wygląd PDF określa `_quarto.yml`.
Plik `_environment` wskazuje istniejącego Pythona z `.venv`, więc nie trzeba
aktywować środowiska przed generowaniem.

Projekt bazuje na analizie następujących publikacji naukowych:

1. Bilski J.M., Jastrzębska A., *CALIMERA: A new early time series classification method*, Information Processing & Management, Vol. 60 (5) (2023).
2. Renault A., Bondu A., Cornuéjols A., Lemaire V., *Early Classification of Time Series: A Survey and Benchmark*, Transactions on Machine Learning Research, arXiv:2406.18332 (2025).
3. Xing, Z., Pei, J., Yu, P.S., *Early classification on time series*, Knowledge and Information Systems 31, 105-127 (2012).

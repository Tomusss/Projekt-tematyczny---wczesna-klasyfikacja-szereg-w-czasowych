# Wczesna klasyfikacja szeregów czasowych

## Cel projektu

Celem projektu jest omówienie i zbadanie zagadnienia wczesnej klasyfikacji szeregów czasowych (ang. *Early Time Series Classification*). W ramach pracy przedstawione zostaną wybrane modele służące do tego celu, a następnie zbadana i porównana zostanie ich efektywność na rzeczywistych zbiorach danych.

## Technologie i narzędzia

* **Język programowania:** Python
* **Środowisko:** Jupyter Notebook

## Uruchomienie

Jeśli masz już środowisko `.venv` z Pythonem 3.10 i zainstalowanymi pakietami,
przejdź do uruchomienia Jupytera. Przy pierwszej instalacji potrzebny jest Git.
Poniższe polecenia wykonaj w katalogu projektu.

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Jeśli launcher `py` nie widzi wersji 3.10, do utworzenia środowiska użyj pełnej
ścieżki do zainstalowanego Pythona 3.10, np.
`& "$env:LOCALAPPDATA\Programs\Python\Python310\python.exe" -m venv .venv`.

Uruchom JupyterLab poniższym poleceniem i wykonaj wszystkie komórki `experiments.ipynb`.

```powershell
.\.venv\Scripts\python.exe -m jupyterlab
```

`aeon` automatycznie pobiera brakujące zbiory do `data/` przy ich pierwszym
wczytaniu. Pobranie wymaga połączenia z internetem. Kolejne uruchomienia
korzystają z lokalnych plików.
Notebook zapisuje zbiorcze `metrics.csv` w katalogu przebiegu w `results/`.
Przy domyślnych ustawieniach zastępuje CSV, z których korzysta raport.
Dołączone CSV pozwalają wygenerować raport bez trenowania modeli.
HGB uczymy tylko raz, a trzy triggery korzystają z tej samej dopasowanej bazy.
CALIMERA i ProbabilityThreshold pochodzą bezpośrednio z `ml_edm`.
TEASER dziedziczy po bibliotece i poprawia tylko uczenie (szczegóły w planie).

## Metodologia badawcza

W ramach eksperymentów planowane jest porównanie skuteczności i wczesności klasyfikacji dla **4 wybranych modeli**:

1. **CALIMERA**
2. **TEASER**
3. **ECTS**
4. **Proba Threshold** (jako *baseline*)

### Zbiory danych

Modele zostaną przetestowane na **6 zbiorach danych** (m.in. na podstawie repozytorium UCR), które zostaną zdefiniowane i dodane do repozytorium w późniejszym etapie projektu.

Do oceny modeli wykorzystane zostaną m.in. metryki takie jak *accuracy*, *earliness*, ...

## Harmonogram prac

* **19.10:** Przygotowanie przeglądu literatury oraz harmonogramu pracy.
* **26.10:** Dokładne zapoznanie się z wybranymi modelami i zrozumienie zasad ich działania.
* **02.11:** Wybór odpowiednich 6 zbiorów danych oraz przygotowanie oprogramowania (Jupyter Notebook).
* **12.11:** Przygotowanie etapu II, opracowanie planu eksperymentów oraz wybór metryk oceny.
* **19.11:** Implementacja wybranych modeli oraz wykonanie pierwszych analiz.
* **26.11:** Przygotowanie pierwszej prezentacji: omówienie podjętych zagadnień i badanych danych, przedstawienie pierwszych eksperymentów oraz dalszych planów realizacji.
* **03.12:** Przeprowadzenie wszystkich eksperymentów i zebranie wyników.
* **10.12:** Przygotowanie prezentacji końcowej z wyszczególnieniem najważniejszych wniosków oraz podsumowaniem projektu.

## Raport PDF

Po jednorazowej instalacji Quarto otwórz terminal w katalogu projektu i uruchom:

```powershell
quarto render
```

Jeśli PowerShell nie widzi polecenia `quarto`, podaj pełną ścieżkę, np.
`& 'C:\Program Files\Quarto\bin\quarto.exe' render`.

Wynikiem jest `build/quarto/Raport_quarto.pdf`. Wymagane są Quarto, XeLaTeX
oraz pakiety Pythona z `requirements.txt`. W TeX Live lub TinyTeX brakujące
pakiety raportu można doinstalować poleceniem
`tlmgr install adjustbox newunicodechar float titling booktabs babel-polish hyphen-polish`.
Quarto odświeża komórki raportu
na podstawie istniejącego `metrics.csv` i składa dokument. Nie uruchamia
eksperymentów ani treningu modeli. Można także wskazać plik wprost:

```powershell
quarto render Raport.ipynb --to pdf
```

Tekst i obliczenia są w `Raport.ipynb`, a wygląd PDF określa `_quarto.yml`.
Plik `_environment` wskazuje istniejącego Pythona z `.venv`, więc nie trzeba
aktywować środowiska przed generowaniem.
Tytuł i autorzy znajdują się w pierwszej komórce notebooka. Podpisy są zapisane
przy komórkach jako `#| fig-cap:` i `#| tbl-cap:`, a odwołania używają etykiet
Quarto, np. `[-@fig-hm-pelne-metody]`. Tabele zapisują równocześnie HTML dla
Jupytera i LaTeX dla PDF; wykresy mają wersje PNG i PDF. Dodatkowy skrypt ani
filtr eksportowy nie jest potrzebny.

Katalogi `materialy/`, `build/` i `Raport_files/` oraz plik `Raport.tex`
są generowane automatycznie i nie są przechowywane w Git.

## Bibliografia / Przegląd literatury

Projekt bazuje na analizie następujących publikacji naukowych:

1. Bilski J.M., Jastrzębska A., *CALIMERA: A new early time series classification method*, Information Processing & Management, Vol. 60 (5) (2023).
2. Renault A., Bondu A., Cornuéjols A., Lemaire V., *Early Classification of Time Series: A Survey and Benchmark*, Transactions on Machine Learning Research, arXiv:2406.18332 (2025).
3. Xing, Z., Pei, J., Yu, P.S., *Early classification on time series*, Knowledge and Information Systems 31, 105–127 (2012).

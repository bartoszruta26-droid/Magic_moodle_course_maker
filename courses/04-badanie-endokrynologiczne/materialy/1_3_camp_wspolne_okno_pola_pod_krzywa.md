# 1.3. Ocena sygnału cAMP zależy od wspólnego okna czasu

**Cel:** porównasz pola pod dwiema fikcyjnymi krzywymi cAMP w tym samym oknie i odróżnisz wniosek wczesny od wniosku za cały obserwowany okres.

## Teoria

cAMP jest przekaźnikiem wewnątrzkomórkowym uczestniczącym w przekazywaniu niektórych sygnałów hormonalnych. Wykres jego poziomu w czasie można streszczać polem pod krzywą. Pole dotyczy zawsze określonego przedziału. Tutaj odczyty są w jednakowych jednostkach umownych, start jest wspólny, a pomiędzy próbkami przyjmujemy proste odcinki. Każdy odcinek daje pole: długość odcinka w czasie × średnia dwu sąsiednich odczytów. Wczesny silny sygnał może dać większe pole do drugiej minuty, choć inny sygnał da większe pole do końca pomiaru.

## Rozwiązany przykład

| Minuta od wspólnego startu | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| A | 0 | 4 | 0 | 0 |
| B | 0 | 1 | 3 | 4 |

Na odcinku 0–2 min A daje 2 + 2 = **4**, a B 0,5 + 2 = **2,5**. Na odcinku 0–3 min A pozostaje przy **4**, a B dochodzi do 2,5 + 3,5 = **6**. Wczesna i pełna kolejność są odwrotne. Obie odpowiedzi są poprawne tylko z podanym oknem; nie porównujemy A do drugiej minuty z B do trzeciej.

## Ćwiczenie samodzielne

| Minuta od wspólnego startu | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| C | 0 | 6 | 0 | 0 | 0 |
| D | 0 | 2 | 2 | 4 | 4 |

Policz oba pola dla 0–2 min i 0–4 min. Który wynik podasz, jeśli tylko o C masz pełne odczyty do czwartej minuty, a zapis D kończy się po drugiej? Czy możesz wpisać zero dla brakujących próbek?

## Odpowiedź i uzasadnienie

- 0–2 min: C **6**, D **3**, więc C ma większe pole wczesne.
- 0–4 min: C **6**, D **10**, więc D ma większe pole za pełne okno, jeśli oba zapisy są dostępne.
- Jeśli dla D zachowano tylko 0–2 min, porównasz wyłącznie wspólny przedział i zaznaczysz, że dalszego przebiegu nie zmierzono. Nie zastępuj nieznanych wartości zerem. Nie wynika z nich też, że działanie ustało.

Pola są w jednostkach umownych × minuty. To model dydaktyczny, nie pomiar kliniczny; pole nie określa samo w sobie odpowiedzi tkanki.

**Źródło fizjologiczne:** [NCBI Bookshelf: The Cell, szlak cAMP](https://www.ncbi.nlm.nih.gov/books/NBK9870/). Tabele i założenie o prostych odcinkach są elementem ćwiczenia.

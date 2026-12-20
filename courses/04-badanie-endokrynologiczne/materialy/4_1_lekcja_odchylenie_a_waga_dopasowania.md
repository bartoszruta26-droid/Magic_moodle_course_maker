# 4.1. Lekcja: odchylenie standardowe a waga dopasowania

**Cel:** obliczyć względne wagi dwóch poziomów kalibracji, gdy ich precyzja jest różna, i odróżnić wagę od samej reszty.

## Teoria

Reszta to różnica między odczytem a wartością przewidywaną przez model. Można otrzymać identyczną resztę na dwóch poziomach, na których pomiary mają różny rozrzut. W zwykłej metodzie najmniejszych kwadratów każda reszta o tej samej wielkości wnosi tyle samo do sumy kwadratów. W wersji ważonej do sumy wchodzi `w × reszta²`. Jeśli wariancje błędu na poszczególnych poziomach są znane, typowy wybór to wagi odwrotnie proporcjonalne do wariancji: `w ∝ 1/σ²`, nie `1/σ`.

Wagi są względne. Pomnożenie wszystkich przez tę samą dodatnią liczbę nie zmienia dopasowania. Mała liczba powtórzeń może dać niestabilne oszacowanie wag, więc poniżej odchylenia są **przyjęte w modelu**, a nie oszacowane z dwóch odczytów.

## Przykład rozwiązany

Poziom A ma odchylenie standardowe **1**, a B **3**. Wagi wynoszą odpowiednio **1** i **1/9**, czyli **9:1**. Jeśli reszta na obu poziomach wynosi 2, po przeskalowaniu wag do 9 i 1 wkłady do sumy wynoszą **36 i 4**. To różne wkłady przy identycznej reszcie, nie dowód, że odczyt B jest błędny.

## Zadanie do samodzielnego wykonania

Nowa fikcyjna karta podaje: odchylenie poziomu C **2 jednostki**, poziomu D **4 jednostki**. Na C reszta wynosi **+1**, na D **−2**.

1. Oblicz względne wagi C i D. Zapisz je jako dwie małe liczby całkowite.
2. Przy tych wagach oblicz wkład każdej reszty do ważonej sumy kwadratów.
3. Czy z identycznego wkładu wynika identyczna reszta lub identyczna precyzja pomiaru?

## Odpowiedź i uzasadnienie

1. **4:1**: wagi są proporcjonalne do 1/4 oraz 1/16.
2. **C: 4 × 1² = 4**. **D: 1 × (−2)² = 4**.
3. **Nie.** D ma większą wartość bezwzględną reszty i mniejszą wagę; iloczyny są równe. Porównanie wkładów nie zastępuje walidacji modelu ani oceny pojedynczego wyniku.

To ćwiczenie rachunkowe na danych fikcyjnych. Nie zaleca metody dla konkretnego oznaczenia.

**Źródło:** [NIST/SEMATECH, Weighted Least Squares Regression](https://www.itl.nist.gov/div898/handbook/pmd/section1/pmd143.htm).

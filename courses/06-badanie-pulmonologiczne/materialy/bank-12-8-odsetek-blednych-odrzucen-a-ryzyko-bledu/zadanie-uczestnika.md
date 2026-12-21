# 12.8. Odsetek błędnych odrzuceń a ryzyko choć jednego błędu

**Cel:** policzysz trzy różne miary błędów na fikcyjnych danych wielokrotnego testowania. Zadanie na 8 pkt. Załóż, że pokazane wyniki są czterema równoprawdopodobnymi scenariuszami modelu, a nie czterema prawdziwymi badaniami.

## Teoria

Niech R oznacza liczbę odrzuconych hipotez, a V liczbę odrzuconych prawdziwych hipotez zerowych. FDR to wartość oczekiwana udziału V/R; scenariusz bez odrzuceń ma udział zero. FWER to prawdopodobieństwo, że wystąpi co najmniej jedno błędne odrzucenie (V > 0). Można też policzyć udział błędów po zsumowaniu wszystkich V i R, ale to nie FDR: w takim ilorazie scenariusz z większą liczbą odrzuceń waży więcej.

## Rozwiązany przykład

Dla scenariuszy (R,V) = (0,0), (1,1), (4,1), (5,0) udziały wynoszą 0, 1, 1/4 oraz 0. FDR modelu to (1 + 1/4)/4 = 31,25%, a FWER to 2/4 = 50%. Po połączeniu wszystkich odrzuceń otrzymujemy 2/10 = 20%. Nie pomijamy scenariusza bez odrzuceń przy liczeniu FDR.

## Zadanie

| Scenariusz | R | V |
|---|---:|---:|
| A | 0 | 0 |
| B | 2 | 1 |
| C | 6 | 2 |
| D | 4 | 0 |

1. Oblicz udział błędnych odrzuceń dla każdego scenariusza i FDR modelu.
2. Oblicz FWER oraz zbiorczy iloraz sum. Uzasadnij, dlaczego zbiorczy iloraz nie jest FDR.
3. W osobnym modelu wszystkie hipotezy zerowe są prawdziwe. Wyjaśnij bez przeliczania tabeli, kiedy FDR i FWER są wtedy równe oraz co oznacza scenariusz bez odrzuceń.

Źródło: [Benjamini i Hochberg, 1995, §2](https://www.math.tau.ac.il/~ybenja/MyPapers/benjamini_hochberg1995.pdf#page=4).

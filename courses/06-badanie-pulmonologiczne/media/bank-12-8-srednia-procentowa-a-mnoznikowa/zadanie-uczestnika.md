# 12.8. Średnia procentowych zmian a średnia zmiana mnożnikowa

**Cel:** policzyć dwie średnie z dodatnich ilorazów i wyjaśnić, dlaczego mogą inaczej uporządkować dwie serie odczytów.

## Teoria i rozwiązany przykład

Dla dodatnich odczytów z tej samej próby można obliczyć iloraz „po/przed”. Średnia arytmetyczna tych ilorazów minus 1 odpowiada średniej arytmetycznej względnych zmian. Średnia geometryczna dwóch ilorazów to pierwiastek z ich iloczynu. Jest również wynikiem podniesienia do potęgi e średniej logarytmów tych ilorazów. Współczynniki wzajemnie odwrotne równoważą się na skali geometrycznej, ale niekoniecznie arytmetycznej. [NIST, Geometric Mean](https://itl.nist.gov/div898/software/dataplot/refman2/auxillar/geommean.htm).

Przykład: dwa ilorazy to 0,25 i 4. Ich średnia geometryczna wynosi √(0,25 × 4) = 1. Średnia arytmetyczna to 2,125, czyli średnia względna zmiana wynosi +112,5%. Nie ma sprzeczności: jednej wartości 0,25 odpowiada spadek o 75%, a wartości 4 wzrost o 300%.

## Zadanie (8 pkt)

W fikcyjnych próbach na stanowisku dydaktycznym porównano wyłącznie powtarzane odczyty papierowego symulatora.

| Seria | Próba | Odczyt przed | Odczyt po |
|---|---|---:|---:|
| A | 1 | 20 | 10 |
| A | 2 | 10 | 20 |
| B | 1 | 20 | 22 |
| B | 2 | 10 | 11 |

1. Oblicz cztery ilorazy „po/przed”.
2. Oblicz średnią arytmetyczną względnych zmian w procentach dla A i B.
3. Oblicz dla obu serii średnią geometryczną ilorazów. Która seria jest wyżej według każdej reguły?
4. Czy geometryczny mnożnik równy 1 w A dowodzi, że odczyt nie zmienił się w żadnej próbie? Uzasadnij.

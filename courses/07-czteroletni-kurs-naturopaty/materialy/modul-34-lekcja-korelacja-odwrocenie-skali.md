# Moduł 34. Odwrócenie skali a znak korelacji

**Cel:** przewidzieć znak i wartość bezwzględną korelacji Pearsona po odwróceniu skali jednej albo obu cech.

## Teoria

Kowariancję tworzą iloczyny odchyleń od średnich. Dodanie stałej przesuwa wartości i średnią o tyle samo, więc nie zmienia odchyleń. Pomnożenie jednej cechy przez liczbę ujemną odwraca jej odchylenia. Przy obliczaniu korelacji odchylenie standardowe skaluje się przez wartość bezwzględną mnożnika, więc znak korelacji odwraca się po odwróceniu jednej skali, ale nie dwóch. Zależność dotyczy tych samych par i niezerowych odchyleń standardowych.

## Rozwiązany przykład

W fikcyjnej serii par kowariancja X, Y wynosi 3, a odchylenia standardowe 2 i 3. Zatem r = 3/(2 × 3) = 0,5. Zapis Y jako 10Y daje kowariancję 30, odchylenie standardowe 30 i nadal r = 0,5. Zapis Y jako 100 − Y daje kowariancję −3, odchylenie standardowe 3 i r = −0,5. Nie zmieniono par ani siły związku liniowego: zmieniono kierunek, w którym rośnie druga skala.

## Ćwiczenie samodzielne

W innej serii X ma odchylenie standardowe 2, Y ma 3, a kowariancja wynosi −3. Oblicz kowariancję i r: (1) dla danych pierwotnych, (2) po zastąpieniu Y przez 50 − Y, (3) po zastąpieniu równocześnie X przez 40 − 2X i Y przez 50 − Y. Czy odwrócenie znaku w kroku 2 wystarcza do stwierdzenia, że powstał nowy związek?

## Odpowiedź i uzasadnienie

1. Kowariancja −3, r = −3/(2 × 3) = −0,5.
2. Kowariancja +3, r = +3/(2 × 3) = +0,5.
3. Iloczyn mnożników to (−2) × (−1) = +2, więc kowariancja wynosi −6. Odchylenia wynoszą 4 i 3, zatem r = −6/(4 × 3) = −0,5.

We wszystkich trzech zapisach |r| = 0,5 i obserwacje są te same. Zmiana znaku w kroku 2 to skutek orientacji skali, nie wynik nowego pomiaru ani dowód przyczynowości. Fikcyjne liczby nie są wynikami pacjenta.

Źródło: [Penn State STAT 414, definicja korelacji Pearsona](https://online.stat.psu.edu/stat414/Lesson18); wnioski o przekształceniach wynikają z podanego wzoru.

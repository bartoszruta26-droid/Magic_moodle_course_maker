# 1.3. Średni bilans bliski zeru nie oznacza małych odchyleń

**Cel:** Rozróżnisz wielkość średniego bilansu i przeciętną wielkość odchylenia w tym samym oknie obserwacji.

## Teoria

W papierowym modelu sygnału cAMP zapisujemy odchylenie od jednej ustalonej wartości odniesienia. Każdy odcinek ważymy czasem jego trwania. Żeby poznać **wielkość średniego bilansu**, dodaj odchylenia z ich znakami, podziel przez czas i dopiero wtedy weź wartość bezwzględną. Żeby poznać **średnią wielkość odchylenia**, usuń znak każdego odchylenia przed dodawaniem. W pierwszym rachunku dodatnie i ujemne wkłady mogą się znieść, w drugim nie. Obie liczby mają jednostkę sygnału, nie jednostkę czasu.

## Przykład rozwiązany

Fikcyjny przebieg ma odchylenie +4 przez 1 minutę i −2 przez 2 minuty. Średni bilans to `(4 × 1 − 2 × 2) / 3 = 0`, a jego wielkość również wynosi 0. Średnia wielkość odchylenia to `(4 × 1 + 2 × 2) / 3 = 8/3`. Zerowy bilans oznacza tu, że wkłady się zniosły, nie że sygnał pozostawał na poziomie odniesienia.

## Ćwiczenie samodzielne

Porównaj dwa całkowicie obserwowane, czterominutowe odcinki z tą samą wartością odniesienia:

- **P:** +5 przez 1 minutę, następnie −1 przez 3 minuty.
- **Q:** +0,5 przez 4 minuty.

Policz dla obu wielkość średniego bilansu i średnią wielkość odchylenia. Wskaż, która z tych dwóch liczb może odróżnić P od Q. Co by się zmieniło w P, gdyby drugi odcinek miał +1 zamiast −1?

## Odpowiedź i uzasadnienie

W P wielkość bilansu to `|(5 × 1 − 1 × 3) / 4| = 0,5`, a średnia wielkość odchylenia to `(5 + 3) / 4 = 2`. W Q obie liczby wynoszą 0,5. Wielkość bilansu nie odróżnia P i Q; średnia wielkość odchylenia je odróżnia. Po zmianie −1 na +1 w P nie ma znoszenia: obie liczby wynoszą 2. Żadna z tych liczb nie pozwala sama odtworzyć pełnego przebiegu.

Źródło wzorów: [OpenStax, Calculus Volume 1: średnia wartość funkcji i pole całkowite](https://openstax.org/books/calculus-volume-1/pages/5-key-terms). Liczby są fikcyjne, bez interpretacji klinicznej.

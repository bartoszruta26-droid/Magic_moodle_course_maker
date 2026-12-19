# Moduł 5. Szansa w jednej próbie a wynik całej serii

**Cel:** odróżnić prawdopodobieństwo jednego wyniku dziedziczenia w prostym modelu od prawdopodobieństwa opisu całej serii i nie traktować oczekiwanej proporcji jak gwarancji.

## Teoria

Załóżmy papierowy model jednej cechy: z dwóch osobnych woreczków reprezentujących parę rodzicielską losujemy po jednej karcie. Każdy woreczek zawiera jedną kartę A i jedną a; wynik to para dwóch liter. Po każdym losowaniu odkładamy karty do tych samych woreczków. To uproszczony model segregacji dwóch wariantów, nie ocena konkretnej rodziny. Ponieważ w ćwiczeniu próby są niezależne, wcześniejsze wyniki nie zmieniają szansy w kolejnej próbie. Mnożymy prawdopodobieństwa, gdy pytamy o wspólne zajście określonych niezależnych zdarzeń.

## Przykład rozwiązany

Cztery jednakowo prawdopodobne zestawienia to AA, Aa, aA i aa. Prawdopodobieństwo aa w jednej próbie wynosi 1/4. Prawdopodobieństwo aa w obu kolejnych próbach wynosi 1/4 × 1/4 = 1/16. Jeżeli w pierwszej próbie faktycznie wypadło aa, w drugiej nadal jest szansa 1/4, ponieważ obie karty wróciły do woreczków.

## Zrób samodzielnie

1. Oblicz szansę, że w dwóch próbach **żadna** para nie będzie aa. Następnie oblicz szansę, że **co najmniej jedna** będzie aa.
2. W dwóch pierwszych próbach nie wypadło aa. Ile wynosi szansa aa w trzeciej? Uzasadnij.
3. W czterech próbach nie pojawiło się ani jedno aa. Czy taki wynik jest niemożliwy, skoro w jednej próbie prawdopodobieństwo to 1/4? Oblicz szansę tego wyniku w czterech próbach.

## Sprawdź odpowiedź

1. Brak aa w jednej próbie ma szansę 3/4, więc brak w obu to 9/16. Zdarzenie dopełniające, co najmniej jedno aa, ma szansę 1 − 9/16 = 7/16.
2. Nadal 1/4. Zwrot kart przywraca ten sam zestaw możliwości; w modelu nie działa zasada „teraz musi wypaść”.
3. (3/4)⁴ = 81/256, czyli około 31,6%. Proporcja z modelu nie jest gwarancją, że w każdej czwórce pojawi się dokładnie jedno aa.

**Źródło:** [OpenStax Biology 2e, §12.1: Mendel’s Experiments and the Laws of Probability](https://openstax.org/books/biology-2e/pages/12-1-mendels-experiments-and-the-laws-of-probability). Losowania kart nie służą do szacowania indywidualnego ryzyka medycznego.

# Moduł 74. Gdy w zadaniu zmieniają się dwa warunki naraz

**Cel:** dobierzesz porównania, które rozdzielają dwie zmiany warunków zadania, i sprawdzisz, czy różnica dla jednej zmiany jest taka sama przy obu ustawieniach drugiej.

## Teoria

Jeśli w dwóch próbach zmienia się zarówno wygląd kart, jak i tło zadania, sam wynik nie mówi, która ze zmian odpowiada za różnicę. Rozpisz cztery kombinacje: każdy wariant kart z każdym wariantem tła. Potem porównuj pola tabeli, w których zmienia się tylko jedna rzecz. Jeżeli różnica dla kart zależy od tła, mówimy o **interakcji na tej skali wyniku**. Tabela z pojedynczymi fikcyjnymi wynikami służy obliczeniom, a nie potwierdzaniu, że obserwowana różnica powtórzy się u ludzi.

## Rozwiązany przykład

W papierowej symulacji wynik to liczba poprawnie dopasowanych kart (maksymalnie 12 w każdej próbie). Wiersze A i B oznaczają dwa umowne warianty tła. Nie odtwarzamy żadnych bodźców.

| Tło | Karty zwykłe | Karty z wyraźnym obrysem |
| --- | ---: | ---: |
| A | 6 | 8 |
| B | 7 | 11 |

Porównanie 6 z 11 zmienia i tło, i obrys. W tle A różnica po dodaniu obrysu wynosi 8 − 6 = 2 karty, a w tle B: 11 − 7 = 4 karty. Różnica tych dwóch różnic wynosi 4 − 2 = 2 karty. W tej tabeli nie da się opisać obrysu jednym stałym przyrostem pasującym do obu teł.

## Ćwiczenie

Uzupełnij na papierze brakujące strzałki porównań. W drugiej symulacji, przy tle A, dopasowano 5 zwykłych kart i 8 kart z obrysem. Przy tle B dopasowano odpowiednio 7 i 10 kart.

1. Wskaż pary wyników, które porównują sam obrys przy stałym tle.
2. Oblicz zmianę dla obrysu w obu warunkach i różnicę między tymi zmianami.
3. Ktoś mówi: „Przyrost z 5 do 10 pokazuje, że obrys daje pięć dodatkowych kart”. Popraw to zdanie i wskaż, czego próba nie rozstrzyga.

## Odpowiedź i uzasadnienie

1. Tło A: **5 i 8**. Tło B: **7 i 10**. W każdej parze tło pozostaje stałe.
2. Przyrosty wynoszą 8 − 5 = 3 oraz 10 − 7 = 3. Różnica przyrostów to 3 − 3 = 0. Nie widać interakcji na tej skali w tych liczbach; to nie dowód braku interakcji poza ćwiczeniem.
3. Pięć dodatkowych kart to różnica między dwiema kombinacjami, a nie między samymi wariantami obrysu. Przy stałym tle obrys odpowiada różnicy trzech kart w każdej parze. Jedna syntetyczna tabela nie rozstrzyga, czy podobny wynik powtórzy się przy innych kartach, warunkach lub uczestnikach. Nie mierzy skuteczności terapii ani nie pozwala interpretować wyniku diagnostycznie.

**Źródło metody:** [NIST/SEMATECH, plan czynnikowy z dwoma poziomami](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35i.htm). Tabele są fikcyjne.

[Program kursu: rok III, semestr VI, moduł 74](../course.md#rok-iii--semestr-vi).

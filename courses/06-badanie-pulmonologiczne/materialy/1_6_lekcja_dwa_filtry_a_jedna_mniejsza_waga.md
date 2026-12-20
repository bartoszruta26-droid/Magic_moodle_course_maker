# 1.6. Dwa kolejne filtry to nie jeden filtr z mniejszą wagą

**Cel:** prześledzić, jak podwójne wygładzanie zmienia pierwsze odczyty po skoku, i odróżnić ten efekt od pojedynczego filtru.

## Teoria

W prostym filtrze wykładniczym następny odczyt wyświetlany powstaje z nowej próbki oraz starego stanu. Przy wadze 1/2 jest to średnia obu liczb. Jeżeli za filtrem A działa filtr B, to B dostaje **aktualne wyjście A**, nie surową próbkę. B ma też własny poprzedni stan. Dwie operacje mają więc dwie pamięci. Mniejsza waga w pojedynczym filtrze może dać taki sam pierwszy odczyt, lecz nie gwarantuje identycznego zachowania w dalszych próbkach.

## Rozwiązany przykład

Filtry startują z odczytem 0. Surowe próbki od pierwszej chwili to stale 8. Filtr A (waga 1/2) daje kolejno **4, 6, 7**. Filtr B (waga 1/2) bierze kolejno te wartości i daje **2, 4, 5,5**. Pojedynczy filtr o wadze 1/4, otrzymujący bezpośrednio próbki 8, daje **2, 3,5, 4,625**. Zgodny pierwszy odczyt 2 nie potwierdza zgodności reszty przebiegu.

## Zadanie samodzielne

Trzy filtry zaczynają od zera. Pierwsze dwie surowe próbki to 16 i 16. A i B działają kolejno z wagami 1/2; C działa bezpośrednio z wagą 1/4.

1. Oblicz dwa pierwsze odczyty A, B i C.
2. Które odczyty drugiego kroku odróżniają B i C mimo zgodności pierwszego kroku?
3. Czy z opóźnionego wzrostu na wyświetlaczu wolno wnioskować, że surowy sygnał wzrósł stopniowo?

### Odpowiedź i uzasadnienie

1. **A: 8, 12. B: 4, 8. C: 4, 7.** Dla B drugi krok to połowa starego wyniku 4 i nowego wyjścia A równego 12. Dla C drugi krok to (3/4)·4 + (1/4)·16 = 7.
2. **8 i 7.** Pierwszy odczyt obu był 4, ale kolejne zależą od innych stanów poprzednich.
3. **Nie.** Tu wejście od razu miało wartość 16, a wzrost wyświetlanego wyniku był skutkiem przetwarzania. Przy ocenie zapisu trzeba odróżnić surowe próbki od wygładzonego podglądu. Fikcyjny przykład nie służy do interpretacji stanu osoby.

[Źródło postaci pojedynczego wygładzania: Ryan Tibshirani, UC Berkeley, wykład 7](https://www.stat.berkeley.edu/~ryantibs/timeseries-f23/lectures/ets.pdf#page=1).

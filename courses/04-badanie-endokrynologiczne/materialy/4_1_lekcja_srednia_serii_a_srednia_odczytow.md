# 4.1. Średnia z serii czy średnia ze wszystkich odczytów?

**Cel:** wybrać właściwy sposób uśredniania na podstawie pytania oraz odróżnić brak liczebności od liczebności zero. Uzupełnienie [rozdziału 4.1](../4_1_wprowadzenie_do_diagnostyki_laboratoryjnej.md). Dane dotyczą papierowej symulacji kontroli, nie próbek, pacjentów ani oceny przydatności serii.

## Teoria

Raport pokazuje średnią dla każdej serii. Jeśli pytamy o **przeciętną średnią serii**, każda seria ma ten sam głos. Jeśli pytamy o **średnią wszystkich pojedynczych odczytów**, każdemu odczytowi należy dać ten sam głos, a więc średnia większej serii dostaje większą wagę. Mnożymy średnią każdej serii przez liczbę odczytów, dodajemy uzyskane sumy i dzielimy przez całkowitą liczbę odczytów. W ćwiczeniu średnich nie zaokrąglono. [NIST: wzór na średnią ważoną](https://itl.nist.gov/div898/software/dataplot/refman2/ch2/weigmean.pdf#page=1).

## Rozwiązany przykład

Seria A: średnia 10 z 2 odczytów. Seria B: średnia 14 z 6 odczytów. Średnia dwóch serii to **12**. Średnia ośmiu odczytów to **13**, bo sumy składowe to 20 i 84, a 104 ÷ 8 = 13. Liczby odpowiadają na różne pytania, więc nie ma sprzeczności.

## Ćwiczenie samodzielne

| Seria z symulatora | Średnia | Liczba odczytów |
|---|---:|---:|
| C | 8 | 3 |
| D | 12 | 1 |
| E | 20 | brak w raporcie |

1. Dla C i D policz średnią serii oraz średnią wszystkich odczytów.
2. Dołącz E. Którą średnią można obliczyć na podstawie raportu? Wskaż konkretnie brakujące dane.
3. Pokaż, że brakujące dane z E mają znaczenie: policz średnią wszystkich odczytów, gdyby E obejmowała 1 odczyt, a potem gdyby obejmowała 4 odczyty.

## Odpowiedź i uzasadnienie

1. **10** dla dwóch serii; **9** dla czterech odczytów, bo (3 × 8 + 1 × 12) ÷ 4 = 9.
2. Przy trzech seriach można obliczyć **40/3, około 13,33** jako średnią ich średnich. Do średniej wszystkich odczytów brakuje liczebności E, od której zależą licznik i mianownik. Nie przyjmujemy zera.
3. Z jednym odczytem w E wychodzi **11,2** (56 ÷ 5), z czterema **14,5** (116 ÷ 8). Ta sama średnia E nie wystarcza do ustalenia średniej ogólnej.

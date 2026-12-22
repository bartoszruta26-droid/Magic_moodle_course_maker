# Moduł 34. Kowariancja zależy od par, nie od samych list liczb

**Cel:** oszacujesz kowariancję średnich z par równoczesnych odczytów i wyjaśnisz, dlaczego nie wolno sortować kolumn niezależnie.

## Teoria

Gdy wykonujesz serię niezależnych powtórzeń, a w każdym powtórzeniu odczytujesz równocześnie dwa przyrządy, numer powtórzenia wiąże oba wyniki. GUM podaje dla takich samych warunków pomiaru oszacowanie kowariancji średnich:

`cov(średnia A, średnia B) = suma[(Aᵢ − średnia A)(Bᵢ − średnia B)] / [n(n−1)]`.

To nie jest kowariancja pojedynczych odczytów, która ma w mianowniku tylko `n−1`. Zależność odczytana z par opisuje zmienność uchwyconą przez te powtórzenia. Nie zastępuje niezależnej informacji o niepewności kalibracji, wspólnym wzorcu lub stałym przesunięciu.

## Rozwiązany przykład

| Powtórzenie | A | B |
|---|---:|---:|
| 1 | 9 | 18 |
| 2 | 11 | 20 |
| 3 | 13 | 22 |

Średnie to 11 i 20. Iloczyny odchyleń w parach to 4, 0 i 4. Kowariancja średnich wynosi **8/6 = 1,33 jednostki²**. Gdy ktoś bez podstawy odwróci tylko kolejność B, średnie się nie zmienią, ale iloczyny będą −4, 0 i −4. Otrzyma **−1,33 jednostki²**, wynik dotyczący fikcyjnych par, nie danych pomiarowych.

## Ćwiczenie samodzielne

Trzy równoczesne pary odczytów wzorca szkoleniowego to (8;18), (10;21), (12;24). Oblicz średnie i kowariancję średnich. Zespół dostał też kopię zawierającą tylko dwie osobno posortowane listy bez numerów powtórzeń. Czy na jej podstawie można potwierdzić tę samą kowariancję? Co, jeśli wszystkie odczyty obu przyrządów mogły zależeć od stałego błędu jednego wzorca?

## Odpowiedź i uzasadnienie

Średnie to **10 i 21**. Zachowane pary dają iloczyny 6, 0 i 6, więc kowariancja średnich wynosi **12/6 = 2 jednostki²**. Dwie osobno posortowane listy nie potwierdzają parowania; do tego potrzebujesz identyfikatorów powtórzeń lub innego wiarygodnego zapisu. Stały składnik nie musi ujawnić się w odchyleniach od średnich. Ocenia się go osobno na podstawie modelu pomiaru i dostępnej informacji o wzorcu.

**Źródło:** [JCGM 100:2008 (GUM), §5.2.3, równanie 17](https://www.iso.org/sites/JCGM/GUM/JCGM100/C045315e-html/C045315e_FILES/MAIN_C045315e/05_e.html). Przykłady są fikcyjne i nie interpretują wyników medycznych.

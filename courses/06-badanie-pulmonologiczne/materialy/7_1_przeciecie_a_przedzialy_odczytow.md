# 7.1. Czy przedziały odczytów pozwalają potwierdzić przecięcie?

**Cel:** sprawdzisz, czy możliwe wartości różnicy ciśnień po obu stronach badanego odcinka rzeczywiście mają przeciwne znaki.

## Teoria

Porównujemy dwa fikcyjne układy przy tych samych przepływach. Jeśli A mieści się w przedziale [a₁, a₂], a B w [b₁, b₂], to bez dodatkowej informacji różnica A − B mieści się w [a₁ − b₂, a₂ − b₁]. To bezpieczna granica wynikająca z podanych zakresów, nie przedział ufności. Gdy cały zakres różnicy jest dodatni na jednym krańcu i ujemny na drugim, przy ciągłym przebiegu różnica musi gdzieś osiągnąć zero. Gdy jeden zakres zawiera zero, znaku na tym krańcu nie potwierdzono.

## Rozwiązany przykład

| Przepływ (umowny) | Przedział A | Przedział B | Możliwa różnica A − B |
|---|---|---|---|
| 1 | [8, 10] | [5, 6] | [2, 5] |
| 3 | [13, 15] | [16, 18] | [−5, −1] |

Zatem przy założeniu ciągłości krzywe muszą się przeciąć między przepływem 1 a 3. Nie znamy dokładnego miejsca ani liczby przecięć. Gdyby B przy przepływie 3 miało szerszy zakres [14, 18], różnica mieściłaby się w [−5, 1]. Mimo ujemnej różnicy środków przedziałów nie dałoby się potwierdzić przeciwnego znaku. To nie dowód braku przecięcia.

## Ćwiczenie samodzielne

Przy przepływie 2 odczyty mieszczą się w A = [11, 12] i B = [8, 10]. Przy przepływie 4 dostępne są A = [15, 17] i B = [16, 20]. Policz zakresy różnic. Czy ciągłość wystarcza do potwierdzenia przecięcia? Co zmieni się, jeśli lepszy odczyt B przy przepływie 4 zawęzi jego zakres do [18, 19]?

## Odpowiedź i uzasadnienie

Przy przepływie 2 możliwa różnica jest w **[1, 4]**. Przy przepływie 4 pierwszy odczyt daje **[−5, 1]**. Ciągłość nie wystarcza, bo nie wiemy, czy znaki są przeciwne. Po zawężeniu zakresu B odczyt przy 4 daje **[−4, −1]**. Wówczas przy ciągłości możemy potwierdzić co najmniej jedno przecięcie w otwartym przedziale (2, 4), nie wskazując jego dokładnej pozycji.

**Źródło metody rachunkowej:** [NIST DLMF §3.1: arytmetyka przedziałowa](https://dlmf.nist.gov/3.1). Przykłady nie pochodzą z pomiarów pacjentów i nie stanowią kryterium klinicznego.

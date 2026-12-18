# 3.2. Tętno i częstość oddechów: „na minutę” to nie ta sama miara

**Cel:** rozróżnić, które zdarzenie policzono, co oznacza przeliczenie na minutę i czy dwie obserwacje odnoszą się do tego samego czasu.

## Teoria

Tętno opisujemy w uderzeniach na minutę, a częstość oddechów w oddechach na minutę. Dopisek „/min” wskazuje jednostkę czasu, lecz nie zastępuje nazwy liczonego zdarzenia. W zapisie symulacji trzeba też podać czas obserwacji: pomnożenie wyniku z krótszego odcinka szacuje tempo z tego odcinka, nie odtwarza nieobserwowanej części minuty.

## Rozwiązany przykład

Papierowy symulator zapisał na kanale P 30 uderzeń w pierwszych 30 s, a na kanale O 30 oddechów w 60 s. Tempo P w przeliczeniu wynosi **60 uderzeń/min**, a zarejestrowane tempo O **30 oddechów/min**. Liczba zdarzeń w obu wierszach jest taka sama, ale różnią się zdarzenia i czas obserwacji. Liczby są umowne i nie stanowią norm.

## Zrób samodzielnie

Przeczytaj trzy fikcyjne etykiety, zapisane w czasie jednego scenariusza:

| Rekord | Co zapisano | Okno |
| --- | --- | --- |
| A | 24 uderzenia | pierwsze 20 s |
| B | 8 oddechów | od 30. do 60. sekundy, 30 s |
| C | 16 oddechów | czasu nie zapisano |

1. Podaj wyniki A i B z pełnymi jednostkami.
2. Czy A i B pokazują dokładnie ten sam odcinek scenariusza? Czy w A zarejestrowano cały wynik minutowy?
3. Czy można podać częstość z C? Napisz jeden uczciwy zapis dla tego rekordu.

## Odpowiedź i uzasadnienie

1. A: 24 × 3 = **72 uderzenia/min** w przeliczeniu. B: 8 × 2 = **16 oddechów/min** w przeliczeniu.
2. Nie. Odczyty mają różne, rozłączne okna. A zawiera tylko 20 s obserwacji; 72 to tempo przeliczone, a nie liczba uderzeń odnotowanych w pełnej minucie.
3. Nie. „Zapisano 16 oddechów, bez czasu obserwacji; częstości nie można obliczyć”. Nie wpisujemy 16/min ani zera.

Ćwiczenie sprawdza rachunek i jakość dokumentacji, nie uczy wykonywania pomiaru u osoby ani interpretowania jej wyniku.

[Rozdział 3.2](../3_2_ocena_parametrow_zyciowych_i_utlenowania.md) · [MedlinePlus, oddzielne parametry życiowe](https://medlineplus.gov/ency/article/002341.htm).

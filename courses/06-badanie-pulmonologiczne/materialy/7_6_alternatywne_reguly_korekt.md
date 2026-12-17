# Moduł 7.6 — Alternatywne reguły korekty nie są dwiema regułami naraz

**Fikcyjna karta dokumentacji.** Wycinek obejmuje **[02:11, 02:14)**. Surowe znaczniki to S3 o 02:11 i S4 o 02:14. Do S3 dodajemy x, do S4 dodajemy y; każda poprawka może wynosić −1, 0 lub +1 minutę.

Z notatki technicznej zachowały się dwie wersje reguły. A dopuszcza **0 ≤ y − x ≤ 1**, B dopuszcza **−1 ≤ y − x ≤ 0**. W raporcie zapisano, że obowiązywała jedna z nich, ale nie wiadomo która. Nie potwierdzono, że działały obie.

| Potwierdzony warunek | Liczba dopuszczalnych par | Możliwy licznik znaczników |
|---|---:|---|
| Tylko A | 5 | 0 lub 1 |
| Tylko B | 5 | 1 lub 2 |
| A albo B, bez rozstrzygnięcia | 7 | 0, 1 lub 2 |
| Obie reguły naraz, gdyby to udokumentowano | 3 | Tylko 1 |

**Zadanie:** uzasadnij, dlaczego samo „A albo B” nie wystarcza do raportowania licznika 1. Wskaż po jednej parze dającej 0 i 2.

**Klucz:** dla `(x,y)=(-1,0)` działa A i licznik wynosi 0; dla `(0,-1)` działa B i licznik wynosi 2. Trzy pary z x = y spełniają obie reguły, ale nie wolno wykluczać pozostałych czterech tylko dlatego, że leżą w jednym zbiorze. Liczba par nie jest liczbą obserwacji ani ich prawdopodobieństwem. To ćwiczenie nie dotyczy wskaźnika klinicznego.

Zobacz też: [Bliskość korekt bez ustalonej kolejności](7_6_bliskosc_korekt_bez_kolejnosci.md).

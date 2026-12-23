# Moduł 34. Jak połączyć kowariancje z serii różnej długości?

**Cel:** Policz wspólną miarę rozrzutu wewnątrz serii i nie myl jej z kowariancją wszystkich danych liczoną wokół jednej średniej.

## Teoria
Każda kowariancja próby dzieli sumę iloczynów odchyleń od średnich serii przez `n−1`. Jeśli ćwiczenie zakłada wspólną kowariancję wewnątrz serii, można dodać te sumy iloczynów i podzielić przez sumę `n−1`. To ważenie kowariancji ich liczbami stopni swobody. Obliczenie po połączeniu wszystkich wierszy wokół średnich globalnych uwzględnia dodatkowo przesunięcia średnich między seriami.

## Przykład rozwiązany
Fikcyjne odczyty dwóch kanałów: A ma (1, 3), (3, 1); B ma (8, 11), (10, 9), (12, 7). Kowariancje to −2 i −4. Średnia nieważona to −3, a wspólna kowariancja wewnątrz serii to `[1×(−2)+2×(−4)]/(1+2) = −10/3`. Kowariancja liczona z pięciu wierszy wokół średnich globalnych to 14,3. Liczby odpowiadają na inne pytania.

## Ćwiczenie samodzielne
Seria C: (2, 5), (4, 3). Seria D: (8, 12), (10, 13), (12, 14). Policz kowariancje C i D, a potem:
1. średnią bez wag;
2. wspólną kowariancję wewnątrz serii z wagami `n−1`;
3. kowariancję po połączeniu pięciu wierszy.

Którą z ostatnich dwóch liczb opiszesz jako rozrzut wewnątrz serii przy założeniu wspólnej kowariancji?

## Odpowiedź i uzasadnienie
Kowariancje C i D to **−2 i +2**. Średnia nieważona wynosi 0. Wynik wewnątrz serii to `(−2+4)/3 = 2/3`. W połączonej tabeli średnie to X=7,2 i Y=9,4, a suma centralnych iloczynów 77,6. Po podzieleniu przez 4 wynik to **19,4**, który zawiera również przesunięcie między seriami. Podaj więc 2/3 dla pytania o wspólną kowariancję wewnętrzną. Z tak małego przykładu nie wnioskuj, że założenie o wspólnej kowariancji jest prawdziwe.

Źródło: [Penn State STAT 505, pooled sample variance-covariance matrix](https://online.stat.psu.edu/stat505/Lesson07). Przykłady są syntetyczne, bez danych lub jednostek klinicznych.

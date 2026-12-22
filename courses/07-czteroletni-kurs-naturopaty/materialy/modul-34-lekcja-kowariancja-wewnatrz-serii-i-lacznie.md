# Moduł 34. Kowariancja w serii a kowariancja po połączeniu serii

**Cel:** Na podstawie dwóch serii fikcyjnych odczytów wyjaśnij, dlaczego poprawnie zachowane pary nie wystarczą do interpretacji znaku kowariancji.

## Teoria
Kowariancję próby obliczamy z par: w każdym wierszu mnożymy odchylenia X i Y od ich średnich, sumujemy iloczyny i dzielimy przez liczbę par minus jeden. Liczenie w obrębie serii porównuje z jej własnym punktem odniesienia. Połączenie serii wprowadza również różnice między ich średnimi. Ujemny znak w każdej serii może współistnieć z dodatnim znakiem w całej tabeli.

## Przykład rozwiązany
Fikcyjne odczyty dwóch kanałów przyrządu: A ma pary (1, 5), (3, 3), B ma (11, 15), (13, 13). W każdej serii iloczyny odchyleń to −1 i −1, więc kowariancja wynosi −2. Po połączeniu średnie wynoszą X = 7 i Y = 9, a cztery iloczyny to po 24: wynik 96/3 = 32. Dodatni znak łączny nie przeczy ujemnemu znakowi wewnątrz serii: B ma wyższą średnią w obu kanałach.

## Ćwiczenie samodzielne
Seria C: (2, 9), (4, 7). Seria D: (8, 15), (10, 13). Policz znak i wartość kowariancji osobno oraz po połączeniu. Co należy zachować w notatce, aby kolejny czytelnik nie pomylił obu pytań?

## Odpowiedź i uzasadnienie
W C i D kowariancja to −2. W połączonej tabeli średnie to X = 6 i Y = 11, a cztery iloczyny odchyleń to po 8, więc kowariancja próbki wynosi 32/3. Zachowaj identyfikatory serii i całe pary oraz podaj, czy obliczenie dotyczy wahań w ramach jednej serii czy obu serii łącznie. Dwie pary na serię służą wyłącznie ilustracji rachunku. Wynik nie dowodzi przyczyny, wpływu kalibracji ani nie zastępuje budżetu niepewności.

Wzór: [Penn State STAT 505, Measures of Association](https://online.stat.psu.edu/stat505/Lesson01). Dane są syntetyczne, bez jednostek klinicznych.

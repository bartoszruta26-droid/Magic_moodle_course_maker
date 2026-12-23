# Moduł 34. Waga serii a waga odczytu

**Cel:** Dobierz wagę do pytania: czy łączysz kowariancje wewnątrz serii, czy uśredniasz odczyty według jawnie ustalonej reguły pomiarowej.

## Teoria

Kowariancja opisuje wspólny kierunek odchyleń dwóch wartości w parach. Przy łączeniu kowariancji z serii, obliczonych wokół ich własnych średnich i z mianownikami n−1, waga n−1 wynika z liczby stopni swobody w danej serii. Jeśli celem jest oszacowanie wspólnej kowariancji, trzeba uzasadnić, że serie opisują porównywalną zależność. Inne pytanie brzmi: jak połączyć dwa odczyty tej samej wielkości według opisanej reguły jakości? W takiej średniej wagi wynikają z tej reguły, nie z liczby par w osobnej analizie kowariancji. Sam rachunek ważony nie udowadnia, że wagi jakości poprawiają dokładność.

## Przykład rozwiązany

Fikcyjne serie A i B mają 3 i 7 pełnych par oraz kowariancje 4 i −1. Łączna kowariancja wewnątrz serii to (2×4 + 6×(−1))/8 = **0,25**. Osobno dwie orientacyjne wartości tej samej wielkości to 10 i 14. Przy jawnej szkolnej regule A:B = 4:1 średnia odczytów wynosi (4×10 + 1×14)/5 = **10,8**. Wagi 4:1 nie zastępują wag 2:6 w pierwszym rachunku.

## Ćwiczenie samodzielne

W drugim przykładzie serie P i Q mają 4 i 6 pełnych par oraz kowariancje −3 i 1. Dwa odczyty kontrolne to 12 i 18; procedura szkolna nadaje im wagi 4:1. Oblicz łączną kowariancję wewnątrz serii i średnią odczytów kontrolnych. Czy mały wynik pierwszego rachunku potwierdza, że obie serie mają zbliżoną kowariancję?

## Odpowiedź i uzasadnienie

Kowariancja wewnętrzna ważona stopniami swobody to **(3×(−3) + 5×1)/8 = −0,5**. Średnia kontrolna według reguły szkolnej to **(4×12 + 1×18)/5 = 13,2**. Pierwsza liczba jest mała m.in. dlatego, że składowe mają przeciwne znaki; nie wykazuje zgodności serii. Pokaż też wartości −3 i 1 oraz zaznacz, że sens wspólnej estymacji wymaga osobnego uzasadnienia. Nie wybieraj po fakcie wag dających oczekiwany znak.

Źródło dla wag n−1: [Penn State STAT 505, łączenie macierzy wariancji i kowariancji](https://online.stat.psu.edu/stat505/Lesson07). Przykłady są fikcyjne, bez danych pacjentów i bez zalecenia wag do rzeczywistych pomiarów.

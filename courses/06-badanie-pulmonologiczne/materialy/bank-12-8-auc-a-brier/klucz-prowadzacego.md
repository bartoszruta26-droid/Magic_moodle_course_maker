# 12.8. Klucz: AUC a wynik Briera (8 punktów)

1. **2 pkt:** oba rankingi to A, B, C, D (1 pkt). Wśród czterech par dodatni–ujemny są trzy poprawnie uporządkowane: B>A, D>A, D>C. AUC = 3/4 = 0,75 dla obu (1 pkt).
2. **2 pkt:** dla P kwadraty błędów to 0,04; 0,36; 0,36; 0,04 (1 pkt). Średnia 0,80/4 = 0,20 (1 pkt).
3. **2 pkt:** dla Q kwadraty błędów to 0,0025; 0,81; 0,81; 0,0025, czyli 1,625/4 = 0,40625 (1 pkt). Rekordy B i C odpowiadają za pogorszenie względem P: błędne prognozy są bliżej skrajności (1 pkt).
4. **2 pkt:** nie. Na tych samych czterech rekordach P ma mniejszy błąd kwadratowy (1 pkt); to mały fikcyjny zbiór, a ocena kalibracji wymaga porównania prognoz z obserwowanymi częstościami na odpowiednich danych (1 pkt).

**Wskazówka:** AUC wykorzystuje kolejność pozycji w rankingu. Do wyniku Briera podstawiamy nie pozycje, lecz prawdopodobieństwa oraz wartości 0 albo 1.

# Moduł 34. Te same wyniki, inne pary: co dzieje się z korelacją?

**Cel:** sprawdzić, czy korelację zmieniła jednostka pomiaru, czy błędne zestawienie odczytów.

## Teoria

Korelacja Pearsona opisuje zależność między wartościami połączonymi w pary. Zmiana centymetrów na milimetry nie zmienia korelacji, o ile wartości nadal są przypisane do tych samych próbek. Posortowanie obu kolumn niezależnie i zestawienie ich według pozycji w tabeli zmienia pary. Średnie i odchylenia standardowe pojedynczych kolumn pozostaną takie same, ale mogą zmienić się iloczyny odchyleń dla poszczególnych par.

## Przykład rozwiązany

Fikcyjne próbki A, B i C mają odczyty X kolejno 1, 2 i 3, a Y odpowiednio 6, 4 i 2. Średnie wynoszą 2 i 4. Iloczyny odchyleń dla par A, B i C to −2, 0 i −2, a r = −1. Jeśli posortujemy samo Y rosnąco i zestawimy liczby z X według numeru wiersza, powstają pary (1, 2), (2, 4), (3, 6), a r = +1. Żaden odczyt się nie zmienił; dwóm próbkom przypisano cudze wyniki.

## Ćwiczenie samodzielne

Tabela X: P = 2, Q = 4, R = 6. W osobnym eksporcie Y wiersze mają kolejność R = 9, P = 3, Q = 6. Zestaw pary najpierw według numeru wiersza, a potem według identyfikatora próbki. Oblicz r w obu przypadkach. Co powinno przesądzić o wyborze par?

## Odpowiedź i uzasadnienie

- Według pozycji powstają pary (2, 9), (4, 3), (6, 6). Odchylenia X to −2, 0, 2, a Y to 3, −3, 0. Suma iloczynów wynosi −6; mianownik wzoru opartego na sumach kwadratów to √(8 × 18) = 12. Stąd r = −0,5.
- Według identyfikatora powstają pary (2, 3), (4, 6), (6, 9). Suma iloczynów wynosi 12 i r = +1. To zgodność potwierdzonych identyfikatorów, a nie wyższe r, uzasadnia wybór. Przy duplikatach trzeba najpierw ustalić właściwy klucz, np. identyfikator próbki i numer odczytu.

Materiał ćwiczy jakość danych na fikcyjnych liczbach i nie służy do interpretacji wyników klinicznych.

Źródło: [Penn State STAT 414, The Correlation Coefficient](https://online.stat.psu.edu/stat414/Lesson18).

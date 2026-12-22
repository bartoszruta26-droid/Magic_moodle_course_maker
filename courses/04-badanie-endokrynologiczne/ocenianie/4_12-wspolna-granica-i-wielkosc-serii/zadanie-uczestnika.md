# 4.12 · Zadanie: ustal wielkość serii dla wspólnej granicy

**Cel:** oceń plan liczby odczytów, gdy ta sama górna granica ma objąć całą przyszłą serię, nie tylko pojedynczy wynik.

W fikcyjnym modelu wszystkie odczyty są niezależne, z tej samej ciągłej populacji. Maksimum z `n` wcześniejszych odczytów obejmuje wszystkie `m` nowych odczytów z trafnością procedury `n/(n+m)`: największy odczyt połączonej serii musi trafić do części wcześniejszej.

**Rozwiązany przykład:** dla `n=8` i `m=2` trafność wynosi `8/10 = 80%`. Dla jednego nowego odczytu byłoby to `8/9 ≈ 88,89%`. Nie jest to wniosek o udziale całej populacji pod konkretną granicą.

W szkoleniowym doświadczeniu zebrano **18 niezależnych wcześniejszych odczytów**. Zespół chce, żeby reguła używająca ich maksimum obejmowała wszystkie odczyty w przyszłej serii z trafnością co najmniej **90%**.

1. Oblicz trafność przy `m=1`, `m=2` i `m=3`. Które warianty spełniają wymóg?
2. Jeśli trzeba objąć trzy nowe odczyty, wyznacz minimalną łączną liczbę wcześniejszych odczytów i pokaż, że o jeden mniej nie wystarcza. Ile trzeba dodać do 18?
3. Czy można użyć `(18/19)³` zamiast trafności dla trzech wyników? Wyjaśnij.
4. Kierownik napisał: „Przy dwóch przyszłych odczytach mamy z ufnością 90% pokrycie co najmniej 90% populacji”. Wskaż, co wynika z przedstawionego obliczenia, a czego ono nie mówi.

Maksymalnie 8 pkt. Źródło: [US EPA, nieparametryczna granica predykcji](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=10000RIL.TXT). Dane są fikcyjne, bez zastosowań klinicznych.

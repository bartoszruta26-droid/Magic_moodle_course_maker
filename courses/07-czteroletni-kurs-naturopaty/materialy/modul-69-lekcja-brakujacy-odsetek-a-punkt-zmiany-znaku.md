# Moduł 69. Jakiej brakującej wartości potrzeba, by zmienił się znak wyniku?

**Cel:** wyznaczyć punkt, w którym założenie o brakującej grupie zmienia kierunek ważonej różnicy.

## Teoria

Gdy nie ma wyniku dla jednej grupy w danej warstwie, można zapytać: **jak duży musiałby być nieznany odsetek, żeby wniosek zmienił kierunek?** Oznaczamy go przez x i podstawiamy do ważonej różnicy. Punkt, w którym różnica wynosi zero, rozdziela założenia prowadzące do dodatniej i ujemnej wartości. Jest to analiza wrażliwości, nie uzupełnienie danych: nie mówi, jaki odsetek rzeczywiście wystąpił ani czy wynik jest istotny statystycznie.

## Przykład rozwiązany

W fikcyjnej ocenie ukończenia ćwiczenia pierwsza warstwa reprezentuje 60% populacji odniesienia; wynik A to 60%, a B 50%. Druga warstwa waży 40%, znamy A = 40%, a wynik B to nieznane x. Licząc odsetki w skali 0–100, mamy różnicę w punktach procentowych:

**Δ(x) = 0,60 × (60 − 50) + 0,40 × (40 − x) = 22 − 0,40x.**

Różnica zeruje się przy **x = 55%**. Gdy założymy x = 50%, otrzymamy +2 pp. Gdy założymy x = 60%, otrzymamy −2 pp. To dwa scenariusze, nie dwie obserwacje.

## Zadanie do samodzielnego wykonania

W drugim przykładzie pierwsza warstwa ma wagę 25%, a odsetki A i B wynoszą 62% i 50%. Druga waży 75%; A ma 30%, a B nie jest obserwowane. Ułóż wzór Δ(x), znajdź punkt zmiany znaku i oblicz różnicę przy założeniu x = 28% oraz x = 40%. Zapisz, czego nie można wywnioskować z tych liczb.

## Odpowiedź i uzasadnienie

**Δ(x) = 0,25 × 12 + 0,75 × (30 − x) = 25,5 − 0,75x.** Punkt zmiany znaku to **34%**. Założenie x = 28% daje **+4,5 pp**, a x = 40% daje **−4,5 pp**. Wniosek o kierunku zależy od założenia o brakującej wartości. Punkt 34% nie jest jej oszacowaniem, a zmiana znaku nie mówi, że obserwujemy przyczynowy efekt.

To fikcyjne ćwiczenie. [Źródło metodologiczne o warunkach porównania przy braku wspólnego zakresu](https://pubmed.ncbi.nlm.nih.gov/37757864/).

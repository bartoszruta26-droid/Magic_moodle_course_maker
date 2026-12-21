# 1.3. Sygnał wygasł, lecz odpowiedź może jeszcze rosnąć

**Cel:** odróżnić chwilę zaniku sygnału od chwili największej odpowiedzi w prostym modelu z pośrednikiem.

## Teoria

Sygnał wejściowy może najpierw zmienić ilość pośrednika, a dopiero później odpowiedź mierzoną na końcu. Jeżeli pośrednik pozostaje przez pewien czas po wygaśnięciu wejścia, odpowiedź może jeszcze rosnąć. Nie musi to oznaczać kolejnego impulsu. W badaniach nad sygnalizacją glikokortykosteroidową obserwowano różne przebiegi czasowe odpowiedzi poszczególnych transkryptów. [Przykład badania mechanizmu](https://pmc.ncbi.nlm.nih.gov/articles/PMC5131830/). Poniższe ułamki wybrano wyłącznie do ćwiczenia na papierze, nie są parametrami hormonu ani zaleceniami klinicznymi.

W modelu po wygaśnięciu sygnału nie powstaje nowy pośrednik **M**. Co krok zostaje połowa M. Odpowiedź **R** zachowuje trzy czwarte poprzedniej wartości i zyskuje połowę **M z początku tego samego kroku**. Zapis: M(n+1) = M(n)/2, R(n+1) = 0,75R(n) + 0,5M(n).

## Rozwiązany przykład

W chwili wyłączenia sygnału M = 8, a R = 4. Po pierwszym kroku M = 4 i R = 0,75 × 4 + 0,5 × 8 = 7. Po drugim M = 2 i R = 0,75 × 7 + 0,5 × 4 = 7,25. Odpowiedź rosła przez oba kroki, mimo że po wyłączeniu M już tylko malał. Gdyby do pierwszej sumy wstawić M = 4, użylibyśmy wartości z końca zamiast początku kroku.

## Samodzielne zadanie

W innej symulacji w chwili wyłączenia M = 12 i R = 4. Wypełnij tabelę M i R po krokach 1, 2 i 3. W którym z tych trzech punktów R było największe? Czy sam wzrost R po wyłączeniu dowodzi nowego impulsu?

## Odpowiedź i uzasadnienie

| Krok | M | R |
|---:|---:|---:|
| 1 | 6 | 9 |
| 2 | 3 | 9,75 |
| 3 | 1,5 | 8,8125 |

W kroku 2 odpowiedź jest największa spośród wymienionych punktów. Na początku kroku 3 pośrednik wnosi 1,5, ale odpowiedź traci 0,25 × 9,75 = 2,4375. Stąd spadek. Wzrost w pierwszych dwóch krokach jest zgodny z założeniem braku nowego impulsu, bo wystarcza już obecny M. Z samej odpowiedzi bez osobnej obserwacji sygnału nie można odtworzyć momentu impulsu.

Nie są to wartości pacjenta ani sposób podejmowania decyzji klinicznych.

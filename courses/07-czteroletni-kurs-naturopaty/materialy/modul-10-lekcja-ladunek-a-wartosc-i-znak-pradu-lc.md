# Moduł 10. Idealny LC: ładunek pozwala obliczyć wartość prądu, ale nie jego znak

**Cel:** obliczysz wartość bezwzględną prądu z ułamka maksymalnego ładunku i wskażesz, czego potrzeba do ustalenia jego znaku.

## Teoria

W idealnym obwodzie LC bez oporu energia przechodzi między kondensatorem i cewką, lecz jej suma jest stała. Jeżeli Q i I oznaczają maksymalne wartości bezwzględne ładunku i prądu, udziały energii to **(q/Q)²** dla kondensatora i **(i/I)²** dla cewki. Ponieważ sumują się do 1, **|i|/I = √(1 − (q/Q)²)**. Energia nie rozróżnia znaków. Gdy dodatni zwrot prądu definiujemy jako i = dq/dt, znak można odczytać z kierunku zmiany ładunku.

## Rozwiązany przykład

Jeżeli q = 0,6Q, kondensator ma 36% energii, cewka 64%, a |i| = **0,8I**. Przy rosnącym q znak jest dodatni, przy malejącym ujemny. Jeden odczyt ładunku nie mówi, którą z tych chwil obserwujemy.

## Zadanie

W fikcyjnym przebiegu q = −0,8Q, a I = 5 mA. Ile wynosi |i|? Jaki jest znak prądu, jeśli ładunek rośnie od −0,8Q w stronę zera? Jaki ułamek energii jest wtedy w kondensatorze?

## Odpowiedź i uzasadnienie

|i| = 5 × √(1 − 0,64) = **3 mA**. Ładunek rośnie, więc w przyjętym zwrocie i = **+3 mA**. Kondensator ma **64%** energii, bo kwadrat ładunku nie zależy od jego znaku. To idealny model bez strat, nie instrukcja pracy z urządzeniem.

Źródło: [OpenStax, University Physics: oscylacje w LC](https://openstax.org/books/university-physics-volume-2/pages/14-5-oscillations-in-an-lc-circuit).

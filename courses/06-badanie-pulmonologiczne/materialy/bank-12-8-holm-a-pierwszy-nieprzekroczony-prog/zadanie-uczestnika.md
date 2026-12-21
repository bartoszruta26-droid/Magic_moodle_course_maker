# 12.8. Metoda Holma: kiedy zatrzymać kolejne porównania

**Cel:** zastosuj procedurę Holma do jednego zestawu powiązanych pytań badawczych. Maksymalnie 8 punktów.

## Teoria

Kontrola błędu rodzinnego ogranicza ryzyko odrzucenia co najmniej jednej prawdziwej hipotezy zerowej w zadanej rodzinie testów. W metodzie Holma porządkujemy m wartości p od najmniejszej. Dla pozycji i porównujemy p z **α/(m−i+1)**. Gdy p jest nie większe od progu, odrzucamy tę hipotezę i idziemy dalej. Przy pierwszym p większym od progu zatrzymujemy się: tej i następnych hipotez nie odrzucamy. Nie zmieniamy składu rodziny po zobaczeniu wyników.

## Rozwiązany przykład

Dla trzech wartości p: 0,010; 0,020; 0,040, przy α=0,05, progi Holma to około 0,0167; 0,025; 0,05. Każdy krok przechodzi, więc odrzucamy wszystkie trzy hipotezy. Przy prostym Bonferronim wspólny próg 0,0167 pozwoliłby odrzucić tylko pierwszą.

## Zadanie

W fikcyjnym projekcie edukacyjnym porównano cztery wyniki ćwiczeń z odczytu danych oddechowych. Dla jednej z góry określonej rodziny uzyskano p: **A=0,028; B=0,008; C=0,040; D=0,014**. Przy α=0,05 wypisz kolejność i progi metody Holma, określ które hipotezy odrzucisz i wyjaśnij, dlaczego same wartości p nic nie mówią o wielkości efektu.

Źródło: [S. Holm (1979), A Simple Sequentially Rejective Multiple Test Procedure](https://www.ime.usp.br/~abe/lista/pdf4R8xPVzCnX.pdf).

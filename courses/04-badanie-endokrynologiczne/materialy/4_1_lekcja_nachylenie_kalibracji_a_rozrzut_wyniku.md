# 4.1. Stromsza kalibracja a rozrzut wyliczonego stężenia

**Cel:** przelicz rozrzut sygnału na rozrzut wyliczonego stężenia i wyjaśnij, dlaczego samo nachylenie nie wystarcza do porównania precyzji.

## Teoria

W modelu liniowym y = a + bx nachylenie b mówi, o ile zmienia się sygnał y, gdy stężenie x wzrasta o jednostkę. Odczyt przeliczamy odwrotnie: x = (y − a)/b. Jeżeli w ćwiczeniu a i b są ustalone, a zmienia się tylko sygnał, odchylenie standardowe wyliczonych wartości x to **sₓ = sᵧ/|b|**. Odjęcie stałego a przesuwa wszystkie wyniki, ale nie zmienia ich rozrzutu.

## Rozwiązany przykład

W dwóch fikcyjnych metodach odchylenie standardowe sygnału dla tej samej próbki wynosi 6 jednostek sygnału. Nachylenia to 2 i 6 jednostek sygnału na jednostkę stężenia.

| Metoda | Nachylenie b | Odchylenie sygnału sᵧ | Odchylenie wyliczonego stężenia sₓ |
| --- | ---: | ---: | ---: |
| A | 2 | 6 | 3 |
| B | 6 | 6 | 1 |

Ten sam rozrzut na skali aparatu oznacza mniejszy rozrzut na skali stężenia w metodzie B. Dotyczy to składowej pochodzącej z sygnału, nie całej niepewności.

## Zadanie samodzielne

Dla metody C nachylenie wynosi 8, a odchylenie sygnału 4. Dla D nachylenie wynosi 12, a odchylenie sygnału 9. Obie zależności są liniowe w rozpatrywanym zakresie. Oblicz odchylenia na skali stężenia. Czy bardziej stroma krzywa daje w tym zadaniu mniejszy rozrzut?

## Odpowiedź i uzasadnienie

C: 4/8 = **0,50** jednostki stężenia. D: 9/12 = **0,75** jednostki stężenia. Krzywa D jest bardziej stroma, lecz szum sygnału wzrósł na tyle, że po przeliczeniu rozrzut jest większy niż w C. Porównujemy ilorazy, nie same nachylenia.

## Źródło i granice

[NIST, propagacja niepewności kalibracji liniowej](https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc3673.htm) uwzględnia także niepewność oszacowania współczynników i ich współzależność. Tutaj celowo traktujemy współczynniki jako ustalone. Dane są fikcyjne; rachunek nie ocenia obciążenia metody, progu wykrywania ani wyniku osoby badanej.

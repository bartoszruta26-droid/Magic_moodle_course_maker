# 4.1. Zerowe nachylenie nie oznacza zerowej niepewności

**Cel:** zauważyć, kiedy lokalne przybliżenie liniowe daje mylące zero w fikcyjnym modelu pomiarowym.

## Teoria

Pierwszy rząd propagacji niepewności ocenia, jak stromo zmienia się wynik w pobliżu przyjętej wartości wejściowej. Dla modelu Y = X² przy X = 0 nachylenie jest równe zero. Gdy jednak wejście może się odchylić od zera, kwadrat nie musi pozostać zerem. Przy znaczącej krzywiźnie trzeba ocenić wpływ nieliniowości zamiast traktować lokalne przybliżenie jako pełną odpowiedź. W prostym modelu dyskretnym można policzyć możliwe wyniki bezpośrednio.

## Przykład rozwiązany

Fikcyjne wejście X przyjmuje −1, 0 lub +1 z równą szansą. Średnie X wynosi 0. Po podniesieniu do kwadratu Y wynosi 0 z szansą 1/3 i 1 z szansą 2/3. Średnie Y wynosi 2/3, a jego odchylenie standardowe √2/3, około 0,47. Choć nachylenie w punkcie 0 jest zerowe, rozkład wyniku nie jest skupiony w jednym punkcie.

## Ćwiczenie samodzielne

Zmień fikcyjne wejście: X = −2 z szansą 1/4, X = 0 z szansą 1/2, X = +2 z szansą 1/4. Dla tego samego modelu Y = X² wypisz możliwe wartości Y i ich szanse. Oblicz średnią Y oraz odchylenie standardowe. Czy sama informacja o zerowym nachyleniu przy średnim X wystarcza do opisu wyniku?

## Odpowiedź i uzasadnienie

Y = 0 z szansą 1/2 oraz Y = 4 z szansą 1/2. Średnia to 2. Oba wyniki leżą 2 jednostki od średniej, więc wariancja wynosi 4, a odchylenie standardowe 2. Samo nachylenie nadal jest zerowe, bo średnie X wciąż wynosi 0; nie odzwierciedla jednak krzywizny modelu. Jest to papierowa demonstracja, nie przepis na oszacowanie niepewności konkretnego oznaczenia ani na interpretację wyniku pacjenta.

Źródło: [JCGM 100:2008 (GUM), pkt 5.1.2 i uwaga do prawa propagacji](https://www.bipm.org/documents/20126/2071204/JCGM1002008E.pdf/cb0ef43f-baa5-11cf-3f85-4dcd86f77bd6#page=31).

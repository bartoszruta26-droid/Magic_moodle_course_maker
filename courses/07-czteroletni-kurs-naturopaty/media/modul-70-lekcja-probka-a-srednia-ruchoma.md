# Moduł 70. Lekcja: bieżąca próbka a średnia ruchoma

**Cel:** obliczysz średnią z trzech kolejnych próbek i wyjaśnisz, dlaczego na wygładzonym wykresie pojedynczy skok może być niższy i utrzymywać się przez kilka punktów.

## Teoria

Wykres może pokazywać bieżącą próbkę albo wartość przeliczoną z okna próbek. W tym ćwiczeniu każdy punkt wygładzonego wykresu oznacza średnią arytmetyczną bieżącej próbki i dwóch poprzednich. Gdy pojawia się pojedyncza wysoka próbka, wpłynie na trzy kolejne okna. Wygładzony ślad nie jest pomiarem wykonanym ponownie ani potwierdzeniem, że sygnał pozostawał podwyższony przez cały ten czas.

## Przykład rozwiązany

Próbki modelu to **2, 2, 8, 2, 2, 2**. Pierwszą średnią liczymy przy trzeciej próbce: **(2 + 2 + 8)/3 = 4**. Kolejne pełne okna dają **4, 4, 2**. W surowej serii wartość 8 występuje jeden raz; w wygładzonej trzy punkty są równe 4. To skutek ponownego użycia tej samej próbki w oknach.

## Ćwiczenie samodzielne

Surowa seria ma sześć próbek: **3, 3, 9, 3, 3, 3**. Użyj takiego samego okna. Nie wpisuj średniej dla dwóch pierwszych chwil, bo okno nie jest jeszcze pełne.

1. Oblicz średnie dla chwil od 3 do 6.
2. Ile surowych próbek przekracza 3, a ile punktów wygładzonych przekracza 3?
3. Czy z wygładzonej serii można tu wnioskować, że sam sygnał był podwyższony przez trzy chwile? Wyjaśnij.

## Odpowiedź i uzasadnienie

1. **5, 5, 5, 3**.
2. **Jedna** surowa próbka, ale **trzy** punkty wygładzone.
3. Nie. Próbka 9 wchodzi kolejno do okien dla chwil 3, 4 i 5. W chwilach 4 i 5 surowe próbki znów wynoszą 3. W opisie warto nazwać użyte okno i rozróżnić oba wykresy.

Dane są fikcyjne. Lekcja uczy odczytu wykresu, a nie interpretacji sygnałów konkretnej osoby.

- [Program kursu: moduł 70](../course.md)
- [NIST/SEMATECH: średnia ruchoma jako metoda wygładzania](https://www.itl.nist.gov/div898/handbook/pmc/section4/pmc421.htm)

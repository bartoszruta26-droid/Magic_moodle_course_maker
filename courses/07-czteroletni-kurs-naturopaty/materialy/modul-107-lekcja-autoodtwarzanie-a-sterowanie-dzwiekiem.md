# Semestr VIII · Moduł 107. Automatyczny dźwięk nie powinien zagłuszać kursu

**Cel:** rozpoznać, kiedy uruchamiany samoczynnie dźwięk wymaga możliwości zatrzymania albo osobnej regulacji głośności.

## Teoria

WCAG 2.2, kryterium 1.4.2 (A), dotyczy dźwięku uruchamianego automatycznie na stronie i trwającego **dłużej niż 3 sekundy**. W takiej sytuacji potrzebna jest możliwość zatrzymania lub wstrzymania dźwięku, albo regulacji głośności aż do zera niezależnie od głośności systemu. Gdy ktoś korzysta z czytnika ekranu, ściszenie urządzenia ścisza także jego mowę i nie zastępuje niezależnej kontroli. Najprościej nie uruchamiać dźwięku przed wybraniem „Odtwórz”.

## Rozwiązany przykład

W fikcyjnej karcie nauki automatycznie gra 7-sekundowe tło podczas odczytywania tytułu przez czytnik. Suwak systemowy wycisza tło i czytnik razem, więc nie rozwiązuje problemu. Projektant usuwa automatyczny start i udostępnia przycisk „Odtwórz tło”. Jeśli musi zachować automatyczny start, osobny przycisk „Zatrzymaj tło”, dostępny z klawiatury od początku karty, pozwala uciszyć tło bez zmiany głośności czytnika.

## Zadanie samodzielne

Sprawdź trzy warianty fikcyjnej strony:

1. Jednorazowy sygnał startuje automatycznie i kończy się po dokładnie 3 sekundach.
2. Automatyczne tło trwa 8 sekund. Jedyny suwak to głośność całego urządzenia.
3. Automatyczne tło trwa 8 sekund. Suwak tła może zejść do zera, nie zmienia głośności urządzenia, a użytkownik odnajduje go klawiaturą.

Wskaż, w którym wariancie brakuje mechanizmu wymaganego przez omawiane kryterium. Zaproponuj próbę z klawiaturą i czytnikiem, która odróżni wariant 2 od 3.

## Odpowiedź i uzasadnienie

Brak występuje w **wariancie 2**. Wariant 1 nie przekracza progu trzech sekund. Wariant 3 spełnia opisany warunek osobnej regulacji, jeśli tło da się rzeczywiście wyciszyć bez zagłuszania czytnika sterowaniem systemowym. W próbie uruchom stronę z aktywnym czytnikiem, niezależnie ustaw głośność urządzenia, a potem doprowadź samą ścieżkę tła do zera klawiaturą. Potwierdź, że tło zniknęło, a czytnik wciąż jest słyszalny na tym samym poziomie. To próba jednego kryterium, nie potwierdzenie dostępności całej strony.

Źródło: [W3C, WCAG 2.2, wyjaśnienie 1.4.2 Audio Control](https://www.w3.org/WAI/WCAG22/Understanding/audio-control.html). Przykłady są fikcyjne.

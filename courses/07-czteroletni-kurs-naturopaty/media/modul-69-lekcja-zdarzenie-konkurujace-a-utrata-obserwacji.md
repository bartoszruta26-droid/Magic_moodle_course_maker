# Moduł 69. Zdarzenie konkurujące a utrata obserwacji

## Cel
Po lekcji odróżnisz brak dalszych danych od zdarzenia, które uniemożliwia wynik, i obliczysz jego wpływ na odsetek ukończeń w prostej fikcyjnej grupie.

## Teoria
Naszym wynikiem jest ukończenie ćwiczenia **w pierwotnym cyklu kursu**. Gdy uczestnik traci kontakt, nie wiemy, czy później ukończył ćwiczenie. Gdy zostaje definitywnie przeniesiony do innego cyklu, ukończenie w pierwotnym cyklu nie jest już możliwe, nawet jeśli później ukończy ćwiczenie gdzie indziej. Przeniesienie jest tu zdarzeniem konkurującym, a utrata kontaktu to brak dalszej obserwacji. Różnica zależy od definicji wyniku.

Gdy liczymy skumulowaną częstość ukończenia, nowy wkład w chwili zdarzenia to udział nadal bez **żadnego** zdarzenia tuż przed chwilą razy udział nowych ukończeń w tej grupie. W przykładach wszyscy są obserwowani do ustalonego dnia lub jednego z dwóch zdarzeń, więc otrzymujemy też zwykły odsetek ukończeń w grupie początkowej.

## Rozwiązany przykład
Zaczyna 5 osób. W dniu 2 dwie definitywnie przeniesiono. W dniu 4 jedna z trzech pozostałych kończy ćwiczenie; innych ukończeń do dnia 5 nie ma. Skumulowana częstość ukończenia w tym cyklu wynosi **(3/5) × (1/3) = 20%**. Gdyby przeniesienia błędnie potraktować jak cenzurowanie w oszacowaniu 1 minus Kaplan–Meier, otrzymalibyśmy 1/3, czyli około 33,3%. To nie jest ten sam opis rzeczywistej szansy ukończenia w tym cyklu.

## Ćwiczenie samodzielne
Zaczyna 8 osób. W dniu 1 dwie kończą ćwiczenie. W dniu 2 trzy spośród pozostałych definitywnie przeniesiono. W dniu 4 jedna z pozostałych trzech kończy; dwie nadal są obserwowane bez zdarzenia do dnia 5. Oblicz nowy wkład ukończeń w dniach 1 i 4 oraz ich sumę do dnia 5. Jak zmieniłaby się klasyfikacja, gdyby trzy osoby tylko przestały odpowiadać, ale formalnie mogły nadal ukończyć pierwotny cykl?

## Odpowiedź i uzasadnienie
Dzień 1 daje **2/8 = 25%**. Przed dniem 4 bez żadnego zdarzenia pozostają 3 z 8 osób, więc nowy wkład to **(3/8) × (1/3) = 12,5%**. Suma wynosi **37,5%**. Jeśli osoby tylko straciły kontakt, nie wiadomo, czy mogły faktycznie ukończyć po ostatnim odczycie. Byłoby to zakończenie obserwacji, a nie potwierdzone zdarzenie wykluczające ukończenie. Wówczas nie można użyć tej samej prostej interpretacji odsetka bez omówienia założeń o brakujących danych.

Źródło metody: [Aalen i Johansen, oryginalny preprint o estymacji przejść na podstawie cenzurowanych obserwacji](https://www.math.ku.dk/bibliotek/arkivet/preprints-fra-ims/1977/preprint_1977_-_no_6_aalen__odd__johansen__s_ren_-_an_empirical_transition_matrix_for_non-homogeneous---.pdf). Przykłady edukacyjne, bez wniosków klinicznych.

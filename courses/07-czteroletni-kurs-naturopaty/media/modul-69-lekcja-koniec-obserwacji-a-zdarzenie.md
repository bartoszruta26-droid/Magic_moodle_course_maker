# Moduł 69. Koniec obserwacji to nie zawsze zdarzenie

## Cel
Po lekcji obliczysz prostą krzywą Kaplana–Meiera i odróżnisz odnotowane zdarzenie od zakończenia obserwacji bez zdarzenia.

## Teoria
W fikcyjnej ocenie materiału edukacyjnego mierzymy liczbę dni do wykonania ćwiczenia. „Zdarzenie” oznacza ukończenie ćwiczenia. Jeżeli kontakt z uczestnikiem kończy się, a do tego czasu nie odnotowano ukończenia, zapis jest **prawostronnie cenzurowany**. Uczestnika uwzględniamy tak długo, jak jest obserwowany. Potem wypada z grupy obserwowanej, ale sam koniec kontaktu nie powoduje spadku krzywej.

Przy każdym odnotowanym zdarzeniu mnożymy dotychczasowe oszacowanie odsetka bez zdarzenia przez (n − d)/n, gdzie n to liczba osób jeszcze obserwowanych bez zdarzenia tuż przed chwilą zdarzenia, a d to liczba zdarzeń w tej chwili. Wynik może być mylący, jeśli zakończenie obserwacji zależy od szansy ukończenia ćwiczenia.

## Rozwiązany przykład
Zaczynamy od 4 fikcyjnych osób. W dniu 2 jedna kończy ćwiczenie, więc odsetek bez zdarzenia wynosi 3/4. W dniu 4 kontakt z jedną osobą się kończy bez zgłoszenia ukończenia. Krzywa nie spada. Bezpośrednio przed dniem 6 pozostają obserwowane 2 osoby bez ukończenia. W dniu 6 jedna z nich kończy, więc oszacowanie wynosi 3/4 × 1/2 = **37,5% bez ukończenia**.

## Ćwiczenie samodzielne
Zaczyna 5 osób. W dniu 1 jedna kończy ćwiczenie. W dniu 3 kontakt z dwiema osobami się kończy bez zgłoszenia ukończenia. W dniu 5 jedna z nadal obserwowanych osób kończy ćwiczenie. Oblicz oszacowanie odsetka bez ukończenia po dniach 1, 3 i 5. Wyjaśnij, dlaczego samo 2 ukończenia na 5 osób nie daje tego samego wyniku.

## Odpowiedź i uzasadnienie
Po dniu 1: **80%**; po dniu 3: nadal **80%**; po dniu 5: **80% × 1/2 = 40% bez ukończenia**. Po dwóch zakończeniach kontaktu w zbiorze tuż przed dniem 5 są dwie osoby. Proste 2/5 to odsetek z udokumentowanym ukończeniem w grupie początkowej. Nie uwzględnia różnych czasów obserwacji i nie rozstrzyga, co stało się z osobami po utracie kontaktu. Jeśli rezygnowały głównie osoby, którym ćwiczenie sprawiało trudność, założenie o cenzurowaniu wymaga osobnego sprawdzenia.

Źródło: [Kaplan i Meier, Nonparametric Estimation from Incomplete Observations, 1958](https://web.stanford.edu/~lutian/coursepdf/KMpaper.pdf). Dane są fikcyjne; ukończenie ćwiczenia nie jest dowodem skuteczności klinicznej.

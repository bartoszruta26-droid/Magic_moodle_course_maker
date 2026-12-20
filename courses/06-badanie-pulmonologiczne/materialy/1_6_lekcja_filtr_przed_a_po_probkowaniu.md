# 1.6. Filtr przed próbkowaniem a wygładzanie po próbkowaniu

**Cel:** wyjaśnij, dlaczego filtr cyfrowy nie może rozdzielić dwóch składowych, które po próbkowaniu dały ten sam przebieg.

## Teoria

W symulatorze toru pomiaru przepływu oddechowego wyobraź sobie dwa etapy. Najpierw zbieramy próbki w równych odstępach, a potem przetwarzamy zapisane liczby. Składowa spoza zakresu od zera do połowy częstotliwości próbkowania może w próbkach wyglądać jak wolniejsza. To aliasing.

Filtr dolnoprzepustowy przed przetwornikiem tłumi szybką składową, zanim trafi ona do próbek. Filtr zastosowany później może stłumić przebieg w danych, lecz nie odróżni jego dwóch źródeł, jeśli ich próbki są identyczne. W rzeczywistym torze filtr nie jest idealny: dobór wymaga uwzględnienia pasma przejściowego i potrzebnego tłumienia. Poniższe częstotliwości są wyłącznie przykładem z symulatora.

## Rozwiązany przykład

Próbkujemy 10 razy na sekundę. Cosinusy 2 Hz i 8 Hz, oba zaczynające się od maksimum, dają te same próbki: dla kolejnych chwil (n/10) argument drugiego cosinusa to (2πn) minus argument pierwszego. Idealny filtr z granicą 3 Hz w torze **przed** próbkowaniem przepuszcza 2 Hz i zatrzymuje 8 Hz. Użyty **po** próbkowaniu przepuszcza obserwowane 2 Hz niezależnie od tego, która składowa dała takie próbki.

## Zadanie

W innym symulatorze częstotliwość próbkowania wynosi 12 Hz. Składowa użyteczna to cosinus 3 Hz, a zakłócenie to cosinus 9 Hz. Oba zaczynają się od maksimum. Zapisz pierwsze cztery próbki każdej składowej. Czy idealny filtr 4 Hz pozwoli oddzielić te składowe, jeżeli działa przed przetwornikiem? A po nim?

## Odpowiedź i uzasadnienie

Obie listy to **1, 0, −1, 0**. Przed przetwornikiem idealny filtr 4 Hz rozróżnia je po częstotliwości i tłumi składową 9 Hz. Po przetworniku obie wyglądają jak 3 Hz. Filtr 4 Hz pozostawi każdą z nich; filtr tłumiący 3 Hz usunąłby również składową użyteczną. Sam wygląd wygładzonego wykresu nie dowodzi usunięcia aliasu.

Źródło: [Analog Devices: filtr na wejściu przetwornika](https://www.analog.com/en/resources/faqs/FAQ_antialiasing_filter.html). Lekcja nie określa ustawień klinicznego sprzętu.

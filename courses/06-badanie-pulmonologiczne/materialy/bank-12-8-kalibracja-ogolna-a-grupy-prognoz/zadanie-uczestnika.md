# Moduł 12.8. Zgodność całkowita może ukryć błędy w grupach prognoz

**Cel:** Porównasz średnią prognozę z obserwowaną częstością zdarzenia w całym zbiorze i oddzielnie przy różnych prognozowanych poziomach.

## Teoria

Kontrola zgodności prognoz w całym zbiorze pyta, czy przewidywana łączna liczba zdarzeń odpowiada obserwowanej. Aby policzyć przewidywaną liczbę w grupie o jednakowej prognozie p, pomnóż liczbę rekordów przez p. Zgodność sum nie wystarcza: przeszacowanie jednych przypadków i niedoszacowanie innych mogą się znieść. Porównanie w grupach prognoz pomaga zobaczyć takie rozbieżności, lecz małe próbki nie wystarczają do walidacji modelu.

## Rozwiązany przykład

W pierwszej grupie 10 fikcyjnych rekordów ma prognozę 20%, a w drugiej 10 rekordów ma 80%. Model przewiduje 2 + 8 = 10 zdarzeń. W rzeczywistości było 4 + 6 = 10. Ogółem prognoza i obserwacja dają 50%. Jednak w pierwszej grupie obserwujemy 40% zamiast 20%, a w drugiej 60% zamiast 80%. Różnice się znoszą.

## Zadanie (8 pkt)

W grupie A jest 20 rekordów z prognozą 25% i 3 zdarzenia. W grupie B jest 10 rekordów z prognozą 70% i 9 zdarzeń.

1. Oblicz oczekiwane liczby zdarzeń w A i B. (2 pkt)
2. Porównaj oczekiwaną i obserwowaną częstość w całym zbiorze. (2 pkt)
3. Oblicz obserwowane częstości w A i B oraz powiedz, w której grupie prognoza jest za wysoka, a w której za niska. (2 pkt)
4. Napisz dwa zdania do raportu: co można stwierdzić o sumie i czego ta suma nie potwierdza. (2 pkt)

Źródło: [Van Calster i współautorzy, A calibration hierarchy for risk models](https://pubmed.ncbi.nlm.nih.gov/26772608/). To fikcyjne zdarzenia szkoleniowe, nie prognozy dla pacjentów.

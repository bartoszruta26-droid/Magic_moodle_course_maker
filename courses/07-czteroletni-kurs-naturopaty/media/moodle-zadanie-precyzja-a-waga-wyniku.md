# Moduł 104. Większa precyzja daje większą wagę, nie większą wiarygodność

[Program kursu: moduł 104](../course.md) · zadanie oceniane · 8 punktów

**Cel:** obliczysz średnią dwóch oszacowań ważoną precyzją i rozpoznasz sytuację, w której sam rachunek nie uzasadnia łączenia wyników.

## Teoria

W prostym modelu z jednym wspólnym efektem, dla niezależnych i porównywalnych oszacowań, można użyć wagi w = 1/SE², gdzie SE to błąd standardowy. Średnia ważona to suma iloczynów wyniku i jego wagi podzielona przez sumę wag. Mniejszy SE daje większą wagę, lecz nie gwarantuje braku błędu systematycznego ani tego, że badania odpowiadają na to samo pytanie.

## Rozwiązany przykład

Dwa fikcyjne badania tej samej umiejętności użyły tej samej skali. Pierwsze dało efekt +2 pkt przy SE = 1, drugie +6 pkt przy SE = 2. Wagi wynoszą 1 i 0,25. Wynik ważony to (2 × 1 + 6 × 0,25)/1,25 = **2,8 pkt**, bliżej precyzyjniejszego +2 niż zwykła średnia 4 pkt.

## Zadanie

W dwóch niezależnych próbach porównano ten sam warsztat, tę samą skalę umiejętności i ten sam moment pomiaru. Fikcyjne wyniki: A = +3 pkt, SE = 2 pkt; B = +8 pkt, SE = 1 pkt.

1. Oblicz wagi A i B i wskaż, która jest większa oraz ile razy.
2. Oblicz średnią ważoną oraz zwykłą średnią. Któremu pojedynczemu wynikowi średnia ważona jest bliższa?
3. Pojawia się badanie C z małym SE, ale jego wynik opisuje odsetek obecności, a nie punkty umiejętności. Czy dodasz go do tego samego rachunku? Uzasadnij.
4. Czy większa waga B dowodzi lepszego projektu badania? Podaj jeden przykład cechy, której SE sam nie rozstrzyga.

## Klucz i kryteria

- **2 pkt:** waga A = 0,25, waga B = 1. B waży czterokrotnie więcej (1 pkt za wagi, 1 pkt za stosunek).
- **2 pkt:** wynik ważony = (3 × 0,25 + 8 × 1)/1,25 = **7 pkt**. Zwykła średnia = **5,5 pkt**. Po 1 pkt za każdy wynik.
- **1 pkt:** 7 jest bliżej +8 niż +3, bo B ma większą wagę.
- **2 pkt:** C nie włączamy do tego rachunku; mierzy inną rzecz i w innej skali. Po 1 pkt za decyzję i uzasadnienie.
- **1 pkt:** nie. SE nie mówi np., czy częściej brakowało wyników w jednej grupie albo czy oceniano prace bez znajomości przydziału.

Dane są fikcyjne, bez wniosków o skuteczności klinicznej. Źródło metody: [Cochrane Handbook, sekcja 10.3](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10).

# Moduł 70. Zmiana jednostki nie zastępuje ustalenia poziomu zera

**Cel:** przeliczysz mV i µV oraz sprawdzisz, czy dwa odczyty odnoszą się do tej samej wielkości.

## Teoria

Przedrostki „mili” i „mikro” oznaczają mnożniki 10⁻³ i 10⁻⁶ względem jednostki podstawowej. Dzięki temu 1 mV = 1000 µV. Przeliczenie zmienia zapis liczbowy, nie zmienia sygnału ani tego, co uznano za zero.

Fikcyjny rejestr może podać napięcie względem swojego zera albo zmianę względem zapisanego poziomu początkowego. Żeby porównać pierwszy zapis z drugim, potrzebujemy zarówno wspólnych jednostek, jak i znanego odniesienia. Gdy porównujemy zmiany w obrębie jednej serii, odejmujemy wskazany poziom początkowy od odczytu późniejszego.

## Rozwiązany przykład

W karcie A zapisano 0,25 mV później i 0,20 mV na początku, względem tego samego zera. Zmiana wynosi +0,05 mV = +50 µV. Karta B pokazuje „+50 µV względem swojego początku”. Można porównać wielkość obu zmian, lecz nie można powiedzieć, że oba odczyty końcowe są równe, jeśli karta B nie podaje swojego poziomu początkowego.

## Ćwiczenie samodzielne

Przyjmij, że początki podane w C i D są zapisane względem wspólnego zera.

| Karta | Początek | Późniejszy odczyt lub zmiana |
| --- | --- | --- |
| C | 0,30 mV | odczyt 280 µV względem tego samego zera |
| D | 0,24 mV | zmiana +40 µV względem swojego początku |
| E | nie podano | zmiana +40 µV względem swojego początku |

1. Oblicz zmianę w C i ustal jej znak.
2. Oblicz odczyt końcowy w D. Porównaj go z C, a potem porównaj zmiany C i D.
3. Czy z E można odtworzyć odczyt końcowy? Jaką informację zapiszesz jako brakującą?

## Odpowiedź i uzasadnienie

1. 0,30 mV = 300 µV. Zmiana w C to 280 − 300 = −20 µV.
2. W D: 0,24 mV = 240 µV. Odczyt końcowy to 240 + 40 = 280 µV, taki sam liczbowo jak w C w modelu wspólnego zera. Zmiany są różne: C maleje o 20 µV, D rośnie o 40 µV.
3. Nie. Brakuje wartości początkowej względem przyjętego zera. Nie należy podstawiać zera ani mylić zmiany +40 µV z odczytem końcowym.

Ćwiczenie korzysta z całkowicie fikcyjnych czujników i nie podaje progów interpretacji klinicznej ani ustawień biofeedbacku.

Źródło przedrostków: [BIPM, SI prefixes](https://www.bipm.org/en/measurement-units/si-prefixes/).

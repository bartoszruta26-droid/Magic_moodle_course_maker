# 4.1. Średnia dwóch kontroli to nie zawsze poprawka dla chwili odczytu

[Wróć do rozdziału](../4_1_wprowadzenie_do_diagnostyki_laboratoryjnej.md) · [Kolejność wyników kontroli](4_1_lekcja_srednia_a_kolejnosc_kontroli.md)

**Cel:** Oszacujesz przesunięcie wskazania między dwiema kontrolami i wyjaśnisz, kiedy ich zwykła średnia daje złą poprawkę.

## Teoria

W symulatorze stabilna kontrola powinna dawać stały sygnał. Jeżeli po odjęciu jej wartości odniesienia widzimy na początku odchylenie d₀, a na końcu d₁, możemy pokazać, **co wynika z założenia** o liniowej zmianie w czasie. W połowie odstępu model daje średnią (d₀ + d₁)/2. W dowolnej innej chwili odchylenie to d₀ + f × (d₁ − d₀), gdzie f oznacza ułamek czasu od pierwszej do drugiej kontroli. Jeżeli odchylenie jest wspólnym błędem dodawanym do sygnału, modelowa korekta polega na jego odjęciu. Dwie wartości kontrolne nie dowodzą, że zmiana między nimi rzeczywiście była liniowa ani że błąd był taki sam dla każdego sygnału.

## Rozwiązany przykład

Wartość odniesienia w symulatorze to 100 j. Kontrole w minutach 0 i 10 wskazują odpowiednio 102 i 108 j., czyli mają odchylenia +2 i +8 j. Odczyt w minucie 2 wynosi 53,2 j. Do tego czasu minęła jedna piąta odstępu. Odchylenie w modelu to **2 + 0,2 × (8 − 2) = 3,2 j.** Po odjęciu zostaje **50 j.** Zwykła średnia odchyleń to +5 j.; użyta tu dałaby 48,2 j., ponieważ odpowiada minucie 5, a nie 2.

## Ćwiczenie samodzielne

Nowe kontrole w minutach 0 i 12 wskazują 101 i 109 j. przy tej samej wartości odniesienia 100 j. Symulator podaje 47 j. w minucie 9. Oblicz odchylenie, skoryguj wskazanie i porównaj ze zwykłą średnią odchyleń. Czy wolno automatycznie użyć tej samej reguły dla odczytu w minucie 15?

## Odpowiedź i uzasadnienie

Po trzech czwartych odstępu model daje **1 + 0,75 × (9 − 1) = +7 j.** Skorygowane wskazanie to **47 − 7 = 40 j.** Prosta średnia +5 j. dałaby 42 j. Minuta 15 jest poza odcinkiem od 0 do 12. Przedłużenie linii byłoby ekstrapolacją i wymagałoby odrębnego uzasadnienia; te dwie kontrole nie potwierdzają zachowania symulatora po minucie 12.

**Źródło:** [NIST/SEMATECH: błąd wskutek liniowego dryfu przy pomiarach porównawczych](https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc3312.htm). Dane są fikcyjne. To ćwiczenie rachunkowe, a nie procedura korekty ani dopuszczania wyników laboratoryjnych.

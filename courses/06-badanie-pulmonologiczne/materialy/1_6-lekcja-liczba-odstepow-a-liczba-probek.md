# 1.6. Między pięcioma próbkami są cztery odstępy

**Cel:** oblicz czas od pierwszej do ostatniej próbki i odróżnij go od zaplanowanej długości okna obserwacji.

## Teoria

Pierwsza próbka wyznacza początek szeregu. Przy jednakowym odstępie Δt następne próbki pojawiają się w chwilach t₀ + Δt, t₀ + 2Δt i dalej. W ciągłym zapisie N próbek od pierwszej do ostatniej upływa (N − 1) × Δt. Nie musi to być długość okna wybranego przez urządzenie. Okno może kończyć się w chwili przypadającej już po ostatniej próbce, a brak jednej próbki pośrodku sprawia, że odstęp między dostępnymi sąsiadami rośnie.

## Przykład rozwiązany

Fikcyjny rejestrator szkolny zapisuje próbki w chwilach 0, 0,25, 0,50, 0,75 i 1,00 s. Jest pięć próbek i cztery odstępy po 0,25 s. Od pierwszej do ostatniej upływa **1,00 s**, nie 1,25 s. Jeżeli dokumentacja określa okno jako [0 s, 1,25 s), to okno ma długość 1,25 s, choć ostatni punkt nadal przypada na 1,00 s.

## Ćwiczenie samodzielne

Z dwóch syntetycznych zapisów odczytano czasy zaczynające się od 5,0 s:

- A: 5,0; 5,2; 5,4; 5,6.
- B: 5,0; 5,2; 5,6. Dziennik wskazuje brak próbki o 5,4 s.

Ile próbek i ile odstępów między dostępnymi próbkami zawiera każdy zapis? Ile czasu upływa od pierwszej do ostatniej próbki? Czy z samej przerwy wolno wywnioskować, że wartość sygnału nie zmieniła się między 5,2 a 5,6 s?

## Odpowiedź i uzasadnienie

A ma 4 próbki i 3 odstępy po 0,2 s. B ma 3 próbki i 2 odstępy: 0,2 s oraz 0,4 s. Oba zapisy obejmują **0,6 s między skrajnymi punktami**. Przerwa w B jest brakiem obserwacji, a nie dowodem stałości sygnału. To ćwiczenie o osi czasu zapisu, bez oceny pacjenta i bez konfigurowania urządzenia.

Źródło: [National Instruments, *LabVIEW User Manual*, rozdział 11: Sampling](https://download.ni.com/support/manuals/320999b.pdf#page=219).

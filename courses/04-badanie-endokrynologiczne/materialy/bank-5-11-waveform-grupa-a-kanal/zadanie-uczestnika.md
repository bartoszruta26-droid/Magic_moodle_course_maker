# 5.11. Zadanie: grupa i kanał w odwołaniu DICOM

**Cel:** odczytać ograniczenie zakresu odwołania do fikcyjnego przebiegu, niezależnie od treści jego próbek.

## Teoria

DICOM zapisuje kanał przebiegu jako parę (M,C). M wskazuje pozycję grupy w Waveform Sequence, a C pozycję kanału wewnątrz tej grupy. C = 0 oznacza wszystkie kanały wskazanej grupy, a nie kanał numer zero ani wszystkie grupy. Gdy odwołanie do wielokanałowego przebiegu nie obejmuje wszystkich kanałów wszystkich grup, w tym makrze trzeba podać Referenced Waveform Channels (0040,A0B0).

## Rozwiązany przykład

Grupa 1 ma kanały A i B, grupa 2 kanały C, D i E. Lista 1,0,2,2 składa się z par (1,0) i (2,2). Wskazuje A i B z grupy 1 oraz D z grupy 2. Numer 2 powtórzony w drugiej parze pełni dwie różne role: raz wskazuje grupę, raz pozycję w niej.

## Zadanie samodzielne

Jeden fikcyjny plik zawiera trzy grupy: 1 = A, B; 2 = C, D, E; 3 = F, G. Odwołanie ma wartości 1,2,2,0,3,1.

1. Zapisz trzy pary (M,C) w poprawnej kolejności.
2. Wypisz wszystkie wskazane kanały nazwami i podaj ich liczbę.
3. Zapisz najkrótszą listę par, która obejmie wyłącznie B i oba kanały grupy 3.
4. Czy pominięcie pola zachowa takie ograniczenie? Uzasadnij.

Źródło: [DICOM PS3.3 §C.18.5 i §C.18.5.1.1](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.18.5.html). Dane są dydaktyczne, bez sygnałów klinicznych.

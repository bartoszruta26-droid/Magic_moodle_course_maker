# 5.11. Zadanie: osobne punkty a połączona linia w DICOM SCOORD

**Cel:** rozstrzygnąć, kiedy lista współrzędnych opisuje same punkty, a kiedy odcinki, i poprawnie zliczyć odcinki zamkniętego obrysu.

## Teoria

W DICOM SCOORD pary Graphic Data mają kolejność (kolumna, wiersz). Graphic Type `MULTIPOINT` oznacza zestaw punktów bez odcinków między nimi. `POLYLINE` łączy kolejne pary w podanej kolejności; jeśli ostatni punkt powtarza pierwszy, polilinia jest domknięta. Długość obliczona w układzie pikselowym nie jest jeszcze długością w milimetrach.

## Rozwiązany przykład

Współrzędne (0,0), (3,0), (3,4) jako `MULTIPOINT` wyznaczają trzy punkty i żadnego odcinka obrysu. Jako `POLYLINE` tworzą dwa odcinki o długości 3 i 4 jednostek pikselowych. Żaden odcinek nie wraca do początku.

## Zadanie samodzielne

W fikcyjnym obrazie 20 × 20 zapisano punkty (2,2), (6,2), (6,5), (2,5).

1. Ile odcinków obrysu wynika z listy dla typu `MULTIPOINT`?
2. Ile odcinków i jaką łączną długość w jednostkach pikselowych daje ta lista dla `POLYLINE`?
3. Którą parę dopisać, aby otrzymać domkniętą polilinię? Podaj nową liczbę odcinków i ich łączną długość.
4. Czy liczba 14 jednostek pikselowych jest już wynikiem 14 mm? Uzasadnij.

Źródło: [DICOM PS3.3 §C.18.6, Spatial Coordinates Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.18.6.html). To ćwiczenie geometrii fikcyjnego obrazu, nie pomiar narządu.

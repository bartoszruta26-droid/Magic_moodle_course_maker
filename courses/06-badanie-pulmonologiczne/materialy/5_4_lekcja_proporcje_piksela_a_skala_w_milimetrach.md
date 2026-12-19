# 5.4. Proporcje piksela a skala w milimetrach

**Cel:** odróżnić stosunek wymiarów piksela od fizycznej skali obrazu i obliczyć długość tylko wtedy, gdy podano odstęp w danym kierunku.

## Teoria

W DICOM `Pixel Aspect Ratio (0028,0034)` to bezwymiarowa para: wymiar pionowy do poziomego. Zapis 2:1 informuje o proporcji, lecz nie podaje milimetrów. `Pixel Spacing (0028,0030)` może podać fizyczne odstępy **między środkami pikseli**: najpierw między sąsiednimi wierszami (krok pionowy), potem między sąsiednimi kolumnami (krok poziomy). Liczymy kroki między środkami, nie liczbę zajętych pól wraz z końcami. Poniższe karty to odrębne fikcyjne opisy obrazów, nie kompletny plik DICOM.

## Rozwiązany przykład

Karta A podaje tylko proporcję 2:1. Przy takiej proporcji odstępy 0,40 i 0,20 mm oraz 0,80 i 0,40 mm byłyby równie możliwe. Dlatego nie wolno wybrać jednej pary milimetrów na podstawie samej proporcji. Na osobnej karcie B jest `Pixel Spacing` 0,40 i 0,20 mm: od wiersza 3 do wiersza 7 są 4 kroki, więc odległość pionowa między środkami to **1,60 mm**.

## Zadanie samodzielne

- **Karta C:** tylko proporcja 3:2. Odcinek biegnie poziomo od środka kolumny 2 do środka kolumny 8. Czy wiadomo, ile ma milimetrów?
- **Karta D:** `Pixel Spacing` 0,60 i 0,40 mm. Oblicz odległość od kolumny 2 do 8 oraz od wiersza 2 do 8 przy tej samej drugiej współrzędnej. Na papierze oznacz sześć kroków w obu kierunkach.

## Odpowiedź i uzasadnienie

C: **nie wiadomo**; znamy względne wymiary, a nie fizyczny odstęp. D: poziomo 6 × 0,40 = **2,40 mm**; pionowo 6 × 0,60 = **3,60 mm**. Taka sama liczba kroków nie oznacza tej samej odległości. Przykład nie służy do ustalania rozmiarów zmiany na rzeczywistym obrazie.

**Źródła:** DICOM PS3.3, [C.7.6.3.1.7](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.3.html#sect_C.7.6.3.1.7) i [§10.7](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_10.7.html).

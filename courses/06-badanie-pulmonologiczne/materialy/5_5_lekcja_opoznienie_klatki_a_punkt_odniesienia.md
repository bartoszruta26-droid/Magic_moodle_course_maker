# 5.5. Zapis cine: opóźnienie pierwszej klatki ma określony początek

**Cel:** rozróżnisz dwa punkty odniesienia czasu i obliczysz odstęp do wybranej klatki bez dodawania dwóch opóźnień prowadzących do tej samej klatki.

## Teoria

W module Cine DICOM pole `Frame Delay (0018,1066)` mierzy czas od `Content Time` do początku pierwszej klatki. `Image Trigger Delay (0018,1067)` mierzy czas od wyzwolenia do pierwszej klatki. To dwie drogi czasowe o wspólnym końcu, a nie kolejne etapy. Jeśli `Frame Increment Pointer` wskazuje `Frame Time`, odstęp klatki n od pierwszej wynosi **(n−1) × Frame Time**. Dodaj do niego tylko opóźnienie odpowiadające wybranemu początkowi.

## Rozwiązany przykład

W fikcyjnym zapisie `Frame Delay` wynosi 90 ms, `Image Trigger Delay` 40 ms, a stały krok klatek 25 ms. Trzecia klatka zaczyna się 50 ms po pierwszej, czyli **140 ms od Content Time** lub **90 ms od wyzwolenia**. Nie dodajemy do siebie wartości 90 i 40 ms.

## Zadanie

Kolejny fikcyjny plik wskazuje stały krok 30 ms, `Frame Delay` 70 ms i `Image Trigger Delay` 20 ms. Ile czasu do początku czwartej klatki minęło od pierwszej klatki, od `Content Time` i od wyzwolenia? Czy czas od wyzwolenia dałoby się wyznaczyć wyłącznie z pozostałych dwóch pól, gdyby `Image Trigger Delay` nie było?

## Odpowiedź i uzasadnienie

Od pierwszej klatki: **3 × 30 = 90 ms**. Od `Content Time`: **70 + 90 = 160 ms**. Od wyzwolenia: **20 + 90 = 110 ms**. Bez opóźnienia od wyzwolenia lub niezależnej relacji między punktami początku nie da się ustalić ostatniej wartości. Ćwiczenie dotyczy metadanych fikcyjnego zapisu, nie interpretacji obrazów ani ustawiania urządzenia.

Źródło: [DICOM PS3.3, C.7.6.5 Cine Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.5.html).

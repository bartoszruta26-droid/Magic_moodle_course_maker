# 5.6. TK: środek zbierania danych a środek rekonstrukcji

[Wróć do programu](../course.md) · [Średnice obszaru zbierania i rekonstrukcji](5_6_lekcja_srednica_zbierania_a_rekonstrukcja.md)

**Cel:** Wybierzesz właściwe pole DICOM i obliczysz przesunięcie środka rekonstrukcji względem środka zbierania danych.

## Teoria

W Enhanced CT pole `Data Collection Center (Patient)` (0018,9313) opisuje środek zbierania danych. `Reconstruction Target Center (Patient)` (0018,9318) opisuje punkt użyty jako środek rekonstrukcji. Oba pola podają współrzędne x, y, z w milimetrach w układzie związanym z pacjentem. Standard wskazuje, że bez powiększenia ani przesunięcia w rekonstrukcji punkty się pokrywają. Nie oznacza to, że wolno przepisywać współrzędne jednego pola do drugiego, gdy tego drugiego brakuje.

## Rozwiązany przykład

W fikcyjnej klatce środek zbierania to (10; 20; 50) mm, a środek rekonstrukcji to (22; 15; 50) mm w tym samym układzie. Odejmij współrzędne zbierania od współrzędnych rekonstrukcji: **(+12; −5; 0) mm**. Przesunięcie względem środka zbierania ma długość **13 mm**, bo √(12² + 5²) = 13. Zmienił się środek rekonstrukcji względem środka zbierania; sam ten rachunek nie dowodzi ruchu osoby ani ponownego zebrania danych.

## Ćwiczenie samodzielne

Dwie fikcyjne klatki mają ten sam układ współrzędnych i środek zbierania (−8; 3; 40) mm. W klatce A cel rekonstrukcji to (−2; 11; 40) mm. W klatce B nie podano celu rekonstrukcji. Oblicz przesunięcie i jego długość dla A. Czy można wpisać zero dla B?

## Odpowiedź i uzasadnienie

A: **(+6; +8; 0) mm**, czyli **10 mm**. B: **brak danych do obliczenia przesunięcia**, nie potwierdzone 0 mm. Zero oznaczałoby, że znane współrzędne obu środków są jednakowe. Z metadanych w zadaniu nie można ustalić, czy brak pola jest dopuszczalny dla tego obiektu, bo nie określono typu klatki.

**Źródło:** [DICOM PS3.3, C.8.15.3.5: CT Position Macro](https://dicom.nema.org/medical/dicom/2025b/output/chtml/part03/sect_C.8.15.3.5.html). Przykłady służą czytaniu metadanych, nie planowaniu nastaw ani interpretacji klinicznej.

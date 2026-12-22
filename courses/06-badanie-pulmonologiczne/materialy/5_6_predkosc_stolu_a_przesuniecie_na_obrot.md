# 5.6. TK: milimetry na sekundę nie są milimetrami na obrót

**Cel:** rozpoznasz dwa różne pola opisujące ruch stołu w Enhanced CT i sprawdzisz, czy dostępne metadane pozwalają je porównać.

## Teoria

W makrze CT Table Dynamics pole **Table Speed (0018,9309)** opisuje ruch względem gantry w jednej sekundzie (mm/s). **Table Feed per Rotation (0018,9310)** opisuje ruch względem gantry podczas pełnego obrotu źródła (mm na obrót). W prostym modelu ruchu jednostajnego można pomnożyć szybkość przez czas jednego obrotu, aby uzyskać drogę na obrót. Taki rachunek wymaga danych z tego samego fragmentu akwizycji. Dla oryginalnej ramki `SPIRAL` oba pola są wymagane. W `CONSTANT_ANGLE` oryginalna ramka wymaga szybkości, lecz pełny obrót nie jest warunkiem opisu w tym makrze.

## Rozwiązany przykład

W fikcyjnej karcie kontroli wpisano 36 mm/s, pełny obrót 0,5 s i 18 mm na obrót. W modelu jednostajnym 36 × 0,5 = 18, więc zapis jest spójny. Skopiowanie 36 do obu kolumn zmieniłoby znaczenie, nawet gdyby oba pola wyglądały podobnie w tabeli.

## Samodzielna praktyka

Karta B: oryginalna ramka `SPIRAL`, szybkość 24 mm/s, pełny obrót 0,75 s, przesunięcie 18 mm. Karta C: oryginalna ramka `CONSTANT_ANGLE`, szybkość 24 mm/s, bez przesunięcia na obrót. Sprawdź spójność B w modelu jednostajnym. Czy brak pola w C oznacza brak ruchu lub pozwala dopisać 18 mm z karty B?

## Odpowiedź i uzasadnienie

B: 24 × 0,75 = 18 mm na obrót, więc w tym modelu dane są spójne. C: brak pola przesunięcia na obrót nie oznacza zera. Właściwa informacja o ruchu to szybkość 24 mm/s. Nie kopiujemy wartości z innej ramki i innego typu akwizycji. W razie niespójności porównujemy metadane źródłowe i warunki ich powstania zamiast zmieniać je z samego rachunku.

Źródło: [DICOM PS3.3, C.8.15.3.4 CT Table Dynamics Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.15.3.4.html). Liczby są fikcyjne, nie są nastawami urządzenia ani oceną badania.

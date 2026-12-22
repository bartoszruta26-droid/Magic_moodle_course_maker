# 5.11. Porównanie punktów po zmianie układu odniesienia (8 pkt)

**Cel:** sprawdź układ źródłowy, właściwy kierunek przeliczenia oraz warunki porównania dwóch punktów zapisanych w fikcyjnych danych obrazowych.

## Teoria i przykład
Równe współrzędne w dwóch różnych układach nie muszą oznaczać tego samego miejsca. Jeśli dla ćwiczenia podano przekształcenie z B do A, wynikiem są współrzędne w A. Przykład: przy regule „z B do A dodaj 5 mm na osi x” punkt B = (2, 1, 0) ma w A współrzędne (7, 1, 0). Nie dodajemy 5 do punktu już opisanego w A.

## Zadanie
Fikcyjne serie S1 i S2 używają odpowiednio układów U i V. Znacznik S1 ma w U współrzędne (12, 4, 1) mm, a znacznik S2 ma w V współrzędne (9, 4, 1) mm. Do zadania dostarczono regułę **V → U**: dodaj 3 mm do x, nie zmieniaj y ani z. Trzecia seria S3 używa układu W i ma znacznik (12, 4, 1) mm, ale nie ma przekształcenia z W do U.

1. Przelicz S2 do U, wskaż kierunek i porównaj z S1. (4 pkt)
2. Czy możesz stwierdzić, że znacznik S3 pokrywa się z S1? Uzasadnij mimo równych liczb. (2 pkt)
3. Czy zgodność jednego punktu S1/S2 potwierdza zgodność całego obrazu? Podaj konkretną brakującą informację lub warunek. (2 pkt)

Źródło: [DICOM PS3.3, C.20.2.1.1: kierunek przekształcenia układów odniesienia](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.20.2.html#sect_C.20.2.1.1). U, V i W to fikcyjne etykiety, nie identyfikatory DICOM.

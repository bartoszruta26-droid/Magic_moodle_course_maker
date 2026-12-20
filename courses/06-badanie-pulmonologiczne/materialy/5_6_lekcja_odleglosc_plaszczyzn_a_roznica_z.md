# 5.6. Odstęp skośnych przekrojów nie jest różnicą współrzędnej z

**Cel:** policzyć odstęp między dwiema równoległymi płaszczyznami fikcyjnych obrazów DICOM na podstawie rzutowania wektora położenia.

## Teoria

`Image Position (Patient)` wskazuje środek pierwszego przesłanego piksela w milimetrach, a `Image Orientation (Patient)` podaje kierunki pierwszego wiersza i pierwszej kolumny. Dla dwóch obrazów o tej samej orientacji można wyznaczyć kierunek prostopadły do ich płaszczyzn: wektor jednostkowy **n** otrzymany jako iloczyn wektorowy kierunku wiersza i kolumny.

Aby uzyskać odstęp płaszczyzn, weź różnicę położeń **Δp** i oblicz wartość bezwzględną rzutu `|Δp · n|`. Używając tylko różnicy z, zakładasz, że kierunek prostopadły pokrywa się z osią z. Dla orientacji skośnej tak nie jest. Bezwzględny odstęp nie określa kierunku sortowania; znak rzutu przed wzięciem wartości bezwzględnej opisuje stronę względem przyjętej normalnej.

## Rozwiązany przykład

W dwóch fikcyjnych obrazach kierunek wiersza to (0; 1; 0), a kolumny (−0,8; 0; 0,6). Normalna to **n = (0,6; 0; 0,8)**. Pierwszy obraz zaczyna się w (0; 0; 0) mm, drugi w (−1; 0; 7) mm.

- Różnica z wynosi **7 mm**.
- Rzut prostopadły wynosi `−1 × 0,6 + 0 × 0 + 7 × 0,8 = 5 mm`.
- Odstęp płaszczyzn wynosi **5 mm**. Przesunięcie pierwszych pikseli wzdłuż płaszczyzny nie zwiększa tego odstępu.

## Zadanie

Obrazy zachowują tę samą normalną. Położenia pierwszych pikseli wynoszą P = (0; 0; 0), Q = (6; 2; 8), R = (−8; 4; 6), w milimetrach.

1. Oblicz odstęp pomiędzy płaszczyznami P i Q; porównaj z różnicą z.
2. Oblicz odstęp P i R. Czy niezerowa różnica z dowodzi, że płaszczyzny są różne?
3. Co zrobisz, jeśli brakuje orientacji drugiego obrazu albo nie jest ona zgodna z pierwszą?

## Odpowiedź i uzasadnienie

1. **10 mm:** `6 × 0,6 + 8 × 0,8 = 10`, podczas gdy różnica z daje 8 mm.
2. **0 mm:** `−8 × 0,6 + 6 × 0,8 = 0`. Mimo różnicy z równej 6 mm pierwsze piksele leżą na tej samej płaszczyźnie modelowej. To nie znaczy, że obrazy pokazują tę samą treść lub ten sam obszar.
3. Nie użyj tego wzoru jako odstępu wspólnego stosu równoległych przekrojów. Najpierw potwierdź zgodność orientacji, położeń i układu współrzędnych; jeśli informacji brakuje, oznacz odstęp jako nieustalony.

Rachunek nie wyznacza nominalnej grubości przekroju i nie mówi nic o rozpoznaniu. Wszystkie współrzędne są wymyślone. Źródło definicji geometrii: [DICOM PS3.3: Image Plane Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.2.html#sect_C.7.6.2.1.1).

# 5.5. MRI: liczba wierszy w pliku nie jest liczbą zebranych danych

**Cel:** rozpoznasz w fikcyjnych rekordach MRI pola opisujące dane przed rekonstrukcją i pola opisujące zapisaną siatkę pikseli.

## Teoria

W module obrazu MR DICOM pole `Acquisition Matrix` opisuje wymiary zebranych danych częstotliwości i fazy przed rekonstrukcją. To pole czteroelementowe, a nie zwykła para wysokość × szerokość obrazu. Pola `Rows` i `Columns` opisują liczbę wierszy i kolumn w zapisanym obrazie. Równa siatka zapisana w dwóch plikach nie potwierdza równej macierzy danych wejściowych. Z samych wymiarów nie wyznaczysz rzeczywistej zdolności rozróżniania szczegółów.

Źródła: [DICOM PS3.3, C.8.3: MR Image Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html) i [C.7.6.3: Image Pixel Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.3.html).

## Rozwiązany przykład

Dwa fikcyjne pliki mają po 256 wierszy i kolumn. Dane wejściowe w opisie technicznym odpowiadają parze wymiarów 192 × 160 dla A oraz 256 × 192 dla B (tu podano uproszczony opis, nie pełne cztery wartości pola DICOM). Oba obrazy mają po 65 536 zapisanych pozycji pikseli, lecz różne dane przed rekonstrukcją. Równa liczba pikseli nie jest dowodem równej rozdzielczości obrazowania.

## Zadanie samodzielne

| Fikcyjny plik | Rows | Columns | Wymiary wejściowe z opisu technicznego |
|---|---:|---:|---|
| C | 320 | 256 | 256 × 180 |
| D | 320 | 256 | brak |
| E | 256 | 256 | 256 × 180 |

Oblicz liczbę zapisanych pozycji w każdym pliku. Wskaż parę o tej samej siatce pikseli i parę o takich samych podanych wymiarach wejściowych. Czy brak wymiarów wejściowych w D można uzupełnić liczbami z C?

## Odpowiedź i uzasadnienie

C i D mają po 81 920 zapisanych pozycji pikseli; E ma 65 536. C i D dzielą rozmiar zapisanej siatki, a C i E mają te same podane wymiary wejściowe. W D nie wolno dopisać parametrów C: zgodność siatki po rekonstrukcji nie rozstrzyga parametrów pozyskania danych. Te przykłady nie pozwalają ocenić jakości rzeczywistego obrazu ani ustalić rozpoznania.

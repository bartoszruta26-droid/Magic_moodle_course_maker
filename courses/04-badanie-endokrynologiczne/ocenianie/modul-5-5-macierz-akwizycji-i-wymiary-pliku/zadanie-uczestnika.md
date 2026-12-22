# 5.5. Zadanie: równa liczba pikseli nie oznacza tej samej siatki MRI (8 pkt)

**Cel:** odróżnisz w raporcie technicznym macierz akwizycji, orientację wymiarów siatki i łączną liczbę zapisanych pozycji.

## Teoria i przykład

W DICOM MR `Acquisition Matrix` opisuje dane częstotliwości i fazy przed rekonstrukcją. `Rows` i `Columns` to dwa wymiary zapisanego obrazu. Iloczyn daje liczbę zapisanych pozycji pikseli, lecz nie zachowuje informacji o tym, który wymiar jest liczbą wierszy. Na przykład siatki 80 × 100 i 100 × 80 mają po 8 000 pozycji, ale inne wartości w polach `Rows` i `Columns`. Metadane same nie dowodzą rzeczywistej rozdzielczości.

Źródła: [DICOM PS3.3, moduł MR](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html) i [moduł Image Pixel](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.3.html).

## Zadanie

| Fikcyjna karta | Rows | Columns | Wymiary zebranych danych według opisu technicznego |
|---|---:|---:|---|
| A | 192 | 256 | 180 × 144 |
| B | 256 | 192 | brak |
| C | 192 | 256 | 160 × 128 |

1. Oblicz liczbę zapisanych pozycji w każdej karcie i wskaż, które karty mają te same wartości obu pól wierszy i kolumn.
2. Oceń zdanie: „A i C mają tę samą siatkę pliku, więc zebrały tyle samo danych przed rekonstrukcją”.
3. W notatce do B brakuje wymiarów zebranych danych. Napisz, co zaznaczysz i gdzie szukać brakującego potwierdzenia, zamiast przepisywać wartość z A.
4. Czy te rekordy wystarczą do porównania najmniejszego szczegółu, który rzeczywiste obrazowanie potrafi rozróżnić?

Wymiary danych wejściowych w tabeli to skrót dydaktyczny, nie czteroelementowe pole standardu.

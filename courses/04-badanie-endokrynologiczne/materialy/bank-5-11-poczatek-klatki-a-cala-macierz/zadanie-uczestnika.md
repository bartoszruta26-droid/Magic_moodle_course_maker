# 5.11. Początek klatki a początek całej macierzy

**Cel:** przelicz współrzędne obszaru prezentacji między klatką i pełną macierzą w fikcyjnym obrazie kafelkowym DICOM. **Punktacja:** 8 punktów.

## Teoria i przykład
Pole `Pixel Origin Interpretation` (0048,0301) w module Displayed Area określa punkt odniesienia narożników. `FRAME` oznacza początek pojedynczej klatki, a `VOLUME` początek całej macierzy pikseli. Tu liczymy pary w kolejności (kolumna, wiersz), od 1, bez obrotu i odbicia. Jeśli lokalny piksel (1, 1) klatki odpowiada globalnemu (101, 51), to lokalny piksel (4, 3) odpowiada globalnemu (104, 53). Nie dodajemy dwóch jedynek: lokalny krok od początku to (4 − 1, 3 − 1).

## Zadanie
Fikcyjna klatka ma 40 kolumn i 30 wierszy. Jej lokalny punkt (1, 1) odpowiada punktowi (201, 101) pełnej macierzy.

1. Przy `FRAME` narożniki obszaru to (8, 6) i (20, 15). Przelicz oba na współrzędne względem całej macierzy.
2. Drugi zapis ma `VOLUME` i pary (208, 106) oraz (220, 115). Czy pokazuje ten sam prostokąt? Uzasadnij.
3. Co można powiedzieć o trzecim zapisie z tymi samymi liczbami co w drugim, ale z nastawą `FRAME`?
4. Czy `VOLUME` w tym polu oznacza, że liczby podano w milimetrach albo że cały obszar ma dostępne dane?

Źródło: [DICOM PS3.3, C.10.4 Displayed Area Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.10.4.html). Dane są dydaktyczne, bez odniesienia do obrazu osoby.

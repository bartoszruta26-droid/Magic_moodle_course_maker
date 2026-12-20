# 5.5. Pasmo nasycenia w MR to nie warstwa gotowego obrazu

**Cel:** odczytać z fikcyjnego rekordu DICOM położenie pasma nasycenia i wyjaśnić, dlaczego jego grubość nie określa grubości warstwy obrazu.

## Teoria

W Enhanced MR opis przestrzennego nasycenia mówi o obszarze, w którym sekwencja ma tłumić sygnał. Nie opisuje geometrii gotowej klatki. Każda zapisana pozycja w **MR Spatial Saturation Sequence** `(0018,9107)` ma m.in. **Slab Thickness** `(0018,9104)` w milimetrach, **Slab Orientation** `(0018,9105)` jako wektor prostopadły do płaszczyzny pasma i **Mid Slab Position** `(0018,9106)` jako współrzędne punktu środkowego w układzie pacjenta. To nie są dwa wektory wiersza i kolumny z Image Orientation (Patient).

## Przykład rozwiązany

Fikcyjne pasmo ma środek (0, 0, 40) mm, normalną (0, 0, 1) i grubość 20 mm. W uproszczonym rysunku jego granice wzdłuż osi z są przy **30 i 50 mm**, bo od środka odkładamy po 10 mm. Osobno w metadanych klatki **Slice Thickness** ma wartość 3 mm. Nie ma sprzeczności: 20 mm dotyczy pasma nasycenia, a 3 mm nominalnej grubości warstwy obrazu. Same te dane nie pokazują skuteczności tłumienia sygnału.

## Zadanie samodzielne

W drugim fikcyjnym rekordzie środek pasma to (−12, 0, 40) mm, normalna (1, 0, 0), a grubość to 16 mm. Klatka nadal ma Slice Thickness 3 mm.

1. Wzdłuż której osi odłożysz połowę grubości? Podaj współrzędne obu granic na tej osi.
2. Czy 16 mm zastępuje odczyt 3 mm w opisie klatki?
3. W kopii widzisz sekwencję bez pozycji. Czy możesz z niej odtworzyć położenie pasma?

### Odpowiedź i uzasadnienie

1. **Oś x: od −20 do −4 mm.** Normalna wskazuje tę oś, a od współrzędnej środka −12 mm odkładamy po 8 mm w obie strony.
2. **Nie.** Liczby opisują różne elementy akwizycji i obrazu.
3. **Nie.** Ta sekwencja dopuszcza zapis bez pozycji, ale bez pozycji nie ma w niej geometrii pasma do odczytania. Nie należy dopisywać domyślnej grubości ani utożsamiać braku opisu z dowodem, że w badaniu nie użyto nasycenia.

To ćwiczenie z dokumentacji i geometrii, nie zalecenie do ustawiania aparatu ani oceny klinicznej.

**Źródła:** [DICOM PS3.3, C.8.13.5.11: MR Spatial Saturation](https://dicom.nema.org/medical/dicom/2026b/output/chtml/part03/sect_C.8.13.5.11.html); [DICOM PS3.3, C.7.6.16.2.1: Pixel Measures](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.2.html).

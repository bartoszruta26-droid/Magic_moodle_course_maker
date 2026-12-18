# 5.6. Lekcja: grubość warstwy a odstęp między środkami warstw TK

**Cel:** w papierowym modelu serii obrazów rozróżnisz nominalną grubość warstwy od odstępu między środkami i wskażesz, kiedy dane nie wystarczają do oceny pokrycia.

## Teoria

Grubość odpowiada na pytanie, jak szeroki odcinek przedstawia jedna warstwa w uproszczonym modelu. Odstęp odpowiada na inne pytanie: jak daleko od siebie leżą środki sąsiednich warstw. Standard DICOM rozróżnia te dwa pola. W modelu równoległych pasów jednakowej grubości: odstęp mniejszy od grubości oznacza nakładanie; równy oznacza styk; większy oznacza przerwę. To model geometryczny, nie pełny opis rozdzielczości obrazu, dawki ani jakości badania.

## Przykład rozwiązany

Dwie papierowe warstwy mają po **4 mm** grubości. Ich środki leżą na **10 i 13 mm**. Pierwsza obejmuje 8–12 mm, druga 11–15 mm. Odstęp środków to **3 mm**, a wspólna część ma **1 mm**: od 11 do 12. To nadal warstwy o grubości 4 mm, nie 3 mm.

## Ćwiczenie samodzielne

Narysuj jedną oś i trzy osobne pary pasków o grubości **6 mm**. W każdej parze pierwszy środek jest na **20 mm**. Drugi środek leży w A na **24 mm**, w B na **26 mm**, w C na **28 mm**.

1. Oblicz odstępy. Dla każdej pary zaznacz wspólny fragment, punkt styku lub przerwę. Podaj długości.
2. W zapisie D widzisz tylko grubość 6 mm; nie podano odstępu ani położeń warstw. Czy możesz odróżnić A od B i C?

## Odpowiedź i uzasadnienie

- **A:** odstęp 4 mm; pierwszy pas to 17–23 mm, drugi 21–27 mm. Pokrywają się na **2 mm**, od 21 do 23.
- **B:** odstęp 6 mm; drugi pas to 23–29 mm. Pasy stykają się na 23 mm; nie mają wspólnego odcinka o dodatniej długości.
- **C:** odstęp 8 mm; drugi pas to 25–31 mm. Między 23 a 25 mm jest **2 mm** przerwy.
- **D:** nie. Sama grubość jest zgodna ze wszystkimi trzema wariantami. Nie wpisuj, że warstwy się stykają, bez oddzielnej informacji o geometrii.

Ćwiczenie jest fikcyjne. Nie ocenia obrazu pacjenta i nie określa ustawień badania.

- [Program kursu: rozdział 5.6](../course.md)
- [DICOM PS3.3, C.7.6.2: Image Plane Module](https://dicom.nema.org/medical/dicom/2026c/output/chtml/part03/sect_C.7.6.2.html)

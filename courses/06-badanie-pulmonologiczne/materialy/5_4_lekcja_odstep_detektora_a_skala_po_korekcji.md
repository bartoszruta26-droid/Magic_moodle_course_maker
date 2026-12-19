# 5.4. Odstęp na detektorze a skala po korekcji

**Cel:** w fikcyjnych kartach rozróżnisz odstęp zapisany dla detektora od skali obrazu i wskażesz, kiedy brakuje dowodu, by stwierdzić kalibrację.

## Teoria

W DICOM **Imager Pixel Spacing** odnosi się do skali na płaszczyźnie odbiornika obrazu. **Pixel Spacing** opisuje odległość między środkami pikseli po stronie obrazowanego obiektu. Jeżeli obie wartości są podane i różnią się, w ujęciu §10.7 informuje to o korekcji powiększenia geometrycznego albo kalibracji względem wzorca o znanej wielkości. Sama różnica nie mówi, którą metodę zastosowano, ani nie potwierdza dokładności na dowolnej głębokości. Gdy nie ma typu kalibracji ani żadnego z porównawczych pól detektora lub skanu, samo Pixel Spacing nie rozstrzyga, czy przeprowadzono korekcję.

Licz **odstępy między środkami**, nie piksele włącznie z obydwoma końcami. W kartach poniżej odstępy w obu osiach w obrębie danego pola są takie same, aby nie pomylić kierunków.

## Rozwiązany przykład

Kartka ma **Imager Pixel Spacing 0,40 mm** i **Pixel Spacing 0,32 mm**. Odcinek od środka kolumny 2 do środka kolumny 12 obejmuje **10 odstępów**. Daje to **4,0 mm** w skali detektora i **3,2 mm** w skali obrazu z karty. Nie są to dwa pomiary tej samej odległości w jednej płaszczyźnie.

## Ćwiczenie samodzielne

Zaznacz na kartce kolumny 4 i 14. Dla każdej karty policz znane długości odcinka i napisz, co wolno powiedzieć o korekcji.

| Karta | Imager Pixel Spacing | Pixel Spacing | Pozostały opis |
| --- | ---: | ---: | --- |
| A | 0,50 mm | 0,40 mm | Nie podano typu korekcji |
| B | 0,45 mm | 0,45 mm | Nie podano typu korekcji |
| C | brak w wycinku metadanych | 0,40 mm | Nie ma też typu kalibracji ani Nominal Scanned Pixel Spacing |

## Odpowiedź i uzasadnienie

- **A:** 10 odstępów daje **5,0 mm** na detektorze i **4,0 mm** według Pixel Spacing. Różnica wskazuje korekcję lub kalibrację, lecz nie przesądza o jej typie.
- **B:** oba przeliczenia dają **4,5 mm**. Zbieżność nie daje podstaw do stwierdzenia, że zastosowano konkretną metodę kalibracji.
- **C:** według zapisanego Pixel Spacing jest to **4,0 mm**. Nie wyliczymy długości na detektorze i nie rozstrzygniemy korekcji. Wycinek metadanych nie jest kompletnym obiektem DICOM i nie przesądza, czy dane pole było wymagane dla typu obrazu.

To model do czytania metadanych, bez rzeczywistych zdjęć, oceny klinicznej i zaleceń.

- [Program kursu: moduł 5.4](../course.md)
- [DICOM PS3.3 §10.7: Basic Pixel Spacing Calibration Macro](https://dicom.nema.org/Medical/dicom/current/output/chtml/part03/sect_10.7.html)

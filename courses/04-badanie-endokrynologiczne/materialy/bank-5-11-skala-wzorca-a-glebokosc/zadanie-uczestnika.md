# Skala ze wzorca a głębokość obiektu w obrazie projekcyjnym

Moduł 5.11 · Zadanie oceniane · 8 pkt

**Cel:** dobierzesz odstęp pikseli do opisanego pomiaru i wskażesz, kiedy skala ze wzorca nie uzasadnia przeliczenia na wymiar obiektu.

## Teoria i rozwiązany przykład

W obrazie projekcyjnym **Imager Pixel Spacing** (0018,1164) odnosi się do płaszczyzny detektora. **Pixel Spacing** (0028,0030) może zawierać skalę po kalibracji lub korekcji powiększenia. Typ kalibracji **FIDUCIAL** oznacza tu oparcie jej na widocznym obiekcie o znanej wielkości. Skala dotyczy obiektów blisko promienia centralnego i na głębokości wzorca; nie jest automatycznie skalą dla całego rzutu. Typ **GEOMETRY** oznacza uwzględnienie efektów geometrii powiększenia, a nie potwierdzenie obecności wzorca.

Przykład: w fikcyjnym obrazie odcinek przy wzorcu obejmuje 30 odstępów między środkami pikseli. Pixel Spacing wzdłuż tej osi wynosi 0,30 mm, a Imager Pixel Spacing 0,40 mm. Po kalibracji FIDUCIAL otrzymujemy **9 mm** dla obiektu na głębokości wzorca; **12 mm** z drugiej wartości opisuje rozmiar rzutu w płaszczyźnie detektora.

## Zadanie

W innym fikcyjnym obrazie, dla osi poziomej, Pixel Spacing to **0,25 mm**, Imager Pixel Spacing to **0,35 mm**, a typ kalibracji to **FIDUCIAL**. Odcinki P i Q obejmują po 40 odstępów między środkami pikseli i oba leżą w rzucie blisko promienia centralnego. Odcinek P znajduje się na głębokości wzorca. Głębokość Q jest nieznana.

1. Oblicz długość P w płaszczyźnie wzorca. **2 pkt**
2. Oblicz długość rzutu odcinka P w płaszczyźnie detektora. **2 pkt**
3. Czy z podanych danych można podać tę samą skalibrowaną długość dla Q? Uzasadnij. **2 pkt**
4. Czy po zamianie typu kalibracji na GEOMETRY można stwierdzić, że w obrazie widoczny był fizyczny wzorzec? Uzasadnij. **2 pkt**

Źródło: [DICOM PS3.3, Basic Pixel Spacing Calibration Macro, §10.7.1](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_10.7.html). Nie ma tu rzeczywistych zdjęć ani pomiarów klinicznych.

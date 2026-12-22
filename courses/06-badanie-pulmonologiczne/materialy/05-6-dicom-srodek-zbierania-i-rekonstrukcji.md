# 5.6. TK: środek zbierania danych to nie środek rekonstrukcji

**Cel:** rozpoznasz z metadanych, czy zmienił się środek obszaru zbierania danych, czy punkt docelowy rekonstrukcji.

## Teoria

W makrze CT Position DICOM pole `Data Collection Center (Patient)` (0018,9313) opisuje środek obszaru zbierania danych. `Reconstruction Target Center (Patient)` (0018,9318) opisuje punkt docelowy środka rekonstrukcji. Oba są trójkami współrzędnych x, y, z w milimetrach w układzie związanym z pacjentem. Aby odejmować współrzędne z różnych wpisów, trzeba upewnić się, że odnoszą się do tego samego układu odniesienia. Zmiana punktu rekonstrukcji sama nie dowodzi ruchu osoby ani powtórzenia obrazowania.

## Rozwiązany przykład

W dwóch fikcyjnych wpisach we wspólnym układzie środek zbierania to (0, 0, 30) mm. Punkty rekonstrukcji to (0, 0, 30) i (12, 0, 30) mm. Od pierwszego do drugiego wpisu zmienia się punkt rekonstrukcji o +12 mm na osi x. Zapisany środek zbierania nie zmienia się. Nie wnioskujemy z tego o rozmiarze obrazu ani o przesunięciu osoby.

## Zadanie

Karta A ma środek zbierania (2, 4, 20) mm i cel rekonstrukcji (6, 4, 20) mm. Karta B we wspólnym układzie ma środek zbierania (2, 4, 20) mm i cel rekonstrukcji (6, 1, 20) mm. Co się zmieniło? Czy karta C bez pola środka zbierania pozwala przepisać tam jej punkt rekonstrukcji?

## Odpowiedź i uzasadnienie

W A i B środek zbierania jest zapisany identycznie. W B zmieniła się wyłącznie współrzędna y celu, o 1 − 4 = **−3 mm**. Nie jest to dowód ruchu osoby. W C brakujący środek zbierania pozostaje nieznany z tego wycinka: pole celu nie jest jego zamiennikiem.

Źródło: [DICOM PS3.3, C.8.15.3.5: CT Position Macro](https://dicom.nema.org/Medical/dicom/current/output/chtml/part03/sect_C.8.15.3.5.html). Wszystkie współrzędne są fikcyjne; nie używano obrazów.

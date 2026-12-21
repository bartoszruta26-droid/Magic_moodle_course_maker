# 5.4. Nachylenie gantry nie zastępuje geometrii obrazu TK

**Cel:** z fikcyjnych danych DICOM wskażesz, które pola opisują płaszczyznę i położenie obrazu, a które tylko nominalną cechę aparatu.

## Teoria

Gantry/Detector Tilt (0018,1120) opisuje nominalny kąt aparatu. Standard DICOM nie przeznacza go do obliczeń geometrycznych. Image Orientation (Patient) (0020,0037) daje dwa wektory kierunkowe: wiersza i kolumny. Image Position (Patient) (0020,0032) wskazuje położenie środka pierwszego transmitowanego piksela. Kierunek płaszczyzny nie mówi sam, gdzie płaszczyzna leży. Do rozstawienia kolejnych płaszczyzn potrzebne są ich pozycje i orientacja, nie tylko jedna liczba kąta.

## Przykład rozwiązany

Dwie fikcyjne klatki mają identyczne wektory (1, 0, 0) i (0, 1, 0). Położenia pierwszego piksela to (10, 20, 30) mm oraz (10, 20, 34) mm. Są to równoległe płaszczyzny, a ich położenia wzdłuż osi z różnią się o 4 mm. Gdy w dwóch eksportach tego samego przykładu pojawiają się różne nominalne wartości Gantry/Detector Tilt, nie wolno na tej podstawie zastąpić powyższych wektorów. Rozbieżność należy odnotować i zweryfikować metadane. Odstęp płaszczyzn nie jest tym samym co grubość warstwy.

## Ćwiczenie samodzielne

Klatki A, B i C mają tę samą orientację (1, 0, 0; 0, 1, 0). Ich pozycje wynoszą odpowiednio (1, 2, 9), (3, 2, 9) i (1, 2, 12) mm. Które leżą w tej samej płaszczyźnie, mimo innej pozycji pierwszego piksela? Jaki jest prostopadły odstęp A–C? Czy w klatce D z takim samym nominalnym kątem, ale bez kierunków wiersza i kolumny, można na tej podstawie samodzielnie odtworzyć płaszczyznę?

## Odpowiedź i uzasadnienie

A i B mają **tę samą płaszczyznę z = 9 mm**. Zmiana x o 2 mm jest przesunięciem w obrębie tej płaszczyzny. A i C dzielą **3 mm** w kierunku prostopadłym. Sam nominalny kąt klatki D nie uzupełnia brakującej geometrii; na podstawie tych danych nie potwierdzamy położenia. To ćwiczenie na współrzędnych, bez rzeczywistych zdjęć i bez interpretacji klinicznej.

Źródła: [DICOM PS3.3, moduły TK](https://dicom.nema.org/Medical/dicom/current/output/chtml/part03/sect_C.8.2.html) oraz [Image Plane Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.2.html).

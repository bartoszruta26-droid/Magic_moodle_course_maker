# 5.3. Odstęp czasu na wykresie, który się zawija

**Cel:** rozpoznać, kiedy odległość pozioma na schemacie Dopplera nie jest bezpośrednio odstępem czasu.

## Teoria i rozwiązany przykład

W widoku zapisywanym od lewej do prawej z zawijaniem po zapełnieniu regionu nowy zapis może pojawić się z lewej, a starszy nadal być widoczny po prawej stronie linii nieciągłości. Dla pary po tej samej stronie linii liczymy zwykłą odległość poziomą. Dla pary po przeciwnych stronach w tym modelu stosujemy szerokość regionu minus odległość poziomą, a potem mnożymy przez przyrost czasu na piksel. Trzeba wiedzieć, czy para jest rozdzielona linią nieciągłości w danej klatce. [DICOM PS3.3, C.8.5.5.1.19](https://dicom.nema.org/Medical/dicom/current/output/chtml/part03/sect_C.8.5.5.html#sect_C.8.5.5.1.19).

Przykład: region ma szerokość 200 pikseli, przyrost to 0,01 s/piksel, a punkty 12 i 192 są po przeciwnych stronach potwierdzonej linii nieciągłości. Odległość ekranowa to 180 pikseli, a odstęp czasu wynosi (200 − 180) × 0,01 = **0,20 s**, nie 1,80 s.

## Zadanie (8 pkt)

W tej samej fikcyjnej klatce region ma szerokość **200 pikseli** (kolumny 0–199), a przyrost **0,01 s/piksel**. Dokumentacja wskazuje linię nieciągłości w kolumnie 100. Żaden punkt nie leży na tej linii.

1. Oblicz odstęp dla punktów 24 i 81.
2. Oblicz odstęp dla punktów 18 i 186.
3. Wyjaśnij, dlaczego samo porównanie odległości 57 i 168 pikseli prowadzi do błędnej kolejności odstępów czasowych.
4. W wydruku innej klatki widać punkty 18 i 186, ale nie wiadomo, czy widok się zawija ani gdzie jest nieciągłość. Co można zapisać z pewnością, a czego nie można ustalić na podstawie tych danych?

To ćwiczenie z papierowych metadanych. Liczby nie są pomiarami pacjenta i nie służą do interpretacji przepływu.

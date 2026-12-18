# Zadanie oceniane: przekątna przy różnych odstępach siatki

**Cel:** przeliczyć przesunięcia w wierszach i kolumnach na milimetry, a następnie obliczyć odległość w płaszczyźnie i wskazać, kiedy danych do tego brakuje.

## Teoria i przykład

W polu DICOM Pixel Spacing pierwsza liczba opisuje odstęp między środkami kolejnych wierszy, druga między środkami kolejnych kolumn. Przy dwóch prostopadłych osiach najpierw przelicz każdą składową oddzielnie. Odległość po przekątnej to pierwiastek z sumy kwadratów składowych, nie ich suma. W papierowej siatce z odstępami (2 mm, 1 mm) przesunięcie o 2 wiersze i 3 kolumny daje 4 mm oraz 3 mm, czyli 5 mm po przekątnej.

## Zastosuj samodzielnie

Wszystkie punkty są na fikcyjnych, płaskich siatkach. Nie używamy obrazów badań.

| Karta | Zmiana numeru wiersza | Zmiana numeru kolumny | Odstępy w kolejności DICOM |
| --- | ---: | ---: | --- |
| A | 3 | −4 | (2 mm, 1 mm) |
| B | 3 | −4 | (1 mm, 2 mm) |
| C | 3 | −4 | (2 mm, brak wartości) |

1. Oblicz składowe ze znakiem i odległość po przekątnej w A i B; zaokrąglij odległość do 0,01 mm.
2. Wyjaśnij, dlaczego te same przesunięcia w indeksach dają różne wyniki.
3. W C podaj, którą składową można obliczyć. Wyjaśnij, dlaczego nie wolno podać pełnej odległości.
4. Czy te ćwiczenia pozwalają stwierdzić, czym jest obserwowana struktura lub czy zmieniła się jej objętość? Uzasadnij.

## Klucz dla prowadzącego

- A: +6 mm i −4 mm. Odległość √52 mm, około **7,21 mm**.
- B: +3 mm i −8 mm. Odległość √73 mm, około **8,54 mm**.
- Wiersze i kolumny mnożono przez inne odstępy. Znak opisuje kierunek indeksu, nie ujemną długość ani stronę anatomiczną.
- C: składowa wierszy +6 mm. Brak odstępu kolumn, więc nie znamy drugiej składowej ani przekątnej. Nie podstawiamy 0 ani 2 mm.
- To tylko odległości między dwoma punktami w płaszczyźnie. Nie mówią o rozpoznaniu, kształcie ani objętości trójwymiarowej.

**Ocena (8 pkt):** A: 1 pkt za obie składowe i 1 pkt za odległość z jednostką. B: tak samo (2 pkt). Po 1 pkt za wyjaśnienie różnych wyników, obliczenie znanej składowej C, wskazanie braku danych do przekątnej oraz ograniczenie wniosku do odległości w płaszczyźnie.

[Źródło: DICOM PS3.3, §10.7.1.3, kolejność i znaczenie odstępów](https://dicom.nema.org/Medical/dicom/current/output/chtml/part03/sect_10.7.html#sect_10.7.1.3) · [Program kursu: moduł 5.4](../course.md).

# Zadanie Moodle: co ukrywa nasycona skala szarości?

**Powiązanie:** moduł 5.6, tomografia komputerowa. **Cel:** zastosujesz prosty model okna wyświetlania i odróżnisz równość wartości zapisanych od równości wyglądu na ekranie.

## Teoria i przykład

Sposób wyświetlania może przypisać ten sam odcień kilku wartościom danych, które leżą poza wybranym oknem. W papierowej skali jeśli wszystkie wartości powyżej 60 pokazujemy jako biel, pola o wartościach 70 i 85 będą wyglądały tak samo. Z samej bieli nie da się odtworzyć, która z tych liczb była zapisana. To uproszczona ilustracja okna, nie algorytm standardu DICOM.

## Polecenie

Masz trzy fikcyjne pola o wartościach **X = 25, Y = 40, Z = 55**. Stosujesz dwa okna. W każdym skala odcieni biegnie od 0 do 10; liczby poniżej dolnej granicy dają 0, liczby powyżej górnej dają 10, a w środku skala jest liniowa.

- **Okno A:** od 30 do 50.
- **Okno B:** od 40 do 60.

1. Oblicz odcienie X, Y i Z w oknie A.
2. Oblicz odcienie X, Y i Z w oknie B.
3. Na podstawie samego widoku B: czy fakt, że X i Y są równie ciemne, dowodzi równości zapisanych wartości?
4. Napisz jedno zdanie do raportu, które wyjaśnia zmianę wyglądu bez sugerowania zmiany badanego obszaru.

## Klucz

1. **A: X = 0, Y = 5, Z = 10.** Y leży w połowie okna.
2. **B: X = 0, Y = 0, Z = 7,5.** Y leży na dolnej granicy, a Z w trzech czwartych przedziału 40–60.
3. Nie. Zarówno wartości poniżej dolnej granicy, jak i sama granica mogą dać 0. Dane X i Y w tabeli są różne.
4. „Zmieniono zakres wyświetlania tych samych pól; nowe odcienie nie oznaczają zmiany zapisanych wartości”.

## Kryteria: 8 punktów

- Sześć poprawnych odcieni: po 1 pkt.
- Poprawne wyjaśnienie, dlaczego równość odcieni nie dowodzi równości danych: 1 pkt.
- Rozdzielenie zmiany widoku od zmiany zapisanych wartości: 1 pkt.

Fikcyjne pola nie są obrazem pacjenta i nie służą do interpretacji klinicznej.

- [Program kursu: moduł 5.6](../course.md)
- [Standard DICOM PS3.17: funkcje okna w prezentacji skali szarości](https://dicom.nema.org/medical/dicom/2023b/output/chtml/part17/chapter_Y.html)

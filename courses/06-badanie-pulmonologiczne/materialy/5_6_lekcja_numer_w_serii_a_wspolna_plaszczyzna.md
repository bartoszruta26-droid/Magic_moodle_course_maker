# Lekcja 5.6: ten sam numer warstwy nie gwarantuje tej samej płaszczyzny

**Cel:** dobierzesz odpowiadające sobie przekroje w dwóch prostych stosach i rozpoznasz brak niezbędnych danych.

Uzupełnienie [rozdziału 5.6](../course.md). Wszystkie karty są fikcyjne. Używamy papierowej osi z, bez obrazów medycznych i oceny anatomii.

## Teoria

Numer widoczny przy obrazie pomaga znaleźć go w danej serii. Nie jest jednak współrzędną w milimetrach ani obietnicą, że druga seria zaczyna liczenie w tym samym miejscu. W DICOM pozycja obrazu i orientacja opisują geometrię przestrzenną; należy też wiedzieć, czy serie mają wspólny układ odniesienia lub zostały wiarygodnie dopasowane. [DICOM PS3.3: Image Plane Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.2.html).

W ćwiczeniu każda płaszczyzna jest równoległa do tej samej kartki, a osie A i B są już wspólne. Można więc porównywać jedną współrzędną z. To uproszczenie nie działa dla dowolnych, nieuzgodnionych serii.

## Przykład rozwiązany

Seria X ma obrazy 1, 2 i 3 w położeniach 0, 3 i 6 mm. Seria Y ma obrazy 1, 2 i 3 w położeniach 3, 6 i 9 mm. Obraz 2 z X leży w tej samej płaszczyźnie co obraz 1 z Y (3 mm), nie co obraz 2 z Y (6 mm). Jeśli zaznaczysz współrzędne na jednej papierowej osi, dopasowanie widać bez oglądania samych obrazów.

## Zrób samodzielnie

| Numer wyświetlany | Seria A: z | Seria B: z |
| --- | ---: | ---: |
| 1 | 12 mm | 18 mm |
| 2 | 15 mm | 15 mm |
| 3 | 18 mm | 12 mm |
| 4 | 21 mm | 9 mm |

1. Ułóż pary numerów A–B dla wszystkich wspólnych płaszczyzn.
2. Czy A4 i B1 (najbliższa pozycja B do A4) to jednakowa płaszczyzna? Podaj różnicę położeń.
3. Seria C również ma obraz nr 2 z liczbą „15”, ale nie opisano jednostki, orientacji ani układu odniesienia. Czy można dopasować go do A2? Wyjaśnij.

## Odpowiedź i uzasadnienie

1. A1–B3 (12 mm), A2–B2 (15 mm), A3–B1 (18 mm). Seria B liczy w przeciwnym kierunku, ale wspólna oś pozwala dopasować pozycje.
2. Nie. A4 leży na 21 mm, a B1 na 18 mm; różnią się o 3 mm. W tabeli nie ma B na 21 mm i nie należy udawać, że jest.
3. Nie. Nie ma pewności, że „15” oznacza porównywalną współrzędną przestrzenną. Zbieżność numeru i napisu nie zastępuje informacji o geometrii.

Jeżeli w rzeczywistym porównaniu brakuje geometrii, odnotuj ograniczenie zamiast wnioskować o zmianie obrazu z nieporównywalnych przekrojów.

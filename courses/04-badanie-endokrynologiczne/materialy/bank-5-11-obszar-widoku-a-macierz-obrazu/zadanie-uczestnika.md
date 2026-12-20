# 5.11. Prostokąt widoku a macierz obrazu źródłowego

**Cel:** policz wymiary wybranego obszaru prezentacji DICOM bez mylenia go z rozmiarem całego zapisanego obrazu. **Punktacja:** 8 punktów.

## Teoria i przykład
Displayed Area określa wybrany obszar do prezentacji. W ćwiczeniu nie ma obrotu ani odbicia. Pary współrzędnych zapisujemy jako **kolumna, wiersz**, a pierwszy piksel ma współrzędne (1, 1). Oba narożniki wskazują piksele należące do obszaru. Jeśli wybieramy od kolumny 3 do 5 i od wiersza 2 do 3, otrzymujemy szerokość 5 − 3 + 1 = 3 i wysokość 3 − 2 + 1 = 2 piksele. Są to piksele obrazu w wybranym prostokącie, nie rozmiar w milimetrach ani liczba pikseli monitora.

## Zadanie
Fikcyjny obraz ćwiczebny ma 320 kolumn i 240 wierszy. Ustawienie A wybiera narożniki (41, 31) i (160, 100). Ustawienie B korzysta z **tego samego pliku** i wybiera (81, 51) oraz (200, 120). W żadnym ustawieniu nie ma obrotu ani odbicia.

1. Oblicz wymiary wybranego obszaru A i B, w kolumnach i wierszach.
2. Czy oba ustawienia obejmują ten sam obszar? Uzasadnij, porównując narożniki.
3. Oceń twierdzenie: „Po przełączeniu na B obraz źródłowy zapisano ponownie w mniejszej rozdzielczości”. Czy z samych narożników można ustalić rozmiar obszaru w milimetrach?

Źródło: [DICOM PS3.3, C.10.4 Displayed Area Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.10.4.html). Zadanie dotyczy metadanych prezentacji, a nie interpretacji klinicznej.

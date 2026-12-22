# 5.5. Klucz: macierz akwizycji i siatka zapisanego MRI

1. A, B i C mają po 49 152 pozycje, ponieważ 192 × 256 = 256 × 192 = 49 152. Tylko A i C mają identyczne pola Rows i Columns w tej samej kolejności.
2. Zdanie jest niepoprawne: A i C mają tę samą siatkę zapisaną, ale różne podane wymiary danych sprzed rekonstrukcji.
3. Dla B zaznacz „brak danych o macierzy akwizycji”; sprawdź oryginalne metadane DICOM i opis akwizycji. Równa liczba pozycji nie upoważnia do uzupełnienia pola wartością z innej karty.
4. Nie. Wymiary macierzy i liczba pozycji nie dowodzą faktycznej zdolności rozróżniania szczegółów. Nie są podstawą do oceny klinicznej.

## Rubryka (8 pkt)

- 3 pkt: 2 pkt za poprawne iloczyny oraz 1 pkt za wskazanie A i C jako identycznej siatki.
- 2 pkt: 1 pkt za odrzucenie wniosku o tej samej akwizycji i 1 pkt za powiązanie tego z różnymi metadanymi wejściowymi.
- 2 pkt: 1 pkt za pozostawienie jawnego braku w B i 1 pkt za właściwe źródło sprawdzenia.
- 1 pkt: za stwierdzenie, że te pola nie wystarczają do oceny rzeczywistej rozdzielczości.

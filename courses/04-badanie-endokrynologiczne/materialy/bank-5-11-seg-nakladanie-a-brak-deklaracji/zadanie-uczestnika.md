# Moduł 5.11. „Nie nakładają się” to nie to samo co „nie ustalono”

**Cel:** Na sztucznej siatce sprawdzisz przecięcie dwóch masek i odróżnisz brak deklaracji od jawnego DICOM SEG `Segments Overlap = NO`.

## Teoria

Pole DICOM `Segments Overlap` opisuje, czy jakiś element obrazu należy lub może należeć do więcej niż jednego segmentu w danej instancji. `YES` oznacza nakładanie, `NO` jego brak, a `UNDEFINED` możliwość bez rozstrzygnięcia. Brak pola nie oznacza `NO`. Dla typu `LABELMAP` każdy piksel zapisuje jeden numer segmentu; jeśli pole `Segments Overlap` jest obecne, musi mieć wartość `NO`.

## Rozwiązany przykład

Wspólna siatka ma pola 1, 2 i 3. Maska A zaznacza pola 1 i 2, maska B tylko pole 3. Nie ma wspólnego pola, choć obie maski mają zaznaczenia. Gdy w innym pliku widzisz jedynie `UNDEFINED` i nie oglądasz masek, nie możesz przenieść tego wniosku na ten plik.

## Zadanie (8 pkt)

Na wspólnej fikcyjnej siatce 1–4 maski binarne to A = (0, 1, 1, 0) i B = (0, 0, 1, 1).

1. Wskaż wszystkie wspólne pola i podaj ich liczbę. (2 pkt)
2. Która wartość z `YES`, `NO`, `UNDEFINED` opisuje ustalony wynik w tej parze? Uzasadnij. (2 pkt)
3. Dla drugiego pliku typu `BINARY` nie masz masek, a pola `Segments Overlap` brak. Czy możesz wpisać „segmenty się nie nakładają”? (2 pkt)
4. Trzeci plik ma typ `LABELMAP` i pole `Segments Overlap = YES`. Co należy odnotować? (2 pkt)

Źródło: [DICOM PS3.3, Segmentation Image Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.20.2.html). Nie użyto danych pacjenta ani rzeczywistego obrazu.

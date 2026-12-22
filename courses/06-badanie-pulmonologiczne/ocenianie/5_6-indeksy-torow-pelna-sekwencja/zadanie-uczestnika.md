# 5.6 · Zadanie: pełna sekwencja torów czy tylko widok tabeli?

**Cel:** sprawdź, kiedy kolejność indeksów wieloenergetycznego CT można ocenić na podstawie eksportu, oraz rozwiąż dwa odsyłacze toru w osobnych wykazach.

DICOM w *Multi-energy CT Path Sequence* `(0018,9379)` wymaga co najmniej dwóch wpisów; indeks toru `(0018,937A)` zaczyna się od 1 i rośnie o 1 w rzeczywistej kolejności tej sekwencji. Osobne odsyłacze do źródła i detektora nie muszą mieć tej samej wartości co indeks toru. **Przykład:** pełna sekwencja 1, 2 jest zgodna z regułą indeksów, choć tor 1 może wskazywać źródło 2 i detektor 1.

Masz trzy fikcyjne materiały. `Ź1` oznacza źródło z indeksem 1, a `D1` detektor z indeksem 1. To oznaczenia dwóch niezależnych wykazów, nie wspólne numery urządzeń.

| Materiał | Deklarowany rodzaj zapisu | Odczytane indeksy torów |
|---|---|---|
| A | Pełna sekwencja w oryginalnej kolejności | 1, 2, 3 |
| B | Pełna sekwencja w oryginalnej kolejności | 1, 3, 2 |
| C | Widok ograniczony filtrem i posortowany, bez oryginalnej kolejności | 3, 1 |

W A tor 2 zawiera `Referenced X-Ray Source Index = 1` i `Referenced X-Ray Detector Index = 2`. Wykaz źródeł zawiera `Ź1` i `Ź2`; wyciąg z wykazu detektorów pokazuje jedynie `D1`.

1. Oceń regułę indeksów osobno w A, B i C. Wskaż dokładnie, gdzie można wykazać naruszenie.
2. Co można odczytać o źródle i detektorze toru 2? Jakiego materiału brakuje do rozstrzygnięcia, czy odsyłacz do detektora działa?
3. Czy przenumerowanie wierszy w C pozwoli potwierdzić oryginalną sekwencję? Uzasadnij.

Maksymalnie 8 pkt. Źródło: [DICOM PS3.3, C.8.2.2.3](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.2.2.3.html). Bez obrazów i danych pacjentów.

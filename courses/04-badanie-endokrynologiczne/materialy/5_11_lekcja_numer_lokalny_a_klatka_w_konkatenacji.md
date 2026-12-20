# Lekcja 5.11. Numer lokalny a klatka w konkatenacji DICOM

**Cel:** Z metadanych fikcyjnych części obrazu odtworzysz numer klatki w całym zestawie i wskażesz możliwy brak bez zmieniania numeracji.

Uzupełnienie [modułu 5.11](../course.md) i [lekcji o kolejności klatek](5_11_lekcja_indeksy_wymiarow_a_kolejnosc_klatek.md). Wystarczą papierowe kartki; nie oglądamy skanów ani danych pacjentów.

## Teoria

Obraz wieloklatkowy może być zapisany w kilku instancjach DICOM. Części należące do jednej konkatenacji mają wspólny **Concatenation UID**. **In-concatenation Number** oznacza numer instancji w tym zestawie, a **Number of Frames** liczbę klatek w danej instancji. To nie są numery klatek w całym zestawie.

Jeżeli klatki w pliku numerujesz od 1, dodaj **Concatenation Frame Offset Number**, czyli przesunięcie pierwszej klatki liczone od zera. Otrzymasz numer logiczny w obrębie konkatenacji. Nie wyciągaj z tej liczby wniosku o czasie akwizycji, położeniu w ciele ani tożsamości klatki w innym zestawie.

## Przykład rozwiązany

Zestaw K zawiera A z 4 klatkami i przesunięciem 0 oraz B z 3 klatkami i przesunięciem 4. A obejmuje klatki logiczne 1–4, B klatki 5–7. Klatka lokalna 2 w B to **6**, bo 4 + 2 = 6. Nie zmieniamy numeru, gdy program pokaże B przed A.

## Zrób samodzielnie

Do ćwiczenia masz trzy wiersze z listy otrzymanych plików:

| Plik | Concatenation UID (umowny symbol) | Numer instancji w zestawie | Przesunięcie | Liczba klatek |
|---|---|---:|---:|---:|
| C | M | 3 | 7 | 2 |
| A | M | 1 | 0 | 3 |
| X | N | 1 | 0 | 4 |

1. Podaj zakresy logiczne plików A i C. Jaki numer logiczny ma druga klatka z C?
2. Których numerów z zakresu 1–9 nie pokrywają dostarczone części M? Czy X uzupełnia ten brak?
3. Czy z tych trzech wierszy można stwierdzić, czy zestaw M kończy się klatką 9?

## Odpowiedź i uzasadnienie

1. A to **1–3**, C to **8–9**. Druga klatka z C ma numer **9**, bo 7 + 2 = 9.
2. Dla M brak pokrycia **4–7**. X ma inny identyfikator konkatenacji, więc nie uzupełnia M. Nie przesuwamy C, by ukryć przerwę.
3. **Nie.** Tabela pokazuje tylko otrzymane części. Nie podano łącznej liczby klatek ani liczby instancji w całym zestawie.

**Źródło:** [DICOM PS3.3, C.7.6.16: multiklatkowe grupy funkcjonalne i pola konkatenacji](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.html).

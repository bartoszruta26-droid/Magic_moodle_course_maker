# 5.4. Bity próbki a znak zapisanej liczby

**Cel:** na karcie z fikcyjną próbką rozpoznasz, które bity należą do wartości i kiedy tę samą kombinację czyta się jako liczbę ujemną.

## Teoria

W całkowitoliczbowych danych pikselowych DICOM **Bits Allocated** określa rozmiar miejsca na próbkę, **Bits Stored** wskazuje, ile bitów niesie wartość, a **High Bit** wskazuje pozycję najwyższego z nich, licząc od zera. W tej lekcji ustawienia to 16, 12 i 11. Cztery najwyższe bity komórki nie należą do próbki i nie wolno zakładać, że są zerami albo że powtarzają jej znak.

**Pixel Representation** mówi, jak czytać zachowane 12 bitów: **0** oznacza liczbę bez znaku, **1** liczbę ze znakiem w kodzie uzupełnień do dwóch. W naszym modelu dla wariantu ze znakiem, gdy bit 11 jest równy 1, od wartości odczytanej bez znaku odejmujemy 4096. Jeśli bit 11 jest zerem, liczba się nie zmienia. Na karcie zapis szesnastkowy ma prefiks `0x`; każda cyfra oznacza cztery bity.

## Przykład rozwiązany

Komórki **0x07FF** i **0xA7FF** mają te same 12 dolnych bitów, czyli **0x7FF = 2047**. Górna cyfra A w drugiej komórce nie zmienia próbki. Najwyższy bit zachowanej części jest zerem, więc zarówno bez znaku, jak i ze znakiem liczba wynosi **2047**.

## Ćwiczenie samodzielne

Zapisz w czterech kolumnach: **komórka | 12 bitów w zapisie szesnastkowym | wartość bez znaku | wartość ze znakiem**. Uzupełnij dla **0x0FFE**, **0xBFFE** oraz **0x0800**. Następnie odpowiedz:

1. Które dwie komórki reprezentują tę samą próbkę, jeżeli ustawienie znaku jest wspólne?
2. Którego pola potrzebujesz, aby zinterpretować znak, i czy sama próbka daje wartość w HU?

## Odpowiedź i uzasadnienie

| Komórka | Część zapisana | Bez znaku | Ze znakiem |
| --- | --- | ---: | ---: |
| 0x0FFE | 0xFFE | 4094 | −2 |
| 0xBFFE | 0xFFE | 4094 | −2 |
| 0x0800 | 0x800 | 2048 | −2048 |

Pierwsze dwie komórki po pominięciu górnych czterech bitów są takie same. Dla wszystkich trzech bit 11 jest równy 1, więc przy interpretacji ze znakiem odejmujemy 4096. O wyborze kolumny decyduje **Pixel Representation**. To nadal wartość zapisana: żeby ustalić wartość w HU, potrzebna jest odpowiednia informacja o przekształceniu i jednostce, nie sam zapis bitów.

To ćwiczenie papierowe. Nie analizuje obrazu pacjenta ani nie stanowi testu dekodera.

- [Program kursu: moduł 5.4](../course.md)
- [DICOM PS3.5 §8.1.1: pola kodowania danych pikselowych](https://dicom.nema.org/medical/dicom/current/output/chtml/part05/chapter_8.html#sect_8.1.1)
- [DICOM PS3.3 C.11.1: przekształcenie wartości zapisanych i jednostki](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.11.html#sect_C.11.1)

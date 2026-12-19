# 5.11 · Numer segmentu a identyfikator śledzenia

**Cel:** w dwóch fikcyjnych obiektach DICOM wskaż, które segmenty są dokumentacyjnie powiązane, a których nie można dopasować na podstawie samego numeru.

## Teoria

`Segment Number` identyfikuje segment **wewnątrz jednego obiektu segmentacji**. Po ponownym opracowaniu obrazu numery mogą być inne. `Tracking UID` służy do śledzenia oznaczonej cechy między obiektami i w czasie. Gdy para `Tracking ID` i `Tracking UID` jest zapisana, zwykła etykieta segmentu nie zastępuje unikatowego identyfikatora. Zgodny `Tracking UID` wskazuje zamierzone powiązanie w dokumentacji; nie dowodzi, że maski są identyczne ani że obraz się nie zmienił.

## Rozwiązany przykład

W obiekcie pierwszym segment nr 2 ma identyfikator śledzenia oznaczony tu skrótem **U-A**. W obiekcie drugim segment nr 7 ma ten sam **U-A**, a numer 2 należy do innej cechy oznaczonej **U-B**. Dokumentacyjnie łączymy nr 2 z pierwszego obiektu z nr 7 w drugim. Łączenie rekordów po samym numerze dałoby niezgodną parę. Symbole U-A i U-B to znaczniki na kartce, nie wartości UID w formacie DICOM.

## Zadanie

Porównaj trzy wiersze z dwóch obiektów szkoleniowych:

| Obiekt | Numer segmentu | Etykieta | Tracking UID (symbolicznie) |
| --- | ---: | --- | --- |
| A | 3 | Obszar X | U-X |
| B | 3 | Obszar X | brak |
| B | 5 | Obszar X po przeglądzie | U-X |

Który wiersz z B wiąże się dokumentacyjnie z segmentem nr 3 z A? Co można powiedzieć o drugim wierszu w B? Czy zgodność identyfikatora wystarczy do stwierdzenia, że powierzchnia maski nie zmieniła się?

## Odpowiedź i uzasadnienie

Powiązanie wynika z **U-X**: segment A/3 odpowiada w dokumentacji segmentowi B/5. Wiersz B/3 nie ma identyfikatora śledzenia w pokazanych danych. Jego zgodny numer i etykieta nie wystarczają do przypisania go do A/3, ale nie dowodzą też, że dotyczy innej cechy. Do porównania powierzchni trzeba zbadać maski i właściwą skalę obrazu. Identyfikator sam w sobie nie jest pomiarem.

Źródło: [DICOM PS3.3, C.8.20.4.1: Segment Description Macro](https://dicom.nema.org/medical/dicom/2026b/output/chtml/part03/sect_C.8.20.4.html). Ćwiczenie służy odczytowi metadanych, nie stawianiu rozpoznań.

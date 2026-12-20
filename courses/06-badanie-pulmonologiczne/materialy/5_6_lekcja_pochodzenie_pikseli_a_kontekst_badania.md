# 5.6. Pochodzenie pikseli a kontekst powstania obrazu

**Cel:** w dwóch pierwszych pozycjach pola DICOM `Image Type` rozpoznasz dwie odrębne informacje i opiszesz, której z nich nie da się ustalić z niepełnej notatki.

## Teoria

W ogólnym module obrazu DICOM pierwsza pozycja `Image Type` dotyczy pochodzenia pikseli: `ORIGINAL` oznacza wartości oparte na pierwotnych danych, a `DERIVED` wartości wyprowadzone z pikseli innych obrazów. Druga pozycja odpowiada na inne pytanie: czy obraz powstał bezpośrednio w wyniku badania (`PRIMARY`), czy po pierwotnym badaniu (`SECONDARY`). Nie należy czytać `PRIMARY` jako synonimu `ORIGINAL`. Ćwiczenie dotyczy kolejności znaczeń w ogólnym module, a nie doboru pełnego zestawu atrybutów dla konkretnej klasy obrazów.

## Przykład rozwiązany

Fikcyjna karta pokazuje `DERIVED / PRIMARY`. Pierwsza pozycja mówi, że wartości pochodzą z przetworzenia innych obrazów, druga, że dany obraz powstał bezpośrednio w ramach badania. Nie ma sprzeczności: przetworzenie może odbyć się jako część badania. Karta nie podaje, jakiego przetworzenia użyto ani czy wynik nadaje się do konkretnej oceny.

## Ćwiczenie samodzielne

Poniższe karty są uproszczonymi odpisami, nie kompletnymi nagłówkami DICOM. Kreska oznacza, że w odpisie nie ma danych z danej pozycji.

| Karta | Pierwsza pozycja | Druga pozycja |
| --- | --- | --- |
| A | `ORIGINAL` | `PRIMARY` |
| B | `DERIVED` | `SECONDARY` |
| C | `DERIVED` | — |
| D | — | `PRIMARY` |

1. Opisz A i B, odpowiadając po kolei na pytanie o piksele oraz kontekst badania.
2. Czego nie wiadomo z C, a czego nie wiadomo z D?
3. Czy oznaczenie A samo dowodzi, że obraz nie był poddany kompresji stratnej?

## Odpowiedź i uzasadnienie

1. **A:** piksele oparte na pierwotnych danych; obraz powstał bezpośrednio w wyniku badania. **B:** piksele pochodne względem innych obrazów; obraz powstał po pierwotnym badaniu.
2. **C:** znamy pochodzenie pikseli, lecz nie kontekst względem badania. **D:** znamy kontekst powstania, lecz nie pochodzenie pikseli. Nie uzupełniamy kreski drugą pozycją ani domysłem.
3. **Nie.** DICOM przewiduje obraz pierwotny, który został pozyskany w formie stratnie skompresowanej. Historię kompresji opisuje osobny atrybut `Lossy Image Compression` (0028,2110).

To ćwiczenie z czytania fikcyjnych metadanych. Nie zawiera obrazów pacjentów i nie służy do oceny klinicznej.

- [Program kursu: moduł 5.6](../course.md)
- [DICOM PS3.3: C.7.6.1.1.2 Image Type i C.7.6.1.1.5 Lossy Image Compression](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.html)

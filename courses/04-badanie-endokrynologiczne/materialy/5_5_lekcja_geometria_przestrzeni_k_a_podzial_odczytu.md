# Lekcja 5.5. Geometria przestrzeni k a podział zbierania danych MRI

**Cel:** Z fikcyjnych metadanych Enhanced MR odróżnisz kształt toru w przestrzeni k od sposobu podziału zbierania danych.

Uzupełnienie [modułu 5.5](../course.md). To interpretacja kart metadanych na papierze, bez wykonywania badania ani oceny klinicznej.

## Teoria

Przestrzeń k to obszar danych używanych do rekonstrukcji obrazu MR, a nie gotowa siatka pikseli na ekranie. Pole **Geometry of k-Space Traversal `(0018,9032)`** opisuje geometrię toru, np. `RECTILINEAR` (prostoliniową), `RADIAL` (promieniową) lub `SPIRAL` (spiralną). Pole **Segmented k-Space Traversal `(0018,9033)`** opisuje sposób zbierania: `SINGLE` oznacza pokrywanie kolejno pojedynczymi echami, `PARTIAL` pokrywanie segmentami, a `FULL` pełne pokrycie w jednym podejściu.

Ta sama geometria nie rozstrzyga, czy zbieranie było segmentowane. Wartość `FULL` w tym polu nie mówi też, czy obraz objął cały narząd; chodzi o sposób zebrania danych, nie o zasięg anatomiczny.

## Przykład rozwiązany

Na obu kartach geometria to `RECTILINEAR`. Karta A ma `PARTIAL`, karta B ma `FULL`. Linie danych należą do tej samej kategorii geometrycznej, ale A zbiera pokrycie segmentami, a B w jednym podejściu. Nie da się na tej podstawie ustalić, czy obrazy obejmują ten sam obszar ciała.

## Zrób samodzielnie

| Karta | Geometria | Sposób zbierania |
| --- | --- | --- |
| X | `RADIAL` | `PARTIAL` |
| Y | `SPIRAL` | `PARTIAL` |
| Z | `SPIRAL` | nie pokazano |

1. Co w kartach X i Y jest takie samo, a co się różni?
2. Czy można przepisać `PARTIAL` z Y do Z na podstawie wspólnej geometrii?
3. Czy z podanych wartości da się odczytać zasięg anatomiczny obrazu?

## Odpowiedź i uzasadnienie

1. Obie mają **pokrywanie segmentami**, ale X ma **tor promieniowy**, a Y **spiralny**.
2. **Nie.** Karta Z określa geometrię, nie sposób podziału. Trzeba sprawdzić pełne metadane; brak pola w skrócie nie oznacza żadnej konkretnej wartości.
3. **Nie.** Oznaczenia opisują zbieranie danych w przestrzeni k. Zasięg anatomiczny wymaga innych informacji o obrazie.

Źródło: [DICOM PS3.3, C.8.13.4, MR Pulse Sequence Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.13.4.html#table_C.8-87).

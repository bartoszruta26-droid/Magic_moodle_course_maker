# 5.11. DICOM LABELMAP: zero nie zawsze oznacza tło

**Cel:** ustal, które piksele opisują segment, a które tło, na podstawie metadanych fikcyjnej maski.

## Przypomnienie

W masce `BINARY` wartości 0 i 1 mówią o braku lub obecności właściwości w masce danego segmentu. W `LABELMAP` całkowita wartość piksela odpowiada numerowi segmentu. Każda faktycznie użyta wartość musi mieć opis w `Segment Sequence`. Wartość wskazana przez `Pixel Padding Value` oznacza tło. Jeśli w LABELMAP jej nie podano, żaden numer nie ma automatycznie tej roli, również 0.

## Rozwiązany przykład

Wiersz maski LABELMAP ma wartości `[0, 7, 0]`, a sekwencja opisuje segmenty 0 i 7. Brak `Pixel Padding Value`. Wiersz ma dwa piksele segmentu 0 i jeden segmentu 7; nie ma podstaw, aby z automatu usunąć piksele z zerem jako tło.

## Zadanie (8 pkt)

Dwie fikcyjne maski LABELMAP mają identyczne dane `[0, 4, 0, 9]` oraz opisy segmentów 0, 4, 9 i 10. W masce A `Pixel Padding Value = 9`, a w B `Pixel Padding Value = 0`.

1. Dla A i B podaj liczbę pikseli tła oraz liczbę pikseli każdego obecnego segmentu innego niż tło (4 pkt).
2. Czy obecność opisu segmentu 10, który nie pojawia się w pikselach, sama jest błędem? Co gdy w pikselach pojawi się 8, lecz opisu 8 nadal nie będzie? (2 pkt).
3. Dlaczego nie można tu zastosować reguły „0 oznacza brak, wszystko inne obecność” z odczytu maski BINARY? (2 pkt).

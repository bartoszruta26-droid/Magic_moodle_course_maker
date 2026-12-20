# 5.5. Efektywny czas echa to nie odstęp między echami

**Cel:** rozpoznać punkty odniesienia dla `Effective Echo Time` i ocenić uproszczony fragment metadanych klatki Enhanced MR.

## Teoria

Makro MR Echo opisuje czas echa danej klatki. W tym makrze `MR Echo Sequence (0018,9114)` zawiera dokładnie jeden element. `Effective Echo Time (0018,9082)` wyraża w milisekundach odstęp od środka impulsu wzbudzającego do szczytu echa przypisanego do kₓ = 0. Nie jest odstępem między dwoma sąsiednimi echami. Pole jest wymagane, gdy pierwsza wartość `Frame Type` danej klatki to `ORIGINAL`; w pozostałych przypadkach może być obecne. Warunek dotyczy klatki, a nie ogólnej etykiety serii.

## Rozwiązany przykład

W fikcyjnym schemacie środek wzbudzenia jest w 10 ms, szczyty ech w 30 i 50 ms, a echo przypisane do kₓ = 0 jest w 50 ms. Efektywny czas echa to **50 − 10 = 40 ms**. Odstęp między szczytami wynosi **50 − 30 = 20 ms**. To różne wielkości mimo wspólnych jednostek.

## Zadanie samodzielne

1. Środek wzbudzenia jest w 6 ms. Trzy szczyty są w 26, 46 i 66 ms. Do kₓ = 0 przypisano drugi. Oblicz efektywny czas echa i odstęp między szczytami.
2. Ile elementów powinno znajdować się w `MR Echo Sequence` dla tej klatki, jeśli makro jest użyte? Czy trzy echa oznaczają trzy elementy tej sekwencji?
3. W klatce A ustawiono `Frame Type` zaczynające się od `ORIGINAL`, a w B od `DERIVED`. W obu brakuje `Effective Echo Time` mimo obecnego makra. Co można stwierdzić według tego pojedynczego warunku?

### Odpowiedź i uzasadnienie

1. **46 − 6 = 40 ms** i **46 − 26 = 66 − 46 = 20 ms**. W pierwszym odejmowaniu punktem początkowym jest wzbudzenie, nie wcześniejsze echo.
2. **Jeden element.** Ta sekwencja nie stanowi listy wszystkich ech scenariusza.
3. **A nie spełnia warunku; w B sam brak nie narusza tej reguły i nie oznacza zera.** Nie jest to pełna walidacja obiektu DICOM. Syntetyczne liczby nie służą do rozpoznania ani doboru protokołu.

[Źródło: DICOM PS3.3, tabela C.8-91](https://dicom.nema.org/medical/dicom/2026a/output/chtml/part03/sect_C.8.13.5.4.html).

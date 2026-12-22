# Moduł 34. Brak jednego odczytu nie tworzy pary z następnego wiersza

**Cel:** wybierzesz pełne pary odczytów, policzysz kowariancję ich średnich i opiszesz ograniczenie wyniku.

## Teoria

We wzorze GUM na kowariancję dwóch średnich sumujemy iloczyny odchyleń w parach równoczesnych odczytów. Przy założeniu niezależności powtórzeń i tych samych warunków pomiaru, dla n pełnych par dzielimy sumę przez `n(n−1)`. Średnie użyte we wzorze liczymy z tych samych pełnych par. Puste pole w jednej kolumnie nie tworzy pary z najbliższą niepustą pozycją w innej kolumnie. Wynik policzony po pominięciu braków opisuje dostępne pary; nie dowodzi, że wykluczone powtórzenia zachowywały się tak samo.

## Rozwiązany przykład

| Powtórzenie | A | B |
|---|---:|---:|
| 1 | 8 | 18 |
| 2 | 10 | brak |
| 3 | 12 | 24 |
| 4 | brak | 30 |

Pełne są powtórzenia 1 i 3: **n = 2**, średnie **10 i 21**. Iloczyny odchyleń to (−2)(−3) = 6 oraz 2×3 = 6. Kowariancja średnich pełnych par wynosi **(6 + 6)/(2×1) = 6 jednostek²**. Wartości 10 i 30 z różnych powtórzeń nie tworzą nowej pary. Dwa kompletne powtórzenia to mało danych; warto podać ten fakt przy wyniku.

## Ćwiczenie samodzielne

W fikcyjnym doświadczeniu pięć powtórzeń dało kolejno (9;15), (11;brak), (13;19), (brak;25), (17;23). Wypisz użyte powtórzenia, policz obie średnie i kowariancję średnich. Co zaznaczysz, jeśli przyrząd B zapisywał braki częściej podczas trudnych pomiarów?

## Odpowiedź i uzasadnienie

Pełne są powtórzenia **1, 3 i 5**. Średnie to **13 i 19**, a iloczyny odchyleń to **16, 0 i 16**. Kowariancja średnich wynosi **32/6 ≈ 5,33 jednostki²**. Trudne pomiary mogły wypadać z analizy częściej, dlatego wynik pełnych par nie musi opisywać całej serii. Należy udokumentować liczbę i przyczyny braków, jeśli są znane, zamiast uzupełniać je zerami lub łączyć wiersze z różnych powtórzeń.

**Źródło wzoru:** [JCGM 100:2008 (GUM), §5.2.3, równanie 17](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf#page=34). Przykłady nie pochodzą z badań klinicznych.

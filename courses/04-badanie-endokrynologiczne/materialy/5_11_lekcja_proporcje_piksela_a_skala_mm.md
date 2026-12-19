# 5.11 · Proporcja piksela nie jest skalą w milimetrach

**Cel:** rozpoznasz, z którego fikcyjnego wpisu da się wyznaczyć proporcję obrazu, a z którego także odległość fizyczną.

## Teoria

W DICOM **Pixel Aspect Ratio** podaje proporcję rozmiaru piksela: najpierw pion, potem poziom. To para dodatnich liczb całkowitych, bez jednostki. **Pixel Spacing** to natomiast odległości między środkami sąsiednich pikseli w milimetrach: najpierw między wierszami, potem między kolumnami. Z poprawnych odstępów można wyliczyć proporcję, ale sama proporcja nie wystarcza do wyznaczenia odstępów. [DICOM PS3.3: proporcja piksela](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.3.html#sect_C.7.6.3.1.7) · [DICOM PS3.3: Pixel Spacing](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_10.7.html).

## Przykład rozwiązany

W fikcyjnej tablicy odstępy wynoszą 0,8 mm pionowo i 0,4 mm poziomo, czyli ich proporcja to **2:1**. Dwa kroki między środkami w pionie dają 1,6 mm. Inna tablica może mieć tę samą proporcję 2:1 i odstępy 1,2 oraz 0,6 mm. Dwa pionowe kroki dałyby w niej 2,4 mm. Z samego 2:1 nie wybierzemy poprawnej skali.

## Samodzielna praktyka

Na trzech papierowych kartach widnieją wyłącznie poniższe fikcyjne metadane. W każdej liczymy od środka do środka: po trzy odstępy w pionie oraz w poziomie.

| Karta | Proporcja pion:poziom | Odstępy pion, poziom |
|---|---|---|
| A | 3:2 | nie podano |
| B | nie podano | 0,9 mm; 0,6 mm |
| C | nie podano | 0,6 mm; 0,4 mm |

1. Dla każdej karty podaj proporcję i, jeśli to możliwe, oba odcinki w mm.
2. Oceń zdanie: „Ponieważ proporcje się zgadzają, do A można przenieść skalę z B”.
3. Ile pionowych odstępów zawiera odcinek od środka wiersza 1 do środka wiersza 4?

## Odpowiedź i uzasadnienie

1. A: **3:2**, odcinki w mm nieznane. B: **3:2**, pion **2,7 mm**, poziom **1,8 mm**. C: **3:2**, pion **1,8 mm**, poziom **1,2 mm**.
2. **Nie.** B i C same pokazują, że ta sama proporcja nie ustala rzeczywistej skali. Do A potrzebna byłaby odrębna informacja o odstępie lub odpowiedniej kalibracji.
3. **Trzy**: 1→2, 2→3 i 3→4. Liczymy odstępy pomiędzy środkami, nie liczbę ponumerowanych wierszy.

Nie korzystamy z badań obrazowych ani danych osób. Lekcja uczy czytania metadanych i nie zatwierdza pomiarów klinicznych.

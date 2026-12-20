# 5.11. Punkt obrazu a punkt w przestrzeni DICOM

**Cel:** rozpoznaj, kiedy dwa punkty można porównać w milimetrach bez dodatkowego przekształcenia.

## Przypomnienie

W raporcie strukturalnym DICOM `SCOORD` określa położenie względem obrazu jako parę (kolumna, wiersz), także z dokładnością ułamka piksela. `SCOORD3D` podaje trójkę (x, y, z) w milimetrach, w układzie wskazanym przez `Referenced Frame of Reference UID`. Dwie trójki liczb z różnych układów nie wskazują z definicji tego samego miejsca. Do rzutowania punktu 3D na obraz trzeba znać geometrię właściwej klatki i jego relację do jej płaszczyzny.

## Rozwiązany przykład

W tym samym fikcyjnym układzie A punkty (0, 0, 8) i (3, 4, 8) dzieli 5 mm. Różnice osi to 3, 4 i 0 mm. Gdy drugi punkt jest w układzie B bez znanego odwzorowania do A, to samo działanie nie daje odległości między punktami.

## Zadanie (8 pkt)

| Rekord | Typ | Dane | Odniesienie |
| --- | --- | --- | --- |
| P | SCOORD3D | (−2, 1, 0) | układ A |
| Q | SCOORD3D | (1, 5, 12) | układ A |
| R | SCOORD3D | (1, 5, 12) | układ B |
| S | SCOORD | (1, 5) | klatka nr 2 |

Litery są skrótami fikcyjnych identyfikatorów; nie podano przekształcenia A ↔ B ani geometrii klatki.

1. Oblicz odległość P–Q i podaj jednostkę (3 pkt).
2. Czy Q i R muszą oznaczać to samo miejsce? Co trzeba sprawdzić przed porównaniem? (2 pkt).
3. Czy z podanych danych można uznać, że S jest rzutem punktu Q? Wyjaśnij różne znaczenie liczb i wskaż brakujące informacje (3 pkt).

Ćwiczenie dotyczy metadanych fikcyjnych, nie oceny obrazu klinicznego.

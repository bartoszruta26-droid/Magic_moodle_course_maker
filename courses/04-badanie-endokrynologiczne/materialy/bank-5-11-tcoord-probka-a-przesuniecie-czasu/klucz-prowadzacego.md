# 5.11. TCOORD: klucz i rubryka (8 pkt)

| Kryterium | Wymagana odpowiedź | Punkty |
|---|---|---:|
| A: typ i pole | `SEGMENT` i `Referenced Sample Positions` = [3, 11] w grupie G1. | 1 + 1 |
| A: przeliczenie | Próbka 3: (3 − 1) × 0,25 = 0,5 s; próbka 11: (11 − 1) × 0,25 = 2,5 s; długość 2 s. | 1 za oba przesunięcia, 1 za długość |
| B: zapis | `MULTIPOINT` i `Referenced Time Offsets` = [0,5 s; 2,5 s]. Są to dwa znaczniki, nie opis ciągłego przedziału. | 1 |
| B: ograniczenia | Pozycje próbek są dozwolone tylko dla kanałów jednej grupy multipleksowej. Czasu bezwzględnego nie da się ustalić na podstawie samych przesunięć. | 1 za oba uzasadnienia |
| C: granica zakresu | `BEGIN`, nie `POINT` ani `SEGMENT`. | 1 |
| C: niepewność | 2,5 s określa początek; bez końca nie znamy pełnej długości, a opis nie potwierdza, co zaszło poza zapisem. | 1 |

Najczęstszy błąd to liczenie od próbki 0. Tutaj przyjęto pozycję 1 jako początek danych oraz stały odstęp; w innych zapisach najpierw sprawdza się informacje o czasie odniesienia. Akceptuj równoważne notacje liczb i poprawne uzasadnienie. To ćwiczenie nie obejmuje pełnej walidacji wszystkich relacji raportu SR.

[Źródło: DICOM PS3.3, C.18.7 oraz tabela C.18.7-1](https://dicom.nema.org/Medical/Dicom/current/output/chtml/part03/sect_C.18.7.html).

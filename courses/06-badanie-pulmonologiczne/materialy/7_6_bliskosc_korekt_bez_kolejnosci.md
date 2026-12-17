# Moduł 7.6 — Bliskość korekt bez ustalonej kolejności

**Fikcyjna karta dokumentacji.** Wycinek obejmuje **[02:11, 02:14)**. S3 ma surową godzinę 02:11, a S4 02:14. Poprawki x i y do obu odczytów mogą wynosić −1, 0 lub +1 minutę. Dziennik potwierdza tylko **|y − x| ≤ 1**; nie potwierdza, która poprawka była większa.

## Zadanie

Porównaj licznik znaczników przy trzech warunkach: x = y, 0 ≤ y − x ≤ 1 oraz |y − x| ≤ 1. Pokaż przypadek, w którym usunięcie informacji o kierunku przywraca możliwość policzenia obu znaczników.

## Klucz

| Warunek | Liczba dopuszczalnych par | Możliwy licznik |
|---|---:|---|
| x = y | 3 | Tylko 1. |
| 0 ≤ y − x ≤ 1 | 5 | 0 lub 1. |
| Bliskość bez kolejności: \|y − x\| ≤ 1 | 7 | 0, 1 lub 2. |

W ostatnim wierszu para **(0, −1)** daje S3 = 02:11 oraz S4 = 02:13, więc oba są w wycinku. Ta para narusza y ≥ x, mimo że poprawki różnią się tylko o minutę. Para **(−1, 0)** daje licznik 0, bo S3 wypada przed początkiem, a S4 na wyłączonej granicy. Pozostałe pięć par dopuszczonych przez samą bliskość daje licznik 1.

**Ocena odpowiedzi:** wskaż parę dającą 0 i parę dającą 2. Nie zastępuj nieznanej kolejności założeniem równości. To ćwiczenie nie dotyczy obliczania wskaźnika klinicznego.

Zobacz też: [Bliskie korekty zegarów bez założenia identyczności](7_6_bliskie_lecz_nieidentyczne_korekty.md).

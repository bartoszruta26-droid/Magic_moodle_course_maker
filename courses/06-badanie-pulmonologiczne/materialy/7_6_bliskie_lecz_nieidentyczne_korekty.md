# Moduł 7.6 — Bliskie korekty zegarów bez założenia identyczności

**Fikcyjna karta dokumentacji.** Liczymy wyłącznie znaczniki szkoleniowe. Wycinek to **[02:11, 02:14)**. S3 ma surowy czas 02:11, a S4 02:14. Korekty x i y do tych czasów mogą przyjąć −1, 0 albo +1 minutę. Dziennik techniczny potwierdza tylko **0 ≤ y − x ≤ 1**: poprawka S4 nie jest mniejsza od poprawki S3 i różni się najwyżej o minutę.

## Zadanie

Wypisz wszystkie dopuszczalne pary (x,y). Sprawdź, czy licznik zawsze wynosi 1 i czy może wynieść 2.

## Klucz

| (x,y) | S3 po korekcie | S4 po korekcie | Licznik |
|---|---|---|---:|
| (−1,−1) | 02:10 | 02:13 | 1 |
| (−1,0) | 02:10 | 02:14 | 0 |
| (0,0) | 02:11 | 02:14 | 1 |
| (0,+1) | 02:11 | 02:15 | 1 |
| (+1,+1) | 02:12 | 02:15 | 1 |

Możliwe są **0 albo 1**. Aby policzyć oba znaczniki, trzeba mieć x co najmniej 0 oraz y = −1, co łamie warunek y ≥ x. Przy dwóch jednakowych korektach zawsze policzylibyśmy 1, ale ten silniejszy warunek nie został potwierdzony.

**Ocena odpowiedzi:** różnica korekt ma także kierunek, nie tylko wielkość. Nie zamieniaj warunku „najwyżej minuta” na „tyle samo” ani nie wliczaj górnej granicy wycinka.

Zobacz też: [Dwa znaczniki z jednym przesunięciem zegara](7_6_dwa_znaczniki_ze_wspolnym_przesunieciem.md).

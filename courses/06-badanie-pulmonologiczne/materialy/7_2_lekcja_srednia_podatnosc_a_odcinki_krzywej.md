# 7.2. Taka sama średnia podatność nie oznacza takiego samego przebiegu

**Cel:** obliczyć `ΔV/ΔP` dla osobnych odcinków fikcyjnej krzywej ciśnienie–objętość i odróżnić je od wyniku dla całego zakresu.

## Teoria

Na wykresie z ciśnieniem na osi poziomej i objętością na pionowej iloraz `ΔV/ΔP` to nachylenie prostej łączącej dwa wybrane punkty. Jeśli wykres jest zakrzywiony, wynik z jednego odcinka nie opisuje automatycznie pozostałych odcinków. Wynik dla kilku sąsiadujących odcinków liczymy z sumarycznej zmiany objętości i ciśnienia. To równoważne średniej nachyleń ważonej rozpiętością ciśnienia, nie zwykłej średniej, jeśli odcinki są różnej szerokości.

## Rozwiązany przykład

| Ciśnienie w jednostkach modelu | 0 | 2 | 4 |
|---|---:|---:|---:|
| Objętość modelu A | 0 | 1,2 | 1,6 |
| Objętość modelu B | 0 | 0,8 | 1,6 |

W odcinkach 0–2 i 2–4 model A ma nachylenia **0,6** i **0,2**, a B **0,4** i **0,4**. Od 0 do 4 oba dają **0,4**, bo punkty końcowe są takie same. Pomiar ograniczony do tych punktów nie ujawni różnicy między modelami.

## Zadanie

W fikcyjnym modelu C przy ciśnieniach 0, 1 i 4 objętości wynoszą kolejno 0, 0,8 i 1,4.

1. Oblicz nachylenia na odcinkach 0–1 i 1–4.
2. Oblicz nachylenie dla zakresu 0–4. Porównaj je ze zwykłą średnią dwóch wyników z punktu 1.
3. Czy z wyniku 0–4 można odtworzyć wartość objętości przy ciśnieniu 1 bez dodatkowego założenia?

## Odpowiedź i uzasadnienie

1. **0,8** na pierwszym odcinku i **0,2** na drugim, bo `(1,4 − 0,8)/(4 − 1) = 0,6/3`.
2. **0,35** dla całego zakresu: `1,4/4`. Zwykła średnia daje 0,5, ale niesłusznie traktuje przedziały ciśnienia o szerokości 1 i 3 tak samo. Średnia ważona daje `(1 × 0,8 + 3 × 0,2)/4 = 0,35`.
3. **Nie.** Dwa punkty wyznaczają nachylenie między nimi, nie cały kształt krzywej. Objętość w środku wymaga odrębnego odczytu albo jawnego modelu.

Rachunek nie służy do interpretacji indywidualnego badania. Porównanie dotyczy tej samej gałęzi krzywej w modelu; przy rzeczywistych pomiarach znaczenie mogą mieć także przebieg i warunki pomiaru. Źródło definicji ilorazu i zależności od zakresu: [Physiological basis and interpretation of indices of pulmonary mechanics](https://pmc.ncbi.nlm.nih.gov/articles/PMC1568215/).

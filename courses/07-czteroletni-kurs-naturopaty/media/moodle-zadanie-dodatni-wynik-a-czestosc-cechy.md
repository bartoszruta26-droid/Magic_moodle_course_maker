# Moduł 104. Co znaczy wynik dodatni, gdy cecha jest rzadsza?

[Program kursu: moduł 104](../course.md) · zadanie oceniane · 8 punktów

**Cel:** obliczysz udział prawidłowych wskazań wśród wszystkich dodatnich wyników i wyjaśnisz, dlaczego zależy on od częstości cechy w badanej grupie.

## Teoria

Czułość to część obiektów **z cechą**, które uzyskały wynik dodatni. Swoistość to część obiektów **bez cechy**, które uzyskały wynik ujemny. Dodatnia wartość predykcyjna zaczyna od innego mianownika: spośród **wszystkich wyników dodatnich** pyta, ile rzeczywiście dotyczy obiektów z cechą. Nawet przy tej samej czułości i swoistości ten ostatni udział może się zmienić, kiedy cecha staje się rzadsza.

## Rozwiązany przykład

Wśród 200 fikcyjnych kart 40 ma znak ukryty pod klapką. Czytnik wskazuje dodatnio 30 kart ze znakiem i 16 ze 160 kart bez znaku. Czułość wynosi 30/40 = 75%, swoistość 144/160 = 90%, a wśród wszystkich 46 wskazań dodatnich prawidłowych jest 30, czyli **30/46 ≈ 65,2%**. To trzy liczby, bo każda odpowiada na inne pytanie.

## Zadanie

W dwóch zestawach po 1 000 kart czytnik ma czułość 80% i swoistość 90%. W zestawie A znak ma 100 kart, a w zestawie B ma go 20 kart. Załóż, że podane odsetki stosują się dokładnie do obu zestawów.

1. Dla A policz dodatnie wskazania prawidłowe i fałszywe oraz dodatnią wartość predykcyjną.
2. Powtórz obliczenia dla B.
3. Wyjaśnij różnicę między wynikami. Czy dane dowodzą, że czytnik w B ma mniejszą czułość?
4. Prowadzący mówi: „W grupie B dodatni wynik sam potwierdza znak, bo czułość wynosi 80%”. Popraw tę wypowiedź, podając właściwy mianownik i ograniczenie wniosku.

## Klucz i kryteria (8 pkt)

| Pozycja | Odpowiedź i rozumowanie | Punkty |
|---|---|---:|
| A: liczebności | 80 prawdziwie dodatnich (0,8 × 100) i 90 fałszywie dodatnich (0,1 × 900). | 2 |
| A i B: odsetki | A: 80/170 ≈ 47,1%. B: 16/114 ≈ 14,0%. Po 1 pkt za każdy odsetek z właściwym mianownikiem. | 2 |
| B: liczebności | 16 prawdziwie dodatnich (0,8 × 20) i 98 fałszywie dodatnich (0,1 × 980). | 2 |
| Porównanie | Czułość pozostaje 80%; w B jest mniej prawdziwie dodatnich, a fałszywie dodatnie stanowią większą część wszystkich dodatnich. | 1 |
| Korekta interpretacji | Mianownik to 114 dodatnich wskazań, nie 20 kart ze znakiem. Znak ma 16 z 114; sam dodatni wynik nie potwierdza go na konkretnej karcie. | 1 |

Ćwiczenie na papierowych kartach uczy interpretacji mianowników, nie stosowania testów u ludzi. Źródło definicji: [FDA, Statistical Guidance on Reporting Results from Studies Evaluating Diagnostic Tests](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda).

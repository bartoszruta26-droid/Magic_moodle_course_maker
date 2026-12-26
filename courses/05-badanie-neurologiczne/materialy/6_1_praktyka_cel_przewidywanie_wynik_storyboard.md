# NIEOPERACYJNA SPECYFIKACJA H5P — 6.1

Nie jest plikiem .h5p, działającym quizem ani importem. Drzewo kursu neurologicznego nie zawierało zweryfikowanego zgodnego lokalnego pakietu rich H5P. Nie kopiujemy bibliotek z innych kursów. Poniższe ekrany opisują docelową interakcję; oryginalny SVG i GIF są gotowymi osobnymi zasobami. Wszystkie wartości to liczebności znaków na papierowych kartach.

## Kompozycja i cztery etapy

[Infografika SVG](6_1_praktyka_cel_przewidywanie_wynik.svg) oraz [GIF](6_1_praktyka_cel_przewidywanie_wynik_etapy.gif) pokazują cztery kolejne karty bez dźwięku: Cel 8; przewidywanie 6; wynik 6; dwa porównania 2 i 0. GIF odtwarza się jeden raz przez sześć sekund, cztery fazy po 1,5 s. Nie wymaga oglądania animacji; infografika stanowi odpowiednik statyczny.

| Ekran | Działanie | Poprawna ścieżka | Błędna ścieżka i feedback |
|---|---|---|---|
| 1 Cel | Odkryj kartę C=8 | Nazwij ją zamierzeniem | „Nie jest to wynik – nie otwarto jeszcze koperty” |
| 2 Przewidywanie | Odkryj P=6 | Wskaż oczekiwanie zapisane przed W | „Oczekiwanie to nie cel, nawet jeśli czasem mają tę samą wartość” |
| 3 Wynik | Otwórz W=6 i przypisz do właściwej karty | Porównaj z obydwoma odniesieniami | „W nie przenosimy do innej koperty ani wersji” |
| 4 Dwa porównania | Wybierz 2 i 0 | C−W=2, P−W=0 | „Zamieniłeś odniesienia; odejmij W od C i od P osobno” |
| 5 Transfer | Użyj karty B: C=8, P=6, W=8 | 0 i −2, zgodność celu przy nietrafionym P | „Nie każda zgodność W z C oznacza trafne przewidywanie” |
| 6 Zakończenie | Wybierz wariant bez W | ? i ?, czekamy na komunikat | „Nieznany W nie jest zerem” |

Ekrany 1–4 dostępne jako cztery przyciski odsłaniania oraz przyciski Wstecz/Dalej w zamierzonym projekcie. Ekrany 5–6 z opcjami wyboru i informacją zwrotną w tekście, bez ograniczenia czasu i bez zapisywania oceny. Po błędnym wyborze dać możliwość powrotu do wcześniejszej fazy. Alternatywa klawiaturowa: sekwencja linków/tekstów w tej samej kolejności; żadna informacja nie zależy wyłącznie od koloru. Alt SVG/GIF: „Karta cel 8, przewidywanie 6, wynik 6, różnice 2 i 0”. Kompozycja 2×2, ciemny granat, kontrastowe karty, cyfry i etykiety, brak migotania. W wersji telefonicznej karty jedna pod drugą.

## Warunki przyszłego wdrożenia

Sprawdzić dostępność bibliotek w właściwym kursie, zgodność manifestu i zależności, strukturę treści, ścieżki, obsługę GIF oraz autentyczny render z klawiaturą i czytnikiem. Nie twierdzimy, że ekran 5–6 działa dziś jako H5P. Realny materiał: autorski SVG/GIF i sześć opisanych ekranów. Alternatywa w pełni dostępna już teraz: [instrukcja](6_1_praktyka_cel_przewidywanie_wynik.md), [klucz](6_1_praktyka_cel_przewidywanie_wynik_klucz.md), [samosprawdzenie](6_1_praktyka_cel_przewidywanie_wynik_samosprawdzenie.md). Model nie jest kliniczny.

Źródła idei, nie materiałów graficznych: [OpenStax](https://openstax.org/books/introduction-to-behavioral-neuroscience/pages/10-3-our-brain-gets-involved-responsibilities-of-upper-motor-systems) i [Prediction precedes control](https://pubmed.ncbi.nlm.nih.gov/12546789/). Grafiki własne.

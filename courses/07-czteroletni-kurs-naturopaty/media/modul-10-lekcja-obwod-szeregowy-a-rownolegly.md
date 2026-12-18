# Moduł 10. Obwód szeregowy a równoległy: co jest wspólne?

**Cel:** Na schemacie dwóch oporników rozpoznasz sposób połączenia i wskażesz, czy oba mają to samo napięcie, czy płynie przez nie ten sam prąd.

## Teoria

Opór mówi, ile napięcia trzeba przyłożyć do opornika, żeby płynął przez niego dany prąd. Prawo Ohma dla idealnego opornika to U = I × R, a więc I = U / R. Napięcie liczymy w woltach (V), prąd w amperach (A), opór w omach (Ω).

- **Szeregowo:** jest jedna droga. Przez oba oporniki płynie ten sam prąd, a spadki napięcia sumują się do napięcia źródła. Opory się dodają.
- **Równolegle:** każda gałąź łączy tę samą parę węzłów. Na obu opornikach jest to samo napięcie, a prąd źródła jest sumą prądów gałęzi. Większy opór gałęzi oznacza mniejszy prąd przy tym samym napięciu.

W tej lekcji używasz tylko narysowanego, idealnego obwodu. Tkanki i elektrody nie zachowują się jak układ dwóch stałych oporników. Wynik nie służy do ustawiania urządzeń ani przepuszczania prądu przez ciało.

## Rozwiązany przykład

W papierowym modelu źródło ma 6 V, a oporniki 2 Ω i 4 Ω.

1. **Szeregowo:** opór sumaryczny wynosi 6 Ω. Przez każdy opornik płynie 1 A. Spadki napięcia to 2 V i 4 V, razem 6 V.
2. **Równolegle:** każde odgałęzienie ma 6 V. Prąd w gałęzi 2 Ω to 3 A, a w gałęzi 4 Ω to 1,5 A. Źródło dostarcza łącznie 4,5 A.

Są to fikcyjne liczby dobrane do rachunku, nie parametry do budowy obwodu.

## Ćwiczenie samodzielne

Na kartce narysuj model A, gdzie oporniki 3 Ω i 6 Ω leżą na jednej drodze, oraz model B, gdzie każdy jest na osobnej gałęzi między tymi samymi punktami. W obu przypadkach fikcyjne źródło ma 9 V.

1. Podaj prąd przez każdy opornik i spadek napięcia na każdym z nich w modelu A.
2. Podaj prąd w każdej gałęzi i całkowity prąd źródła w modelu B.
3. Wyjaśnij, dlaczego na podstawie samych wartości oporników nie da się ustalić prądu źródła.

## Klucz z uzasadnieniem

1. **A:** 3 Ω + 6 Ω = 9 Ω, więc 9 V / 9 Ω = **1 A** przez każdy opornik. Spadki to **3 V** i **6 V**; ich suma zgadza się z napięciem źródła.
2. **B:** każda gałąź ma 9 V. Prądy: 9 V / 3 Ω = **3 A**, a 9 V / 6 Ω = **1,5 A**. Źródło dostarcza **4,5 A**.
3. Te same elementy mogą być połączone inaczej. Nawet przy tym samym napięciu źródła zmiana połączenia zmienia opór całego obwodu, a z nim prąd.

**Powrót:** [Spis treści kursu, moduł 10](../course.md#rok-i--semestr-i).

**Źródło teorii:** [OpenStax, University Physics Volume 2, rozdz. 10.2: Resistors in Series and Parallel](https://openstax.org/books/university-physics-volume-2/pages/10-2-resistors-in-series-and-parallel).

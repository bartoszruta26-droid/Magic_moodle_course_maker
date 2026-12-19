# 1.4. Dwa sygnały: takie same średnie, inne nakładanie się w czasie

**Cel:** z dwóch wierszy danych ustalić, ile razy dwa sygnały były obecne równocześnie, i wskazać, dlaczego same średnie tego nie mówią. To prosty model papierowy, a nie twierdzenie o tym, że konkretne hormony działają jak włączniki.

## Teoria

Komórka docelowa odpowiada na sygnał m.in. dzięki właściwym receptorom. W zadaniu będzie odgrywać rolę papierowego układu z dwoma wejściami. Przyjmujemy jego **umowną regułę**: kreskę odpowiedzi stawiamy tylko w chwili, w której oba sygnały mają wartość 1. Wartość 0 oznacza brak sygnału w danej chwili, a „?” brak odczytu. Średnia każdego wiersza osobno nie informuje, czy jedynki stoją w tej samej kolumnie.

## Rozwiązany przykład

| Model | Sygnał X w chwilach 1–4 | Sygnał Y w chwilach 1–4 | Chwile równoczesnej obecności |
|---|---|---|---|
| A | 1, 0, 1, 0 | 1, 0, 1, 0 | 1 i 3 |
| B | 1, 0, 1, 0 | 0, 1, 0, 1 | żadna |

Średnia każdego z dwóch sygnałów w obu modelach to 2/4 = 0,5. Model A daje jednak dwie kreski odpowiedzi, a B ani jednej. Zmieniło się położenie sygnału Y w czasie, nie jego średnia.

## Ćwiczenie samodzielne

- X: **1, 1, 0, 0, 1, 0**.
- Y w karcie C: **0, 1, 0, 1, 1, 0**.
- Y w karcie D: **0, 0, 1, 1, 0, 1**.
- Y w karcie E: **?, 1, ?, 0, 0, 0**.

1. Porównaj średnie X, Y w C i Y w D. Wypisz chwile odpowiedzi dla C i D.
2. W E podaj minimalną i maksymalną liczbę kresek. Który brakujący wpis ma znaczenie dla tej reguły? Dlaczego drugiego nie trzeba znać?
3. Czy z opisu „oba sygnały miały średnią 0,5” można twierdzić, że przez połowę okresu były aktywne razem?

## Odpowiedź i uzasadnienie

1. Każdy z kompletnych wierszy zawiera trzy jedynki w sześciu chwilach: średnie wynoszą 0,5. W C obie jedynki stoją w kolumnach 2 i 5, w D w żadnej.
2. W E odpowiedź na pewno występuje w chwili 2, a może wystąpić także w chwili 1. Zakres to **1–2**. W chwili 3 X wynosi 0, więc brak odczytu Y nie zmienia decyzji modelu w tej kolumnie.
3. Nie. Karty C i D są kontrprzykładem: średnie takie same, liczba chwil wspólnej obecności różna. Wniosek dotyczy reguły tego ćwiczenia, nie rozpoznania ani przewidywania odpowiedzi organizmu.

**Źródło kontekstu receptorów:** [OpenStax, *Anatomy and Physiology*, 17.2 „Hormones”](https://openstax.org/books/anatomy-and-physiology/pages/17-2-hormones). Dwustanowa reguła jest wyłącznie ilustracją dydaktyczną.

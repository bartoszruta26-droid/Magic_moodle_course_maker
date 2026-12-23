# 5.5. Liczba części podziału a liczba klatek

**Cel:** W fikcyjnym eksporcie wieloklatkowym rozpoznasz, z którego pola wynika liczba brakujących części, a z którego liczba brakujących klatek.

## Teoria

W DICOM `In-concatenation Total Number` (0020,9163) opisuje liczbę instancji należących do jednego podziału. `Total Number of Frames in Concatenation` (0020,9168) opisuje liczbę klatek łącznie. Oba pola są opcjonalne w bazowym module. Trzecie pole, `Number of Frames`, dotyczy danej instancji. Instancje mogą zawierać różne liczby klatek, więc nie przeliczaj części na klatki przez wykorzystanie rozmiaru pierwszej. Zanim odejmiesz odebrane klatki od zadeklarowanej sumy, sprawdź liczbę różnych pozycji w ramach tego samego podziału i brak sprzeczności w metadanych.

## Przykład rozwiązany

Fikcyjny podział zawiera trzy części i siedem klatek. Odebrano dwie odrębne części obejmujące zakresy 1–2 oraz 3–5. W tej spójnej makiecie brakuje **jednej części i dwóch klatek**. Gdyby nie podano całkowitej liczby klatek, nadal można byłoby wskazać brak części, nie jej rozmiar.

## Ćwiczenie samodzielne

Dla dwóch niezależnych fikcyjnych podziałów odebrano po dwa różne elementy: numery części 1 i 2, z zakresami 1–3 oraz 4–5. W podziale A zapisano 9 klatek łącznie, lecz nie podano liczby części. W B podano 4 części, lecz bez sumy klatek. Co wiadomo o brakujących elementach w A oraz B? Co zrobić, jeśli później w A zamiast zakresu 4–5 stwierdzisz nakładający się zakres 3–4?

## Odpowiedź i uzasadnienie

- **A:** Według zgodnej deklaracji brakuje **4 klatek** (9−5). Bez sumy części nie wiadomo, w ilu instancjach je zapisano.
- **B:** Brakuje **2 części** (4−2), lecz liczba ich klatek pozostaje nieznana.
- **Nakładanie:** Zakresy 1–3 i 3–4 obejmują tylko cztery różne pozycje i powtarzają trzecią. Nie traktuj ich jak pięciu poprawnie odebranych klatek ani nie potwierdzaj kompletności. Zgłoś sprzeczność i sprawdź zgodność identyfikatora grupy oraz przesunięć w źródle.

Źródło: [DICOM PS3.3, tabela C.7.6.16-1](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.html). Ćwiczenie dotyczy wyłącznie fikcyjnych metadanych, nie oceny obrazu.

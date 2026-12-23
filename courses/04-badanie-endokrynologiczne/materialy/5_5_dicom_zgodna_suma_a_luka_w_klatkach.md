# 5.5. Zgodna suma klatek może ukryć nakładanie i lukę

**Cel:** Na podstawie przesunięć i liczby klatek rozpoznasz, czy pozycje w fikcyjnym podziale pokrywają oczekiwany przedział dokładnie raz.

## Teoria

W podziale wieloklatkowym DICOM `Concatenation Frame Offset Number` liczy przesunięcie od zera. Jeśli przesunięcie części wynosi o, a część zawiera n klatek, jej logiczne pozycje numerowane od 1 biegną od o+1 do o+n włącznie. Porównuj tak tylko części tego samego podziału. Sama suma n liczy wszystkie pozycje zadeklarowane przez części, również powtórzone. Sprawdź każdy numer logiczny: jedne pozycje mogą występować dwukrotnie, inne wcale.

## Rozwiązany przykład

Szkolny nagłówek deklaruje 8 klatek. Trzy części mają pary (przesunięcie, liczba klatek): (0, 3), (2, 3), (6, 2). Zakresy to 1–3, 3–5 i 7–8. Suma liczb wynosi 8, lecz pozycja 3 występuje dwa razy, a 6 nie występuje wcale. To sprzeczny zestaw metadanych, nie potwierdzenie kompletności. Z samej nakładki nie wynika, że zawartość obu pozycji 3 jest identyczna.

## Ćwiczenie samodzielne

W dwóch niezależnych fikcyjnych podziałach podano po 12 klatek i trzy części. W każdej tabeli analizujesz części jednego podziału.

| Zestaw | Część 1 (o, n) | Część 2 (o, n) | Część 3 (o, n) |
| --- | --- | --- | --- |
| A | (0, 4) | (3, 4) | (8, 4) |
| B | (0, 4) | (4, 4) | (8, 4) |

Dla obu wpisz zakresy i liczbę różnych pozycji. Wskaż lukę lub nakładanie, jeśli występuje. Napisz zwięzłe zdanie do raportu, które nie myli spójności nagłówków z oceną obrazów.

## Odpowiedź i uzasadnienie

- **A:** 1–4, 4–7, 9–12. Pozycja 4 powtarza się, brakuje pozycji 8; jest 11 różnych pozycji mimo sumy 12. „Liczba zadeklarowanych klatek jest zgodna z sumą, ale zakresy nie dają jednokrotnego pokrycia. Sprawdzić przesunięcia w źródle”.
- **B:** 1–4, 5–8, 9–12. Jest 12 różnych pozycji, każda dokładnie raz. „Zakresy metadanych pokrywają pozycje 1–12; nie oceniano danych obrazu”. Nie wyrównuj A przez arbitrarną zamianę klatek ani nie przenoś do niego klatki z B.

Źródło: [DICOM PS3.3, C.7.6.16, numeracja i przesunięcie części](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.html). Ćwiczenie dotyczy wyłącznie fikcyjnych metadanych.

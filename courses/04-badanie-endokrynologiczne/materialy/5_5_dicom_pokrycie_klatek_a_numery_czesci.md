# 5.5. Ciągłe pozycje klatek nie wystarczą, gdy numery części są sprzeczne

**Cel:** sprawdzić w fikcyjnej konkatenacji DICOM zarówno pokrycie pozycji klatek, jak i zgodność numerów części.

## Teoria

`Concatenation Frame Offset Number` służy do obliczenia pozycji logicznych klatek. `In-concatenation Number` opisuje numer instancji w grupie: pierwsza instancja według przesunięcia ma numer 1, kolejne mają rosnąć o 1. Numer części to nie liczba klatek ani pozycja w dzienniku odbioru. Można otrzymać wszystkie oczekiwane pozycje klatek i nadal stwierdzić sprzeczność numerów części.

## Rozwiązany przykład

W fikcyjnej grupie G część A obejmuje trzy klatki z przesunięciem 0, a B dwie klatki z przesunięciem 3. Są pozycje 1–3 i 4–5. Jeśli obie części mają deklarowany numer 1, rozkład klatek pozostaje ciągły, ale druga część powinna mieć numer 2. W zapisie kontroli podaj osobno „pokrycie pozycji 1–5” i „niezgodność numerów części”. Nie nadpisuj deklaracji w źródle na podstawie samego arkusza ćwiczenia.

## Ćwiczenie samodzielne

Niezależny wykaz określa trzy części i siedem klatek tej samej fikcyjnej grupy. Otrzymano:

| Instancja | Przesunięcie | Liczba klatek | Deklarowany numer części |
|---|---:|---:|---:|
| C | 5 | 2 | 2 |
| A | 0 | 2 | 1 |
| B | 2 | 3 | 3 |

Wyznacz pozycje logiczne klatek dla A, B i C. Ustal oczekiwane numery części i zaznacz rozbieżności. Czy komplet pozycji potwierdza pełną zgodność metadanych? Co dałoby tylko przestawienie kolejności wierszy w arkuszu?

## Odpowiedź i uzasadnienie

A obejmuje pozycje 1–2, B 3–5, C 6–7. Pokrycie oczekiwanych pozycji jest pełne, bez nakładania. Według przesunięć części powinny mieć numery A=1, B=2, C=3. W deklaracjach B i C mają zamienione numery. Przestawienie wierszy poprawia czytelność wykazu, ale nie zmienia zapisanych liczb ani nie potwierdza poprawności całej konkatenacji. Nie wynika z tego również czas akwizycji ani interpretacja kliniczna.

Źródło: [DICOM PS3.3, tabela C.7.6.16-1](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.html). Bez obrazów medycznych i bez danych pacjentów.

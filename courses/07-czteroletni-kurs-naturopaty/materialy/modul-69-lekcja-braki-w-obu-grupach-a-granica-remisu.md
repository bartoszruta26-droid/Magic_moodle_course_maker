# Moduł 69. Braki w obu grupach: zamiast jednego progu jest granica scenariuszy

**Cel:** wyznaczysz kombinacje brakujących wyników, przy których porównanie dwóch fikcyjnych grup daje remis. Nie oceniamy działania prawdziwej interwencji.

## Teoria

W przykładowym porównaniu materiałów edukacyjnych wynik to ukończenie ćwiczenia: tak albo nie. Brak zapisu nie jest odpowiedzią „nie”. Gdy wyników brakuje w obu grupach, w analizie wrażliwości zmieniamy **dwa** założenia: x to liczba ukończeń wśród brakujących w A, y to liczba ukończeń wśród brakujących w B. Każda liczba jest całkowita i nie może przekraczać liczby brakujących wyników w swojej grupie.

W każdym scenariuszu do potwierdzonych ukończeń dodajemy założoną liczbę i dzielimy przez pełną liczebność odpowiedniej grupy. Porównujemy odsetki, nie same liczniki. Granica remisu pokazuje, gdzie różnica wynosi zero; nie podaje prawdopodobieństwa scenariusza ani przedziału ufności.

## Rozwiązany przykład

W A i B jest po 12 osób. W A mamy 7 potwierdzonych ukończeń w 9 dostępnych wynikach, w B 6 ukończeń w 10 wynikach. Brakuje więc 3 i 2 wyników. Remis oznacza (7 + x)/12 = (6 + y)/12, czyli y = x + 1. Dopuszczalne pary remisowe to (0,1) i (1,2). Przy (0,2) wyższy odsetek ma B: 8/12 zamiast 7/12. Przy (2,1) wyższy odsetek ma A: 9/12 zamiast 7/12.

## Zadanie

W A jest 20 osób: 17 wyników dostępnych, w tym 10 ukończeń. W B jest 10 osób: 7 wyników dostępnych, w tym 4 ukończenia. Przyjmij x i y jak powyżej.

1. Wyznacz wszystkie dopuszczalne pary (x,y) dające remis.
2. Dla y = 2 oblicz różnicę w punktach procentowych A minus B, gdy x = 1, oraz gdy x = 3.
3. Wyjaśnij, dlaczego większa liczba ukończeń w A nie musi oznaczać wyższego odsetka.

## Odpowiedź i uzasadnienie

1. (10 + x)/20 = (4 + y)/10, stąd x = 2y − 2. Przy 0 ≤ x,y ≤ 3 daje to pary **(0,1)** i **(2,2)**.
2. Przy x = 1 odsetki to 55% i 60%, czyli **−5 p.p.** Przy x = 3 jest 65% i 60%, czyli **+5 p.p.** Sprawdzenie tylko jednego założenia o brakach mogłoby dać przeciwny wniosek.
3. Grupy mają różne mianowniki. Przy (1,2) 11 ukończeń jest większą liczbą niż 6, lecz 11/20 jest mniejsze niż 6/10. Wszystkie brakujące wyniki w zadaniu są hipotetyczne.

Źródło metodologiczne: [ICH E9(R1), sekcja B.2 o analizie wrażliwości](https://www.fda.gov/media/148473/download#page=20).

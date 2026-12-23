# 5.6. Zadanie: dwa eksporty, a nie dwie niezależne kolekcje

**Cel:** oblicz liczbę różnych zadeklarowanych instancji i wskaż granice weryfikacji kompletności.

## Teoria i rozwiązany przykład
SOP Instance UID rozróżnia instancje DICOM. Eksport I z UID A,B oraz eksport II z UID B,C mają łącznie cztery wpisy, ale tylko trzy różne identyfikatory (A,B,C). Uznanie B za jedną deklarowaną instancję nie dowodzi zgodności bajtów lub pełnego zbioru źródłowego.

## Zadanie (8 pkt)
Dwie fikcyjne listy eksportów obrazów TK (wyłącznie umowne identyfikatory):
- I: P,Q,R,S.
- II: Q,S,T,U.
- Oczekiwany, zweryfikowany wykaz sześciu UID: P,Q,R,S,T,V.

1. Podaj liczbę wpisów obu eksportów razem, liczbę różnych UID i liczbę UID wspólnych.
2. Wypisz unikatowe UID zgodne z wykazem, brakujące i nadmiarowe względem niego. Oblicz pokrycie oczekiwanego wykazu.
3. Dostarczono osobny, sprawdzony plik o UID V. Co teraz zmienia się w pokryciu i co nadal pozostaje niezgodne?
4. Napisz wniosek w dwóch zdaniach, odróżniając kompletność wykazu od jakości obrazów.

Żadne UID nie jest prawdziwym identyfikatorem.

# 1.6. Lekcja: ten sam bilans przepływu, różne największe odchylenie

**Cel:** wyznaczyć największy i najmniejszy chwilowy stan objętości z kolejnych odcinków przepływu, nie myląc go z wynikiem końcowym.

## Teoria

Dodatni przepływ w papierowym modelu dodaje objętość do zbiornika, a ujemny ją odejmuje. Dla odcinka o stałym przepływie zmiana wynosi **przepływ × czas**. Po każdym odcinku dodaj tę zmianę do poprzedniego stanu. Wynik końcowy jest sumą wszystkich zmian i nie zależy od ich kolejności. Największy lub najmniejszy stan po drodze może się jednak zmienić. Przy stałym przepływie na każdym odcinku szukamy skrajnych stanów w chwilach granicznych, łącznie z początkiem.

## Przykład rozwiązany

Obie karty zaczynają z objętością 6 L. Zmiany przypadają na cztery kolejne odcinki po 1 s. W A wynoszą +2, +2, −2, −2 L, więc stany to **6 → 8 → 10 → 8 → 6 L**. W B zmiany to +2, −2, +2, −2 L, więc stany to **6 → 8 → 6 → 8 → 6 L**. Obie karty kończą na 6 L i w obu suma zmian bez znaku to 8 L. Mimo to maksimum A wynosi 10 L, a maksimum B tylko 8 L.

## Zadanie do samodzielnego wykonania

Dwie nowe karty zaczynają z 5 L. Każdy odcinek trwa 1 s. Przepływy w L/s są następujące:
- C: −2, −1, +2, +1;
- D: −2, +2, −1, +1.

Wypisz stany objętości, znajdź minimum każdej karty i oblicz bilans końcowy. Czy znając tylko bilans i całkowitą objętość przemieszczoną w obu kierunkach, da się wskazać minimum?

## Odpowiedź i uzasadnienie

- C: **5 → 3 → 2 → 4 → 5 L**, minimum **2 L**.
- D: **5 → 3 → 5 → 4 → 5 L**, minimum **3 L**.
- Bilans w obu wynosi **0 L**, a suma wartości bezwzględnych zmian **6 L**. Nie wystarczą one do obliczenia minimum; potrzebna jest kolejność odcinków. Wynik dotyczy wyłącznie papierowego modelu, nie jest pomiarem objętości płuc.

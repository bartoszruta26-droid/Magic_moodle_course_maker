# 1.4. Odpowiedź na sygnał: zero wyjściowe to nie brak pomiaru

**Cel:** nie zastępować pustego pola zerem i rozróżnić brak danych od niedozwolonego dzielenia. Wszystkie odczyty pochodzą z fikcyjnego modelu sygnału, nie z oznaczeń hormonalnych.

| Przykład | Odczyt wyjściowy | Odczyt późniejszy | Różnica w jednostkach | Zmiana procentowa |
| --- | --- | --- | --- | --- |
| A | Zmierzono 0 | 10 | +10 | Niezdefiniowana: mianownik wynosi zero. |
| B | Brak odczytu | 10 | Nie można ustalić | Nie można ustalić: brak wartości wyjściowej. |
| C | Zmierzono 10 | 10 | 0 | 0%. |

**Klucz (3 punkty):** po 1 punkcie za parę wyników oraz wskazanie przyczyny w każdym wierszu. A i B nie mają procentu, ale w A można policzyć różnicę w jednostkach, w B nie. Tylko C pokazuje brak zmiany między dwoma dostępnymi odczytami. W fikcyjnym formularzu wartość liczbowa i status odczytu powinny pozostać rozróżnialne.

**Źródło metodyczne:** [NCHS, obliczanie zmiany procentowej względem wartości wyjściowej](https://www.ncbi.nlm.nih.gov/books/NBK613904/?report=classic), część dotycząca zmiany procentowej. Przykłady nie są normą laboratoryjną, decyzją kliniczną ani podstawą rozpoznania.

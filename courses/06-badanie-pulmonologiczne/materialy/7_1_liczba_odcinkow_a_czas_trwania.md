# 7.1 — Odsetek odcinków a odsetek czasu

**Cel:** obliczyć osobno udział odcinków spełniających warunek i udział czasu jego spełnienia w fikcyjnym modelu sygnału przepływu. Czas: 10 minut.

## Teoria
Liczba odcinków, w których sygnał spełnia warunek, jest innym wynikiem niż suma ich długości. Jeśli odcinki są różnej długości, te dwa odsetki nie muszą być równe. Aby policzyć czas na podstawie tabeli, potrzebujemy przedziałów o wiadomych długościach oraz wiedzy, że przypisany stan obejmuje dany odcinek. Sam pojedynczy odczyt punktowy nie uprawnia do przypisania tej wartości do całego przedziału.

## Rozwiązany przykład
W dwóch papierowych modelach po 10 sekund zapisano cztery odcinki, dwa z warunkiem W i dwa bez W. W modelu A odcinki W trwają po 1 s, pozostałe po 4 s. W B odcinki W trwają po 4 s, pozostałe po 1 s. W obu 2/4 = 50% odcinków spełnia W. Czas W w A to 2/10 = 20%, w B 8/10 = 80%. Liczba odcinków nie opisuje więc czasu.

## Ćwiczenie samodzielne
Narysuj dwa paski po 12 pól sekundowych. Użyj oznaczenia „W” dla stanu spełniającego warunek i „N” dla stanu niespełniającego warunku. Nie jest to rzeczywisty sygnał oddechowy.

| Model | Odcinki od początku do końca (czas w sekundach) |
|---|---|
| C | W 2; N 3; W 1; N 6 |
| D | W 4; N 1; W 3; N 4 |

1. Oblicz odsetek odcinków W i odsetek czasu W w C i D.
2. Ile odrębnych ciągłych odcinków W ma każdy model (N rozdziela W)?
3. W D utracono informację o stanie ostatnich 4 sekund, ale długość okna pozostała znana. Jaki może być zakres udziału czasu W w całych 12 sekundach? Nie przypisuj brakowi stanu W ani N.

## Odpowiedź i uzasadnienie
- C: 2/4 = 50% odcinków; 3/12 = 25% czasu. D: 2/4 = 50% odcinków; 7/12 ≈ 58,3% czasu.
- C i D mają po dwa rozłączne odcinki W, ale długości tych odcinków różnią się.
- Po utracie informacji w D, potwierdzono 7 sekund W. Ostatnie 4 sekundy mogą obejmować od 0 do 4 sekund W, zatem udział mieści się między 7/12 (58,3%) a 11/12 (91,7%). Ostatni odcinek może zawierać zmiany, więc nie przypisuj mu arbitralnie jednego stanu.

W raporcie nazwij odcinek lub sekundę jako jednostkę i podaj mianownik. Dane są fikcyjne, nie stanowią progu diagnostycznego ani wskazania do leczenia. W realnej interpretacji trzeba ocenić jakość oraz rzeczywisty zakres informacji.

Źródło dla częstości względnej: [OpenStax Introductory Statistics 2e, §1.3](https://openstax.org/books/introductory-statistics-2e/pages/1-3-frequency-frequency-tables-and-levels-of-measurement), odczyt 23.12.2026.

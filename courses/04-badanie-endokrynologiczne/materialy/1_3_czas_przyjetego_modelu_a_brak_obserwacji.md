# 1.3 — Jak długo model używa ostatniej wartości?

**Cel:** rozróżnić wartość pomierzoną w jednym momencie, założenie o jej utrzymaniu oraz nieznany przebieg fizjologiczny. Czas: 12 minut.

## Teoria
Wydzielanie hormonalne nie zawsze jest jednostajne. Na przykład w prawidłowej fizjologii ACTH występują pulsacje, a jego stężenie zmienia się w czasie. Punktowy odczyt nie jest zapisem wszystkich chwil przed następnym pomiarem. W modelu komputerowym można umownie utrzymywać ostatnią wartość przez pewien czas, ale trzeba oznaczyć, kiedy kończy się to założenie. Dalszy brak informacji to nie wartość zero ani dowód, że hormon utrzymuje poprzednie stężenie.

W tej lekcji pracujemy na papierowym modelu niezwiązanym z konkretną metodą laboratoryjną. Umowna reguła modelu: przez maksymalnie dwie minuty od odczytu (przedział lewostronnie domknięty, prawostronnie otwarty) przypisujemy jego wartość kolejnym chwilom, chyba że wcześniej nastąpi nowy odczyt. Reguła ta jest fikcyjna; nie wyznacza klinicznego czasu ważności wyniku.

## Rozwiązany przykład
W chwili 0 sygnał ma wartość 3 j.u.; w chwili 4 — 7 j.u. Analizujemy okno [0,6). Według modelu ograniczonego:
- [0,2): 3 × 2 = 6 j.u.·min;
- [2,4): brak wartości modelowej;
- [4,6): 7 × 2 = 14 j.u.·min.

Pokrycie okna: 4/6 = 2/3. Średnia **w objętych modelem odcinkach**: (6+14)/4 = 5 j.u. Bez ograniczenia model przypisałby w [0,4) wartość 3, a w [4,6) — 7; średnia wyniosłaby (12+14)/6 ≈ 4,33 j.u. Druga liczba świadczy o innym założeniu, nie o innym pomiarze.

## Zadanie samodzielne
Narysuj siedem kolejnych pól minutowych od 0 do 7. Odczyty fikcyjne: t=0 — 8 j.u., t=3 — 2 j.u., t=5 — 5 j.u.
1. Zapisz wartości modelu ograniczonego do dwóch minut na odpowiednich odcinkach. Zaznacz odcinek bez wartości.
2. Oblicz pokrycie i średnią w objętych odcinkach.
3. Dla porównania oblicz średnią przy nieograniczonym utrzymaniu poprzedniego odczytu. Czy któraś z liczb dowodzi rzeczywistej średniej fizjologicznej?

## Odpowiedź i uzasadnienie
- [0,2): 8; [2,3): nieznane; [3,5): 2; [5,7): 5. Pokrycie 6/7, około 85,7%.
- Suma iloczynów w znanych odcinkach modelu = 8×2 + 2×2 + 5×2 = 30 j.u.·min. Średnia modelowa 30/6 = 5 j.u.
- Bez ograniczenia: [0,3) = 8, pozostałe bez zmian. Suma 38 j.u.·min; 38/7 ≈ 5,43 j.u.
- Żadna nie jest dowodem rzeczywistej średniej stężenia. Obie zależą od hipotetycznych reguł między chwilami pomiaru. Nie wolno podstawiać zera w luce ani przedstawiać tego ćwiczenia jako protokołu pobierania próbek.

Źródło fizjologiczne: [Endotext — Normal Physiology of ACTH and GH Release in the Hypothalamus and Anterior Pituitary in Man](https://www.ncbi.nlm.nih.gov/books/NBK279116/), część dotycząca pulsacyjności ACTH, odczyt 23.12.2026. Liczby i ograniczenie czasu są wyłącznie ilustracją matematyczną.

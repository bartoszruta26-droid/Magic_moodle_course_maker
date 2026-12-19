# Moduł 69. Druga runda: wpływ czasu czy wpływ pierwszego zadania?

**Cel:** rozróżnisz wspólną zmianę między rundami od wpływu pierwszego wariantu na wynik drugiej rundy i wyjaśnisz, dlaczego sam układ AB/BA nie usuwa obu problemów.

## Teoria

W układzie naprzemiennym AB/BA każda osoba wykonuje oba warianty, ale osoby z kolejności AB zaczynają od A, a osoby z kolejności BA od B. Porównujemy wynik B z wynikiem A **tej samej osoby**, bez względu na kolejność.

- **Wpływ rundy (okresu):** w drugiej rundzie wszystkim może pomagać większa znajomość gry. To zmienia wynik niezależnie od wariantu.
- **Przeniesienie:** pierwsze zadanie może pozostawić wskazówkę użyteczną tylko w niektórych kolejnościach. Przykładowo A zdradza regułę, którą da się wykorzystać w późniejszym B; B nie daje podobnej wskazówki do późniejszego A.

Równa liczba kompletnych obserwacji w obu kolejnościach pozwala w prostym modelu zrównoważyć wspólny wpływ rundy. Nie znosi automatycznie wpływu przeniesienia. Bez dodatkowych informacji same liczby nie dowodzą, że reguła się przeniosła.

## Rozwiązany przykład

W papierowej grze warianty mają taki sam wynik wyjściowy: 10 punktów. W modelu druga runda dodaje każdemu 2 punkty. Najpierw załóż brak przeniesienia:

| Kolejność | Runda 1 | Runda 2 | B − A |
| --- | ---: | ---: | ---: |
| AB | A: 10 | B: 12 | +2 |
| BA | B: 10 | A: 12 | −2 |

Średnia różnica B − A wynosi **0**. Teraz model dodaje kolejne 4 punkty tylko wtedy, gdy B następuje po A. AB ma więc B: 16, a BA nie zmienia się. Różnice to **+6 i −2**, średnia **+2**. Wymyślone warianty nie różnią się wynikiem wyjściowym, więc tej średniej nie można nazwać przewagą B niezależną od kolejności.

## Ćwiczenie samodzielne

Narysuj dwie karty z nagłówkami AB oraz BA. Każdy wariant ma w modelu wynik początkowy 20 punktów. Każda druga runda dodaje 3 punkty. Rozpatrz dwie wersje modelu: X bez przeniesienia i Y, w której A przekazuje B wskazówkę wartą 2 punkty, ale odwrotnie nie.

1. Wpisz wyniki w kolejnych rundach dla obu kart w X i Y.
2. Oblicz B − A dla każdej kolejności oraz ich średnią.
3. Jeśli w sprawozdaniu jest tylko średnia z Y, bez wyników według kolejności i opisu założeń, jak oceniasz zdanie „B samo daje o punkt więcej”?

## Odpowiedź i uzasadnienie

1. X: AB = A20/B23; BA = B20/A23. Y: AB = A20/B25; BA = B20/A23.
2. X: **+3 i −3, średnia 0**. Y: **+5 i −3, średnia +1**. W BA odejmujemy wynik A w drugiej rundzie od wyniku B w pierwszej, nie odwrotnie.
3. **Nie wynika to z samej średniej.** W podanym modelu +1 powstaje z wpływu wskazówki w jednej kolejności. W prawdziwym sprawozdaniu należałoby sprawdzić wyniki obu kolejności, kompletność par oraz uzasadnienie, czy efekt pierwszego wariantu mógł zaniknąć przed oceną drugiego.

To fikcyjna gra na papierze, nie porównanie ani zalecenie technik terapeutycznych.

**Źródło:** [Cochrane Handbook, rozdział 23, §23.2.3](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-23#section-23-2-3), rozróżnienie wpływu okresu i przeniesienia.

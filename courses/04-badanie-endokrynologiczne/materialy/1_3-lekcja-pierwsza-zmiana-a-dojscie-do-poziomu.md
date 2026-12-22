# 1.3. Pierwszy widoczny odczyt a dojście do ustalonego poziomu

**Cel:** w papierowym modelu odróżnij pierwszy odczyt po zmianie od chwili, w której odpowiedź osiągnęła połowę umownego poziomu końcowego.

## Teoria

Odpowiedź skokowa pokazuje zmianę wyjścia po nagłej, utrzymanej zmianie wejścia. Można pytać, kiedy po raz pierwszy zauważono zmianę i kiedy osiągnięto konkretną część końcowej różnicy. To nie jest to samo. Jeżeli obserwujemy stan tylko raz na krok, pierwszy dodatni odczyt nie podaje dokładnego początku zmiany między odczytami. W fikcyjnym modelu poziom wyjściowy to 0, końcowy 10, więc połowa zmiany to 5.

## Przykład rozwiązany

Po skoku w chwili 0 zapisano wartości w krokach 0–4:

- A: 0, 0, 0, 8, 10.
- B: 0, 2, 4, 7, 10.

W A pierwszy dodatni odczyt jest w kroku 3, w B w kroku 1. W obu kartach pierwszy odczyt co najmniej 5 przypada na krok 3. Zgodność chwili przekroczenia połowy w zebranych danych nie oznacza równego początku ani identycznego przebiegu.

## Ćwiczenie samodzielne

- C: 0, 0, 5, 7, 10.
- D: 0, 2, 5, 5, 10.

Wskaż w obu kartach pierwszy dodatni odczyt, pierwszy odczyt co najmniej 5 i pierwszy odczyt równy 10. Czy można powiedzieć, że obie odpowiedzi zaczęły się dokładnie o tym samym czasie, bo w kroku 2 przyjęły tę samą wartość?

## Odpowiedź i uzasadnienie

C: odpowiednio kroki **2, 2, 4**. D: kroki **1, 2, 4**. Zgodność w kroku 2 nie oznacza zgodnego początku; D jest już dodatni w poprzednim kroku. Karty nie podają dokładnej chwili zmiany ani mechanizmu przyczynowego. To papierowa analogia pomagająca opisywać dynamikę regulacji, a nie model dawkowania, normy ani przewidywanie wyniku hormonalnego.

Źródło analogii: [Åström i Murray, *Feedback Systems*, odpowiedź skokowa](https://www.cds.caltech.edu/~murray/books/AM08/pdf/am08-modeling_10Aug12.pdf#page=4).

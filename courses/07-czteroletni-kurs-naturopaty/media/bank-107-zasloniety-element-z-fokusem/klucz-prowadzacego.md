# Moduł 107. Klucz: zasłonięty element z fokusem

2.4.11 wymaga, aby element z fokusem nie był całkowicie ukryty przez treść strony. 2.4.12 wymaga pełnej widoczności elementu względem takiej treści. Zewnętrzny fragment obrysu w A nie jest widocznym fragmentem przycisku.

| Przypadek | 2.4.11 minimum | 2.4.12 rozszerzone | Uzasadnienie |
| --- | --- | --- | --- |
| A | Nie | Nie | Cały element jest pod stopką. |
| B | Tak | Nie | Widoczna jest część, lecz nie cały element. |
| C | Tak | Tak | Element nie jest zasłonięty. Brak widocznego wskazania fokusu wymaga oddzielnej oceny, np. 2.4.7. |

Przykładowa poprawka: zapewnij miejsce pod przewijaną treścią odpowiadające wysokości przypiętej stopki i spraw, by po wejściu fokusu przycisk przewinął się nad stopkę. W wąskim widoku przejdź do przycisku klawiszami Tab i Shift+Tab w obu kierunkach, nie korygując pozycji myszą, i sprawdź, czy cały przycisk jest widoczny.

| Obszar | Kryterium | Punkty |
| --- | --- | ---: |
| Teoria | 1 za element zamiast zewnętrznego obrysu, 1 za różnicę progów | 0–2 |
| A i B | Po 1 za trafną parę ocen dla każdego przypadku | 0–2 |
| C | 1 za trafną parę ocen, 1 za odrębną widoczność fokusu | 0–2 |
| Poprawka | 1 za właściwą zmianę, 1 za sensowną próbę klawiaturą | 0–2 |

Źródła: [W3C WAI, 2.4.11 minimum](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html) i [2.4.12 rozszerzone](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-enhanced.html).

# 12.7. Telemonitoring: czas pomiaru to nie czas odebrania

**Cel:** poprawnie uporządkować fikcyjne odczyty zdalne, nawet gdy przesłano je w innej kolejności. Liczby i godziny są dydaktyczne, bez progów alarmowych lub decyzji leczniczych.

| Wpis | Czas pomiaru | Czas wpływu | Zapis |
| --- | --- | --- | --- |
| A | 08:00 | 10:30 | Starszy pomiar dotarł później; zachowaj oba znaczniki. |
| B | 10:00 | 10:02 | Nowszy pomiar dotarł wcześniej niż A. |
| C | Nie podano | 10:45 | Znamy tylko chwilę wpływu. Nie wstawiaj jej jako czasu pomiaru. |

## Zadanie

1. Który wpis jest ostatnio odebrany, a który jest najnowszym **potwierdzonym** pomiarem?
2. Czy można użyć C do obliczenia czasowego trendu razem z A i B?
3. Jak przekazać równoległą wiadomość o pogorszeniu, jeśli właśnie wtedy dotarł starszy pomiar?

## Klucz

- Najpóźniej odebrano C; najnowszy pomiar z potwierdzoną porą to B. Odczyty z ustaloną porą uporządkuj A → B, niezależnie od kolejności dostarczenia. C odnotuj osobno, bez dopisywania godziny pomiaru.
- W rzeczywistym raporcie doprecyzuj datę, strefę czasową i pochodzenie zegara, jeśli mają znaczenie. Nie opóźniaj odpowiedniej oceny zgłoszonego pogorszenia po to, by uzupełnić zapis lub poczekać na kolejny pakiet.
- Samo uporządkowanie odczytów nie dowodzi ich porównywalności ani nie zastępuje relacji o objawach.

**Źródło kliniczne:** [FDA: Pulse Oximeter Basics](https://www.fda.gov/consumers/consumer-updates/pulse-oximeter-basics), w tym zapisywanie daty i czasu odczytu. Rozróżnienie czasu pomiaru i wpływu jest ćwiczeniem dokumentacyjnym.

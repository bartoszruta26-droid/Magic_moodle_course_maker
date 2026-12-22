# 12.6. Jedno zadanie może obejmować tylko część zlecenia

## Cel
Po tej lekcji odróżnisz pełny zakres fikcyjnego zlecenia od jego części przydzielonej w pojedynczym zadaniu FHIR R5.

## Teoria
Gdy `Task` prosi o wykonanie wskazanego zlecenia, `Task.focus` wskazuje to zlecenie. `Task.restriction` może zawęzić jego wykonanie do części, np. do określonej liczby powtórzeń albo czasu. Ograniczenie nie poszerza uprawnień wynikających ze zlecenia i nie jest zapisem wykonania. Reguła **tsk-1** wymaga, aby przy podanym `restriction` istniało `focus` i zadanie miało odpowiedni kod realizacji `fulfill`.

## Przykład rozwiązany
Fikcyjne zlecenie organizacyjne obejmuje przekazanie czterech comiesięcznych materiałów edukacyjnych od maja do sierpnia. Zespół przydziela jedno zadanie na pierwsze dwa przekazania. `focus` wskazuje całe zlecenie, `restriction.repetitions` opisuje dwa przekazania objęte tym zadaniem, a `restriction.period` ogranicza je do maja i czerwca. Z zapisu nie wynika jeszcze, czy przekazano choć jeden materiał.

## Zadanie
Fikcyjne zlecenie dotyczy trzech spotkań organizacyjnych od lipca do września. Jedno zadanie ma objąć wyłącznie spotkanie sierpniowe. Zaproponuj wartości dla `focus`, liczby powtórzeń oraz okresu zadania. Czy okres obejmujący październik byłby poprawnym rozszerzeniem? Czy wpisana liczba 1 dowodzi, że spotkanie się odbyło?

## Odpowiedź i uzasadnienie
Wskaż całe zlecenie w `focus`, ustaw w zadaniu kod realizacji, a w `restriction` zapisz jedno powtórzenie i sierpień. Październik nie mieści się w okresie zlecenia, więc nie można dopisać go przez ograniczenie tego zadania. Liczba 1 określa zakres przydziału, nie liczbę zakończonych spotkań. Wykonanie wymaga osobnego, potwierdzonego zapisu.

Źródło: [HL7 FHIR R5: Task.restriction i reguła tsk-1](https://hl7.org/fhir/R5/task-definitions.html#Task.restriction). Przykłady są fikcyjne i organizacyjne, nie stanowią zleceń klinicznych.

# 12.6. Lekcja: intencja zadania nie jest stanem jego wykonania

**Cel:** odróżnić rodzaj zapisu zadania od etapu, na którym ten zapis się znajduje, na fikcyjnych przykładach organizacji opieki.

## Teoria

W FHIR R5 `Task.intent` określa, jakiego rodzaju zadanie zapisano: może to być między innymi propozycja (`proposal`), plan (`plan`) lub zlecenie (`order`). `Task.status` określa aktualny stan danego zadania, na przykład `draft` dla wersji roboczej. Dwa zadania mogą mieć ten sam stan, choć jedno zapisano jako propozycję, a drugie jako zlecenie. W FHIR R5 intencja należy do tożsamości takiego zapisu: propozycja i późniejsze zlecenie to odrębne instancje, a nie zmiana pola `intent` w tej samej instancji.

## Przykład rozwiązany

Zespół fikcyjnej poradni rozważa przygotowanie instrukcji dla uczestników szkolenia. Rekord A to propozycja w wersji roboczej: `intent=proposal`, `status=draft`. Po decyzji powstaje osobny rekord B ze zleceniem w wersji roboczej: `intent=order`, `status=draft`. Po wysłaniu tego zadania do realizacji B może zmienić status na `requested`, ale nadal ma `intent=order`. Żaden z tych zapisów nie dowodzi, że instrukcja została już przygotowana.

## Zadanie do samodzielnego wykonania

| Rekord | Intencja | Stan |
|---|---|---|
| C. Propozycja przygotowania listy | proposal | draft |
| D. Zlecenie przygotowania listy | order | draft |
| E. Zlecenie sprawdzenia listy | order | requested |

1. Które rekordy mają ten sam stan, ale różną intencję?
2. Które mają tę samą intencję, ale różny stan?
3. Czy można opisać przejście od C do D jako zmianę samego statusu C? Czy `requested` w E potwierdza wykonanie?

## Odpowiedź i uzasadnienie

1. **C i D**: oba są robocze, ale propozycja i zlecenie to różne rodzaje zapisu.
2. **D i E**: oba są zleceniami, jedno jest robocze, drugie przekazane do realizacji.
3. **Nie w obu przypadkach.** C i D mają różną intencję, więc w FHIR R5 to odrębne wpisy. Stan `requested` nie oznacza zakończenia.

To ćwiczenie z dokumentacji fikcyjnego procesu, nie instrukcja postępowania klinicznego.

**Źródło:** HL7 FHIR R5, [Task.status](https://hl7.org/fhir/R5/task-definitions.html#Task.status) i [Task.intent](https://hl7.org/fhir/R5/task-definitions.html#Task.intent).

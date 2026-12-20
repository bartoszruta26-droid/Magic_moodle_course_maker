# 12.6. Lekcja: kto odpowiada za zadanie, a kto je wykonał?

**Cel:** rozdzielić oczekiwanego wykonawcę, podmiot odpowiedzialny i wykonawcę faktycznego w fikcyjnej karcie organizacji opieki.

## Teoria

W FHIR R5 pole `Task.requestedPerformer` wskazuje osobę, zespół albo rolę, której oczekuje się przy zadaniu. `Task.owner` oznacza podmiot odpowiedzialny za zarządzanie wykonaniem. `Task.performer.actor` wskazuje osobę lub podmiot, który faktycznie wykonał działanie. Jedna osoba może pełnić kilka funkcji, ale nie można tego założyć. Nazwanie zespołu w polu odpowiedzialności nie dowodzi, że wykonał on już zadanie.

## Przykład rozwiązany

W fikcyjnej poradni przygotowanie karty informacyjnej powierzono roli „koordynator edukacji”. Za organizację odpowiada zespół Północ. Przygotowanie wykonała osoba E-4. W karcie rola jest oczekiwanym wykonawcą, zespół Północ odpowiada za wykonanie, a E-4 jest faktycznym wykonawcą. Nie trzeba zastępować nazwy zespołu nazwą wykonawcy.

## Ćwiczenie samodzielne

| Karta | Kogo wskazano do wykonania | Kto odpowiada za zorganizowanie | Kto wykonał według zapisu |
| --- | --- | --- | --- |
| A | rola „koordynator rehabilitacji” | zespół Zachód | osoba K-11 |
| B | rola „koordynator rehabilitacji” | zespół Wschód | brak wpisu |
| C | osoba K-12 | zespół Zachód | osoba K-12 |

1. Rozpisz w każdej karcie `requestedPerformer`, `owner` i `performer.actor`. Zaznacz, gdzie informacji nie ma.
2. Czy na podstawie samej karty B można wpisać zespół Wschód jako faktycznego wykonawcę albo uznać, że czynność nie została wykonana?
3. Czy w C należy usunąć jedno z pól odnoszących się do K-12? Uzasadnij.

## Odpowiedź i uzasadnienie

1. **A:** koordynator rehabilitacji / Zachód / K-11. **B:** koordynator rehabilitacji / Wschód / brak informacji o wykonawcy. **C:** K-12 / Zachód / K-12. W B nie tworzymy pustego wpisu wykonawcy; w istniejącym wpisie `actor` jest wymagany.
2. Nie w obu przypadkach. Odpowiedzialność nie potwierdza wykonania, a brak wpisu nie przesądza, czy czynność miała miejsce.
3. Nie. Oczekiwanie i faktyczne wykonanie opisują dwa różne fakty, nawet jeśli dotyczą tej samej osoby.

Materiał dotyczy organizacji i dokumentacji na fikcyjnych rekordach, nie wyznaczania odpowiedzialności prawnej ani przydzielania świadczeń.

[Program kursu](../course.md) · HL7 FHIR R5: [Task.requestedPerformer](https://hl7.org/fhir/R5/task-definitions.html#Task.requestedPerformer), [Task.owner](https://hl7.org/fhir/R5/task-definitions.html#Task.owner), [Task.performer.actor](https://hl7.org/fhir/R5/task-definitions.html#Task.performer.actor).

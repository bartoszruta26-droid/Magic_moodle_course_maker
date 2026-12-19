# Lekcja 12.7. Identyfikator rekordu a identyfikator obserwacji

**Cel:** W fikcyjnym dzienniku zdalnym rozróżnisz adres zapisu na serwerze od identyfikatora, który może pozostać wspólny dla kopii tej samej obserwacji.

Uzupełnienie [modułu 12.7](../course.md) i [lekcji o urządzeniu przekazującym wynik](12_7_lekcja_urzadzenie_pomiarowe_a_przekaznik.md). Posługujemy się kartami papierowymi. Nie korzystamy z prawdziwych pomiarów, serwerów ani danych pacjentów.

## Teoria

W HL7 FHIR R5 pole `id` identyfikuje zasób danego typu na danym serwerze. Liczba „17” w dwóch różnych systemach może więc wskazywać dwa niezwiązane zapisy. Po skopiowaniu obserwacji do innego systemu jej lokalny `id` może się zmienić.

Pole `Observation.identifier` opisuje identyfikator nadany obserwacji przez system, który ją oznaczył. Przy porównywaniu identyfikatorów liczy się para **przestrzeń nazw (`system`) i wartość (`value`)**, nie sama wartość. Identyfikator nie potwierdza jeszcze, że dwa zapisy mają tę samą wersję treści.

## Przykład rozwiązany

Serwer A przechowuje `Observation/17`, serwer B `Observation/44`. Oba wpisy mają pełny identyfikator `pracownia-X / pomiar-31`, który w tym ćwiczeniu oznacza tę samą obserwację. Inny numer lokalny nie dowodzi nowego pomiaru. Przed potraktowaniem wpisów jako identycznych trzeba osobno sprawdzić, czy nie pokazują różnych wersji tej obserwacji.

## Zrób samodzielnie

| Karta | Serwer i zasób | Identyfikator obserwacji: system / wartość |
| --- | --- | --- |
| A | A: Observation/21 | X / pomiar-80 |
| B | B: Observation/77 | X / pomiar-80 |
| C | B: Observation/21 | Y / pomiar-80 |
| D | C: Observation/42 | brak systemu / pomiar-80 |

1. Która karta ma ten sam pełny identyfikator co A?
2. Czy C można uznać za kopię A tylko dlatego, że oba lokalne numery to 21, a wartości identyfikatorów to „pomiar-80”?
3. Co można powiedzieć o D? Czy z identyfikatora A i B wynika, że ich treść jest identyczna?

## Odpowiedź i uzasadnienie

1. **B**: zgadzają się zarówno system X, jak i wartość „pomiar-80”.
2. Nie. Lokalna liczba 21 jest przypisana na dwóch różnych serwerach, a przestrzenie nazw X i Y są różne. Nie ma podstaw do sparowania ich w tym ćwiczeniu.
3. D ma tę samą wartość tekstową, ale bez systemu nie potwierdzimy dopasowania na tej podstawie. Zgodność A i B dotyczy identyfikatora obserwacji, nie identyczności treści ani wersji.

**Źródła:** [HL7 FHIR R5: identyfikator logiczny i biznesowy](https://hl7.org/fhir/R5/resource.html#id), [Observation.identifier](https://hl7.org/fhir/R5/observation-definitions.html#Observation.identifier) oraz [typ Identifier](https://hl7.org/fhir/R5/datatypes.html#Identifier).

# Endokrynologia 4.12. Kod obserwacji a kod składowej

**Cel:** sprawdzić, czy wartość wpisana na poziomie całej obserwacji nie powiela miejsca na wynik składnika o tym samym kodzie.

## Teoria

FHIR R5 pozwala zapisać wartość główną w `Observation.value[x]` i wartości składowe w `Observation.component.value[x]`. Reguła `obs-7` zabrania wartości głównej, jeśli kod składowej zawiera to samo kodowanie co kod obserwacji. Porównujemy zapis kodowania, nie sam napis w interfejsie. W zadaniu porównujemy wyłącznie tę regułę, nie pełną zgodność rekordu.

## Przykład rozwiązany

Fikcyjna obserwacja ma kod A. Wartość główna to 8. Składowa A, z tym samym kodowaniem, ma wartość 8. To nadal narusza `obs-7`, mimo zgodnych liczb. Wartość dotyczącą A pozostawiamy w składowej, usuwając wartość główną.

## Zadanie (8 punktów)

Symbole P, Q i R oznaczają trzy różne kompletne kodowania. Powtórzenie symbolu oznacza identyczne kodowanie. Wszystkie rekordy są fikcyjne; liczby nie są wynikami klinicznymi.

| Rekord | Kod obserwacji | Wartość główna | Składowe (kod → wartość) |
|---|---|---:|---|
| A | P | 11 | Q → 4, P → 11 |
| B | P | 11 | Q → 4, R → 9 |
| C | P | brak | P → 11, R → 9 |

1. Oceń każdy rekord pod kątem `obs-7`: narusza czy nie narusza? **(3 pkt)**
2. Popraw A, zachowując obie wartości składowe, i uzasadnij, dlaczego identyczna liczba przed poprawką nie wystarczała. **(3 pkt)**
3. W rekordzie B napis dla składowej Q na ekranie jest taki sam jak napis dla obserwacji P, ale kodowania są różne. Czy sam ten napis rozstrzyga o naruszeniu reguły? Czy zaliczenie `obs-7` potwierdza pełną poprawność rekordu? **(2 pkt)**

Źródło: HL7, [definicje FHIR R5 Observation i reguła obs-7](https://hl7.org/fhir/R5/observation-definitions.html#Observation.code).

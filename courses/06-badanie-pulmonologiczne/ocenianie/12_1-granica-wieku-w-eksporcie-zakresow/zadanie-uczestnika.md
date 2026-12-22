# 12.1 · Zadanie: dwa wpisy zakresu na granicy wieku

**Cel:** sprawdzisz, czy eksport nie miesza warunku wieku z granicami wyniku i nie ukrywa dwóch wpisów pasujących do tego samego wieku.

W FHIR R5 pole `Observation.referenceRange.age` określa zakres wieku, dla którego wpis może mieć zastosowanie. Ma typ `Range`, który obejmuje oba zapisane krańce. Osobne pola `referenceRange.low` i `referenceRange.high` dotyczą wyniku. Nie używa się wyniku do wybierania grupy wieku.

**Rozwiązany przykład:** zakresy wieku 10–12 i 12–14 lat oba obejmują 12 lat. Nie można wybrać pierwszego tylko dlatego, że wynik mieści się w jego przedziale odniesienia.

## Przypadek testowy

Fikcyjny, bezjednostkowy wskaźnik szkoleniowy ma trzy wpisy. Wszystkie dotyczą tej samej metody, mają ten sam typ, a wiek jest wyrażony w ukończonych latach.

| Wpis | Zakres wieku `age` | Przedział wyniku `low–high` |
|---|---:|---:|
| A | 12–16 lat | 40–60 |
| B | 16–18 lat | 50–70 |
| C | 19–21 lat | 55–75 |

1. Dla wieku 15, 16 i 19 lat wypisz wszystkie wpisy pasujące wiekiem.
2. Fikcyjna osoba ma 16 lat i wynik 45. Program pokazuje tylko A z dopiskiem „wybrano grupę po wyniku”. Wskaż błąd; wyjaśnij, jak wynik ma się do obu przedziałów bez rozpoznawania stanu zdrowia.
3. Napisz jedno zdanie, które powinna pokazać kontrola eksportu dla wieku 16 lat, jeśli brak dodatkowej reguły rozróżnienia wpisów.

Oddaj tabelę i krótkie uzasadnienie. Maksymalnie 8 pkt.

Źródła: [HL7 FHIR R5, Observation.referenceRange](https://hl7.org/fhir/R5/observation-definitions.html#Observation.referenceRange.age) oraz [typ Range](https://hl7.org/fhir/R5/datatypes.html#Range).

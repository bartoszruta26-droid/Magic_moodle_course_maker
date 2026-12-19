# Zadanie oceniane 4.12. Do którego wyniku pasuje przedział odniesienia?

**Cel:** Dobierzesz przedział według warunków jego stosowania i rozpoznasz, kiedy brakuje informacji do porównania.

## Teoria i przykład rozwiązany

W zapisie HL7 FHIR R5 dwa osobne wpisy `referenceRange` mogą opisywać alternatywne populacje. Gdy w jednym wpisie zapisano kilka warunków `appliesTo`, dotyczą one tej samej populacji łącznie. Nie wolno wybrać wygodniejszego przedziału na podstawie uzyskanej liczby.

Przykład: w fikcyjnej karcie przedział 4–9 służy wyłącznie grupie X z cechą M, a przedział 7–12 grupie Y z cechą M. Karta modelowa X+M ma odczyt 6: jest on w swoim przedziale. Dla X z nieznaną cechą nie można jeszcze dobrać przedziału. X samo nie wystarcza.

## Zrób samodzielnie

W ćwiczeniu nie ma innych przedziałów. Wszystkie liczby są w tej samej jednostce umownej. X i Y oraz M i N to rozłączne etykiety, a nie rzeczywiste kategorie pacjentów.

| Wpis `referenceRange` | Warunki `appliesTo` | Przedział zamknięty |
| --- | --- | --- |
| R1 | X i M | 10–16 |
| R2 | X i N | 14–20 |
| R3 | Y i M | 18–22 |

| Karta | Cechy | Odczyt |
| --- | --- | ---: |
| A | X i M | 18 |
| B | X i N | 18 |
| C | Y i M | 18 |
| D | X, druga cecha nieznana | 18 |

1. Dobierz wpis do kart A, B i C i określ, gdzie leży ich wynik względem właściwego przedziału. (3 pkt)
2. Czy dla D można wybrać R2 tylko dlatego, że 18 mieści się w jego przedziale? Podaj brakującą informację i wyjaśnij różnicę między warunkami jednego wpisu a osobnymi wpisami. (3 pkt)
3. Czy z samej tabeli można wyciągnąć wniosek, że A jest osobą chorą, a B zdrową? Uzasadnij. (2 pkt)

**Źródło:** [HL7 FHIR R5: Observation.referenceRange](https://hl7.org/fhir/R5/observation-definitions.html#Observation.referenceRange) i [appliesTo](https://hl7.org/fhir/R5/observation-definitions.html#Observation.referenceRange.appliesTo).

# Moduł 3.10 · Czy tekstowy zakres jest pusty? (8 pkt)

**Cel:** sprawdzisz regułę FHIR R5 `obs-3` dla fikcyjnych wpisów i rozdzielisz wartość obserwacji od opisu odniesienia.

## Teoria i przykład rozwiązany

Jeżeli w obserwacji podano wpis `referenceRange`, reguła `obs-3` wymaga w tym wpisie co najmniej jednego z pól `low`, `high` albo `text`. Nie żąda obu granic ani nie nakazuje utworzenia zakresu dla każdej obserwacji. Poprawna struktura nie dowodzi jeszcze, że wybrane odniesienie jest merytorycznie właściwe.

Przykład: w symulacji wynik brzmi „sygnał nieustalony”, a `referenceRange.text` opisuje kategorię „sygnał stabilny”. Tekst sprawia, że wpis nie jest pusty. Nie jest jednak nowym wynikiem pomiaru dla tej obserwacji.

## Samodzielna praktyka

| Rekord | Wynik | Wpis odniesienia |
|---|---|---|
| A | „test nieukończony” | `text = „test ukończony”` |
| B | 8 | `high = 10`, te same umowne jednostki |
| C | 8 | brak elementu `referenceRange` |
| D | 8 | element `referenceRange` istnieje, ale nie ma `low`, `high` ani `text` |

1. Oceń regułę osobno dla A–D: spełniona dla wpisu, nie dotyczy (brak wpisu) albo niespełniona. (4 pkt)
2. Przepisz dla A dwie oddzielne linie: wynik i odniesienie. Dlaczego nie uzupełniasz brakujących liczb zerem? (2 pkt)
3. Eksporter sam wpisał w D wartość `low = 0`, bez źródła, po czym walidator nie zgłasza już braku pola. Czy to poprawia wiarygodność danych? Podaj lepsze działanie. (2 pkt)

[Źródło: HL7 FHIR R5, Observation.referenceRange i obs-3](https://hl7.org/fhir/R5/observation-definitions.html#Observation.referenceRange).

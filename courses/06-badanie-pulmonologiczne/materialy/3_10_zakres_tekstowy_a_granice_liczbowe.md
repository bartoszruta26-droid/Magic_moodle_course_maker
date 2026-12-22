# 3.10 · Tekstowy zakres odniesienia to nie ukryte granice liczbowe

**Cel:** w fikcyjnej karcie danych rozpoznasz poprawnie zapisany zakres tekstowy i odróżnisz go od pustego zakresu oraz od stanu pomiaru.

## Teoria

FHIR R5 pozwala opisać zakres odniesienia obserwacji bez liczb, jeśli do danej obserwacji lepiej pasuje kategoria tekstowa lub tabela opisowa. Reguła `obs-3` wymaga przynajmniej jednego z pól: `low`, `high` albo `text`. Ta reguła dotyczy zawartości wpisu `referenceRange`; nie wymaga, żeby każda obserwacja miała zakres, i sama nie potwierdza pełnej zgodności całego rekordu. Tekst zakresu informuje, z czym porównujemy wynik, a nie co wpisano jako wynik. Nie dorabiaj do niego granic liczbowych.

## Przykład rozwiązany

W fikcyjnym formularzu warsztatu miernik obliczeń modelu ma kategorie „stabilny” i „niestabilny”. Wynik zapisano jako „niestabilny”, a w `referenceRange.text` jako odniesienie wpisano „stabilny”. Brak `low` i `high` nie narusza tu reguły `obs-3`, bo tekst istnieje. Nie zmieniaj wyniku na „stabilny” ani nie zapisuj go jako liczby 0. To opis makiety, nie ocena badania osoby.

## Ćwiczenie samodzielne

- A: wynik „próba przerwana”; w zakresie jest tylko `text = „próba ukończona”`.
- B: wynik 23; brak całego elementu `referenceRange`.
- C: wynik 23; istnieje pusty element `referenceRange`, bez dolnej granicy, górnej granicy i tekstu.

Dla A zapisz osobno wynik i odniesienie. Rozróżnij B od C w kontroli reguły. Czy którykolwiek z rekordów B lub C uzasadnia ocenę 23 jako wewnątrz lub poza zakresem?

## Odpowiedź i uzasadnienie

A: wynik to „próba przerwana”, odniesienie to „próba ukończona”; obecny tekst spełnia warunek `obs-3` dla tego wpisu. B: nie podano elementu; sam brak nie narusza `obs-3`. C: podano wpis, który tej reguły nie spełnia. W B i C nie ma podstawy do porównania 23 z zakresem. Nie wstawiaj 0 i nie przenoś zakresu z innej obserwacji. W rzeczywistej dokumentacji brakujący kontekst trzeba sprawdzić w źródle przed interpretacją.

Źródło: [HL7 FHIR R5, Observation.referenceRange.text i obs-3](https://hl7.org/fhir/R5/observation-definitions.html#Observation.referenceRange.text).

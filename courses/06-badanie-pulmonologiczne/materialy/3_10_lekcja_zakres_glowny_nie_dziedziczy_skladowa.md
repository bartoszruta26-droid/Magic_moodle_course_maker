# 3.10. Zakres odniesienia wyniku głównego nie przechodzi na składowe

**Cel:** rozpoznasz, który zakres przypisano do której wartości w fikcyjnym rekordzie obserwacji, i nie uzupełnisz brakującego zakresu zakresem sąsiedniego pola.

## Teoria

Obserwacja w FHIR R5 może mieć wartość główną i dodatkowe składowe (`Observation.component`). Każda składowa ma swój kod i wartość. Zakres zapisany w `Observation.referenceRange` nie jest automatycznie dziedziczony przez składowe. Jeśli potrzebny jest zakres do składowej, sprawdź jej własne `component.referenceRange`. Identyczne jednostki w dwóch polach nie wystarczą, by przenieść między nimi zakres.

Źródło: [HL7 FHIR R5, Observation.component](https://hl7.org/fhir/R5/observation-definitions.html#Observation.component).

## Rozwiązany przykład

W fikcyjnym modelu pomiarowym wartość główna wynosi 12 jednostek, a jej zakres porównawczy to 10–14. Składowa A ma wartość 12 w tych samych jednostkach, lecz nie podano dla niej zakresu. Można stwierdzić, że wartość główna mieści się w swoim zakresie. Nie można z tego wyciągnąć takiego samego wniosku o A.

## Zadanie samodzielne

| Pole w fikcyjnej karcie | Wartość | Własny zakres porównawczy |
|---|---:|---|
| Wynik główny | 18 | 15–21 |
| Składowa X | 18 | 8–12 |
| Składowa Y | 18 | brak |

Wszystkie wartości mają tę samą fikcyjną jednostkę. Porównaj każdą z odpowiednim zakresem, a następnie popraw zdanie: „Wszystkie trzy wartości są w zakresie głównym, więc wszystkie pola oznaczmy tak samo”.

## Odpowiedź i uzasadnienie

Wynik główny mieści się w swoim zakresie. X przekracza górną granicę swojego zakresu o 6 jednostek. Dla Y zakresu nie podano, więc nie przypisuj jej wyniku porównania. Poprawiona notatka brzmi: „Wynik główny mieści się w przypisanym zakresie; X jest powyżej przypisanej granicy; Y nie można porównać na podstawie dostępnych danych”. To opis powiązań w rekordzie, nie diagnoza ani ocena stanu zdrowia.

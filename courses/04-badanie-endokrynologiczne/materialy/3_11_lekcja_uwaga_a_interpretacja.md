# 3.11. Lekcja: uwaga o pomiarze a kategoria jego wyniku

**Cel:** rozdzielić wartość, zakodowaną interpretację i uwagę tekstową w fikcyjnej karcie pomiaru.

## Teoria

W FHIR R5 pole `Observation.value[x]` służy do zapisania wyniku, `Observation.interpretation` do zapisania oceny wyniku wyrażonej kategorią, a `Observation.note` do uwag o obserwacji lub wyniku. Te pola odpowiadają na trzy pytania: „Co odczytano?”, „Jak wynik zaklasyfikowano?” oraz „Co warto dopowiedzieć?”. Uwaga o warunkach pomiaru nie staje się kategorią przez samo wpisanie jej do karty. Brak kategorii nie oznacza „w normie”.

## Przykład rozwiązany

W karcie szkoleniowej zapisano długość papierowego wzorca **18 cm**. Przypisano jej kategorię **powyżej zakresu wzorca**, a obok zanotowano „oznaczenie początku było słabo widoczne”. Do wartości trafia 18 cm, do interpretacji podana kategoria, do uwagi opis oznaczenia. Przepisanie kategorii nie potwierdza prawidłowej techniki ani nie usuwa uwagi.

## Ćwiczenie samodzielne

Wszystkie wpisy pochodzą z fikcyjnych kart ćwiczeniowych. Użyj podanych kategorii, bez dobierania progów ani kodów.

| Karta | Odczyt | Podana kategoria porównania | Uwaga |
| --- | --- | --- | --- |
| A | 24 cm | poniżej zakresu wzorca | powtórzono odczyt |
| B | 24 cm | brak nadanej kategorii | nie udostępniono karty odniesienia |
| C | 26 cm | w zakresie wzorca | brak uwagi |

1. Rozpisz wartość, interpretację i uwagę osobno dla A, B i C.
2. Czy można skopiować interpretację A do B, skoro obie wartości są równe? Uzasadnij.
3. Czy pusta rubryka uwag w C dowodzi, że zweryfikowano wszystkie warunki odczytu?

## Odpowiedź i uzasadnienie

1. **A:** wartość 24 cm; interpretacja poniżej zakresu wzorca; uwaga o powtórzeniu. **B:** wartość 24 cm; pole interpretacji niewypełnione; uwaga o braku karty odniesienia. **C:** wartość 26 cm; interpretacja w zakresie wzorca; brak wpisu w uwagach.
2. **Nie.** Równość wartości nie daje podstaw do przypisania B kategorii z innej karty.
3. **Nie.** Brak uwagi informuje jedynie, że w tym polu nic nie zapisano. Nie zastępuje potwierdzenia warunków.

Ćwiczenie dotyczy dokumentacji, nie interpretacji klinicznej ani doboru wartości odniesienia.

[Program kursu](../course.md) · HL7 FHIR R5: [Observation.interpretation](https://hl7.org/fhir/R5/observation-definitions.html#Observation.interpretation), [Observation.note](https://hl7.org/fhir/R5/observation-definitions.html#Observation.note).

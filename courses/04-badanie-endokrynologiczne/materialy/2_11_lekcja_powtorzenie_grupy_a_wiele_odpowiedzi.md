# Moduł 2.11. Powtarzanie grupy a kilka odpowiedzi w FHIR R5

**Cel:** zapisać osobne zdarzenia wywiadu bez gubienia tego, które odpowiedzi należą do jednego zdarzenia.

## Teoria

W definicji formularza `Questionnaire.item.repeats = true` pozwala powtórzyć grupę lub wskazać kilka odpowiedzi na pytanie. Efekt w `QuestionnaireResponse` jest różny. Dla powtarzanej **grupy** zapisuj osobny element grupy z tym samym `linkId` dla każdego wystąpienia. Dla powtarzalnego **pytania w danym wystąpieniu grupy** zapisuj jeden element pytania z wieloma pozycjami w `answer`. `linkId` należy do definicji pola; nie jest numerem kolejnego wiersza w odpowiedziach.

## Rozwiązany przykład

W fikcyjnym formularzu grupa `wpis` może się powtarzać. W jej obrębie jest jedna `godzina` oraz pytanie `znacznik`, które pozwala wybrać kilka etykiet. Pierwszy zapis z godz. 08:00 ma etykiety A i B, drugi z 17:00 ma etykietę C. W odpowiedzi zapisujemy dwa elementy grupy `wpis`. W pierwszym znajdują się godzina 08:00 i jeden element `znacznik` z dwiema odpowiedziami; w drugim godzina 17:00 i jeden `znacznik` z jedną odpowiedzią. Złączenie etykiet A, B i C w jednym miejscu pozbawiłoby nas powiązania z godziną.

## Zadanie samodzielne

W tym samym szablonie zapisano trzy fikcyjne wiersze:

| Godzina | Etykiety |
| --- | --- |
| 09:00 | A |
| 12:00 | B, C |
| 18:00 | A, D |

Ile razy wystąpi `linkId = wpis`? Ile elementów pytania `znacznik` znajdzie się w całej odpowiedzi, ile listowanych wartości `answer` łącznie i z którą godziną będzie powiązana etykieta D? Czy nadanie identyfikatorów `wpis-1`, `wpis-2` i `wpis-3` zachowa powiązanie ze zdefiniowaną grupą?

## Odpowiedź i uzasadnienie

Będą **3 elementy grupy** o tym samym `linkId = wpis`, **3 elementy pytania** `znacznik` i **5 odpowiedzi** w listach o długościach 1, 2 i 2. Etykieta D pozostanie w trzecim wystąpieniu grupy z godziną **18:00**. Nie zastępujemy identyfikatora grupy numerem wiersza: w szablonie pole nazywa się `wpis`. To struktura zagnieżdżenia, a nie zmiana nazwy elementu, łączy godzinę z etykietami.

Źródło: [HL7 FHIR R5, definicja Questionnaire.item.repeats](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.repeats). Etykiety i godziny są umowne i nie stanowią zapisu klinicznego.

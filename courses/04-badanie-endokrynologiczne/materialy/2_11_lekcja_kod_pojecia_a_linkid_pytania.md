# 2.11. Kwestionariusz: kod pojęcia a identyfikator pytania

**Cel:** rozdzielisz identyfikację miejsca odpowiedzi w formularzu od opisu znaczenia pytania.

## Teoria

W HL7 FHIR R5 pole `Questionnaire.item.linkId` jest identyfikatorem elementu w obrębie danego kwestionariusza; `QuestionnaireResponse.item.linkId` pozwala powiązać odpowiedź z tym elementem. Pole `Questionnaire.item.code` opisuje znaczenie pytania lub grupy za pomocą kodu terminologicznego. Jest opcjonalne i może przyjmować więcej niż jeden kod. Element typu `display`, który tylko wyświetla treść, nie może mieć pola `code` (reguła `que-3`). Kod nie zastępuje `linkId`, nawet gdy pytania dotyczą podobnej informacji.

## Rozwiązany przykład

W fikcyjnym formularzu pytania o poziom aktywności wczoraj i dziś mają identyfikatory `aktywnosc-wczoraj` i `aktywnosc-dzis`. Autor klasyfikuje je pod tym samym ćwiczebnym pojęciem „aktywność”, a okres wskazuje w tekście. Odpowiedź „spacer” z `linkId=aktywnosc-dzis` przypisz do pytania o dziś, nie do obydwu, nawet jeśli ich kod pojęcia jest taki sam.

## Zadanie

W kwestionariuszu ćwiczebnym pytanie ma `linkId=sen-rano` i dwa kody z dwóch fikcyjnych słowników. Drugie pytanie ma `linkId=sen-wieczor` i tylko pierwszy z tych kodów. Odpowiedź wskazuje `sen-wieczor`. Z którym pytaniem ją połączysz? Autor chce dopisać ten sam kod do elementu `display` „Poniżej podaj odpowiedź”. Czy jest to zgodne z regułą?

## Odpowiedź i uzasadnienie

Połącz odpowiedź wyłącznie z **`sen-wieczor`**, bo decyduje identyfikator elementu. Dwa kody dla pierwszego pytania nie tworzą dwóch pól odpowiedzi. **Nie dopisuj kodu do `display`**; ten typ wyświetla wskazówkę i nie może mieć `item.code`. Przykład nie używa rzeczywistych kodów klinicznych ani danych pacjentów.

Źródła: [HL7 FHIR R5, Questionnaire.item.code](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.code) i [QuestionnaireResponse.item.linkId](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.item.linkId).

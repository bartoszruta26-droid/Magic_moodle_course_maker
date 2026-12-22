# 2.11. Obowiązkowe pytanie w opcjonalnej części formularza

**Cel:** sprawdzisz, czy pominięcie pytania uniemożliwia uznanie fikcyjnego formularza FHIR R5 za ukończony.

## Teoria

`Questionnaire.item.required=true` określa wymaganie dotyczące ukończonej odpowiedzi (`QuestionnaireResponse` o statusie `completed`). Wymagane pytanie musi mieć własną odpowiedź, jeśli jest włączone i występuje jego element nadrzędny. Jeśli opcjonalnej grupy w ogóle nie dodano do odpowiedzi, wymagane pytanie wewnątrz niej nie wymusza dodania całej grupy. Jeśli pytanie warunkowe jest wyłączone, jego własne `required` nie wymusza odpowiedzi.

Źródło: [HL7 FHIR R5, Questionnaire.item.required](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.required).

## Rozwiązany przykład

Fikcyjna karta wywiadu zawiera opcjonalną grupę „Wcześniejsza notatka w ćwiczeniu”. W grupie pytanie „Skąd pochodzi notatka?” jest wymagane, gdy grupa jest obecna. Karta A nie zawiera tej grupy i z tego powodu nie brakuje jej wymaganej odpowiedzi. Karta B zawiera grupę i notatkę, ale nie odpowiedź na pytanie o źródło. Tego braku nie uzupełnia obecność innego pola z tej samej grupy.

## Zadanie samodzielne

W drugiej fikcyjnej karcie grupa „Dodatkowy zapis” jest opcjonalna. Znajduje się w niej wymagane pytanie „Czy opisano godzinę?”, a pole „Podaj godzinę” jest wymagane tylko wtedy, gdy odpowiedź na pierwsze pytanie brzmi „Tak”. Oceń trzy rekordy pod względem tych dwóch wymagań:

1. Grupy w ogóle nie ma.
2. Grupa jest, odpowiedź na pierwsze pytanie brzmi „Nie”, pola godziny nie wypełniono.
3. Grupa jest, odpowiedź brzmi „Tak”, pola godziny nie wypełniono.

## Odpowiedź i uzasadnienie

1. Nie ma braku w tych dwóch polach. Opcjonalnej grupy nie dodano.
2. Nie ma braku: włączone pytanie ma własną odpowiedź, a pole godziny jest wyłączone.
3. Jest brak: po odpowiedzi „Tak” godzina staje się wymagana. Nie wpisuj domyślnej godziny ani nie uznawaj żadnego z tych wariantów za dowód o stanie zdrowia.

Karta sprawdza logikę dokumentacji, nie pełną zgodność FHIR ani zasadność zbierania informacji medycznych.

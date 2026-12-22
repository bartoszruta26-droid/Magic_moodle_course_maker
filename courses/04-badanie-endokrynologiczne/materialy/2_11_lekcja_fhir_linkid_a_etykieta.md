# 2.11. Taki sam tekst pola nie oznacza tego samego pytania

## Cel
Po tej lekcji użyjesz identyfikatora `linkId`, żeby przypisać fikcyjne odpowiedzi do właściwych pytań, nawet gdy ich etykiety są takie same lub zmieniła się kolejność.

## Teoria
FHIR R5 wymaga unikatowych `linkId` dla pytań i grup w definicji jednego `Questionnaire` (reguła **que-2**). W `QuestionnaireResponse` identyfikator odwołuje odpowiedź do pozycji tego formularza. Widoczny tekst nie pełni tej samej funkcji: pytania w różnych sekcjach mogą mieć identyczny napis. Porównując eksporty, trzeba znać właściwy formularz. Sama zbieżność identyfikatora w dwóch różnych formularzach nie wystarcza do uznania pytań za tożsame.

## Przykład rozwiązany
W fikcyjnym formularzu F1 etykieta „Dodatkowa uwaga” występuje w sekcji pracy jako `uwaga-praca` i w sekcji odpoczynku jako `uwaga-odpoczynek`. Wyeksportowane odpowiedzi mają odwróconą kolejność: najpierw `uwaga-odpoczynek` = „tylko weekend”, potem `uwaga-praca` = „zmienny grafik”. Uwagę przypisujemy po identyfikatorze i właściwej sekcji formularza, nie według kolejności ani napisu.

## Zadanie
W kopii szkoleniowego F1 dwa pola „Kontakt” mają identyfikatory `kontakt-zespol` i `kontakt-organizacja`. W eksporcie jest tylko `kontakt-organizacja` = „biblioteka”. Które pole jest udokumentowane, a które nie? Co zrobisz, jeśli później otrzymasz osobny eksport F2 z identycznym `kontakt-organizacja`, ale nie znasz treści F2?

## Odpowiedź i uzasadnienie
W F1 udokumentowany jest kontakt z organizacją: „biblioteka”. Brak wpisu dla zespołu nie oznacza, że osoba nie zna kontaktu lub że go odmówiła. W F2 sprawdź wskazaną definicję formularza przed porównaniem; identyfikator jest unikatowy w obrębie formularza, nie globalnie. Nie przypisuj odpowiedzi do pola F1 tylko na podstawie wspólnego napisu lub identyfikatora.

Źródła: [HL7 FHIR R5: Questionnaire.item.linkId i que-2](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.linkId) oraz [QuestionnaireResponse.item.linkId](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.item.linkId).

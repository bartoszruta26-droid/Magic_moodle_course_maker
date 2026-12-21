# 2.11. Co zlecono, w ramach czego wykonano i którego kontaktu dotyczy formularz?

**Cel:** rozdziel podstawę formularza, czynność nadrzędną i kontekst spotkania w fikcyjnym zapisie.

## Teoria

W HL7 FHIR R5 pole `QuestionnaireResponse.basedOn` łączy odpowiedzi z planem lub zleceniem, które w całości lub części realizują (`CarePlan` lub `ServiceRequest`). `partOf` wskazuje czynność lub obserwację, w ramach której wykonano formularz (`Procedure` lub `Observation`). `encounter` wskazuje spotkanie, podczas którego powstała odpowiedź lub z którym jest ściśle związana. Formularz zaczęty przed spotkaniem może nadal należeć do jego kontekstu. Zbieżność godziny nie dowodzi takiego powiązania.

## Przykład rozwiązany

Fikcyjna pracownia szkolna dostaje zlecenie Z na zebranie krótkiego formularza przed ćwiczeniem. Uczestnik zaczyna odpowiadać przed spotkaniem S. Dane zostały umyślnie przypisane do S, ale formularz nie jest częścią odrębnej udokumentowanej czynności lub obserwacji. Odpowiedź wskazuje Z przez `basedOn` i S przez `encounter`; nie trzeba sztucznie wpisywać S jako `partOf`.

## Ćwiczenie samodzielne

Zespół ma drugi formularz wypełniany jako część fikcyjnej czynności P. Realizuje on również punkt planu L. Dokumentujący powiązał go jednoznacznie ze spotkaniem K, choć odpowiedzi przesłano po zakończeniu spotkania. Wskaż pola dla P, L i K. Co zrobisz, jeśli w trzecim zapisie widzisz jedynie godzinę formularza i godzinę spotkania, ale brak jasnego powiązania?

## Odpowiedź i uzasadnienie

P (`Procedure`) trafia do `partOf`, L (`CarePlan`) do `basedOn`, K (`Encounter`) do `encounter`. Są to trzy różne relacje. Późniejsze przesłanie nie wyklucza udokumentowanego kontekstu K. W trzecim zapisie sama godzina pozostawia kontekst niepotwierdzony; nie dopisujemy dowolnego spotkania i nie przenosimy go do `basedOn`. To ćwiczenie o dokumentowaniu, nie o ocenie pacjenta.

Źródło: [HL7 FHIR R5, QuestionnaireResponse: Detailed Descriptions](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.basedOn).

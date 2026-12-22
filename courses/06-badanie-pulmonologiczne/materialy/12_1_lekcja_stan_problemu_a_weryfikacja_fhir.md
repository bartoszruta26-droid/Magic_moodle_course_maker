# 12.1. Problem ustąpił czy wcześniejszy zapis został podważony?

**Cel:** w fikcyjnej karcie przekazania opieki odróżnij stan problemu od statusu jego weryfikacji.

## Teoria

W HL7 FHIR R5 rekord `Condition` rozdziela dwa pytania:

- **`clinicalStatus`** opisuje stan odnotowanego problemu, np. `active` (aktywny) lub `resolved` (ustąpił).
- **`verificationStatus`** opisuje status potwierdzenia samego problemu, np. `confirmed` (potwierdzony), `refuted` (podważony przez późniejsze dowody) lub `entered-in-error` (wpis utworzony omyłkowo).

`Resolved` nie oznacza „nigdy tego nie było”. `Refuted` nie oznacza „było i ustąpiło”. Brak opcjonalnego `verificationStatus` nie oznacza ani potwierdzenia, ani wykluczenia. Ćwiczenie polega na odczytaniu podanej treści notatki zespołu, nie na rozpoznawaniu schorzeń.

## Rozwiązany przykład

W fikcyjnej karcie A zespół wcześniej potwierdził problem i teraz odnotował jego ustąpienie. Podsumowanie pary to `clinicalStatus = resolved` oraz `verificationStatus = confirmed`. W karcie B zespół odnotował, że późniejsze dowody podważyły wcześniej rozważany problem. Kluczowy jest `verificationStatus = refuted`; nie opisujemy tego jako ustąpienia potwierdzonego problemu. To dwa różne komunikaty do osoby przejmującej opiekę.

## Samodzielna praktyka

Przyporządkuj właściwe pole i kod do nowych informacji w trzech fikcyjnych zapisach:

1. Zespół potwierdza w notatce, że wcześniej potwierdzony problem nadal jest aktywny.
2. Przy uzgadnianiu dokumentacji stwierdzono, że odrębny rekord w ogóle został utworzony omyłkowo. Nie ma decyzji, że problem ustąpił.
3. Dla innego rekordu widnieje `clinicalStatus = active`, ale nie przekazano pola `verificationStatus`.

Napisz po jednym zdaniu do fikcyjnego podsumowania przekazania. Użyj tylko informacji zawartej w zapisie.

## Odpowiedź i uzasadnienie

1. `clinicalStatus = active`, `verificationStatus = confirmed`: „Potwierdzony problem pozostaje aktywny”.
2. `verificationStatus = entered-in-error`: „Rekord oznaczono jako wpis omyłkowy”. Nie zastępuj tego słowem „ustąpił” ani „wykluczony na podstawie badań”.
3. „Problem zapisano jako aktywny; w otrzymanych danych nie podano statusu weryfikacji”. Aktywność nie zastępuje potwierdzenia.

Źródło: [HL7 FHIR R5, Condition i definicje pól](https://hl7.org/fhir/R5/condition-definitions.html) oraz [Condition, opis zapisu podważonego problemu](https://hl7.org/fhir/R5/condition.html#status). To fragmenty fikcyjnej dokumentacji, nie pełne zasoby gotowe do importu ani wskazówki kliniczne.

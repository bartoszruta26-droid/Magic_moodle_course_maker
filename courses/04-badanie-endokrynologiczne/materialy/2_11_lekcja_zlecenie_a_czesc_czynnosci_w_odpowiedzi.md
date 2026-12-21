# 2.11. Formularz realizuje zlecenie, ale może też być częścią czynności

**Cel:** dobrać w FHIR R5 właściwą relację dla fikcyjnej odpowiedzi na kwestionariusz bez domyślania się wykonanej procedury.

## Teoria

| Pole w `QuestionnaireResponse` | Na jakie pytanie odpowiada? | Przykładowy typ zasobu |
|---|---|---|
| `basedOn` | Jaki plan lub zlecenie realizuje ta odpowiedź w całości lub części? | `ServiceRequest`, `CarePlan` |
| `partOf` | W ramach wykonania jakiej czynności lub obserwacji wypełniono kwestionariusz? | `Procedure`, `Observation` |
| `encounter` | Z jaką wizytą utworzenie odpowiedzi jest ściśle związane? | `Encounter` |

Pola nie są trzema nazwami tej samej relacji. Można je zapisać osobno, jeżeli istnieją odpowiednie powiązania. Sam wpis `basedOn` nie identyfikuje wykonanej procedury ani nie świadczy sam z siebie o ukończeniu całego zlecenia. W R5 relację z wizytą zapisujemy w polu `encounter`.

## Rozwiązany przykład

W fikcyjnym projekcie szkoleniowym istnieje `ServiceRequest/szkol-1` dotyczące zebrania ankiety, `Procedure/proba-2` oznaczająca wykonaną symulację, w której ankietę wypełniono, oraz `Encounter/wizyta-3` powiązana z utworzeniem odpowiedzi. Kolejno wpisujemy te odsyłacze do `basedOn`, `partOf` i `encounter`. Gdyby nie udokumentowano wykonania symulacji, nie można dopisać jej w `partOf` tylko na podstawie zlecenia.

## Zadanie

1. Ankieta Y realizuje część udokumentowanego `CarePlan/plan-y`. Nie wskazano wykonanej czynności ani wizyty. Które pole wypełnisz i czego nie dopiszesz?
2. Ankieta Z została opracowana w ramach `Observation/obserwacja-z` i jest związana z `Encounter/wizyta-z`. Brak danych o zleceniu. Wskaż właściwe pola.
3. Czy można wpisać `Encounter/wizyta-z` w `partOf` w miejsce obserwacji, ponieważ oba rekordy dotyczą tej samej sesji?

## Odpowiedź i uzasadnienie

1. `basedOn` → `CarePlan/plan-y`. Nie dopisuj `partOf` ani `encounter` bez źródła.
2. `partOf` → `Observation/obserwacja-z`; `encounter` → `Encounter/wizyta-z`. Brak zlecenia pozostaw jako brak wpisu w `basedOn`.
3. **Nie.** Odniesienie do obserwacji opisuje udział ankiety w czynności, a odniesienie do wizyty opisuje kontekst odpowiedzi. Typy odniesień i znaczenia tych pól są inne.

To fikcyjne wyciągi do nauki dokumentowania, nie kompletne zasoby FHIR ani wskazówki kliniczne. Źródło: [HL7 FHIR R5: QuestionnaireResponse](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.basedOn).

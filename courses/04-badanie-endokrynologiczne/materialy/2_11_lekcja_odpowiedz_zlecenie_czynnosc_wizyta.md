# 2.11. Zlecenie formularza, wykonana czynność i wizyta

**Cel:** przypisz trzy odsyłacze fikcyjnej odpowiedzi do odpowiednich pól FHIR R5, bez dopisywania związku na podstawie wspólnej daty.

## Teoria

W `QuestionnaireResponse` odsyłacze mogą mówić o trzech różnych rzeczach:

- `basedOn`: jakie zlecenie lub plan jest realizowany przez tę odpowiedź (np. `ServiceRequest`).
- `partOf`: w ramach wykonania której czynności lub obserwacji wypełniono formularz (odpowiednio `Procedure` lub `Observation`).
- `encounter`: z którą wizytą odpowiedź jest powiązana (`Encounter`).

Można zapisać więcej niż jeden związek, jeśli każdy został ustalony. Nie używamy `partOf` zamiast odsyłacza do wizyty. Powiązanie ze zleceniem nie dowodzi samo w sobie, że osobna czynność się odbyła lub że odpowiedź jest kompletna.

## Rozwiązany przykład

W fikcyjnym centrum szkoleniowym formularz uzupełniono na podstawie zlecenia Z-4, jako element ćwiczenia wywiadu P-2, podczas spotkania W-1. Jeżeli rodzaje zapisów to odpowiednio `ServiceRequest`, `Procedure` i `Encounter`, zapis wskazuje Z-4 w `basedOn`, P-2 w `partOf` i W-1 w `encounter`. Każdy odsyłacz odpowiada na inne pytanie.

## Samodzielna praktyka

| Karta | Co odnotowano |
|---|---|
| A | Odpowiedź realizuje zlecenie Z-8 i należy do wizyty W-2. Nie zapisano żadnej wykonanej czynności, której była częścią. |
| B | Odpowiedź zebrano w ramach ćwiczenia P-5. W systemie w tym samym dniu widnieje wizyta W-6, ale bez związku z odpowiedzią. |
| C | Odpowiedź powiązano z wizytą W-7. Brak danych o zleceniu i o czynności. |

Dla każdej karty wskaż pola, które można wypełnić, oraz te, których nie wolno uzupełnić przez analogię. Czy można na tej podstawie orzec, że formularze są kompletne?

### Odpowiedź i uzasadnienie

A: `basedOn = Z-8`, `encounter = W-2`; `partOf` pozostaje bez odsyłacza. B: `partOf = P-5`; zgodna data nie wystarcza do powiązania z W-6, nie podano też zlecenia. C: `encounter = W-7`; nie przenosimy wizyty do pola zlecenia ani wykonanej czynności. Z samych odsyłaczy nie wynika kompletność formularza. To oddzielna ocena odpowiedzi względem użytego kwestionariusza.

Źródło: [HL7 FHIR R5, QuestionnaireResponse: basedOn, partOf i encounter](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.basedOn). Karty są fikcyjnymi opisami metadanych, nie dokumentacją pacjentów ani gotowymi zasobami do importu.

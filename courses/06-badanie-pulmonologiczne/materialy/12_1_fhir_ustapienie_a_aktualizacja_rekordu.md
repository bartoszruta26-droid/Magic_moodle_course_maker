# 12.1. Kiedy ustąpił problem, a kiedy zmienił się rekord?

**Cel:** Rozdzielisz w fikcyjnym przekazaniu opieki datę ustąpienia, datę pierwszego wpisu i datę technicznej aktualizacji.

## Teoria

W HL7 FHIR R5 `Condition.abatement[x]` opisuje to, kiedy problem ustąpił lub przeszedł w remisję. Gdy wiadomo tylko, że stało się to w pewnym oknie, zapis nie powinien wymuszać pozornej dokładności. `Condition.recordedDate` opisuje moment utworzenia tego wpisu o problemie. `meta.lastUpdated` opisuje ostatnią zmianę zasobu w systemie, nie zmianę stanu osoby.

W regule con-3 podanie `abatement[x]` wymaga zgodnego `clinicalStatus`: `inactive`, `resolved` albo `remission`. Odwrotny wniosek nie jest uprawniony: sam status nie podaje daty. Nie uzupełniaj jej dniem przesłania rekordu lub aktualizacji.

## Rozwiązany przykład

W fikcyjnym przekazaniu wpis utworzono 2 marca. Osoba dokumentująca odnotowała, że problem ustąpił między 4 a 6 marca. Zasób zaktualizowano 8 marca ze statusem `resolved`, a 9 marca poprawiono literówkę. W podsumowaniu przekazania zapiszesz „ustąpienie między 4 a 6 marca; pierwszy wpis 2 marca; aktualizacja rekordu 9 marca”. Nie zamieniasz okna ustąpienia na 8. lub 9. marca.

## Zadanie do samodzielnego wykonania

W ćwiczeniu otrzymujesz dwa niezależne rekordy:

| Rekord | Potwierdzony stan w dokumentacji | Pierwszy zapis | Ostatnia aktualizacja |
| --- | --- | --- | --- |
| A | Remisja odnotowana; czas jej rozpoczęcia nie został podany | 5 kwietnia | 12 kwietnia |
| B | Wpis o ustąpieniu 9 kwietnia, ale w danych przekazano status `active` | 5 kwietnia | 12 kwietnia |

Jak opiszesz A? Co zrobisz z rozbieżnością w B? Czy godzina lub data aktualizacji rozwiązuje którąkolwiek wątpliwość?

### Odpowiedź i uzasadnienie

W A możesz odnotować status remisji zgodnie z przekazaną dokumentacją, nie wpisując daty ustąpienia. Data aktualizacji nie dowodzi początku remisji. W B zaznacz rozbieżność i poproś autora dokumentacji o wyjaśnienie: data ustąpienia przy statusie `active` nie spełnia con-3. Nie poprawiaj samodzielnie ani daty, ani statusu na podstawie `meta.lastUpdated`. W obu przypadkach 12 kwietnia mówi tylko o zasobie w systemie.

**Źródła:** HL7 FHIR R5, [`Condition.abatement[x]` i con-3](https://hl7.org/fhir/R5/condition-definitions.html#Condition.abatement_x_), [`Condition.recordedDate`](https://hl7.org/fhir/R5/condition-definitions.html#Condition.recordedDate) oraz [`Meta.lastUpdated`](https://hl7.org/fhir/R5/resource-definitions.html#Meta.lastUpdated). Scenariusze są fikcyjne i uczą dokumentacji, nie podejmowania decyzji klinicznych.

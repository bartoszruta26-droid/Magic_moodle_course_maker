# 12.1. Lekcja: ten sam numer w dwóch rejestrach nie identyfikuje tego samego dokumentu

**Cel:** odróżnić identyfikator dokumentu nadany przez rejestr od adresowania zasobu FHIR i ocenić, czy dwa odsyłacze wskazują ten sam identyfikator biznesowy.

## Teoria

W HL7 FHIR R5 pole **DocumentReference.identifier** przechowuje identyfikatory biznesowe dokumentu. **Identifier.system** określa przestrzeń numeracji, a **Identifier.value** wartość w tej przestrzeni. Przy porównywaniu lokalnych numerów sprawdzamy oba pola, nie sam napis w value. **DocumentReference.id** identyfikuje konkretny zasób FHIR na danym serwerze. Dwa serwery mogą użyć tego samego lokalnego id dla różnych zasobów lub nadać różne id odsyłaczom do tego samego dokumentu. Potwierdzenie zgodności pary identyfikatorów nie jest dowodem zgodności bajtów załącznika ani prawa do odczytu.

## Przykład rozwiązany

Fikcyjny odsyłacz na serwerze A ma id **41** i identyfikator **https://example.invalid/rejestr-polnoc | 024**. Na serwerze B odsyłacz ma id **85**, ale tę samą parę identyfikatora. Można odnotować zgodność zgłoszonych identyfikatorów biznesowych mimo innych id. Trzeci odsyłacz ma **https://example.invalid/rejestr-poludnie | 024**. Sam napis 024 nie łączy go z pierwszą parą.

## Zadanie do samodzielnego wykonania

W ćwiczeniu zapisano:

| Karta | Serwer FHIR | id zasobu | Przestrzeń numeracji | Wartość |
|---|---|---|---|---|
| P | A | 17 | rejestr-szkoly | 007 |
| Q | B | 17 | rejestr-poradni | 007 |
| R | B | 92 | rejestr-szkoly | 007 |
| S | B | 93 | nie podano | 007 |

Skróty nazw rejestrów zastępują w tabeli fikcyjne adresy system. Które karty mają tę samą znaną parę system–value? Czy wspólne id 17 wystarcza do powiązania P i Q? Co zapiszesz o S?

## Odpowiedź i uzasadnienie

**P i R** mają tę samą parę. **P i Q** mają id o tej samej postaci, ale na różnych serwerach, i różne przestrzenie numeracji. Dla **S** zapisz: „Wartość 007, przestrzeń numeracji nieznana; zgodność z P lub R niepotwierdzona”. Nie uzupełniaj system domyślną nazwą i nie usuwaj początkowych zer bez udokumentowanej reguły rejestru.

Źródła: [HL7 FHIR R5, DocumentReference.identifier](https://hl7.org/fhir/R5/documentreference-definitions.html#DocumentReference.identifier) i [definicja Identifier.system](https://hl7.org/fhir/R5/datatypes-definitions.html#Identifier.system). Materiał operuje wyłącznie fikcyjnymi zapisami.

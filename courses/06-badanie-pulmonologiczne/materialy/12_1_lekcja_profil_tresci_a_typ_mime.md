# 12.1. Ten sam typ pliku, inny profil treści dokumentu

**Cel:** rozróżnij typ MIME załącznika od deklaracji profilu jego treści i wskaż, co trzeba sprawdzić przed automatycznym importem.

## Teoria

W FHIR R5 pole `DocumentReference.content.attachment.contentType` mówi, jakiego rodzaju dane ma odczytać program, np. `application/fhir+json`. Pole `DocumentReference.content.profile` wskazuje dodatkową strukturę lub reguły, z którymi deklarowana jest zgodność. Dla treści FHIR może wskazywać kanoniczny adres definicji profilu. Dwa pliki o tym samym MIME można otworzyć tym samym parserem, ale ich zawartość może podlegać innym regułom. Sama deklaracja profilu nie jest wynikiem walidacji.

## Rozwiązany przykład

Dwa fikcyjne odsyłacze mają `contentType = application/fhir+json`. Pierwszy deklaruje profil ćwiczeniowy `RaportSpaceru`, drugi `DziennikSamopoczucia`. Importer skonfigurowano na `RaportSpaceru`. Wspólny MIME pozwala oba pliki przekazać parserowi JSON, ale nie wystarcza do wybrania obu do importu raportów marszu. Pierwszy jest kandydatem do walidacji względem właściwego profilu; drugi deklaruje inny profil.

## Zadanie samodzielne

Importer raportów w szkoleniowym systemie wymaga deklaracji profilu `RaportSpaceru` i pozytywnej walidacji według tego profilu. Oceń trzy fikcyjne pozycje:

| Pozycja | Typ MIME | Deklaracja profilu | Wynik walidacji |
| --- | --- | --- | --- |
| A | `application/fhir+json` | `RaportSpaceru` | Brakuje wymaganego pola |
| B | `application/fhir+json` | Brak | Nie wykonano |
| C | `application/fhir+json` | `RaportSpaceru` | Zgodny |

Która pozycja spełnia oba warunki importera? Co można uczciwie napisać o plikach A i B?

## Odpowiedź i uzasadnienie

Tylko **C** spełnia oba warunki. **A** deklaruje właściwy profil, ale go nie spełnia według walidatora. O **B** wiemy, jaki MIME zadeklarowano; nie potwierdzono zgodności z wymaganym profilem. Brak deklaracji nie dowodzi uszkodzenia pliku, a polityka tego ćwiczenia nie jest ogólnym wymaganiem FHIR. Żaden wynik walidacji struktury nie potwierdza jeszcze poprawności merytorycznej dokumentu.

## Źródło i zakres

[HL7 FHIR R5, DocumentReference.content.profile](https://hl7.org/fhir/R5/documentreference-definitions.html#DocumentReference.content.profile) oraz [Attachment.contentType](https://hl7.org/fhir/R5/datatypes-definitions.html#Attachment.contentType). Nazwy profili są fikcyjnymi skrótami, nie identyfikatorami stosowanymi w rzeczywistych systemach. Ćwiczenie nie dotyczy diagnozy ani dostępu do danych.

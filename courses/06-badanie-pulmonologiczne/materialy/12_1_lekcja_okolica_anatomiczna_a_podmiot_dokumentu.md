# 12.1. Dokumentacja: okolica anatomiczna a podmiot dokumentu

**Cel:** rozróżnisz podmiot dokumentu od opisanej w nim okolicy anatomicznej i odnotujesz brak danych bez zgadywania.

## Teoria

W HL7 FHIR R5 pole `DocumentReference.subject` odpowiada na pytanie „kogo lub czego dotyczy dokument?”. Pole `DocumentReference.bodySite` odpowiada na inne pytanie: „jakie struktury anatomiczne dokument obejmuje?”. Okolicę można przedstawić jako pojęcie albo wskazać przez odwołanie do zasobu `BodyStructure`. Metadane okolicy pomagają porządkować dokumenty, ale nie stwierdzają obecności choroby. Brak pola `bodySite` nie oznacza, że w samym dokumencie nie opisano anatomii.

## Rozwiązany przykład

W fikcyjnym indeksie widnieje `subject = Patient/demo-01`, a w `bodySite` zapisano pojęcie „płuco prawe”. Wiemy, kogo dotyczy dokument i jaką okolicę oznaczono w indeksie. Nie wiemy, jaki jest wynik badania ani czy dokument obejmuje również inne okolice. Do tego potrzebna jest jego treść.

## Zadanie samodzielne

Dwa fikcyjne odsyłacze mają identyczne `subject = Patient/demo-02`. W odsyłaczu A `bodySite` wskazuje `BodyStructure/demo-lewe`, opisane w tym ćwiczeniu jako „płuco lewe”. W odsyłaczu B pola `bodySite` nie ma. Który możesz wskazać na podstawie tych metadanych w spisie dokumentów oznaczonych jako dotyczące lewego płuca? Jak zaznaczysz B?

## Odpowiedź i uzasadnienie

**A** można wskazać po sprawdzeniu, że odwołanie prowadzi do struktury opisanej jako płuco lewe. Przy **B** zapisz „okolicy nie oznaczono w metadanych”. Nie kopiuj okolicy z A: wspólny podmiot nie dowodzi wspólnej okolicy. Nie nazywaj też B wynikiem ujemnym. Przykład służy wyłącznie nauce dokumentacji i nie wykorzystuje danych pacjentów.

Źródło: [HL7 FHIR R5, definicje pól DocumentReference](https://hl7.org/fhir/R5/documentreference-definitions.html#DocumentReference.bodySite).

# 12.1. Nowy plik: zastąpienie, dopisek czy zmiana formatu?

**Cel:** nazwać relację między dwoma fikcyjnymi zapisami i wskazać kierunek odsyłacza. Ćwiczenie dotyczy dokumentacji, nie interpretacji wyniku.

## Teoria

W HL7 FHIR R5 pole `DocumentReference.relatesTo` mówi, jak dokument opisany przez bieżący odsyłacz wiąże się z dokumentem wskazanym w `target`. Kod `replaces` oznacza logiczne zastąpienie dokumentu docelowego. `appends` oznacza dodanie informacji: do zrozumienia dopisku potrzebny jest również dokument, do którego się odnosi. `transforms` oznacza wykonanie przekształcenia, np. przeniesienie tej samej treści do innego formatu. Data pliku nie rozstrzyga, która zaszła relacja.

## Przykład rozwiązany

Fikcyjna karta ćwiczenia A zawiera spis obserwacji. Plik B dodaje wyłącznie warunki rejestracji, bez powtarzania spisu. B ma relację `appends` do A, więc A jest `target` w odsyłaczu B. W samym B brakuje spisu i nie należy traktować go jako kompletnego zamiennika. Jeżeli plik C jest jedynie konwersją A z tekstu do PDF, to C ma relację `transforms` do A i sam fakt konwersji nie oznacza nowego pomiaru.

## Ćwiczenie samodzielne

- D1 to pierwotna fikcyjna karta sesji.
- D2 jest pełną kartą w tym samym formacie, która zgodnie z podpisem autora zastępuje D1 z powodu poprawionej jednostki.
- D3 zawiera jedynie dodatkową informację, w jakich warunkach powstał zapis D2.
- D4 zawiera treść D2 w formacie dostosowanym do druku, bez zmian danych.

Dla D2, D3 i D4 podaj po jednej parze: kod relacji i identyfikator dokumentu docelowego. Powiedz też, czy można poprawnie odczytać dopisek D3 bez D2.

## Odpowiedź i uzasadnienie

D2: `replaces → D1`; D3: `appends → D2`; D4: `transforms → D2`. Dopisek D3 nie odtwarza treści karty, więc należy go czytać z D2. Relacja nie potwierdza, że odbiorca przeczytał zapis ani że pierwotny plik usunięto z archiwum.

Źródła: [HL7 FHIR R5, DocumentReference.relatesTo](https://hl7.org/fhir/R5/documentreference-definitions.html#DocumentReference.relatesTo) oraz [kody relacji dokumentów](https://hl7.org/fhir/R5/codesystem-document-relationship-type.html).

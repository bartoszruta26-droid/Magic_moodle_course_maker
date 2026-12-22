# 3.10 · Definicja pomiaru to nie zlecenie jego wykonania

**Cel:** rozdzielisz w fikcyjnym rekordzie FHIR odsyłacz do definicji obserwacji i odsyłacz do zlecenia.

## Teoria

W HL7 FHIR R5 pole `Observation.instantiates[x]` wskazuje `ObservationDefinition`: definicję, według której zapisano obserwację w całości lub części. Może przyjąć postać `instantiatesCanonical` lub `instantiatesReference`. To dwie reprezentacje jednego pola, nie miejsca na dwa jednoczesne odsyłacze.

`Observation.basedOn` wskazuje plan, propozycję lub zlecenie, które obserwacja realizuje w całości albo części. Przykładowym celem odsyłacza jest `ServiceRequest`. Sama definicja nie potwierdza zlecenia. Sam odsyłacz do zlecenia nie wskazuje wersji definicji pomiaru.

## Rozwiązany przykład

W pracowni szkoleniowej trzy zespoły używają definicji D1 do zapisu odczytów z papierowego modelu. Zespół A wykonuje zadanie na podstawie zlecenia R1. Jego rekord może mieć `instantiatesReference → ObservationDefinition/D1` i `basedOn → ServiceRequest/R1`. Zespół B ma zlecenie R2. W zapisie B zmienia się odsyłacz do zlecenia, choć definicja D1 pozostaje ta sama.

## Zadanie

W fikcyjnym eksporcie jest obserwacja X z odsyłaczem `basedOn → ServiceRequest/R7`. Osobne dane źródłowe pozwalają potwierdzić, że X oparto na definicji D3. Program wpisał D3 do drugiej pozycji `basedOn`. Jak poprawisz przypisanie? Czy wypełnisz równocześnie `instantiatesCanonical` i `instantiatesReference`, jeśli oba wskazują D3? Co można stwierdzić o zleceniu obserwacji Y, w której widnieje jedynie odsyłacz do definicji D3?

## Odpowiedź i uzasadnienie

1. Zostaw `ServiceRequest/R7` w `basedOn`. Usuń z tego pola definicję D3. Zapisz ją jako `instantiatesReference → ObservationDefinition/D3` albo użyj jej znanego adresu kanonicznego w `instantiatesCanonical`.
2. Wybierz jedną wersję pola. W FHIR R5 `instantiates[x]` może wystąpić najwyżej raz.
3. Dla Y wiadomo, że zapis wskazuje D3. Nie ma odsyłacza do zlecenia, więc z samego rekordu nie można rozstrzygnąć, czy zlecenia nie było, czy go nie zapisano w tym polu.

Źródło: [HL7 FHIR R5, Observation, definicje pól instantiates[x] i basedOn](https://hl7.org/fhir/R5/observation-definitions.html#Observation.instantiates_x_). Ćwiczenie dotyczy struktury danych, nie interpretacji klinicznej.

# 3.10. Próbka nie jest miejscem badania na ciele

**Cel:** odróżnić odsyłacz do próbki, jej miejsce pobrania i miejsce bezpośredniej obserwacji.

## Teoria
W FHIR R5 `Observation.specimen` wskazuje próbkę używaną w obserwacji. Miejsce anatomiczne pobrania tej próbki, jeśli zostało udokumentowane, opisuje `Specimen.collection.bodySite` w jej własnym rekordzie. W bezpośredniej obserwacji na ciele miejsce badania może opisywać `Observation.bodySite`, jeśli nie wynika już z kodu obserwacji. Te pola nie są trzema sposobami zapisania tej samej informacji.

## Przykład rozwiązany
W fikcyjnej dokumentacji zapis A to obserwacja na próbce S4. W rekordzie S4 opisano pobranie z lewego przedramienia. Zapis B to osobna obserwacja skóry prawego przedramienia bez próbki. W A odsyłacz S4 należy do `Observation.specimen`; lewe przedramię jest miejscem pobrania w S4. W B prawe przedramię jest miejscem samego badania, a nie odsyłaczem do próbki. Wspólny kontakt nie daje podstaw do przepisania strony z jednego zapisu do drugiego.

## Zadanie
Zapis C odsyła do próbki S9; w udostępnionym rekordzie brakuje miejsca jej pobrania. W tym samym kontakcie zapis D opisuje bezpośredni pomiar z miejscem „prawy palec”. Czy uzupełnisz miejsce pobrania próbki z D? Zapisz krótko, co można raportować o C i D.

## Odpowiedź i uzasadnienie
Nie. W C można potwierdzić odsyłacz do S9, ale miejsce pobrania jest w dostępnym zapisie nieudokumentowane. W D „prawy palec” określa miejsce tego pomiaru, nie pobrania S9. Zgodność kontaktu i numeru rekordu osoby nie tworzy brakującego związku. Miejsce można uzupełnić dopiero z wiarygodnego zapisu pobrania.

Ćwiczenie dotyczy dokumentacji, nie pobierania próbek ani rozpoznania. [HL7 FHIR R5: Observation](https://hl7.org/fhir/R5/observation-definitions.html#Observation.specimen), [Specimen.collection.bodySite](https://hl7.org/fhir/R5/specimen-definitions.html#Specimen.collection.bodySite).

# 3.10 · Pomiar zrealizował zlecenie, ale był częścią zdarzenia

**Cel:** przypiszesz osobno odsyłacz do zlecenia, zdarzenia nadrzędnego i kontaktu, w którego kontekście zapisano obserwację.

## Teoria

W HL7 FHIR R5 `Observation.basedOn` wskazuje plan lub zlecenie realizowane przez obserwację. `Observation.partOf` wskazuje większe zdarzenie, którego obserwacja jest wykonaną częścią, np. `Procedure`. `Observation.encounter` wskazuje kontakt, w którym wykonano obserwację lub z którym jest ona ściśle związana. Te trzy odsyłacze odpowiadają na różne pytania. Nie wybiera się pola na podstawie tego, że w trzech rekordach powtarza się numer lub nazwa.

## Rozwiązany przykład

Fikcyjne ćwiczenie R1 zostało zlecone przez prowadzącego. Student wykonał w ramach zdarzenia P1 kilka odczytów z modelu. Odbyło się to podczas kontaktu E1. Zapis jednego odczytu może wskazać `basedOn → ServiceRequest/R1`, `partOf → Procedure/P1` i `encounter → Encounter/E1`. Pierwszy odsyłacz wyjaśnia, które zlecenie realizowano; drugi, do czego należał wykonany krok; trzeci, w jakim kontakcie to zapisano.

## Zadanie

Karta obserwacji X wskazuje `ServiceRequest/R4` w `basedOn` i `Encounter/E7` w `encounter`. W wyciągu brakuje `partOf`. Osobny wiarygodny zapis potwierdza, że X była elementem `Procedure/P8`. Karta Y ma ten sam kontakt E7, ale nie wiadomo, czy była częścią P8.

1. Gdzie dopiszesz P8 dla X?
2. Czy trzeba wtedy usunąć R4 lub E7?
3. Czy można dopisać P8 także do Y tylko dlatego, że oba pomiary mają E7?

## Odpowiedź i uzasadnienie

1. Do `Observation.partOf`, ponieważ P8 jest zdarzeniem nadrzędnym, którego X jest częścią.
2. Nie. R4 nadal wskazuje realizowane zlecenie, a E7 kontakt. To nie są duplikaty odsyłacza P8.
3. Nie. Jeden kontakt może obejmować kilka odrębnych działań. Wspólne E7 nie dowodzi przynależności Y do P8. Zachowaj brak tej informacji, dopóki nie zweryfikujesz powiązania w zapisie źródłowym.

Źródło: [HL7 FHIR R5, Observation: basedOn, partOf i encounter](https://hl7.org/fhir/R5/observation-definitions.html#Observation.partOf). Ćwiczenie dotyczy fikcyjnej dokumentacji, nie interpretacji klinicznej ani wykonywania badań.

# 12.6. Wspólny epizod opieki nie czyni jednej wizyty częścią drugiej

**Cel:** w fikcyjnej karcie rozpoznasz dwa rodzaje powiązań kontaktu i nie utworzysz relacji nadrzędnej na podstawie samego kalendarza.

## Teoria

W HL7 FHIR R5 pole `Encounter.episodeOfCare` pozwala powiązać kontakt z epizodem opieki, który grupuje powiązane kontakty. Pole `Encounter.partOf` wskazuje inny **kontakt**, którego dany kontakt jest częścią organizacyjnie albo w czasie. Epizod i kontakt to różne rodzaje zapisów. Wspólny epizod nie ustanawia hierarchii między kontaktami; także częściowe nakładanie godzin nie wystarcza do przypisania takiej relacji bez informacji o organizacji opieki.

## Przykład rozwiązany

Fikcyjny program oznaczono jako epizod E1. Kontakt A w poniedziałek i kontakt B w czwartek należą do E1. Oba mogą wskazać E1 przez `episodeOfCare`, ale nie ma dowodu, że B jest częścią A. Osobny zapis A1, wyraźnie wydzielony jako część poniedziałkowego kontaktu A, wskazuje A przez `partOf`.

## Zadanie samodzielne

- Kontakt K1: 10:00–10:40, przypisany do epizodu E2.
- Kontakt K2: 10:15–10:30, także przypisany do E2. Organizacyjny opis nie wskazuje relacji nadrzędnej.
- Kontakt K3: opisany wprost jako część K1. W danych ćwiczenia nie podano bezpośredniego odnośnika K3 do epizodu.

Dla każdego zapisz potwierdzone powiązanie. Czy K2 można przypisać do K1 tylko dlatego, że godziny się mieszczą? Czy dla K3 można potwierdzić istnienie bezpośredniego pola `episodeOfCare` z tych danych?

## Odpowiedź i uzasadnienie

K1 i K2 mają `episodeOfCare → E2`. K3 ma `partOf → K1`. Z czasu K2 nie wynika relacja `partOf`. Dla K3 można opisać kontekst pośrednio przez K1, ale nie można twierdzić, że zapisano bezpośredni odnośnik do E2. Ćwiczenie dotyczy jakości dokumentacji organizacyjnej, nie interpretacji klinicznej.

Źródło: [HL7 FHIR R5 — Encounter, definicje pól](https://hl7.org/fhir/R5/encounter-definitions.html#Encounter.episodeOfCare).

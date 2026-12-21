# 12.1. Zarezerwowany termin to nie odbyta wizyta

**Cel:** rozróżnisz odniesienie do terminu i do kontaktu z opieką w fikcyjnych metadanych dokumentu, nie przypisując zdarzeń, których karta nie potwierdza.

## Teoria

W HL7 FHIR R5 pole DocumentReference.context może odsyłać m.in. do Appointment, Encounter albo EpisodeOfCare. **Appointment** opisuje umawianie i rezerwację terminu. Status booked potwierdza rezerwację, nie wykonanie badania. **Encounter** opisuje kontakt związany z opieką; sam odsyłacz nie mówi, czy kontakt zakończono, dlatego sprawdzamy status powiązanego zasobu. Nawet status completed nie potwierdza wykonania każdej czynności z planu. Do potwierdzenia konkretnego badania potrzebny jest odpowiedni zapis o tej czynności lub wyniku.

## Rozwiązany przykład

Karta szkoleniowa ma w context wyłącznie Appointment/a17, status booked. Pole DocumentReference.date mówi, kiedy utworzono odsyłacz. Bez dalszych informacji poprawny zapis brzmi: „Karta jest powiązana z zarezerwowanym terminem; z tych metadanych nie wynika, czy wizyta albo planowane badanie się odbyły”. Nie zapisujemy „pacjent nie przyszedł” tylko dlatego, że karta nie ma powiązanego Encounter.

## Zadanie

Porównaj trzy fikcyjne karty dokumentacji. W żadnej nie udostępniono osobnego potwierdzenia, że wykonano pomiar.

| Karta | Dostępne powiązanie w context | Status podany przez źródło |
|---|---|---|
| A | Appointment/a1 | booked |
| B | Encounter/e2 | completed |
| C | Encounter/e3 | powiązanego rekordu nie udostępniono |

Dla każdej napisz jedno zdanie o tym, co jest potwierdzone. Która karta pozwala stwierdzić, że planowany pomiar wykonano?

## Odpowiedź i uzasadnienie

- **A:** „Potwierdzono zarezerwowany termin, nie odbycie wizyty”. Status dotyczy rezerwacji.
- **B:** „Powiązany rekord oznacza wizytę jako zakończoną”. Status wizyty nie opisuje każdego składowego pomiaru.
- **C:** „Karta wskazuje wizytę, ale jej statusu nie zweryfikowano”. Sam identyfikator nie pozwala zastąpić brakującego statusu słowem „zakończona” ani „odwołana”.
- **Żadna** karta nie potwierdza wykonania planowanego pomiaru. Takie zdanie wymaga dodatkowego źródła.

Źródła: [HL7 FHIR R5: DocumentReference.context](https://hl7.org/fhir/R5/documentreference-definitions.html#DocumentReference.context) · [HL7 FHIR R5: Appointment Statuses and Encounters](https://hl7.org/fhir/R5/appointment.html#status).

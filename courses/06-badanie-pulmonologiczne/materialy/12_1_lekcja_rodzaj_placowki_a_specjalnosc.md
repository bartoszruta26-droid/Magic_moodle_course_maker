# 12.1. Dokumentacja: rodzaj placówki a specjalność

**Cel:** rozdzielisz informację o rodzaju miejsca udzielenia świadczenia od informacji o specjalności, w której powstał dokument.

## Teoria

W HL7 FHIR R5 pole `DocumentReference.facilityType` opisuje rodzaj placówki, w której odbył się kontakt z pacjentem. Pole `practiceSetting` opisuje tło praktyki, w której powstała treść, często specjalność. Nie można wywnioskować specjalności z samego rodzaju placówki ani nazwy konkretnej placówki z samej specjalności. Oba pola są opcjonalne. Ćwiczenie dotyczy odsyłaczy bez `context`. Przy powiązaniu z wizytą sprawdź reguły `docRef-1` i `docRef-2`: wyrażenia walidacyjne ostrzegają przed powtarzaniem tych pól, gdy `context` wskazuje rozpoznany zasób `Encounter`.

## Rozwiązany przykład

W fikcyjnej karcie zapisano, że kontakt odbył się w poradni ambulatoryjnej, a treść powstała w ramach pulmonologii. **Poradnia ambulatoryjna** jest rodzajem placówki, **pulmonologia** opisuje specjalność. Drugi dokument może dotyczyć tej samej specjalności, lecz pochodzić z kontaktu w szpitalu. Wtedy filtr rodzaju placówki odróżni wpisy, a filtr specjalności wybierze oba.

## Zadanie

Odsyłacz A zawiera tylko rodzaj placówki „szpital”. Odsyłacz B zawiera „poradnia ambulatoryjna” i „pulmonologia”. Nie masz dodatkowych danych. Który odsyłacz wyświetlisz w filtrze „pulmonologia”? Co wyświetlisz przy rodzaju placówki i specjalności A, aby nie pomylić braku oznaczenia z wynikiem ujemnym?

## Odpowiedź i uzasadnienie

B ma jawnie oznaczoną pulmonologię. Dla A podaj rodzaj „szpital” i **„specjalność nieoznaczona”**. Nie klasyfikuj A jako „inna specjalność” tylko dlatego, że pole jest puste. Fikcyjne etykiety są opisem dydaktycznym, nie kodami terminologicznymi ani wnioskiem klinicznym.

Źródło: [HL7 FHIR R5, DocumentReference: facilityType i practiceSetting](https://hl7.org/fhir/R5/documentreference-definitions.html#DocumentReference.facilityType).

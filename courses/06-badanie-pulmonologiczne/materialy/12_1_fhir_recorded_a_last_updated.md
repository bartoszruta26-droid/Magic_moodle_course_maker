# 12.1. Rejestracja czynności a ostatnia zmiana rekordu

**Cel:** Ułóż oś czasu dokumentacji bez podstawiania technicznej chwili aktualizacji za chwilę rejestracji czynności.

## Teoria
FHIR R5 rozróżnia czas czynności w `Provenance.occurred[x]`, chwilę jej zarejestrowania w `Provenance.recorded` i chwilę ostatniej zmiany danego zasobu w `meta.lastUpdated`. To ostatnie pole odczytuj z właściwego zasobu: inna może być aktualizacja rekordu pochodzenia, a inna aktualizacja wyniku, którego on dotyczy. Sam późniejszy znacznik nie mówi, które pole treści się zmieniło.

## Przykład rozwiązany
W fikcyjnym materiale szkolnym opracowanie notatki zakończono o 10:10. `Provenance.recorded` ma 10:22, `Provenance.meta.lastUpdated` ma 11:05, a `Observation.meta.lastUpdated` ma 11:30. Między zakończeniem czynności a jej rejestracją minęło 12 minut. Nie zastępuj tego odstępu 55 lub 80 minutami. Znaczniki 11:05 i 11:30 dotyczą różnych rekordów; bez historii zmian nie wskazują, co zmieniono.

## Ćwiczenie samodzielne
Wyciąg ze szkolnego systemu podaje: `Provenance.recorded` 14:06, `Provenance.meta.lastUpdated` 14:42, a `Observation.meta.lastUpdated` 14:19. Pole `occurred[x]` nie jest pokazane. Wszystkie godziny są tego samego dnia i w tej samej strefie.
1. O ile późniejsza jest pokazana aktualizacja rekordu pochodzenia niż chwila rejestracji?
2. Czy można policzyć opóźnienie rejestracji względem samej czynności?
3. Czy 14:19 dowodzi zmiany wartości wyniku lub wykonania nowego badania?

## Odpowiedź i uzasadnienie
1. O **36 minut**; porównano dwa pola rekordu pochodzenia, nie czas pomiaru.
2. **Nie.** Czas czynności nie jest ustalony z tego wyciągu. Nie zastępuj go godziną drugiego rekordu.
3. **Nie.** 14:19 to metadana zmiany zasobu Observation; do ustalenia zmienionych danych potrzeba porównania wersji lub innego potwierdzonego śladu.

Źródła: [HL7 FHIR R5: Provenance](https://hl7.org/fhir/R5/provenance-definitions.html#Provenance.recorded), [HL7 FHIR R5: Meta.lastUpdated](https://hl7.org/fhir/R5/resource-definitions.html#Meta.lastUpdated). Przykłady nie zawierają danych pacjentów.

# 12.6. Planowana czynność a powiązany zapis wykonania

**Cel:** rozpoznaj, co w szkolnym planie FHIR opisuje zamierzenie, a co odsyła do zdarzenia, i nie uznawaj braku zapisu za dowód braku czynności.

## Teoria

W HL7 FHIR R5 pole `CarePlan.activity.plannedActivityReference` odsyła do szczegółów planowanej czynności, np. zlecenia. `CarePlan.activity.performedActivity` identyfikuje czynność wykonaną, np. przez odsyłacz do zapisu zdarzenia. W polu `progress` można zapisać notatkę o postępie. Te informacje odpowiadają na różne pytania. Sam plan nie potwierdza wykonania; sama notatka w widocznym wykazie nie zastępuje niezależnego odczytu powiązanego zdarzenia, gdy właśnie tego wymaga audyt.

## Przykład rozwiązany

Fikcyjna pracownia szkolna chce przekazać uczestnikom papierową instrukcję odczytu wykresów. Zlecenie Z opisuje planowaną prezentację. Po prezentacji powstaje rekord zdarzenia E z jej oznaczeniem. W planie Z należy do `plannedActivityReference`, a E do `performedActivity`. Notatka „uzupełniono objaśnienia legendy” może opisywać postęp; nie zamienia Z w zdarzenie E.

## Ćwiczenie samodzielne

- Plan A ma dwa wpisy ze zleceniami Z1 i Z2. Przy Z1 istnieje odsyłacz do zdarzenia E1, które po odczycie opisuje faktyczne wykonanie. Przy Z2 widnieje tylko notatka „termin uzgodniony”.
- Plan B ma odsyłacz do zdarzenia E2. System chwilowo nie pozwala odczytać tego rekordu.

Policz liczbę zaplanowanych wpisów w A i liczbę wykonanych czynności potwierdzonych w A na podstawie odczytu zdarzenia. Jak opiszesz Z2 i E2, by nie przypisać im błędnego stanu?

## Odpowiedź i uzasadnienie

W A są **dwa** wpisy planowane i **jeden** z odczytanym potwierdzeniem wykonania. Dla Z2 wiadomo, że uzgodniono termin; wykonania nie potwierdzono. Dla E2 wiadomo, że odsyłacz istnieje, lecz jego treść pozostaje nieodczytana. „Nie potwierdzono” w obu przypadkach nie oznacza „nie wykonano”. Opis dotyczy fikcyjnego przepływu edukacyjnego, nie planowania leczenia.

Źródło: [HL7 FHIR R5, CarePlan: opis pól activity](https://hl7.org/fhir/R5/careplan-definitions.html#CarePlan.activity.performedActivity).

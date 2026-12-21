# 2.11. Lekcja: definicja pola, kod pojęcia i identyfikator pytania w FHIR R5

**Cel:** rozpoznać, kiedy użyć odsyłacza do definicji danych, kiedy podać kod pojęcia i jak powiązać odpowiedź z właściwym pytaniem.

## Teoria

W formularzu FHIR R5 (**Questionnaire**) element **item.definition** jest opcjonalnym URI (0..1). Prowadzi do wspólnej definicji danych: do **ObservationDefinition** albo do **ElementDefinition** w zasobie **StructureDefinition**. W tym drugim przypadku część po znaku # wskazuje identyfikator elementu. Gdy fragmentu brak, odsyłacz wskazuje na definicję korzenia, a nie na dowolne pole z wnętrza struktury.

**item.code** opisuje pojęcie w terminologii, gdy taki kod jest dostępny. **item.linkId** odróżnia pytanie w konkretnym formularzu i łączy je z odpowiednią pozycją odpowiedzi. Wspólna definicja pozwala opisać ten sam typ danych w więcej niż jednym formularzu, ale nie identyfikuje konkretnej odpowiedzi.

## Przykład rozwiązany

Fikcyjny formularz A ma pytanie z linkId **czas-a**, formularz B ma odpowiadające pytanie **czas-b**. Oba używają definicji `https://example.invalid/fhir/StructureDefinition/Notatka#Notatka.czasZdarzenia`. Fragment wskazuje konkretnie na element **Notatka.czasZdarzenia**. Jeśli formularz B zawiera odpowiedź, powiązanie w jego QuestionnaireResponse używa **czas-b**, a nie URI definicji. Nie trzeba wymyślać kodu terminologicznego, jeśli go nie ustalono.

## Zadanie do samodzielnego wykonania

W formularzu C są pytania **poczatek** i **koniec**. Każde ma korzystać z tej samej definicji elementu **Notatka.czasZdarzenia**. W projekcie pierwsze pytanie ma pełen URI z przykładu, a drugie tylko `https://example.invalid/fhir/StructureDefinition/Notatka`.

1. Czy oba odsyłacze wskazują to samo?
2. Jak poprawić drugi odsyłacz, zachowując możliwość rozróżnienia odpowiedzi?
3. Czy samo powielenie definicji dopisuje brakujący kod pojęcia?

## Odpowiedź i uzasadnienie

1. **Nie.** Krótszy URI wskazuje definicję korzenia, a pełny URI wskazuje pole o podanym identyfikatorze.
2. Do drugiego URI dopisz **#Notatka.czasZdarzenia**. Pozostaw odrębne **poczatek** i **koniec** jako linkId; wspólny URI nie zastępuje żadnego z nich.
3. **Nie.** Odsyłacz to nie kod terminologiczny. HL7 dopuszcza zaczerpnięcie kodu z podlinkowanej definicji, jeśli jest w niej ustalony, lecz sam URI nie potwierdza jego istnienia.

Źródło: [HL7 FHIR R5, szczegółowe definicje Questionnaire](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.definition). Nazwy i adresy są fikcyjne. Lekcja dotyczy dokumentacji, nie interpretacji klinicznej.

# 12.1. Historia przebiegu wizyty a techniczna historia wersji

**Cel:** Odróżnisz czas zdarzenia podczas fikcyjnej wizyty od czasu utworzenia lub zmiany wpisu w systemie.

## Teoria

W FHIR R5 bieżący zasób `Encounter` przechowuje najnowszy opis wizyty. `EncounterHistory` może zapisywać istotne etapy lub zmiany przebiegu, np. przeniesienie między jednostkami. Pole `actualPeriod` wiąże zestaw danych historii z rzeczywistym okresem. Techniczna historia `_history` pokazuje kolejne wersje zasobu. Powstanie nowej wersji może odzwierciedlać zdarzenie, późniejsze uzupełnienie albo korektę literówki. Nie jest samo w sobie kolejnym zdarzeniem w przebiegu wizyty.

## Rozwiązany przykład

W fikcyjnym centrum szkoleniowym uczestnik zmienił salę o 11:10, ale informację uzupełniono w systemie o 11:45. Czas przebiegu to **11:10**, a czas zmiany zapisu to **11:45**. Jeżeli o 11:50 poprawiono w systemie błędny numer sali, pojawiła się kolejna wersja, lecz nie mamy podstaw do wniosku, że uczestnik przeniósł się wtedy jeszcze raz.

## Zadanie samodzielne

System pokazuje trzy kolejne wersje: v1 utworzona o 09:00, v2 zapisana o 10:00, v3 zapisana o 10:07. Uzupełniony zapis `EncounterHistory` wskazuje rozpoczęcie etapu o 09:20, a notatka robocza stwierdza, że w v3 poprawiono literówkę. Którą godzinę przyjmiesz jako początek etapu? Czy trzy wersje dowodzą, że uczestnik przeszedł trzy etapy?

### Odpowiedź i uzasadnienie

Początek etapu według zapisu przebiegu to **09:20**. Godziny 10:00 i 10:07 opisują aktualizacje systemu. Trzy wersje nie dowodzą trzech etapów, a v3 ma opis korekty tekstowej. Gdy historia przebiegu nie ma użytecznej godziny, zostaw ją jako nieustaloną zamiast podstawiać godzinę zapisu.

Źródła: [HL7 FHIR R5: zakres EncounterHistory i różnica względem _history](https://hl7.org/fhir/R5/encounterhistory.html) oraz [definicja actualPeriod](https://hl7.org/fhir/R5/encounterhistory-definitions.html#EncounterHistory.actualPeriod). Dane są fikcyjne, bez decyzji klinicznych.

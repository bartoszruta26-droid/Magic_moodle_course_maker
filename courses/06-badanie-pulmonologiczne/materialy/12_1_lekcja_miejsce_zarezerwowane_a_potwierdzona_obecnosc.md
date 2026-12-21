# 12.1. Rezerwacja miejsca a udokumentowana obecność podczas wizyty

**Cel:** Z zapisu fikcyjnej wizyty odczytasz, w których pomieszczeniach udokumentowano obecność, i nie dopiszesz przebiegu brakującego w danych.

## Teoria

W HL7 FHIR R5 zasób `Encounter` może zawierać kilka wpisów `location`. Każdy odnosi się do konkretnego miejsca. Status `reserved` oznacza miejsce trzymane wolne dla danej osoby, a `planned` wskazuje miejsce planowane. Żaden z tych statusów sam w sobie nie potwierdza obecności. Wpis `completed` w połączeniu z `location.period` dokumentuje, że osoba przebywała tam w podanym przedziale. To status danego miejsca, a nie całej wizyty. Nie potwierdza wykonania czynności, nawet jeśli sala jest przeznaczona do określonego badania.

## Rozwiązany przykład

Spotkanie szkoleniowe trwało od 09:00 do 09:25. Wpisy fikcyjne:

| Miejsce | Status | Okres obecności |
|---|---|---|
| Sala A | completed | 09:00–09:06 |
| Sala B | completed | 09:10–09:25 |
| Sala C | reserved | brak |

Mamy zapis **6 minut w A i 15 minut w B**. Cztery minuty między 09:06 a 09:10 nie są przypisane do żadnego miejsca w tabeli. Nie wiadomo, czy był to czas przejścia, oczekiwania czy brak zapisu. Nie dopisujemy go do sali C tylko dlatego, że ją zarezerwowano.

## Zadanie samodzielne

Fikcyjna wizyta trwała od 10:00 do 10:30. Dokumentacja wskazuje: poczekalnia `completed` 10:00–10:07, sala prób `planned` bez okresu, gabinet `completed` 10:12–10:30. Podaj czas udokumentowanej obecności w obu miejscach. Co wiadomo o pięciu pozostałych minutach i wykonaniu spirometrii?

### Odpowiedź i uzasadnienie

Udokumentowano **7 minut w poczekalni i 18 minut w gabinecie**. Pięć minut nie ma przypisanej lokalizacji w podanych wpisach. Planowana sala prób nie oznacza odbytego pobytu, a z samych wpisów lokalizacji **nie można potwierdzić ani wykluczyć wykonania spirometrii**. Do tego potrzebny jest odrębny zapis badania lub wyniku.

Źródła: [HL7 FHIR R5: okres obecności w miejscu](https://hl7.org/fhir/R5/encounter-definitions.html#Encounter.location.period) i [znaczenie statusów miejsca](https://hl7.org/fhir/R5/codesystem-encounter-location-status.html).

# 3.11. Obserwacja zarejestrowana, anulowana czy wpisana omyłkowo?

**Cel:** dobrać status fikcyjnego rekordu badania fizykalnego na podstawie historii zdarzenia, a nie na podstawie pustego pola.

## Teoria

W [HL7 FHIR R5, ObservationStatus](https://hl7.org/fhir/R5/codesystem-observation-status.html#content) status opisuje stan obserwacji. `registered` oznacza, że jej istnienie zarejestrowano, ale nie ma jeszcze wyniku. `cancelled` oznacza, że wynik jest niedostępny, ponieważ pomiaru nie rozpoczęto albo go nie ukończono. `entered-in-error` dotyczy w tym słowniku wycofanego po wcześniejszym wydaniu końcowym rekordu, który w ogóle nie powinien był powstać. To inna sytuacja niż faktycznie rozpoczęta próba, której nie dokończono. Sam status nie jest wartością wyniku i nie zastępuje źródła, czasu ani opisu ograniczenia.

## Rozwiązany przykład

W szkoleniowym badaniu na modelu zarejestrowano pomiar. Ćwiczenie rozpoczęto, ale potem je przerwano i nie ma wartości końcowej. Pasuje `cancelled`: była rzeczywista próba, choć nie powstał wynik. `registered` sugerowałoby oczekiwanie na wynik, a `entered-in-error` opisuje inny przypadek: wcześniej wydany, nieuprawniony rekord, a nie rozpoczętą próbę.

## Zadanie samodzielne

Zespół ma trzy oddzielne zapisy. W każdym wskaż status i dopisz po jednym zdaniu, czego nie wolno wnioskować.

1. Przyjęto kartę zaplanowanej próby; nadal jest w toku przygotowania, nie ma jeszcze wyniku i nie odnotowano rezygnacji.
2. Pomiar przerwano po rozpoczęciu; instruktor potwierdził, że próba jest zakończona bez wyniku.
3. Po udostępnieniu jako końcowego odkryto, że rekord R-41 powstał omyłkowo dla próby, której nigdy nie zlecono ani nie wykonano. Wycofano go.

## Odpowiedź i uzasadnienie

1. **`registered`**. Zarejestrowanie nie dowodzi wykonania ani anulowania.
2. **`cancelled`**. Zakończenie próby bez wyniku nie oznacza zera, wyniku prawidłowego ani omyłkowego powstania rekordu.
3. **`entered-in-error`**. Rekord nigdy nie powinien istnieć i został wycofany po wydaniu końcowym. Nie ma podstaw, aby z jego wcześniejszej obecności wnioskować, że pomiar wykonano.

Ćwiczenie dotyczy znaczenia kodów dla zasobu Observation w R5, nie statusów innych zasobów ani procedury usuwania danych z systemu. Dane są fikcyjne; nie podejmujemy decyzji klinicznych.

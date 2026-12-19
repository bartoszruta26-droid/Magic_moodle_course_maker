# 12.6. Okno planowane a czas wykonania

**Cel:** rozróżnić czas oczekiwany, czas wykonania i godzinę edycji wpisu podczas przekazywania fikcyjnego zadania.

## Teoria

W HL7 FHIR R5 dla samodzielnego zadania `Task.requestedPeriod` opisuje oczekiwane okno wykonania. `Task.executionPeriod` opisuje, kiedy faktycznie podjęto pierwsze działanie i kiedy wykonano ostatnie działanie przed oznaczeniem zadania jako zakończone. `Task.lastModified` to czas ostatniej zmiany wpisu. Godzina edycji nie jest automatycznie godziną wykonania; pustego końca wykonania nie uzupełniamy końcem planowanego okna. Stan zadania odczytujemy osobno.

## Rozwiązany przykład

Kartę kontroli kompletności instrukcji przygotowano na okno **09:00–09:30**. Działania zapisano od **09:08 do 09:20**, a literówkę w opisie poprawiono o **10:05**. Wykonanie trwało według zapisu 12 minut i zakończyło się w planowanym oknie. Edycja o 10:05 nie zmienia tej informacji.

## Zadanie samodzielne

- **Karta A:** plan 14:00–14:20, wykonanie 14:06–14:24, aktualizacja wpisu 14:40.
- **Karta B:** plan 15:00–15:30, wykonanie od 15:09 bez wpisanego końca, aktualizacja wpisu 15:44.

Wszystkie godziny na każdej karcie pochodzą z tego samego dnia i tej samej strefy. Podaj czas wykonania A i różnicę między zapisanym końcem a końcem planu. Czy na karcie B można ustalić godzinę zakończenia i czas wykonania?

## Odpowiedź i uzasadnienie

A: **18 minut** wykonania; koniec był **4 minuty** po planowanym końcu. Godzina 14:40 dotyczy wpisu. B: nie znamy końca wykonania ani pełnego czasu trwania; 15:30 jest godziną planowaną, 15:44 godziną edycji. Nie dobieramy żadnej z nich jako zastępczego czasu wykonania.

To ćwiczenie z przekazania informacji na fikcyjnych danych, nie zalecenie dotyczące terminów klinicznych.

**Źródło:** [HL7 FHIR R5, definicje Task](https://hl7.org/fhir/R5/task-definitions.html#Task.executionPeriod).

# 12.6. Okno planowane a czas wykonania zadania

**Cel:** w dokumentacji FHIR R5 odróżnisz czas utworzenia zadania, okno oczekiwanej realizacji i zapisane czasy rzeczywistych działań.

## Teoria

W zasobie Task pole `authoredOn` mówi, kiedy utworzono zadanie. `requestedPeriod` opisuje, kiedy zadanie ma zostać wykonane. `executionPeriod` opisuje kiedy podjęto pierwsze działanie związane z zadaniem lub kiedy nastąpiło ostatnie działanie przed oznaczeniem go jako zakończone. Nie kopiujemy terminów planowanych do pól rzeczywistych. Gdy znamy oba końce rzeczywistego przedziału, możemy policzyć odstęp między nimi. Odstęp nie mówi jednak, czy praca trwała bez przerwy.

## Przykład rozwiązany

Fikcyjny zespół przygotowywał materiały organizacyjne do warsztatów pulmonologicznych. Zadanie utworzył o 08:40; planowane okno to 10:00–11:00. Pierwsze działanie zapisano o 10:15, ostatnie o 11:07. W dokumentacji `authoredOn` to 08:40, `requestedPeriod` to 10:00–11:00, a `executionPeriod` to 10:15–11:07. Między działaniami upłynęły 52 minuty, ostatnie działanie było 7 minut po końcu planowanego okna. Nie wpisujemy 52 minut jako przepracowanego czasu.

## Ćwiczenie samodzielne

Zadanie A utworzono o 12:10, zaplanowano na 13:00–13:40, działania odnotowano od 13:12 do 13:37. W zadaniu B okno planowane to 14:00–14:30; odnotowano pierwsze działanie o 14:18, lecz brak godziny ostatniego działania i informacji o zakończeniu. Wskaż przedziały rzeczywiste. Oblicz odstęp między działaniami albo wyjaśnij, czemu nie da się go obliczyć.

## Odpowiedź i uzasadnienie

A: `executionPeriod` 13:12–13:37, odstęp **25 minut**. Ostatnie działanie było **3 minuty przed** końcem planowanego okna. 12:10 pozostaje w `authoredOn`. B: znany jest tylko początek `executionPeriod`, 14:18. 14:30 to koniec `requestedPeriod`, nie dowód wykonania. Nie podajemy czasu zakończenia ani odstępu. Wszystkie przykłady dotyczą organizacji zajęć, bez danych pacjentów i bez decyzji klinicznych.

Źródło: [HL7 FHIR R5, szczegółowe definicje Task](https://www.hl7.org/fhir/R5/task-definitions.html#Task.executionPeriod).

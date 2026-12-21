# Moduł 12.1. Status spotkania a status osoby w FHIR R5

**Cel:** przyporządkować dwie informacje do odpowiednich pól i wskazać, czego na ich podstawie nie można stwierdzić.

## Teoria

`Encounter.status` określa ogólny etap spotkania, np. `in-progress` (w toku). `Encounter.subjectStatus` to osobne, opcjonalne pole opisujące osobę w kontekście tego spotkania, np. `arrived` (dotarła) albo `triaged` (odnotowano wstępną ocenę). W FHIR R5 `arrived` i `triaged` nie są kodami ogólnego statusu spotkania. Brak `subjectStatus` oznacza tu, że w rekordzie nie podano tej informacji; nie zaprzecza przybyciu. Ani ogólny status, ani status osoby samodzielnie nie potwierdza formalnego przyjęcia do szpitala.

## Przykład rozwiązany

Na fikcyjnej karcie A zapisano `status = in-progress` i `subjectStatus = arrived`; na karcie B zapisano `status = in-progress` i `subjectStatus = triaged`. Oba spotkania są w toku, choć odnotowano inne etapy po stronie osób. Karta B nie zawiera wyniku wstępnej oceny i nie potwierdza, że wykonano badanie pulmonologiczne.

## Zadanie samodzielne

W trzech fikcyjnych rekordach C, D i E wszystkie spotkania są `in-progress`. W C wpisano `arrived`, w D nie podano `subjectStatus`, w E wpisano `triaged`. Podaj osobno liczbę spotkań w toku, liczbę rekordów z dokładnym kodem `arrived` i liczbę rekordów bez statusu osoby. Czy raport może stwierdzić, że osoba z D nie przybyła?

## Odpowiedź i uzasadnienie

**3 spotkania w toku, 1 rekord z kodem `arrived` i 1 rekord bez statusu osoby.** Kod `triaged` nie spełnia warunku „dokładny kod `arrived`”; to ćwiczenie liczy zapisane kody, nie osoby, które kiedykolwiek dotarły. Rekord D nie pozwala stwierdzić, czy osoba przybyła. Do ustalenia przebiegu zdarzeń potrzebny byłby osobny zapis lub historia.

Źródła: [HL7 FHIR R5: Encounter, zarządzanie statusem](https://hl7.org/fhir/R5/encounter.html#status), [kody statusu osoby](https://hl7.org/fhir/R5/valueset-encounter-subject-status.html). Przykłady są fikcyjne i służą wyłącznie nauce dokumentacji.

# Moduł 12.1. Czas spotkania nie jest sumą okresów uczestnictwa

**Cel:** rozróżnić czas całego spotkania, czas udziału poszczególnych osób i czas, w którym odnotowano udział co najmniej jednej z nich.

## Teoria

W FHIR R5 `Encounter.actualPeriod` opisuje rzeczywisty przedział spotkania. `Encounter.participant.period` dotyczy konkretnego uczestnika i jest opcjonalny. Okresy uczestników mogą się nakładać i nie muszą wypełniać całego spotkania. Aby ustalić czas pokryty przez **co najmniej jednego wpisanego uczestnika**, łączymy przedziały i liczymy część wspólną tylko raz. Brak podanego okresu dla osoby nie oznacza, że jej udział trwał zero minut.

## Rozwiązany przykład

W fikcyjnym wpisie spotkanie trwa od 09:00 do 09:45, czyli **45 min**. Dwa zapisane okresy uczestnictwa to 09:00–09:20 i 09:10–09:30. Ich suma to 40 minut udziału, ale obejmują **30 minut na zegarze**, bo przez 10 minut zakresy nakładają się. Ani 40, ani 30 nie zastępuje udokumentowanego czasu spotkania 45 minut.

## Zadanie samodzielne

W nowym przykładowym zapisie `actualPeriod` to 13:00–13:40. Dla A zapisano 13:00–13:12, dla B 13:08–13:20, dla C 13:25–13:35. D ma wpis w `participant`, lecz bez `period`. Oblicz czas spotkania, sumę udokumentowanych czasów A, B i C oraz łączny czas z udziałem co najmniej jednego z A, B i C. Czy można powiedzieć, że w pozostałe minuty nikogo nie było?

## Odpowiedź i uzasadnienie

Spotkanie trwa **40 min**. Suma znanych okresów wynosi 12 + 12 + 10 = **34 minuty udziału**. Po połączeniu przedziałów liczymy 13:00–13:20 i 13:25–13:35, czyli **30 minut na zegarze**. Pozostałe 10 minut nie jest pokryte przez **te trzy wpisane okresy**, ale nie dowodzi nieobecności wszystkich. Czas D i ewentualne inne okresy nie są tu znane. Nie wyznaczamy z tego również chwili wykonania badania.

Źródło: [HL7 FHIR R5, Encounter.participant.period oraz Encounter.actualPeriod](https://hl7.org/fhir/R5/encounter-definitions.html#Encounter.participant.period). Dane i osoby są fikcyjne; ćwiczenie dotyczy interpretacji dokumentacji.

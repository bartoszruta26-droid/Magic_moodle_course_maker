# Moduł 5.11. Zadanie: badanie obrazowe, pomiar i wniosek w FHIR R5

**Cel:** przypiszesz trzy elementy opisu do właściwych pól raportu i wyjaśnisz, czego nie wolno wnioskować z braku odsyłacza.

## Teoria

W HL7 FHIR R5 zasób `DiagnosticReport` rozdziela odsyłacze do badań źródłowych (`study`), obserwacje składające się na wynik (`result`) i tekstowy wniosek (`conclusion`). W dokumentacji obrazowania `study` może wskazywać `ImagingStudy`, a `result` wskazuje `Observation`. Odsyłacz do badania nie jest wynikiem pomiaru, a tekst raportu nie zastępuje odsyłacza do obserwacji.

## Rozwiązany przykład

W fikcyjnej próbie aparatu `ImagingStudy/proba-1` opisuje zestaw obrazów wzorca, `Observation/pomiar-1` zawiera szerokość znacznika 8 mm, a tekst „Znacznik widoczny w zestawie ćwiczeniowym” jest wnioskiem. Odsyłacz do zestawu trafia do `study`, odsyłacz do pomiaru do `result`, a zdanie do `conclusion`.

## Zadanie (8 punktów)

W ćwiczeniu z fikcyjnym obrazem fantomu masz:
- `ImagingStudy/zestaw-b`, opis dwóch serii obrazów,
- `Observation/szerokosc-b` (12 mm) i `Observation/wysokosc-b` (7 mm),
- zdanie „Oceniono dwa wymiary wzorca”.

1. Dopasuj każdą pozycję do pola raportu. Podaj liczbę odsyłaczy w każdym z dwóch pól odsyłaczowych.
2. Drugi eksport zachowuje obrazowanie i wniosek, ale nie zawiera `result`. Czy możesz z tego wywnioskować, że pomiarów nie wykonano albo że wyniosły 0 mm? Uzasadnij.
3. Napisz jedno zdanie do zespołu kontroli danych: czego brakuje i co trzeba zweryfikować bez zmiany wniosku.

Źródło: [HL7 FHIR R5, definicje DiagnosticReport](https://hl7.org/fhir/R5/diagnosticreport-definitions.html). Nie użyto danych ani obrazów pacjentów.

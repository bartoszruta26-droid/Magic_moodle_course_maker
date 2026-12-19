# 2.7. Warunek stosowania, limit i relacja o przyjęciu

**Cel:** rozdzielisz w wywiadzie trzy różne informacje: warunek „w razie potrzeby”, górny limit oraz zgłoszone zdarzenia.

## Teoria

Sformułowanie **„w razie potrzeby”** opisuje warunek, a nie nakaz powtarzania czynności codziennie. Górna granica mówi, czego instrukcja nie pozwala przekroczyć w danym okresie. Nie jest planowaną liczbą wykonań ani dowodem, że czynność miała miejsce. W zapisie wywiadu zaznacz osobno, co pochodzi z instrukcji i co osoba rozmówczyni zgłosiła dla określonego przedziału. Pustego pola nie zamieniaj na „nie przyjęto”.

Pomocne rozróżnienie w HL7 FHIR R5: `Dosage.asNeeded` dotyczy stosowania w razie potrzeby, `Dosage.asNeededFor` wyszczególnia warunek, a `Dosage.maxDosePerPeriod` opisuje górną granicę w okresie. Żadne z tych pól samo nie dokumentuje konkretnego przyjęcia. Tu czytamy papierowe karty, nie kodujemy pełnego rekordu FHIR.

## Rozwiązany przykład

Na szkolnej karcie P-01 przy fikcyjnym preparacie napisano „w razie wystąpienia warunku X” i wskazano, że obowiązuje górny limit. W wywiadzie osoba powiedziała: „W poniedziałek wystąpił warunek X; przyjęłam raz. We wtorek nie przyjęłam”. Zapisz osobno **instrukcję warunkową** i **relację: poniedziałek raz, wtorek zero**. Nie wpisuj dodatkowych zdarzeń do wysokości limitu i nie wnioskuj z tego o środzie.

## Ćwiczenie samodzielne

Dla każdej karty zanotuj, co wiadomo o warunku, limicie i faktycznych zdarzeniach. Zapisz też jedno neutralne pytanie uzupełniające dla karty C.

- **A:** „W razie warunku X”, limit odnotowany w instrukcji. Osoba mówi: „Wczoraj nie przyjęłam”.
- **B:** „W razie warunku X”, limit odnotowany w instrukcji. Nie zapytano o wczorajsze zdarzenia.
- **C:** Karta zawiera tylko oznaczenie górnej granicy i okresu. Osoba mówi: „Miałam przy sobie opakowanie”. Nie zapisano, czy instrukcja była warunkowa.

## Odpowiedź i uzasadnienie

- **A:** instrukcja warunkowa i górna granica są udokumentowane; wczoraj zgłoszono nieprzyjęcie. Nie wiemy, czy wystąpił warunek X.
- **B:** instrukcja i granica są udokumentowane; wczorajsze stosowanie nie zostało ustalone. Brak pytania to nie zgłoszone zero.
- **C:** znamy informację o granicy, lecz nie warunek. Posiadanie opakowania nie dowodzi przyjęcia. Przykładowe pytanie: „Czy w ciągu wczorajszego dnia zdarzyło się Pani przyjąć ten preparat? Jeśli tak, ile razy?”.

To ćwiczenie w dokumentowaniu fikcyjnego wywiadu, bez zaleceń stosowania preparatów.

- [Program kursu: moduł 2.7](../course.md)
- [HL7 FHIR R5: definicje pól Dosage](https://www.hl7.org/fhir/R5/dosage-definitions.html)

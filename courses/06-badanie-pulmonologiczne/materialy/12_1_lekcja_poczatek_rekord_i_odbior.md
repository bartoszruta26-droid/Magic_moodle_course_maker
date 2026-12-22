# 12.1. Początek problemu, pierwszy zapis i odbiór rekordu

**Cel:** rozdziel trzy daty w fikcyjnej karcie przekazania opieki, nie zamieniając przybliżonej informacji w dokładną.

## Teoria

FHIR R5 opisuje oszacowany lub ustalony początek problemu w `Condition.onset[x]`. Jeśli wiadomo tylko, że początek przypada na pewien okres, `onsetPeriod` może zachować ten zakres zamiast sztucznej pojedynczej daty. `Condition.recordedDate` dotyczy utworzenia konkretnego rekordu w systemie. Gdy system odbierający zna tę datę z przekazu, standard zaleca jej zachowanie. Data technicznego odbioru to osobne zdarzenie. Nie jest datą początku problemu.

## Rozwiązany przykład

W fikcyjnej karcie zespół określił początek problemu na przedział 2–4 grudnia. Rekord utworzono w systemie źródłowym 8 grudnia, a drugi system odebrał go 10 grudnia. Przekaz zachowuje zakres 2–4 grudnia jako określenie początku i 8 grudnia jako `recordedDate`. Nie zastępujemy żadnej z nich datą 10 grudnia i nie wybieramy bez podstawy 3 grudnia jako dnia początku.

## Samodzielna praktyka

| Karta | Początek problemu | Utworzenie rekordu w systemie źródłowym | Odbiór |
|---|---|---|---|
| A | 11 grudnia | 12 grudnia | 14 grudnia |
| B | Nie podano | 12 grudnia | 14 grudnia |
| C | Między 9 a 11 grudnia | 13 grudnia | 13 grudnia |

Ułóż krótki opis przekazania dla A–C. Podaj, gdzie można odczytać czas początku, gdzie trzeba zachować jego zakres, a gdzie można powiedzieć jedynie, że problem odnotowano określonego dnia. Czy zbieżność dat w C oznacza, że utworzenie i odbiór to ten sam rodzaj zdarzenia?

### Odpowiedź i uzasadnienie

A: początek 11 grudnia, pierwszy zapis tego rekordu 12 grudnia; 14 grudnia to odbiór. B: początek nieznany; problem odnotowano 12 grudnia, co nie ustala dnia jego pojawienia się. C: początek przypada między 9 a 11 grudnia, utworzenie rekordu 13 grudnia. Odbiór ma tę samą datę kalendarzową, ale pozostaje innym zdarzeniem. Nie dopisujemy godzin, których nie przekazano.

Źródło: [HL7 FHIR R5, Condition.onset[x] oraz Condition.recordedDate](https://hl7.org/fhir/R5/condition-definitions.html#Condition.onset_x_). To fikcyjne opisy pól, nie wnioski kliniczne ani kompletne rekordy do importu.

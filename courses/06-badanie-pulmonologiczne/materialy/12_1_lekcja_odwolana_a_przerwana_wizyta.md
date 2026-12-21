# 12.1. Odwołana a przerwana wizyta w FHIR R5

**Cel:** rozróżnić odwołanie przed rozpoczęciem od przerwania już rozpoczętej wizyty i poprawnie policzyć je w zestawieniu.

## Teoria

W FHIR R5 pole Encounter.status opisuje stan spotkania, a nie wynik poszczególnych badań. `cancelled` oznacza zakończenie przed rozpoczęciem spotkania; `discontinued` oznacza, że spotkanie się zaczęło, lecz nie zostało doprowadzone do końca. `entered-in-error` oznacza, że samego wpisu nie powinno być w dokumentacji; nie jest to trzecia forma odwołania. `completed` oznacza zakończone spotkanie, lecz sam status nie potwierdza wykonania np. spirometrii.

## Przykład rozwiązany

W fikcyjnej poradni spotkanie R1 odwołano, zanim rozpoczęła się rozmowa: `cancelled`. W R2 rozpoczął się wywiad, ale spotkanie przerwano z powodu awarii systemu: `discontinued`. R3 jest zdublowanym wpisem oznaczonym `entered-in-error`. Spośród dwóch poprawnych wpisów rozpoczęło się jedno spotkanie i jedno przerwano. Żadne z tych oznaczeń nie rozstrzyga, czy zachował się odrębny pomiar.

## Zadanie samodzielne

W fikcyjnym eksporcie jest pięć wpisów: A i B to `cancelled`, C to `discontinued`, D to `completed`, a E to `entered-in-error`. Do ćwiczenia licz tylko poprawne wpisy o jednym ze znanych tu stanów końcowych; C i D rozpoczęły się zgodnie z opisem przypadków. Podaj liczbę poprawnych wpisów, liczbę rozpoczętych spotkań i udział przerwanych wśród rozpoczętych. Czy status D wystarcza do zaliczenia spirometrii jako wykonanej?

## Odpowiedź i uzasadnienie

Poprawne są cztery wpisy (A–D), rozpoczęły się dwa spotkania (C, D), w tym jedno przerwano: 1/2 = 50%. Odwołanych A i B nie ma w mianowniku rozpoczętych, a E nie jest zdarzeniem do zliczenia. D nie potwierdza spirometrii: potrzebny jest powiązany zapis konkretnego badania lub dokumentacja jego wykonania. To ćwiczenie z odczytu metadanych, nie ocena kliniczna.

Źródło: [HL7 FHIR R5, EncounterStatus](https://hl7.org/fhir/R5/valueset-encounter-status.html).

# 12.6. Dwa kryteria celu, dwa terminy (8 punktów)

**Cel:** rozdziel rozpoczęcie realizacji celu, terminy jego kryteriów i zmianę statusu w fikcyjnej dokumentacji zespołu.

W FHIR R5 planowany początek celu to data albo zdarzenie (`Goal.start[x]`). Każde kryterium w `Goal.target` może mieć własny termin. Data zmiany statusu celu jest osobna. Przykład: „zacznij po spotkaniu organizacyjnym, sprawdź kryterium do 20 maja” zapisuje początek jako zdarzenie, a termin kryterium jako datę. Nie dowodzi to, że spotkanie się odbyło.

## Zadanie
W fikcyjnym rejestrze zaakceptowano cel edukacyjny 2 lipca. Realizację zaplanowano po udostępnieniu materiałów, bez znanej jeszcze daty tego zdarzenia. Kryterium A, „uczestnik znajduje instrukcję kontaktu”, ma termin 12 lipca. Kryterium B, „uczestnik samodzielnie odnajduje formularz pytania”, ma termin 16 lipca. Nie odnotowano wysłania materiałów ani wyniku żadnego kryterium.

1. Przypisz początek, datę zmiany statusu i oba terminy do pól. (5 pkt)
2. Ktoś wpisuje 2 lipca jako datę rozpoczęcia oraz usuwa termin 12 lipca, pozostawiając tylko 16 lipca. Wskaż dwie poprawki i podaj, czego nie wolno wywnioskować z samych terminów. (3 pkt)

Źródło: [HL7 FHIR R5: Goal](https://hl7.org/fhir/R5/goal-definitions.html).

# 4.12. Kiedy wykonano badanie, a kiedy udostępniono raport?

**Cel:** rozdzielić trzy znaczniki czasu w fikcyjnym raporcie i poprawnie uporządkować go na dwóch osiach czasu.

## Teoria

W HL7 FHIR R5 pole `DiagnosticReport.effective[x]` oznacza czas lub okres, którego dotyczą wyniki. `DiagnosticReport.issued` wskazuje, kiedy dana wersja raportu została udostępniona personelowi. `meta.lastUpdated` opisuje aktualizację rekordu w systemie, nie wydanie raportu. Brak czasu badania nie upoważnia do podstawienia daty wydania.

## Przykład rozwiązany

Fikcyjny panel A dotyczy pobrania o 08:10. Raport udostępniono o 13:15, a jego kopię zmieniono o 15:40. Na osi zdarzeń badania przypisz panel do 08:10. Na osi udostępniania wersji użyj 13:15. Czas 15:40 nie oznacza nowego pobrania ani ponownego udostępnienia.

## Zadanie (8 pkt)

Wszystkie godziny w tabeli są z tego samego dnia i tej samej strefy. W R1 `effective[x]` to okres dwóch pobrań, od pierwszego do ostatniego. R2 ma pojedynczy czas pobrania. Dla R3 nie zapisano czasu ani okresu badania.

| Raport | Czas lub okres badania | Udostępnienie wersji | Aktualizacja rekordu |
| --- | --- | --- | --- |
| R1 | 07:15–07:45 | 12:20 | 13:10 |
| R2 | 08:00 | 11:40 | 11:55 |
| R3 | brak | 12:05 | 12:30 |

1. Przypisz trzem kolumnom właściwe pola FHIR. Podaj pełne nazwy pól czasu badania dla R1 i R2.
2. Uporządkuj raporty według czasu rozpoczęcia badania; wyjaśnij, co zrobić z R3.
3. Uporządkuj raporty według udostępnienia wersji i wskaż, które były dostępne o 12:10 w tym modelu.
4. Wyjaśnij, czy zmiana rekordu R1 o 13:10 dowodzi nowego badania albo nowego wydania raportu.

Źródło: [HL7 FHIR R5, definicje DiagnosticReport](https://hl7.org/fhir/R5/diagnosticreport-definitions.html). Ćwiczenie dotyczy dokumentacji, nie interpretacji klinicznej wyników.

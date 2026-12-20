# Klucz prowadzącego: czas badania i udostępnienie raportu (8 pkt)

| Kryterium | Odpowiedź i uzasadnienie | Punkty |
| --- | --- | ---: |
| Pola | R1: `DiagnosticReport.effectivePeriod` (07:15–07:45); R2: `DiagnosticReport.effectiveDateTime` (08:00). Udostępnienie to `DiagnosticReport.issued`, aktualizacja rekordu to `meta.lastUpdated`. | 2 (1 za obie postaci effective, 1 za pozostałe pola) |
| Oś badania | R1, potem R2. R3 oznacz jako brak czasu albo pokaż osobno; 12:05 nie zastępuje brakującego czasu. | 2 (1 za kolejność, 1 za R3 z uzasadnieniem) |
| Oś udostępnienia | R2, R3, R1. O 12:10 były dostępne R2 oraz R3; późniejsze wydanie R1 o 12:20 jeszcze nie było dostępne. | 2 (1 za kolejność, 1 za wybór o 12:10) |
| Granica wnioskowania | 13:10 nie dowodzi nowego badania (to nie pole effective) ani nowego udostępnienia (to nie issued). Jest to czas aktualizacji rekordu. | 2 (po 1 za każde odróżnienie) |

Nie wymagaj zapisu strefy w odpowiedzi opisowej. W tabeli nie ma pełnych zasobów FHIR i nie jest to test ich walidacji.

Źródło: [HL7 FHIR R5, definicje DiagnosticReport](https://hl7.org/fhir/R5/diagnosticreport-definitions.html).

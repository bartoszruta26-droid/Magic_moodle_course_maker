# Endokrynologia 5.11. Klucz: czas badania a udostępnienie opisu

1. `DiagnosticReport.effective[x]` określa czas, którego dotyczą obserwacje raportu. Dla przedziału stosuje się `effectivePeriod`. `DiagnosticReport.issued` określa, kiedy ta wersja opisu stała się dostępna dla odbiorców opieki, a nie kiedy ktoś ją otworzył.
2. Dla A1: 09:32 − 08:55 = **37 min**. Dla A2: 09:58 − 08:55 = **63 min**. To odstępy od końca okresu do udostępnienia wersji, nie czas pracy osoby opisującej.
3. Nie ma dowodu wykonania drugiej akwizycji. Zapis opisuje dwie wersje dotyczące tego samego okresu. Sam znacznik udostępnienia nie jest śladem odczytania dokumentu.
4. Przykład: „Wersja opisu B udostępniona o 10:10; w eksporcie nie podano czasu, którego dotyczą wyniki”. Nie zastępuj nieznanego pola godziną 10:10.

| Obszar | Kryterium | Punkty |
| --- | --- | ---: |
| Pola | 1 za poprawne pole i wariant okresu, 1 za `issued` | 0–2 |
| Odstępy | Po 1 za 37 i 63 min | 0–2 |
| Granice wnioskowania | Po 1 za brak dowodu drugiej akwizycji i brak dowodu odczytu, z uzasadnieniem | 0–2 |
| Notatka B | 1 za zachowanie godziny udostępnienia, 1 za jasne oznaczenie nieznanego czasu badania | 0–2 |

Źródło: [HL7 FHIR R5, DiagnosticReport – definicje elementów](https://hl7.org/fhir/R5/diagnosticreport-definitions.html#DiagnosticReport.effective_x_).

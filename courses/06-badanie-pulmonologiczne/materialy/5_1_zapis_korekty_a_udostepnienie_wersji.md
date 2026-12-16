# 5.1. Zapis korekty a udostępnienie nowej wersji raportu

**Cel:** w fikcyjnej karcie gazometrii oddzielić poprawienie zapisu od udostępnienia nowej wersji raportu. Ćwiczenie nie dotyczy wykonania badania ani interpretacji wyniku.

Punkt odniesienia: badanie zapisano jako wykonane o 09:00; raport R1 udostępniono o 09:20. Wszystkie godziny pochodzą z tego samego dnia i zegara.

| Późniejszy ślad | Co można stwierdzić |
| --- | --- |
| O 09:30 zapisano korektę godziny badania na 09:02. Nie ma wpisu o wydaniu nowej wersji. | Czas badania po korekcie to 09:02, zapis korekty 09:30. O nowym wydaniu brak danych. |
| Korektę zapisano o 09:30; rejestr odnotował udostępnienie wersji R2 o 09:45. | Czas korekty i czas udostępnienia R2 są różne. R2 oznacza nową wersję raportu, nie nowe badanie. |
| Podgląd zawiera tylko „ostatnia aktualizacja: 09:45”, bez wersji i bez wpisu o udostępnieniu. | Potwierdzono znacznik aktualizacji. Nie wiadomo, czy o 09:45 udostępniono raport ani co zmieniono. |

**Klucz (3 punkty):** po 1 punkcie za rozdzielenie zdarzeń w każdym wierszu. Nie zamieniaj czasu aktualizacji w czas udostępnienia bez odpowiedniego zapisu. Nawet potwierdzone udostępnienie nie dowodzi odczytania raportu przez konkretną osobę.

Odniesienie techniczne: [HL7 FHIR R4, DiagnosticReport.issued](https://hl7.org/fhir/R4/diagnosticreport-definitions.html#DiagnosticReport.issued). Pole dotyczy udostępnienia danej wersji raportu i może różnić się od czasu aktualizacji rekordu. Ćwiczenie nie wymaga kodowania FHIR.

# 5.1. Gazometria: zmiana daty, zapis UTC i nieznany zegar

**Cel:** w papierowej symulacji sprawdzić, czy z dwóch etykiet czasu można obliczyć odstęp. Wszystkie rekordy są fikcyjne. W A i B systemy są zgodne czasowo; w C tej zgodności nie potwierdzono.

| Wariant | Znacznik pierwszego zdarzenia → drugiego | Wniosek |
| --- | --- | --- |
| A | 15.12, 23:59:50 +01:00 → 16.12, 00:00:20 +01:00 | Północ zmieniła datę; odstęp wynosi 30 s. |
| B | 15.12, 23:59:50 +01:00 → 15.12, 23:00:20 UTC | Pierwszy zapis to 22:59:50 UTC, więc odstęp wynosi 30 s. Nie oznacza to korekty zegara. |
| C | 15.12, 23:59:50 +01:00 → „00:00:20” z innego urządzenia | Bez daty, strefy i potwierdzenia zgodności zegarów nie wyliczamy pewnego odstępu. |

**Klucz (3 punkty):** po 1 punkcie za odstęp lub właściwe oznaczenie niepewności w każdym wariancie. Zachowaj oba znaczniki źródłowe. Przeliczenie z oznaczonej strefy na UTC tłumaczy zapis tej samej chwili, natomiast poprawka błędnego zegara wymaga osobnego dowodu. Założenie synchronizacji należy zapisać osobno.

Źródło zapisu czasu: [RFC 3339, sekcja 4.2](https://www.rfc-editor.org/rfc/rfc3339#section-4.2). Ćwiczenie nie ustala limitu dla gazometrii, nie ocenia jakości próbki i nie zawiera procedury pobrania.

# 4.12 · Wynik w raporcie i w załączniku

**Cel:** rozpoznaj, kiedy masz dwa formaty jednego raportu, a kiedy dwie wersje dokumentu lub niespójny zapis. Zadanie na fikcyjnych danych, 8 pkt.

## Teoria

W FHIR R4 `DiagnosticReport.result` wskazuje na zasoby `Observation` z wynikami, a `presentedForm` może zawierać wydaną postać całego raportu, np. PDF lub HTML. Jeżeli ten sam raport zawiera kilka formatów w `presentedForm`, muszą przekazywać to samo znaczenie. Nie oznacza to identycznego układu ani plików o tych samych bajtach. Sam format nie rozstrzyga też, która liczba jest prawidłowa, gdy źródła się nie zgadzają.

## Rozwiązany przykład

Wersja 1 raportu B-7 dla fikcyjnej próbki S-7 podaje 20 j.u. Wersja 2, jawnie oznaczona jako korekta tej samej próbki, podaje 22 j.u. Różne wartości wynikają tu z porównania dwóch udokumentowanych wersji, nie z porównania PDF i danych cyfrowych. W notatce zachowujemy informację, że nowszy zgłoszony wynik należy do wersji 2, bez nazywania go nowym pomiarem.

## Zadanie

W fikcyjnym systemie odczytano następujące dane. Wszystkie dotyczą tej samej próbki S-12 i tego samego oznaczenia w tych samych jednostkach.

| Zapis | Wersja lub powiązanie | Wartość |
| --- | --- | ---: |
| PDF | kopia poprzedniej wersji 1, nie jest załącznikiem wersji 2 | 14 |
| PDF | `presentedForm` wersji 2 | 16 |
| HTML | `presentedForm` wersji 2 | 19 |
| Observation | odsyłacz w `result` wersji 2 | 16 |

1. Wskaż parę, która bezpośrednio narusza wymóg zgodności znaczenia między formatami tego samego raportu. Uzasadnij, dlaczego stary PDF nie należy do tej pary. **3 pkt.**
2. Czy zgodność dwóch zapisów na 16 wystarcza do automatycznego rozstrzygnięcia rozbieżności? Zaproponuj, co zapisać do czasu wyjaśnienia. **3 pkt.**
3. Czy z czterech wartości można wywnioskować, że próbkę zbadano ponownie? Podaj jeden rodzaj dowodu, którego brakuje. **2 pkt.**

Źródło: [HL7 FHIR R4, DiagnosticReport – definicje result i presentedForm](https://hl7.org/fhir/R4/diagnosticreport-definitions.html).

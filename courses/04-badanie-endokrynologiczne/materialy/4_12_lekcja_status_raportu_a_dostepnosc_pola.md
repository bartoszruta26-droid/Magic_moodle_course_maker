# Lekcja 4.12: status raportu a dostępność pojedynczego wyniku

**Cel:** rozdzielić status całego raportu od dostępności jego pól. Nie wpisuj zera ani wyniku ujemnego w miejscu, w którym nie ma wartości.

## Teoria

W słowniku HL7 FHIR status `preliminary` oznacza, że udostępniono zweryfikowane wczesne wyniki, ale nie wszystkie są ostateczne. `final` oznacza raport kompletny i zweryfikowany przez osobę upoważnioną. Status dotyczy raportu: sam napis nie zastępuje odczytu wartości i oznaczeń poszczególnych pól. Wewnętrznie sprzeczną kopię, np. raport oznaczony jako kompletny z niedostępnym oczekiwanym polem, porównaj ze źródłem. Bez takiej weryfikacji nie zgaduj, co oznacza brak.

## Przykład rozwiązany

Fikcyjny panel ma dwa oczekiwane pola X i Y. W podglądzie `preliminary` X = 7 jednostek umownych, Y „w toku”. W notatce zapisz: „Raport wstępny; dla X podano 7, Y jeszcze niedostępne”. Nie stwierdzaj, że X wzrosło lub spadło, ani że Y = 0. Nie oznaczaj całego panelu jako ostatecznego.

## Zrób samodzielnie

Wszystkie liczby są fikcyjne. W każdej karcie oczekiwano tych samych pól X i Y.

| Karta | Status całego raportu | X | Y |
| --- | --- | --- | --- |
| A | `preliminary` | 11 | w toku |
| B | `final` | 11 | 0, wartość jawnie wpisana |
| C | `final` w kopii podglądu | 11 | pole nieobecne w kopii |

1. Napisz po jednej krótkiej notatce technicznej do każdej karty, zachowując różnicę między zerem a brakiem.
2. Czy można porównać liczbę dla Y w A i B? Czy opis C dowodzi, że źródłowy raport nie zawiera Y?
3. Wskaż jedną rzecz, którą trzeba sprawdzić w C przed użyciem wyniku Y.

## Odpowiedź i uzasadnienie

- **A:** „Raport wstępny; X = 11, Y w toku”. Nie ma liczby do porównania z B.
- **B:** „W raporcie ostatecznym X = 11 i Y = 0”. To zero jest udostępnioną liczbą, nie etykietą „ujemny”.
- **C:** „Kopia nosi status ostateczny i pokazuje X = 11; oczekiwanego pola Y nie widać”. Sprawdź kompletną wersję raportu u źródła, w tym opis pola i ewentualne uzasadnienie braku. Kopia nie dowodzi braku w źródle.

**Źródło:** [HL7 FHIR R5, DiagnosticReportStatus](https://www.hl7.org/fhir/codesystem-diagnostic-report-status.html). Karta uczy odczytu dokumentacji, nie interpretacji klinicznej wyników ani podejmowania decyzji na ich podstawie.

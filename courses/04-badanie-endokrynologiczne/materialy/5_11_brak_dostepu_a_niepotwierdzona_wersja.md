# 5.11. Brak dostępu do pliku a niepotwierdzona wersja aneksu

**Cel:** w fikcyjnej karcie dokumentacji rozdzielić identyfikację wersji od możliwości otwarcia pliku. Notatka wskazuje aneks A9 v3. Ćwiczenie nie zawiera obrazów ani treści wyników.

| Stan archiwum | Co można odnotować? |
| --- | --- |
| W rejestrze wskazano A9 v3, ale po otwarciu widnieje komunikat „brak dostępu”. | Identyfikator docelowy jest znany, ale treści v3 nie odczytano. Komunikat nie dowodzi usunięcia. |
| Otwiera się plik nazwany „A9”, ale nie ma oznaczenia wersji ani przypisania w rejestrze. | Plik jest dostępny; nie potwierdzono, że odpowiada v3. Nie utożsamiaj nazwy z wersją. |
| Otwiera się plik z oznaczeniem A9 v3, a wpis archiwum wiąże go z tym samym identyfikatorem i wersją. | W założeniach ćwiczenia potwierdzono dostęp i zgodność oznaczenia wersji. Nie potwierdzono jeszcze zgodności konkretnych treści z innym dokumentem. |

**Klucz (4 punkty):** po 1 punkcie za rozróżnienie dostępu i wersji w każdym wierszu. Dodatkowy punkt: w pierwszym wierszu pytanie dotyczy dostępu do znanej wersji, a w drugim powiązania dostępnego pliku z właściwą pozycją historii. Nie zastępuj automatycznie v3 najnowszym aneksem.

Odniesienie techniczne: [HL7 FHIR R4: odwołania do wersji](https://hl7.org/fhir/R4/references.html). Zachowanie fikcyjnego archiwum nie opisuje rzeczywistej konfiguracji systemu ani decyzji klinicznej.

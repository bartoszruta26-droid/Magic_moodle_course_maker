# 4.12. Którą wersję raportu laboratoryjnego przywołujesz?

**Karta odczytu dokumentacji.** Identyfikatory, godziny i statusy są fikcyjne. Nie ma wartości hormonów ani decyzji klinicznych. Polecenie dotyczy identyfikacji wersji, nie rozstrzygania przyczyny zmiany wyniku.

[HL7 FHIR R4: status raportu diagnostycznego](https://hl7.org/fhir/R4/codesystem-diagnostic-report-status.html) rozróżnia m.in. raport wstępny, końcowy i skorygowany. W rzeczywistym systemie trzeba sprawdzić, jakie etykiety stosuje pracownia. W ćwiczeniu zapisz osobno: identyfikator raportu, wersję, status, czas wydania i, jeśli jest znany, czas pobrania. Czas otrzymania wydruku lub pliku nie ustala kolejności wersji.

| Sytuacja w symulacji | Poprawny zapis |
| --- | --- |
| A. Raport L17, wersja 1, jest wstępny o 09:00. Wersja 2 tego samego raportu jest końcowa o 11:00. Kopię wersji 1 wysłano ponownie o 12:00. | Przywołaj wersję 2, jeśli jest potwierdzona jako aktualna. Ponowne przesłanie starszej kopii nie czyni jej nowszą wersją. |
| B. Wersja 3 raportu L17 jest oznaczona „skorygowany” i wskazuje, że zastępuje wersję 2. | Odnotuj obie wersje i informację o zastąpieniu. Nie przedstawiaj wersji 2 i 3 jako dwóch odrębnych pobrań i nie ukrywaj przyczyny zmiany, jeśli podano ją w raporcie. |
| C. Dwie kopie mają ten sam dzień wydania i różny status, ale nie można odczytać identyfikatora ani numeru wersji jednej z nich. | Nie można ustalić, czy dotyczą tego samego raportu. Oznacz brakujące dane i poproś o weryfikację w źródle przed ich zestawieniem. |

**Zadanie:** ułóż po jednym zdaniu do notatki dla A i C. Nie zastępuj nieznanej wersji założeniem, że ostatni odebrany dokument jest aktualny.

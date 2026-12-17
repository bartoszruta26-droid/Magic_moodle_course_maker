# 2.11. Godzina zdarzenia a godzina wpisu w rejestrze

**Cel:** rozdzielić czas czynności od chwili, w której zapisano ją w fikcyjnym rejestrze. W przykładach chodzi o otwarcie notatki N2, nie o potwierdzenie jej przeczytania.

| Fikcyjna informacja | Poprawny zapis na osi czasu |
| --- | --- |
| „Otwarcie 09:11; zdarzenie zarejestrowano 09:14”. | Otwarcie o 09:11, zapis o 09:14. Odstęp wynosi 3 minuty, nie jest czasem czytania. |
| „Wpis w rejestrze o 09:14”; wcześniejszego czasu nie podano. | Znamy godzinę zapisu, nie godzinę otwarcia. Nie przypisuj obu zdarzeniom 09:14. |
| Rejestr wskazuje „otwarcie między 09:10 a 09:12; zapis o 09:14”. | Zachowaj przedział 09:10–09:12 i odrębne 09:14. Nie wybieraj środka przedziału jako dokładnej godziny. |

**Klucz (4 punkty):** po 1 punkcie za każdy wiersz oraz 1 punkt za obliczenie, że odstęp w trzecim wierszu wynosi w modelu od 2 do 4 minut, przy podanej dokładności zegarów. Czas dodania wpisu nie jest potwierdzeniem treści ani tożsamości osoby.

Odniesienie techniczne: [HL7 FHIR R4: AuditEvent.period i AuditEvent.recorded](https://hl7.org/fhir/R4/auditevent-definitions.html#AuditEvent.period). Ćwiczenie dotyczy dokumentowania, nie rzeczywistej konfiguracji rejestru.

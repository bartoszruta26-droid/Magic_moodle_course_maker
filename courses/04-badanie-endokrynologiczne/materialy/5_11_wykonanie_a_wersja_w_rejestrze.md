# 5.11. Wykonanie kroku a zgodność wersji dokumentu

**Cel:** sprawdzić, czy ślad wykonania dotyczy właśnie oczekiwanej wersji aneksu. W trzech fikcyjnych przypadkach zadanie administracyjne brzmi: zarejestrować aneks v3.

| Dowód wykonania | Co można uznać za potwierdzone? |
| --- | --- |
| Rejestr wskazuje „zapisano aneks v3, 10:15”. | Jest ślad zapisu właściwej wersji i jego godziny. Nie dowodzi to podjęcia decyzji klinicznej. |
| Rejestr wskazuje „zapisano aneks v2, 10:15”, a osobna wiadomość potwierdza odbiór v3. | Istnieją dwa różne ślady: zapis v2 i odbiór v3. Nie stanowią razem dowodu zapisu v3. |
| Rejestr wskazuje „zapisano aneks, 10:15”, bez identyfikatora wersji. | Zapis dokumentu odnotowano, ale zgodność z wymaganą wersją jest nieustalona. |

**Klucz (3 punkty):** po 1 punkcie za wiersz, jeśli odpowiedź uwzględnia i czynność, i identyfikator wersji. Przy rozbieżności zachowaj oba ślady, zamiast usuwać starszy lub podmieniać oznaczenie bez potwierdzenia.

Odniesienie techniczne: [HL7 FHIR R4: Provenance.target](https://hl7.org/fhir/R4/provenance-definitions.html#Provenance.target). Odniesienie do wersji pozwala udokumentować, czego dotyczył ślad. Materiał nie wymaga kodowania FHIR ani pracy na rzeczywistych raportach.

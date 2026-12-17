# 5.11. Wersja wpisu w rejestrze a wersja aneksu

**Cel:** w fikcyjnej dokumentacji badania obrazowego odróżnić numer wersji notatki od wersji dokumentu, na który notatka wskazuje. W przykładach E17 to identyfikator wpisu, a A9 identyfikator aneksu.

| Ślad w rejestrze | Co można stwierdzić |
| --- | --- |
| E17 zmienił się z r1 na r2 po poprawieniu literówki. Obie wersje wskazują A9 v3. | Zmieniła się notatka. Nie ma śladu zmiany wersji aneksu. |
| E17 r2 wskazuje A9 v3, a E17 r3 wskazuje A9 v4. | Zmieniła się wersja wpisu i docelowa wersja aneksu. Samo odwołanie nie dowodzi, że ktoś przeczytał v4. |
| Widać E17 r3 i odnośnik do A9 bez wersji; brak wcześniejszego śladu. | Znamy wersję notatki, nie wersję aneksu, której dotyczył wpis. Nie można podstawić v3 na podstawie r3. |

**Klucz (3 punkty):** po 1 punkcie za rozróżnienie obu identyfikatorów w każdym wierszu. W opisie podaj osobno numer wpisu i numer dokumentu. Jeśli któregoś brakuje, pozostaw go jako nieustalony.

Odniesienie techniczne: [HL7 FHIR R4: Provenance.target](https://hl7.org/fhir/R4/provenance-definitions.html#Provenance.target). Numery E17 i A9 to przykłady umowne, nie format FHIR. Ćwiczenie nie dotyczy prawdziwych obrazów ani decyzji klinicznych.

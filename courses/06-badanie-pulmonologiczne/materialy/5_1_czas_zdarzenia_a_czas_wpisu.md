# 5.1. Gazometria: czas zdarzenia a czas wpisu

**Cel:** rozdzielić czas zdarzenia od czasu ręcznego wprowadzenia go w fikcyjnym rejestrze. W A znaczniki pochodzą ze zgodnych zegarów; żaden przykład nie dotyczy jakości próbki.

| Przykład | Zapis | Wniosek |
| --- | --- | --- |
| A | Zdarzenie o 10:02 według urządzenia, wpis osoby o 10:06. | Cztery minuty od zdarzenia do wpisu. Nie jest to czas między pobraniem i analizą. |
| B | Wpis o 10:06, pole czasu zdarzenia puste. | Czas wpisu znany; czas zdarzenia i odstęp nieustalone. Nie kopiuj godziny wpisu do pustego pola. |
| C | Przy wpisie o 10:06 podano „około 10:00” jako przybliżony czas zdarzenia. | Zachowaj przybliżenie i jego źródło; nie zapisuj dokładnego odstępu sześciu minut. |

**Klucz (3 punkty):** po 1 punkcie za odrębny zapis dwóch czasów i właściwe określenie pewności. Jeśli znana jest trzecia godzina, np. udostępnienia wersji wyniku, zapisz ją osobno.

Odniesienie techniczne: [HL7 FHIR R4: Observation.effective i Observation.issued](https://hl7.org/fhir/R4/observation-definitions.html). Pole `issued` dotyczy udostępnienia wyniku, nie dowolnego ręcznego wpisu. To ćwiczenie dokumentacyjne, nie procedura medyczna.

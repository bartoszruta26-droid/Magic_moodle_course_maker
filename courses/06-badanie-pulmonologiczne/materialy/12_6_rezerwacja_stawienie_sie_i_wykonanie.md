# 12.6. Rezerwacja, stawienie się i wykonanie badania

**Cel:** w fikcyjnej karcie opieki nie utożsamiać potwierdzonego terminu z przybyciem, a przybycia z wykonaniem badania. Wszystkie przykłady odnoszą się do tego samego, potwierdzonego terminu o 09:00.

| Dodatkowy ślad | Co można zapisać |
| --- | --- |
| Przed wizytą wysłano potwierdzenie terminu. Po 09:00 brak dalszych wpisów. | Rezerwacja była potwierdzona. Nie wiadomo, czy osoba przybyła ani czy wykonano badanie. |
| O 08:54 odnotowano zgłoszenie przy recepcji; nie ma wpisu o przebiegu badania. | Stawienie się odnotowano o 08:54. Wykonanie badania pozostaje niepotwierdzone. |
| Obok wpisu recepcji zachowano odrębną kartę z informacją, że badanie wykonano o 09:12. | Rezerwację, przybycie i wykonanie można odnotować osobno, przypisując informację do właściwego zapisu. |

**Klucz (3 punkty):** po 1 punkcie za rozróżnienie stanów bez dopisywania zdarzenia. W pierwszym wierszu brak wpisu nie jest podstawą do oznaczenia niestawienia się. W drugim sam wpis rejestracji nie dowodzi wykonania badania.

Odniesienie techniczne: [HL7 FHIR R4: AppointmentStatus](https://www.hl7.org/fhir/R4/valueset-appointmentstatus.html). Statusy „booked” i „arrived” rozróżniają rezerwację od przybycia; wykonanie konkretnego badania w ćwiczeniu potwierdza odrębna karta. Bez kodowania FHIR, rezerwacji i retrospektywnego wnioskowania klinicznego.

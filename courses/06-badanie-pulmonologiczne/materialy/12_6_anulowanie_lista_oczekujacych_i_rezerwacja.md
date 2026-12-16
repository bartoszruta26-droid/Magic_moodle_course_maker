# 12.6. Odwołanie terminu, lista oczekujących i rezerwacja

**Cel:** osobno zapisać status poprzedniego terminu i ewentualnego następnego. Wszystkie przykłady to symulacja organizacyjna. Rejestr wskazuje, że wtorkowa wizyta o 10:30 została anulowana.

| Kolejny ślad w rejestrze | Co można przekazać w symulacji? |
| --- | --- |
| Nie ma kolejnego terminu ani wpisu na listę. | Wtorek odwołany, nowego terminu nie ustalono. Nie obiecuj, że ktoś już umieścił osobę na liście. |
| Zapisano przyjęcie na listę oczekujących. Nie ma potwierdzonej daty. | Wtorek odwołany; potwierdzono oczekiwanie, nie rezerwację. Nie podawaj terminu jako pewnego. |
| Zapisano i potwierdzono nową rezerwację na piątek o 09:00. | Wtorek odwołany; piątek o 09:00 jest nową, potwierdzoną rezerwacją. Nie opisuj wizyty jako odbytej. |

**Klucz (3 punkty):** po 1 punkcie za rozróżnienie stanów obu zapisów i niedodawanie niepotwierdzonego ustalenia. W fikcyjnym formularzu zapisz źródło potwierdzenia, nie tylko datę.

Źródło techniczne: [HL7 FHIR R4: AppointmentStatus](https://hl7.org/fhir/R4/valueset-appointmentstatus.html). Wartości „cancelled”, „waitlist” i „booked” pokazują różnicę pojęć; ćwiczenie nie wymaga kodowania ani zmiany realnej rezerwacji.

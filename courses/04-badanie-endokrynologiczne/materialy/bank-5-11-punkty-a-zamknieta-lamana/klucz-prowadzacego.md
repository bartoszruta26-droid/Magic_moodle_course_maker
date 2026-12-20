# Klucz 5.11. Te same punkty: znaczniki, łamana czy obrys?

**Cel oceniania:** uczestnik czyta typ geometrii i kolejność punktów, nie dopowiada niezakodowanego odcinka i nie przypisuje arbitralnych jednostek fizycznych.

| Punkty | Odpowiedź i uzasadnienie |
|---|---|
| 1 + 1 | `MULTIPOINT` to A, B i C bez odcinków (1). `POLYLINE` A,B,C zawiera A–B i B–C (1). |
| 1 + 1 | A–B ma długość 3, B–C 4, razem **7 jednostek siatki** (1). Zapis jest otwarty, bo pierwszy i ostatni punkt różnią się (1). |
| 1 + 1 | Zapis **A,B,C,A** dodaje odcinek C–A i powtarza punkt początkowy na końcu (1). C–A ma długość √(3²+4²)=5, więc obwód to **12 jednostek** (1). |
| 1 + 1 | B–A ma długość 3, A–C 5. Kolejność B,A,C zmienia zestaw odcinków, więc wynik to **8 jednostek** (1 za długość z uzasadnieniem). Bez skali klatki nie podajemy wyniku w milimetrach (1). |

**Razem: 8 pkt.** Uznaj równoważne zapisy odcinków i obliczeń. Informacja zwrotna przy automatycznym domknięciu: „Wypisz tylko pary sąsiadujące w podanej kolejności, a potem sprawdź, czy pierwszy punkt powtórzono na końcu”.

[Podstawa merytoryczna: DICOM PS3.3, C.18.6](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.18.6.html). To zadanie dotyczy geometrii zapisu, nie interpretacji klinicznej ani pomiaru na prawdziwym obrazie.

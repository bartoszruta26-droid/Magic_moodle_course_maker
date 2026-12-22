# 5.6 · Zadanie: nie scalaj wpisów detektora po fizycznym ID

**Cel:** sprawdź automatycznie skrócony raport o fikcyjnej akwizycji wieloenergetycznego CT.

W DICOM indeks detektora numeruje **wpis** sekwencji, a `X-Ray Detector ID` identyfikuje fizyczny detektor. Ten sam detektor może mieć kilka wpisów reprezentujących różne wyjścia energetyczne. Etykieta wpisu jest opcjonalna. **Przykład:** jeśli wpisy 1 i 2 mają to samo fizyczne ID, tor wskazujący indeks 2 nadal kieruje do wpisu 2, nie do pierwszego wiersza o pasującym ID.

Fikcyjna sekwencja detektorów:

| Indeks wpisu | Fizyczne ID | Etykieta |
|---:|---|---|
| 1 | MOD-X | Przedział A |
| 2 | MOD-X | Przedział B |
| 3 | MOD-Y | Brak |

Tory fikcyjnego obiektu mają następujące odsyłacze: tor 1 → indeks 2, tor 2 → indeks 1, tor 3 → indeks 3. Skracający raport usunął drugi wiersz o ID MOD-X i przepisał etykietę „Przedział A” do toru 1. Technik dopisał, że wiersz 3 „bez etykiety” nie ma fizycznego detektora.

1. Dla każdego toru podaj prawidłowy indeks detektora, fizyczne ID i dostępną etykietę.
2. Ile wpisów sekwencji i ile różnych fizycznych ID widzisz?
3. Wskaż oba błędy raportu i zaproponuj jedną regułę, która zapobiega pierwszemu.
4. Jeśli otrzymasz jedynie skróconą tabelę bez oryginalnego wpisu 2, co napiszesz o odsyłaczu toru 1?

Maksymalnie 8 pkt. Źródło: [DICOM PS3.3 C.8.2.2.2](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.2.2.2.html) i [C.8.2.2.3](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.2.2.3.html). Bez obrazów, sterowania skanerem i interpretacji klinicznej.

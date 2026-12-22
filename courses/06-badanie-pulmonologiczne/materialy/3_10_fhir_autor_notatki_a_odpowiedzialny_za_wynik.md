# 3.10. Kto potwierdził odczyt, a kto dopisał uwagę?

**Cel:** W fikcyjnym przekazaniu wyniku odróżnisz osobę odpowiedzialną za obserwację od autora notatki oraz czas pomiaru od czasu dopisania komentarza.

## Teoria

W HL7 FHIR R5 `Observation.performer` wskazuje, kto odpowiada za stwierdzenie, że zapisana wartość jest prawdziwa. Nie jest to automatycznie każda osoba, która później dopisała komentarz. `Observation.note` może zawierać adnotację z własnym autorem i czasem: `Annotation.author[x]` oraz `Annotation.time`.

`Observation.effective[x]` opisuje chwilę lub okres, do którego odnosi się właściwy wynik. W zapisie przykładowego pomiaru przyjmiemy rzeczywistą godzinę odczytu. Godzina dopisania uwagi nie przesuwa czasu pomiaru. Jeśli informacji o autorze adnotacji lub jej czasie nie zachowano, nie odtwarzaj ich na podstawie danych o obserwacji.

## Rozwiązany przykład

Na trenażerze odczyt wykonano o 09:00. Osoba A potwierdziła wartość w formularzu. O 09:25 osoba B dopisała „Na etykiecie urządzenia jest numer stanowiska 2”. W obserwacji zapisujesz `performer` = A i `effectiveDateTime` = 09:00 z właściwą datą i strefą. Adnotacja ma autora B i czas 09:25. Nie zmieniasz czasu odczytu i nie dopisujesz B do osób potwierdzających wartość.

## Zadanie do samodzielnego wykonania

W fikcyjnym protokole odczyt odpowiada godzinie 10:10. Osoba C odpowiada za podaną wartość. W wyeksportowanym rekordzie są dwie adnotacje:

| Adnotacja | Tekst | Dane towarzyszące |
| --- | --- | --- |
| 1 | „Szkic wykresu dołączono w osobnym pliku” | autor D, 10:40 |
| 2 | „Numer stanowiska nieczytelny na kopii” | brak autora i czasu |

Przypisz osoby i czasy do obserwacji oraz obu adnotacji. Czy druga uwaga jest dowodem, że D albo C wpisał ją o 10:40? Czy dopisanie uwagi stanowi ponowne potwierdzenie wartości?

### Odpowiedź i uzasadnienie

Obserwacja: C odpowiada za wartość; czas odczytu to 10:10. Adnotacja 1: D, 10:40. Adnotacja 2: pozostaw zapisany tekst, bez dopisywania autora lub czasu. Ani wspólny rekord, ani sąsiedztwo pierwszej uwagi nie przypisuje automatycznie drugiej uwagi tej samej osobie. Dopisanie komentarza nie stanowi ponownego potwierdzenia wartości. Jeśli źródło dokumentuje formalną korektę danych, to odrębna czynność, której nie zastępuje zwykły komentarz.

**Źródła:** HL7 FHIR R5, [`Observation.performer`, `effective[x]` i `note`](https://hl7.org/fhir/R5/observation-definitions.html) oraz [typ `Annotation`](https://hl7.org/fhir/R5/datatypes-definitions.html#Annotation). Przykłady nie zawierają danych pacjentów.

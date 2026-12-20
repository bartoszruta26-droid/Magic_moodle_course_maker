# 3.11. Obserwacja przypisana do wizyty nie musi pochodzić z czasu wizyty

**Cel:** rozdzielisz w fikcyjnym wywiadzie i dokumentacji powiązanie obserwacji z wizytą od czasu, którego dotyczy obserwacja.

## Teoria

W HL7 FHIR R5 pole `Observation.encounter` wskazuje wizytę lub inne spotkanie związane z obserwacją. Pole `Observation.effective[x]` opisuje czas istotny dla samej obserwacji. Zwykle obserwacja dotyczy czasu wizyty, ale może też być powiązana z wizytą, chociaż wykonano ją wcześniej. Samo odwołanie do wizyty nie pozwala zastąpić brakującego czasu obserwacji godziną rozpoczęcia wizyty.

## Przykład rozwiązany

Fikcyjna wizyta W-1 zaczęła się o **09:00** i skończyła o **09:20**. W zapisie zaznaczono, że odczyt O-1 wykonano o **08:45** w ramach przygotowania do W-1. O-1 jest powiązany z W-1 i został wykonany przed wizytą. Zdania „odczyt należy do dokumentacji tej wizyty” oraz „odczyt wykonano w czasie wizyty” nie znaczą tego samego. Drugie zdanie byłoby tu nieprawdziwe.

## Ćwiczenie samodzielne

Fikcyjna wizyta W-2 trwała od **11:00 do 11:30**. Wszystkie podane godziny są z tego samego dnia. Przyjmij wyłącznie powiązania zapisane w tabeli.

| Wpis | Zapisany czas obserwacji | Odnośnik do wizyty |
| --- | --- | --- |
| A | 10:50 | W-2 |
| B | 11:10 | Brak |
| C | Nie podano | W-2 |
| D | 11:45 | W-2 |

Dla A–D podaj oddzielnie: **czy zapis wiąże obserwację z W-2** oraz **czy jej czas wypada w granicach W-2**. Wskaż, o co dopytasz w przypadku C.

## Odpowiedź i uzasadnienie

| Wpis | Powiązanie zapisane? | Czas wypada w granicach wizyty? |
| --- | --- | --- |
| A | Tak | Nie, odczyt jest wcześniejszy. |
| B | Nie podano | Tak, ale zbieżność godzin nie dowodzi powiązania. |
| C | Tak | Nie da się ustalić. |
| D | Tak | Nie, odczyt jest późniejszy. |

Dla C zapytaj: „Kiedy wykonano obserwację lub jakiego okresu dotyczyła?”. Nie wpisuj godziny 11:00 w zastępstwie. D pozostaje powiązany, ponieważ tabela podaje to wprost; nie uznajemy na tej podstawie, że każda późniejsza obserwacja ma taki sam związek.

To ćwiczenie z opisu fikcyjnych rekordów, nie pełne kodowanie FHIR ani wskazówka dotycząca opieki.

- [Program kursu: moduł 3.11](../course.md)
- [HL7 FHIR R5: `Observation.encounter` i `Observation.effective[x]`](https://hl7.org/fhir/R5/observation-definitions.html#Observation.encounter)

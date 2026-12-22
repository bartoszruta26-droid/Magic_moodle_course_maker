# 2.11. Jak sprawdzić, jakie pytanie widziała osoba odpowiadająca?

**Cel:** W historycznym eksporcie FHIR R5 odróżnisz zapisane brzmienie pytania od tekstu aktualnego formularza i wskażesz, kiedy odpowiedzi nie da się wiarygodnie przypisać do okresu.

## Teoria

`QuestionnaireResponse.item.linkId` wskazuje pozycję w powiązanym formularzu. `QuestionnaireResponse.item.text` opisuje tekst pokazany nad pozycją. To pole opcjonalne: może pomóc odczytać historyczną odpowiedź bez otwierania definicji formularza. HL7 zaleca, by tekst odpowiadał właściwej pozycji `Questionnaire`, ale późniejsza zmiana formularza oznacza, że dziś możesz widzieć inne brzmienie.

Nie zastępuj zachowanego tekstu aktualną etykietą tylko dlatego, że `linkId` pozostał taki sam. Gdy tekstu nie ma, poszukaj definicji wersji wskazanej w `QuestionnaireResponse.questionnaire`. Jeśli nie masz tekstu ani właściwej definicji, nie zgaduj okresu. Sam tekst z rekordu pomaga ustalić brzmienie, ale nie jest niezależnym dowodem, że interfejs dokładnie tak je wyświetlił.

## Rozwiązany przykład

W fikcyjnym formularzu szkoleniowym v1 pole `dziennik` brzmiało „Czy zapisałeś obserwację w ostatnich 7 dniach?”. W v2 ten sam identyfikator ma tekst „Czy zapisałeś obserwację od wczoraj?”. Odpowiedź historyczna wskazuje v1, zachowuje w `item.text` wersję z 7 dniami i ma wartość „Tak”. Podsumowanie „zapis w ostatnich 7 dniach” jest zgodne z rekordem. „Zapis od wczoraj” nie wynika z tej odpowiedzi. Porównując dane szkoleniowe, oznacz dwa różne okna zamiast połączyć odpowiedzi jak na jedno pytanie.

## Zadanie do samodzielnego wykonania

Wszystkie rekordy zawierają `linkId` = `plan` i wartość „Tak”. Aktualna wersja v3 pyta: „Czy plan był dostępny dzisiaj?”.

| Rekord | Odwołanie do formularza | Zachowany tekst i dostęp do starszej definicji |
| --- | --- | --- |
| A | v2 | Zapisano pytanie „Czy plan był dostępny w ubiegłym tygodniu?” |
| B | v2 | Brak tekstu; archiwalna v2 potwierdza pytanie o ubiegły tydzień |
| C | bez wersji | Brak tekstu; dostępna jest tylko v3 |

Dla których rekordów wpiszesz „Tak, plan był dostępny w ubiegłym tygodniu”? Czy któryś potwierdza dostępność dzisiaj?

### Odpowiedź i uzasadnienie

A zachował pytanie o ubiegły tydzień. W B ten sam okres wynika z dostępnej, właściwej wersji formularza. W C możesz odnotować „Tak, okres nieustalony”; samo dopasowanie identyfikatora do aktualnej v3 nie pozwala ustalić, jakie pytanie zadano. Żaden z trzech rekordów nie potwierdza dostępności dzisiaj.

**Źródło:** HL7 FHIR R5, [`QuestionnaireResponse.item.text`](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.item.text) i [`QuestionnaireResponse.questionnaire`](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.questionnaire). Przykłady są fikcyjne i nie zawierają danych zdrowotnych.

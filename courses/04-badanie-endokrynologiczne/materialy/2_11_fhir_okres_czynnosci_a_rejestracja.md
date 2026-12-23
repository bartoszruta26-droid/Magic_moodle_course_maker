# 2.11. Godzina czynności, okres jej trwania i moment rejestracji

**Cel:** odróżnić czynność opisaną jedną godziną od czynności opisanej okresem i obliczyć wyłącznie odstępy wynikające z zapisu.

## Teoria

W FHIR R5 pole `Provenance.occurred[x]` opisuje, kiedy czynność miała miejsce. W zapisie JSON wybieramy jedną postać: `occurredDateTime` dla daty i czasu albo `occurredPeriod` dla okresu. `recorded` określa moment zarejestrowania informacji o czynności. Daty rejestracji nie należy kopiować w miejsce brakującej granicy okresu. Pojedyncza godzina oznaczenia formularza jako sprawdzonego nie mówi, ile trwało sprawdzanie.

## Przykład rozwiązany

W fikcyjnym dzienniku przegląd odpowiedzi trwał od 09:14 do 09:22, a zarejestrowano go o 09:25. Udokumentowany przegląd trwał 8 minut. Od jego końca do rejestracji upłynęły 3 minuty. To dwa różne odstępy; 11 minut od rozpoczęcia do wpisu nie jest czasem trwania przeglądu.

## Ćwiczenie samodzielne

| Karta | Czynność i zapis jej czasu | Rejestracja |
|---|---|---:|
| A | Przegląd odpowiedzi: 13:06–13:15 | 13:21 |
| B | Oznaczenie formularza jako sprawdzonego: 13:15 | 13:21 |
| C | Przegląd odpowiedzi: początek 13:06, koniec nieudokumentowany w udostępnionym zapisie | 13:21 |

Wszystkie godziny dotyczą tego samego dnia i tej samej strefy. Wskaż odpowiednią postać pola dla każdej czynności i ustal, które odstępy można podać. Czy równa godzina rejestracji pozwala wpisać tę samą długość przeglądu?

## Odpowiedź i uzasadnienie

- **A:** `occurredPeriod` z dwiema granicami. Przegląd trwał 9 minut. Od końca do rejestracji minęło 6 minut.
- **B:** `occurredDateTime` dla oznaczenia jako sprawdzone. Rejestracja nastąpiła 6 minut po oznaczeniu. Czasu trwania przeglądu nie podano.
- **C:** `occurredPeriod` z udokumentowanym początkiem. Między początkiem a rejestracją było 15 minut, ale nie jest to długość przeglądu. Bez końca nie da się obliczyć również opóźnienia od zakończenia do rejestracji.

Nie wyciągamy wniosków o stanie zdrowia. Karty są fikcyjne i zawierają wyłącznie czasy potrzebne do ćwiczenia.

Źródło: [HL7 FHIR R5, Provenance](https://www.hl7.org/fhir/R5/provenance.html).

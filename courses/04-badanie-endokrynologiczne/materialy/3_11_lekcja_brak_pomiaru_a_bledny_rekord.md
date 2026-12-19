# 3.11. Niewykonany pomiar a błędnie utworzony rekord

**Cel:** rozróżnić brak wyniku po niewykonanym pomiarze od wycofania rekordu, który nie powinien był powstać.

## Teoria

W HL7 FHIR R5 pole `Observation.status` opisuje stan obserwacji, a nie jej wartość. `cancelled` oznacza, że wyniku nie ma, bo pomiar nie został rozpoczęty lub nie został ukończony. `entered-in-error` oznacza wycofanie wcześniej wydanego rekordu, który nie powinien był istnieć. W definicji HL7 ta druga etykieta nie zastępuje `cancelled`, gdy doszło do rzeczywistej czynności. Brak wyniku nie oznacza zera ani normy.

## Rozwiązany przykład

W fikcyjnej karcie zapisano zamiar pomiaru obwodu ramienia, lecz pomiaru nie rozpoczęto i czynność odwołano. Pasuje `cancelled`; obwodu nie wpisujemy. Na drugiej karcie podczas prezentacji szkoleniowej opublikowano przez pomyłkę rekord fikcyjnego pomiaru w dokumentacji, choć takiej czynności nie było i rekord nie powinien istnieć. Wycofanie tego rekordu odpowiada `entered-in-error`.

## Zadanie samodzielne

- **Karta A:** rozpoczęto fikcyjny pomiar wysokości, ale zapis przerwano przed uzyskaniem odczytu. Pomiaru już nie kończono.
- **Karta B:** wcześniej wydany wpis „obwód przedramienia 26 cm” był tekstem demonstracyjnym. Nie przeprowadzono czynności, której miał dotyczyć, a wpis oficjalnie wycofano.
- **Karta C:** w przekazanym wycinku widnieje tylko napis „brak wartości”; nie wiadomo, czy pomiar podjęto ani czy wpis wycofano.

Przypisz pasujący status tam, gdzie pozwalają na to fakty. W którym przypadku sam brak wartości nie pozwala wybrać między dwoma statusami?

## Odpowiedź i uzasadnienie

A: `cancelled`, bo czynność rozpoczęto, lecz nie ukończono pomiaru. B: `entered-in-error`, bo wycofano wcześniej wydany wpis, który nigdy nie dokumentował rzeczywistej czynności. Liczby 26 cm nie używamy jako wyniku. C: nie rozstrzygamy na podstawie wycinka; trzeba odczytać status lub ustalić historię rekordu. Żadnej z tych luk nie wypełniamy zerem.

To ćwiczenie z odczytu dokumentacji, nie instrukcja edycji dokumentacji pacjenta ani interpretacja kliniczna.

**Źródło:** [HL7 FHIR R5, ObservationStatus](https://hl7.org/fhir/R5/codesystem-observation-status.html).

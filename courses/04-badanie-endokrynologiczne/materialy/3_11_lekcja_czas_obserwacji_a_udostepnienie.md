# 3.11. Godzina obserwacji a godzina udostępnienia wpisu

**Cel:** Na podstawie dwóch znaczników czasu odtworzysz kolejność obserwacji w fikcyjnym badaniu i wskażesz, kiedy danych nie wystarcza do ustalenia kolejności.

## Teoria

Godzina obserwacji mówi, kiedy wykonano pomiar lub stwierdzono opisywaną cechę. Godzina udostępnienia mówi, od kiedy dana wersja wyniku była dostępna w systemie. To dwie różne osie czasu: kolejność pojawiania się kart na ekranie może być inna niż kolejność zdarzeń, których dotyczą. Udostępnienie nie oznacza też, że odbiorca już odczytał wynik. Jeśli w karcie nie ma godziny obserwacji, nie przepisuj w jej miejsce godziny udostępnienia.

## Przykład rozwiązany

W fikcyjnym warsztacie przerwa zaczęła się o 10:00. Kartę A sporządzono na podstawie obserwacji z 09:56; udostępniono ją o 10:14. Karta B dotyczy obserwacji z 10:04 i była dostępna od 10:06. Obie godziny podano według tego samego zegara, tego samego dnia.

- Przed przerwą była obserwacja A, po rozpoczęciu przerwy była obserwacja B.
- Najpierw udostępniono B (10:06), choć najpierw wykonano A (09:56).
- Od obserwacji A do jej udostępnienia upłynęło 18 minut. To nie jest czas do odczytania karty.

## Ćwiczenie samodzielne

W drugim warsztacie przerwa zaczęła się o 11:30. Zegary i data są wspólne dla wszystkich kart.

| Karta | Kiedy obserwowano | Kiedy udostępniono wpis |
|---|---|---|
| C | 11:27 | 11:42 |
| D | 11:33 | 11:35 |
| E | Brak godziny w karcie | 11:36 |

1. Uporządkuj karty według udostępnienia, a potem podaj kolejność znanych obserwacji.
2. Ile minut upłynęło od obserwacji D do jej udostępnienia?
3. Czy na podstawie tabeli można wpisać, że obserwacja E była po rozpoczęciu przerwy? Zapisz jedno zdanie do dokumentacji, nie uzupełniając brakującego faktu.

## Odpowiedź i uzasadnienie

1. Udostępniono kolejno D, E, C. Spośród obserwacji o znanej godzinie C była pierwsza (11:27), D druga (11:33). Nie da się wstawić E do tej kolejności.
2. D: 11:35 − 11:33 = 2 minuty.
3. Nie. Poprawny zapis: „Wpis E udostępniono o 11:36; brak godziny obserwacji, więc nie ustalono jej położenia względem początku przerwy”. To, że karta stała się dostępna po 11:30, nie dowodzi, że wtedy też wykonano obserwację.

**Źródło pojęć:** [HL7 FHIR R4: Observation.effective[x] i Observation.issued](https://hl7.org/fhir/R4/observation-definitions.html#Observation.effective_x_). Standard rozróżnia czas, do którego odnosi się obserwacja, i czas udostępnienia danej wersji. Przykłady są fikcyjne i uczą dokumentacji, nie interpretacji klinicznej.

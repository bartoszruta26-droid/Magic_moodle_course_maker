# 4.1. Sukces zdarzenia audytowego a sukces czynności

**Cel:** rozpoznasz, jakiej czynności dotyczy status powodzenia i czego nie można wywnioskować z samego wpisu audytowego.

## Teoria

HL7 FHIR R5 AuditEvent dokumentuje określone zdarzenie. Pole `code` opisuje jego rodzaj, `recorded` określa czas zarejestrowania, a opcjonalne `outcome` odnosi się do powodzenia lub niepowodzenia tego zdarzenia. Wpis może dokumentować nieudaną czynność. Dodatkowo sam status sukcesu nie zawsze oznacza pełne wykonanie wszystkich oczekiwanych elementów, dlatego należy odczytać szczegóły. Nie wolno utożsamiać dostępności wpisu audytowego z poprawnością oznaczenia laboratoryjnego.

## Rozwiązany przykład

W fikcyjnym środowisku do nauki jakości danych zapisano zdarzenie „kontrola zgodności jednostki”, status „niepowodzenie”. Dziennik audytowy zawiera wpis, więc potwierdzono zarejestrowanie tego zgłoszenia. Nie oznacza to pomyślnego przejścia kontroli. Jeżeli inny wpis opisuje „odczyt arkusza”, status „sukces”, potwierdza w ramach źródła odczyt, nie wykonanie kontroli każdej pozycji.

## Zadanie

Karty dotyczą czterech niezależnych ćwiczeń na fikcyjnych rekordach; uproszczone opisy nie są pełnymi zasobami FHIR.

| Karta | Rodzaj zarejestrowanego zdarzenia | Outcome / szczegóły |
|---|---|---|
| A | sprawdzenie jednostki | niepowodzenie; niezgodna etykieta |
| B | otwarcie arkusza | sukces |
| C | przekazanie zestawu 5 kart | sukces; potwierdzono 3 z 5 |
| D | sprawdzenie jednostki | brak pola outcome |

1. Ustal, czy w każdym przypadku potwierdzono istnienie wpisu i rodzaj zdarzenia.
2. Czy w A lub D możesz stwierdzić, że kontrola jednostki zakończyła się powodzeniem?
3. Czy B pozwala przyjąć, że każda karta arkusza jest poprawna? Ile kart z C ma potwierdzone przekazanie? Czy wolno automatycznie uznać pozostałe za nieprzekazane?
4. Napisz raport w dwóch zdaniach, zachowując rozróżnienie między statusem zdarzenia a zweryfikowaną treścią.

## Odpowiedź i uzasadnienie

A–D mają wpisy opisujące wskazane zdarzenia. W A kontrola nie powiodła się, w D wynik nieustalony; brak pola nie oznacza sukcesu. B dokumentuje otwarcie arkusza, nie pomyślną kontrolę. W C potwierdzono 3/5 (60%) kart; pozostałe dwie są niepotwierdzone, niekoniecznie odrzucone. Przykładowy raport: „W dzienniku odnotowano odczyt, nieudaną kontrolę, kontrolę bez wyniku oraz przekazanie z potwierdzeniem trzech kart. Treść pozostałych dwóch kart i poprawność całego zestawu wymagają niezależnej kontroli”. Nie przypisujemy statusu zdrowia na podstawie wpisu systemowego.

Źródło: [HL7 FHIR R5 AuditEvent – definicje code, recorded i outcome](https://hl7.org/fhir/R5/auditevent-definitions.html). Materiał ćwiczy jakość dokumentowania, nie dotyczy postępowania klinicznego.

# Moduł 5.1 — Kiedy zapisy czasu są sprzeczne po przeliczeniu na UTC?

**Fikcyjna karta dokumentacji.** To ćwiczenie z porównywania zapisów, nie ocena postępowania klinicznego.

Potwierdzenie odbioru zarejestrowano dokładnie o **08:04:00 UTC**. Dziennik A wyświetla czas późniejszego wpisu jako **09:11 +01:00**, zaokrąglając do najbliższej minuty, z granicą 30 s zaokrąglaną w górę. Źródłowe czasy są zapisane w pełnych sekundach. Dziennik B ma dotyczyć tego samego wpisu; warianty rozpatruj osobno.

## Zadanie

Najpierw wyznacz dopuszczalny zakres czasu wpisu z A. Następnie dla każdego wariantu wskaż, czy B doprecyzowuje A, przeczy mu, czy nie pozwala na porównanie.

## Klucz

Po przeliczeniu etykieta A to **08:11 UTC**. Dopuszczalny czas źródłowy mieści się między **08:10:30 a 08:11:29 UTC**, włącznie.

| Zapis B | Wniosek |
|---|---|
| 08:10:50 UTC, ten sam wpis, pełna dokładność do sekundy | Zgodny. Ustala odstęp od potwierdzenia na 6 min 50 s. |
| 08:10:20 UTC, ten sam wpis, pełna dokładność do sekundy | Sprzeczny z A: wyprzedza jego dolną granicę o 10 s. Nie wybieraj czasu tylko dlatego, że B ma sekundy. |
| 08:10:50, bez strefy i bez potwierdzonego przesunięcia | Nie można ustalić zgodności na podstawie samych cyfr. |

**Ocena odpowiedzi:** wskaż dolną i górną granicę A oraz uzasadnij, dlaczego dokładniejszy format nie rozstrzyga sprzeczności. Przed rozstrzygnięciem sprawdź tożsamość wpisu, regułę zaokrąglenia i strefę.

Zobacz też: [Zmiana strefy a chwila rejestracji](5_1_strefa_wyswietlania_a_czas_rejestracji.md).

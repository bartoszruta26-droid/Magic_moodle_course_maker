# Moduł 107 · Czy podpowiedź potwierdza cel pola? (8 pkt)

**Cel:** ocenisz kryterium WCAG 2.2 1.3.5 w fikcyjnej karcie zapisów bez używania prawdziwych danych.

## Teoria i przykład rozwiązany

Cel popularnego pola o osobie wypełniającej formularz, np. „Twoje nazwisko”, powinien być zapisany w sposób odczytywalny przez program, jeśli technologia to umożliwia. Widoczna etykieta pomaga użytkownikowi, lecz nie zastępuje odpowiedniego oznaczenia. Przeglądarka może też zgadnąć, co wpisać, nawet gdy kod nie podaje celu. Z kolei przy prawidłowym kodzie może nie mieć zapisanych danych do podpowiedzenia.

Przykład: pole „Twoje nazwisko” ma `type="text"` i `autocomplete="family-name"`. W czystym profilu nic się nie podpowiada. To nie obala wyniku kontroli tego pola: atrybut wskazuje cel zgodny z etykietą.

## Praktyka samodzielna

| Pole w makiecie HTML | Oznaczenie | Obserwacja |
|---|---|---|
| A · Twój numer telefonu | `type="tel"`, brak oznaczenia celu | przeglądarka podpowiada numer |
| B · Twój numer telefonu | `type="tel" autocomplete="tel"` | brak podpowiedzi |
| C · Twój kod pocztowy | `type="text" autocomplete="country-name"` | przeglądarka podpowiada kraj |
| D · Tytuł warsztatu | `type="text"` | brak podpowiedzi |

Załóż, że poza pokazanymi atrybutami nie ma innego programowego oznaczenia celu.

1. Oceń każde pole: prawidłowo oznaczone, nieprawidłowo oznaczone albo poza opisanym zakresem. Uzasadnij wybory. (4 pkt)
2. Zaproponuj brakujący lub poprawny atrybut dla A i C. Zachowaj ich etykiety. (2 pkt)
3. Ułóż próbę odbiorczą dla poprawionego pola C w pustym profilu przeglądarki. Co sprawdzisz w kodzie i jak potraktujesz brak podpowiedzi? (2 pkt)

[Źródło: W3C, WCAG 2.2, 1.3.5](https://www.w3.org/WAI/WCAG22/Understanding/identify-input-purpose.html).

# Moduł 107 · Czy stan rozwinięcia dotyczy właściwego panelu? (8 pkt)

**Cel:** sprawdzisz obsługę dwóch niezależnych paneli w fikcyjnej karcie kursu, porównując widoczność i stan dostępny programowo.

## Teoria i przykład rozwiązany

Przycisk odsłaniający treść udostępnia `aria-expanded`: `true`, jeśli jego panel jest widoczny, i `false`, jeśli własny panel jest ukryty. Dwa niezależne przyciski opisują dwa oddzielne panele. Jeżeli klawiatura otworzy „Przykład”, stan „Wskazówki” nie musi się przez to zmienić. Nie wystarczy, że oba przyciski mają czytelne etykiety, jeżeli programowo przekazują stan niezgodny z widokiem.

Przykład: „Materiały” są ukryte, „Wzór odpowiedzi” jest pokazany. Oczekujesz odpowiednio `false` i `true` na przyciskach. Jeżeli kod daje obu `true`, sprawdzanie pojedynczej, otwartej treści nie ujawni błędu drugiej.

## Samodzielna praktyka

Na początku panele A i B są zwinięte. Każdy ma działać niezależnie.

| Krok | Panel A po działaniu | Panel B po działaniu | Odczytane `aria-expanded` A/B |
|---|---|---|---|
| 1 · Enter na A | otwarty | ukryty | true / true |
| 2 · Spacja na B | otwarty | otwarty | true / true |
| 3 · Enter na A | ukryty | otwarty | false / false |

1. Dla każdego kroku zapisz właściwą parę stanów. (3 pkt)
2. Wskaż, na którym przycisku w kroku 1 i w kroku 3 występuje niezgodność. (2 pkt)
3. Zaproponuj poprawkę do modelu stanu oraz próbę odbiorczą, która obejmuje oba przyciski i porównuje skutek z informacją odczytywalną programowo. (3 pkt)

[Źródło: W3C WAI-ARIA APG, Disclosure Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/).

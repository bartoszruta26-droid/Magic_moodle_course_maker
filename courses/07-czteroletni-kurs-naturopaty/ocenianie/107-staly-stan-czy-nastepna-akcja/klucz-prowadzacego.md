# Klucz prowadzącego: nazwa przycisku i stan wyciszenia

1. **A** pasuje do ustalonego wzorca. Nazwa „Wyciszenie lektora” opisuje funkcję, a stan wciśnięty oznacza włączone wyciszenie, czyli brak dźwięku.
2. W **B** przy włączonym dźwięku powinno być `false`, a przy wyciszeniu `true`. Odwrócenie oznacza, że osoba otrzymuje przeciwną informację do rzeczywistej.
3. **C** opisuje następną akcję. Sam brak `aria-pressed` nie jest błędem tego wzorca, ale C nie trzyma się wspólnej decyzji. Zastosuj stałe „Wyciszenie lektora” i stany jak w A.
4. Przejdź do kontrolki Tabem i włącz oraz wyłącz wyciszenie Enterem lub Spacją; porównaj efekt w odtwarzaczu. Na co najmniej dwóch stronach porównaj odczytaną nazwę i stan przed oraz po naciśnięciu, np. czytnikiem. Nazwa powinna pozostać taka sama, natomiast stan ma odpowiadać rzeczywistemu wyciszeniu.

## Rubryka (8 punktów)

- 2 pkt: 1 za wskazanie A, 1 za prawidłowe znaczenie `true`.
- 2 pkt: 1 za obie poprawne wartości w B, 1 za opis rozbieżności dla użytkownika.
- 2 pkt: 1 za rozpoznanie wzorca następnej akcji bez wymogu `aria-pressed`, 1 za ujednolicenie C w obu stanach.
- 2 pkt: 1 za sprawdzenie klawiaturą i efektu, 1 za porównanie dostępnej nazwy i stanu na dwóch stronach.

Uznaj równoważne opisy i kolejność testów. Nie utożsamiaj wyboru wzorca przez projekt z zakazem drugiego wzorca w WCAG. Klucz trzymaj osobno od materiału uczestnika.

**Źródła:** W3C [ARIA APG, Button Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/button/) i [WCAG 2.2, kryterium 3.2.4](https://www.w3.org/WAI/WCAG22/Understanding/consistent-identification.html).

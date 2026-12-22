# Moduł 107 · Klucz: zakres nagłówka po eksporcie

W pierwszym wierszu zmień trzy atrybuty na `scope="col"`. W wierszach danych zmień zakres komórek „Zespół A” i „Zespół B” na `scope="row"`. Liczby zostają w `td`. Można użyć `thead` i `tbody`, lecz samo ich dodanie nie naprawi odwróconych atrybutów.

Pierwsza dziewiątka to „Zespół A, Sprawdzone”. Druga to „Zespół B, Zgłoszone”. Podpis informuje, że tabela dotyczy stanu materiałów, ale nie pozwala rozróżnić obu wartości. Po zapisie sprawdź w wygenerowanym HTML, czy `scope` zachowało właściwe wartości. W jednorazowej instancji szkoleniowej przejdź w trybie czytnika do obu komórek i sprawdź kontekst wiersza i kolumny; forma wypowiedzi czytnika może się różnić.

## Kryteria (8 pkt)

- 2 pkt: wszystkie trzy nagłówki w pierwszym wierszu mają `scope="col"`.
- 2 pkt: oba nagłówki wierszy danych mają `scope="row"`.
- 1 pkt: poprawne wskazanie wiersza i kolumny pierwszej dziewiątki.
- 1 pkt: poprawne wskazanie wiersza i kolumny drugiej dziewiątki.
- 1 pkt: kontrola atrybutów w wygenerowanym HTML po zapisie.
- 1 pkt: próba z czytnikiem sprawdza kontekst obu wartości i wskazuje, że sam podpis nie wystarcza.

Nie wymaga się od uczestnika konkretnego czytnika ani jednej kolejności odczytywanych słów.

Źródła: [W3C WAI, Tables with Two Headers](https://www.w3.org/WAI/tutorials/tables/two-headers/) i [WCAG 2.2, informacje i relacje](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships.html).

# Moduł 107. Nagłówek wiersza a nagłówek kolumny

**Cel:** przypisać każdej liczbie w prostej tabeli dydaktycznej oba nagłówki, tak aby jej znaczenie nie zależało wyłącznie od wyglądu.

## Teoria

Pogrubienie pomaga odróżnić wizualnie nagłówek, ale samo nie oznacza go jako nagłówka tabeli. W prostej tabeli HTML z nagłówkami w pierwszym wierszu i kolumnie użyj komórek `th`: `scope="col"` dla nagłówków kolumn, a `scope="row"` dla etykiet poszczególnych wierszy. Podpis `caption` nazywa całą tabelę, nie zastępuje relacji między komórkami.

## Przykład rozwiązany

```html
<table>
  <caption>Fikcyjna liczba ukończonych ćwiczeń</caption>
  <tr><th scope="col">Grupa</th><th scope="col">Próba 1</th><th scope="col">Próba 2</th></tr>
  <tr><th scope="row">A</th><td>4</td><td>7</td></tr>
  <tr><th scope="row">B</th><td>7</td><td>6</td></tr>
</table>
```

Siódemki znaczą dwie różne rzeczy: „A, próba 2” oraz „B, próba 1”. Zapis semantyczny pozwala odczytać znaczenie każdej komórki również bez patrzenia na jej położenie.

## Zrób samodzielnie

W drugiej fikcyjnej tabeli wszystkie komórki pierwotnie zapisano jako `td`. W pierwszym wierszu są „Grupa”, „Kwiecień”, „Maj”. W drugim są „C”, „5”, „5”, a w trzecim „D”, „5”, „8”. Tabela ma przedstawiać liczbę oddanych prac.

1. Wskaż komórki do zamiany na `th` i dopisz właściwe wartości `scope`.
2. Rozwiń trzy piątki w trzy różne zdania, każde z nazwą grupy i miesiąca. Zaproponuj podpis tabeli.
3. Dodatkowy test: jeśli zamienisz miejscami wiersze C i D, co trzeba przenieść razem z liczbami, aby zachować znaczenie?

## Odpowiedź i uzasadnienie

„Grupa”, „Kwiecień” i „Maj” to `th scope="col"`; C i D to `th scope="row"`. Piątki oznaczają: „C oddała 5 prac w kwietniu”, „C oddała 5 prac w maju” i „D oddała 5 prac w kwietniu”. Proponowany podpis: „Liczba oddanych prac w kwietniu i maju”. Przy zamianie wierszy przenosimy nagłówek wiersza razem z jego danymi. Gdy tabela ma wielopoziomowe nagłówki, nie należy bez sprawdzenia stosować tej prostej reguły.

**Źródło:** [W3C WAI, Tables with Two Headers](https://www.w3.org/WAI/tutorials/tables/two-headers/). Przykłady są fikcyjne. Po wklejeniu do edytora kursu trzeba sprawdzić wynikową strukturę tabeli; wygląd podglądu nie potwierdza zachowania atrybutów.

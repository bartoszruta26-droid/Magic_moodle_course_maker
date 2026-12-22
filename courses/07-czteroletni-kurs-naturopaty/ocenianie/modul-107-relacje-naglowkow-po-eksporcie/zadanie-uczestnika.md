# Moduł 107 · Zadanie: czy nagłówki tabeli nadal wskazują właściwe komórki?

**Cel:** sprawdź, czy po przeniesieniu tabeli do edytora kursu nagłówki wierszy i kolumn zachowały właściwy zakres.

**Zasada:** w prostej tabeli `th scope="row"` nazywa wiersz, a `th scope="col"` nazywa kolumnę. Podpis opisuje całą tabelę, nie zastępuje relacji nagłówków z danymi.

**Rozwiązany przykład:** jeżeli kolumna nazywa się „Oddane”, a wiersz „Grupa R”, komórka 12 oznacza „Grupa R, Oddane: 12”. Oznaczenie „Grupa R” jako nagłówka kolumny nie wyraża tej relacji, nawet jeżeli tekst pozostaje pogrubiony.

## Przypadek testowy

Fikcyjna strona projektu przedstawia materiały zgłoszone i sprawdzone. Edytor zwrócił ten fragment:

```html
<table>
  <caption>Stan materiałów szkoleniowych</caption>
  <tr><th scope="row">Zespół</th><th scope="row">Zgłoszone</th><th scope="row">Sprawdzone</th></tr>
  <tr><th scope="col">Zespół A</th><td>12</td><td>9</td></tr>
  <tr><th scope="col">Zespół B</th><td>9</td><td>6</td></tr>
</table>
```

1. Wskaż dwie grupy błędnych atrybutów i zaproponuj poprawkę bez zmiany tekstu i liczb.
2. Napisz, jaki wiersz i kolumna powinny identyfikować każdą z dwóch komórek o wartości 9.
3. Podaj jedno sprawdzenie struktury po zapisaniu lekcji i jedno sprawdzenie praktyczne czytnikiem ekranu. Czy zachowanie samego podpisu wystarczy?

Maksymalnie 8 pkt. Źródło: [W3C WAI, tabele z nagłówkami wierszy i kolumn](https://www.w3.org/WAI/tutorials/tables/two-headers/).

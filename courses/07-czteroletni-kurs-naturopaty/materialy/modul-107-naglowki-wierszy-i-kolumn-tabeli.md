# Moduł 107 · Tabela: do którego wiersza i której kolumny należy liczba?

**Cel:** w prostej tabeli projektu końcowego oznaczysz nagłówki tak, żeby można było ustalić znaczenie pojedynczej liczby bez polegania na wyglądzie tabeli.

## Teoria

Pogrubienie działa wizualnie, ale nie mówi przeglądarce, że komórka nazywa wiersz albo kolumnę. W prostej tabeli danych `<th scope="col">` oznacza nagłówek kolumny, `<th scope="row">` oznacza nagłówek wiersza, a `<td>` to komórka z wartością. `<caption>` opisuje tabelę jako całość, nie zastępuje nagłówków. Powiązania pomagają m.in. użytkownikowi czytnika ekranu ustalić, do czego odnosi się odczytana liczba.

## Rozwiązany przykład

W fikcyjnym projekcie policzono zgłoszone i oddane karty ćwiczeń. Wyróżnienie tekstu „Grupa A” na niebiesko nie zastępuje oznaczenia wiersza.

```html
<table>
  <caption>Karty ćwiczeń w pilotażu kursu</caption>
  <thead>
    <tr>
      <th scope="col">Grupa</th>
      <th scope="col">Zgłoszone</th>
      <th scope="col">Oddane</th>
    </tr>
  </thead>
  <tbody>
    <tr><th scope="row">A</th><td>12</td><td>8</td></tr>
    <tr><th scope="row">B</th><td>10</td><td>7</td></tr>
  </tbody>
</table>
```

Dla komórki 7 można ustalić jednocześnie grupę B i kolumnę „Oddane”. Nie trzeba wnioskować z koloru, tekstu sąsiedniej komórki ani z aktualnego widoku.

## Zadanie

W innej tabeli pierwszy wiersz ma pola „Próba”, „Pierwszy odczyt” i „Drugi odczyt”. Wiersze A i B zawierają odpowiednio pary 5/7 i 7/5. Wszystkie komórki używają `td`, a nagłówki są tylko pogrubione. Jak je poprawisz? Podaj, jakie etykiety identyfikują wartość 7 w wierszu A i wartość 7 w wierszu B. Jak sprawdzisz wynik po zapisaniu lekcji?

## Odpowiedź i uzasadnienie

Oznacz trzy pola pierwszego wiersza jako `th scope="col"`, a A i B jako `th scope="row"`. Liczby zostaw w `td`. Dodaj tytuł tabeli, np. „Dwa odczyty w próbach A i B”. Siódemka z A należy do „Drugiego odczytu”, a siódemka z B do „Pierwszego odczytu”. Po zapisaniu sprawdź wygenerowany HTML oraz, jeśli jest dostępny, sposób nawigacji po obu komórkach w czytniku ekranu. Sam wygląd tabeli nie dowodzi zachowania powiązań.

Źródła: [W3C WAI, tabele z nagłówkami wierszy i kolumn](https://www.w3.org/WAI/tutorials/tables/two-headers/) i [WCAG 2.2, informacje i relacje](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships.html). Przykłady nie zawierają danych uczestników ani pacjentów.

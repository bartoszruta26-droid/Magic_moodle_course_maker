# 12.1. Pusta lista a usunięcie pola z dokumentu

**Cel:** rozróżnić w JSON Merge Patch zachowanie listy, zastąpienie jej pustą tablicą i usunięcie klucza.

## Teoria

W formacie JSON Merge Patch, jeżeli aktualizujemy obiekt, pominięty klucz nie zmienia jego dotychczasowej wartości. Pusta tablica `[]` zastępuje poprzednią listę, ale zostawia klucz. Wartość `null` w poprawce usuwa klucz z wyniku; nie pozostawia wartości `null` w dokumencie. Są to efekty techniczne formatu, a nie interpretacja medyczna. W fikcyjnym rejestrze lista zawiera wyłącznie nazwy odsyłaczy, nie pliki.

## Rozwiązany przykład

Wersja początkowa to `{"notatka":"szkic","zalaczniki":["instrukcja-A"]}`. Każdą poprawkę stosujemy osobno do wersji początkowej:

- `{"notatka":"sprawdzona"}` zostawia odsyłacz „instrukcja-A”.
- `{"zalaczniki":[]}` daje obecny klucz z listą o długości zero.
- `{"zalaczniki":null}` usuwa klucz z dokumentu. Nie mówi, czy plik istnieje w osobnym magazynie.

## Ćwiczenie samodzielne

Dokument ma treść `{"kontrola":{"opis":"A","odnosniki":["plik-X","plik-Y"]},"wersja":"szkic"}`. Dla każdej niezależnej poprawki zapisz wynik lub opisz dokładnie, które klucze i wartości przetrwały.

1. `{"kontrola":{"opis":"B"}}`
2. `{"kontrola":{"odnosniki":[]}}`
3. `{"kontrola":{"odnosniki":null}}`

W którym wyniku można zmierzyć długość obecnej tablicy i otrzymać zero? Który wynik dowodzi usunięcia pliku X z osobnego magazynu?

## Odpowiedź i uzasadnienie

1. `opis` zmienia się na B, a `odnosniki` zachowują oba wpisy.
2. `opis` nadal to A, a `odnosniki` to obecna tablica długości zero.
3. `opis` nadal to A, ale klucza `odnosniki` w obiekcie `kontrola` już nie ma.

W każdym przypadku `wersja` pozostaje „szkic”. Zero jest długością w przypadku 2, a brak pola w przypadku 3 nie jest długością. Żaden wynik nie dowodzi usunięcia pliku z magazynu; sprawdziliśmy wyłącznie treść dokumentu.

Źródło: [RFC 7396, sekcja 2](https://www.rfc-editor.org/rfc/rfc7396.html#section-2). Przykłady nie zawierają danych pacjentów.

# 12.1. Pole już nie istnieje: brak zmiany czy błąd poprawki?

**Cel:** rozpoznać, kiedy powtórzenie tej samej poprawki prowadzi do braku zmiany, a kiedy format traktuje je jako błąd.

## Teoria

Usuwając pole w JSON Merge Patch za pomocą wartości `null`, usuwamy je tylko wtedy, gdy jest obecne. Jeśli go nie ma, ta część poprawki nie zmienia dokumentu. Operacja `remove` w JSON Patch wymaga istniejącej ścieżki. Po wcześniejszym usunięciu jej ponowne wykonanie nie może odnieść sukcesu w tej postaci. Zasada dotyczy formatu poprawki, nie uprawnień użytkownika ani medycznego znaczenia pola.

## Rozwiązany przykład

W fikcyjnej karcie zapisano `{"wersja":"szkic","notatka":"A"}`. JSON Merge Patch `{"notatka":null}` daje `{"wersja":"szkic"}`. Powtórzenie tej poprawki pozostawia ten sam dokument. JSON Patch `[{"op":"remove","path":"/notatka"}]` zastosowany do tej samej początkowej karty także usuwa pole, ale powtórzony na wyniku napotyka brak ścieżki i kończy się błędem.

## Ćwiczenie samodzielne

Rozpatrz oddzielnie dwie fikcyjne karty:

- A: `{"kontrola":{"status":"szkic","opis":null}}`
- B: `{"kontrola":{"status":"szkic"}}`

Dla każdej przewidź skutek dwóch osobnych operacji: JSON Merge Patch `{"kontrola":{"opis":null}}` oraz JSON Patch `[{"op":"remove","path":"/kontrola/opis"}]`. Następnie ustal, co można powiedzieć o drugim zastosowaniu tej samej operacji w przypadku A.

## Odpowiedź i uzasadnienie

A: w obu formatach istniejące pole `opis` zostanie usunięte; status pozostaje „szkic”. Obecność pola z wartością `null` jest istotna dla operacji remove. B: Merge Patch pozostawia dokument bez zmian, a remove z JSON Patch zgłasza brak oczekiwanej ścieżki. Dlatego przy drugim zastosowaniu do wyniku A Merge Patch nic nie zmienia, a remove kończy się błędem. Sam brak pola nie dowodzi, dlaczego albo przez kogo zostało usunięte. Nie ponawiaj automatycznie operacji w niezweryfikowanej dokumentacji; najpierw ustal wynik pierwszego zapisu.

Źródła: [RFC 7396, sekcja 2](https://www.rfc-editor.org/rfc/rfc7396.html#section-2) i [RFC 6902, sekcja 4.2](https://www.rfc-editor.org/rfc/rfc6902.html#section-4.2). Wszystkie dane są fikcyjne; nie wykonywano operacji na dokumentacji medycznej.

# 12.1. Kiedy null jest treścią, a kiedy pole oznaczono do usunięcia?

**Cel:** rozpoznać, czy brak pola w wyniku zależy od zastosowanego formatu poprawki, i nie mylić go z zapisaną wartością `null`.

## Teoria

Pełny dokument JSON może zawierać klucz z wartością `null`. W JSON Merge Patch właściwość o wartości `null` w obiektowej poprawce oznacza usunięcie klucza. W JSON Patch zamiar jest wskazany wprost przez operację: `replace` ustawia podaną wartość istniejącego pola, nawet jeśli jest nią `null`, a `remove` usuwa pole. Nie przypisujemy samemu `null` znaczenia „nie badano” czy „wynik ujemny”; reguły znaczenia musiałby określać formularz.

## Rozwiązany przykład

W fikcyjnej karcie zapisano `{"komentarz":"do sprawdzenia","wersja":1}`. JSON Merge Patch `{"komentarz":null}` daje `{"wersja":1}`. JSON Patch `[{"op":"replace","path":"/komentarz","value":null}]` daje `{"komentarz":null,"wersja":1}`. W drugim wyniku pole istnieje i ma wartość `null`; w pierwszym go nie ma. Odczyt samego słowa `null` bez znajomości formatu nie wystarcza do ustalenia wyniku poprawki.

## Ćwiczenie samodzielne

Zacznij za każdym razem od tej samej fikcyjnej karty: `{"notatka":{"status":"szkic","opis":"A"}}`. Określ, czy po zastosowaniu poniższego zapisu klucz `opis` istnieje, jaka jest jego wartość, a także czy zmienił się status.

1. JSON Merge Patch: `{"notatka":{"opis":null}}`
2. JSON Patch: `[{"op":"replace","path":"/notatka/opis","value":null}]`
3. JSON Patch: `[{"op":"remove","path":"/notatka/opis"}]`

W którym wyniku można odczytać istniejące pole z jawną wartością `null`? Czy którykolwiek zapis mówi, dlaczego nie ma tekstu „A”?

## Odpowiedź i uzasadnienie

W 1 i 3 klucz `opis` jest usunięty. W 2 istnieje, a jego wartość to `null`. `status` we wszystkich trzech wynikach pozostaje „szkic”. Żadna operacja nie podaje uzasadnienia zmiany. Przy weryfikacji porównaj zarówno obecność klucza, jak i jego wartość; wyświetlenie wszędzie pustej rubryki zaciera tę różnicę.

Źródła: [RFC 7396, sekcja 2](https://www.rfc-editor.org/rfc/rfc7396.html#section-2) i [RFC 6902, sekcje 4.2–4.3](https://www.rfc-editor.org/rfc/rfc6902.html#section-4.2). Wszystkie dane są fikcyjne; ćwiczenie nie dotyczy produkcyjnej dokumentacji.

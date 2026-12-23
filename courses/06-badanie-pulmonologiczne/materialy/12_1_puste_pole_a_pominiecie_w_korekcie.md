# 12.1. Puste pole, pominięte pole i usunięcie w korekcie zapisu

**Cel:** po ćwiczeniu odtworzysz końcowy zapis dokumentacji na podstawie poprzedniej wersji, korekty i reguły przekazania.

## Teoria

Pełny odczyt pokazuje stan zapisu, natomiast korekta częściowa opisuje tylko zmiany. W tym ćwiczeniu korekta ma format JSON Merge Patch: jeśli pole pominięto, jego poprzednia wartość pozostaje; jeśli podano pusty tekst `""`, zastępuje on poprzednią wartość; wartość `null` w korekcie usuwa pole. Nie stosuj tych reguł do zrzutu ekranu, eksportu ani innego formatu, jeśli jego zasady nie są znane.

Pusty komentarz mówi, że w tym miejscu nie ma tekstu. Nie mówi, że nie zaobserwowano objawu ani że badanie się odbyło. Gdy widzisz jedynie wyciąg bez komentarza, nie wiesz nawet, czy pole pominięto w samym zapisie, czy tylko w tym widoku.

## Rozwiązany przykład

W fikcyjnej karcie P-12 stan początkowy to `{"komentarz":"wpisać warunki obserwacji","źródło":"karta A"}`. Przyszła korekta `{"komentarz":""}`. Stan końcowy to `{"komentarz":"","źródło":"karta A"}`: komentarz istnieje i jest pusty, a pominięte w korekcie źródło pozostało bez zmiany. W przekazaniu napisz „pole komentarza jest puste”, a nie „nie stwierdzono nieprawidłowości”.

## Ćwiczenie samodzielne

Zacznij od stanu końcowego przykładu. Zastosuj po kolei:

1. korektę `{"źródło":"karta B"}`;
2. korektę `{"komentarz":null}`.

Po każdym kroku zapisz pełny stan i powiedz, czy komentarz ma pustą wartość, czy pola nie ma. Następnie wyjaśnij, czy sam wyciąg `{"źródło":"karta B"}`, bez informacji o formacie i zakresie pól, pozwala odróżnić oba wyniki.

## Odpowiedź i uzasadnienie

Po pierwszej korekcie: `{"komentarz":"","źródło":"karta B"}`. Brak komentarza w treści korekty zachowuje jego pustą wartość. Po drugiej: `{"źródło":"karta B"}`. W tym formacie `null` usuwa pole zamiast wpisywać pusty tekst. Sam wyciąg nie wystarczy: eksport mógł nie pokazać istniejącego pola. Jeśli rozróżnienie jest potrzebne, należy sprawdzić pełny odczyt lub reguły tworzenia wyciągu. Żaden wynik nie rozstrzyga stanu zdrowia.

Źródło reguł formatu: [RFC 7396, sekcja 2](https://www.rfc-editor.org/rfc/rfc7396.html#section-2). Przykłady są fikcyjne; nie stanowią zaleceń klinicznych.

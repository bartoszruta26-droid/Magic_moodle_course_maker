# 12.1. Odczyt kopii a potwierdzenie jej aktualności

**Cel:** rozróżnisz odtworzenie zapisanej kopii, sprawdzenie jej aktualności i pobranie nowej reprezentacji. Ćwiczenie dotyczy fikcyjnej karty szkoleniowej, bez dostępu do systemu medycznego.

## Teoria

HTTP pozwala oznaczyć reprezentację zasobu identyfikatorem ETag. Odpowiedź 304 na warunkowy odczyt GET nie zawiera treści; oznacza, że istniejąca odpowiednio dobrana kopia może zostać ponownie wykorzystana po walidacji. Nie jest jednak nową treścią ani dowodem, że każdy inny zapis o podobnej nazwie jest aktualny. Ważne są właściwy adres, reprezentacja i walidator. Samo otwarcie lokalnej kopii bez walidacji nie potwierdza stanu źródła w chwili odczytu.

## Przykład

Lokalna fikcyjna karta K ma treść „ćwiczenie A”, ETag "v1". Serwer w odpowiedzi na warunkowy odczyt dokładnie tej reprezentacji z If-None-Match "v1" zwraca 304 wraz z tym samym silnym walidatorem. Możemy odnotować, że kopię potwierdzono w zakresie tego odczytu, choć nie przesłano nowej treści. Jeżeli tylko otwarto plik na dysku, nie mamy takiego dowodu.

## Zadanie

Kopia K w magazynie szkoleniowym zawiera treść „Teoria A”, ETag "a1". Rozważ niezależne sytuacje:

| Sytuacja | Obserwacja |
|---|---|
| A | Otworzono kopię lokalną, nie uzyskano odpowiedzi źródła. |
| B | Dla tego samego zasobu i reprezentacji, warunkowy odczyt z "a1" dostał 304 z "a1". |
| C | Dla tego samego zasobu otrzymano 200 z treścią „Teoria B” i ETag "a2". |
| D | Odpowiedź 304 z "a1" dotyczy innego zasobu, a nie K. |

1. Ustal, w których sytuacjach znasz treść kopii, w których potwierdzono jej aktualność, a w których otrzymano nową treść.
2. Czy D pozwala potwierdzić K wyłącznie dlatego, że napis walidatora jest taki sam?
3. Czy C dowodzi, kto i kiedy zmienił dokument? Czy 304 oznacza, że dokument jest pusty?

## Odpowiedź i uzasadnienie

A: znana treść lokalna, stan źródła niepotwierdzony. B: potwierdzenie właściwej kopii K, bez nowej treści. C: otrzymano nową reprezentację K, „Teoria B”; nie ustalono autorstwa ani dokładnej chwili zmiany. D: nie stanowi walidacji K, mimo zgodnego napisu walidatora; zakres zasobu jest inny. 304 nie oznacza pustego dokumentu: jest odpowiedzią bez treści, która kieruje do odpowiedniej zapisanej reprezentacji. W raporcie nazwij źródło odczytu i zakres walidacji. Nie wykonuj rzeczywistych żądań w ramach ćwiczenia.

Źródła: [RFC 9110 §15.4.5](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.4.5) i [RFC 9111 §4.3.4](https://www.rfc-editor.org/rfc/rfc9111.html#section-4.3.4). Papierowy model nie dowodzi zachowania konkretnej aplikacji ani poprawności klinicznej dokumentu.

# 12.1. Błąd części poprawki a odczyt stanu całej karty

**Cel:** rozróżnisz odrzuconą poprawkę, utracone potwierdzenie i zweryfikowany wynik zapisu. Ćwiczenie dotyczy fikcyjnej karty szkoleniowej, bez systemu medycznego, danych osobowych i zmian dokumentacji.

## Teoria

HTTP PATCH ma stosować zmiany składające się na jedną poprawkę w całości albo nie stosować żadnej. Jeżeli w dokumencie JSON Patch jedna operacja kończy się błędem, całość nie jest skutecznie zastosowana. Tak określa zachowanie zgodnego serwera RFC 5789 i RFC 6902. Nie należy jednak wnioskować o rzeczywistym stanie karty tylko z komunikatu lokalnego programu: brak odpowiedzi może oznaczać, że poprawka dotarła albo nie dotarła. Niezależny odczyt tej samej karty pozwala sprawdzić, co zapisano. Nie zakładamy, że odczyt z pamięci podręcznej jest aktualny.

## Przykład rozwiązany

Fikcyjna karta K: dział = A, numer = 3. Jedna poprawka ma zmienić dział na B i sprawdzić, czy numer wynosi 5. Sprawdzenie zawodzi, bo numer wynosi 3 i nie był modyfikowany. Według kontraktu HTTP PATCH zmiana działu na B nie zostaje utrwalona; karta pozostaje A,3, zakładając brak równoległych modyfikacji i zgodne z RFC działanie serwera. Sam błąd nie jest pomiarem rzeczywistej karty po operacji.

## Zadanie

Karta ćwiczebna L początkowo zawiera dział C, numer 8. Proponowana poprawka obejmuje zmianę działu na D i zmianę numeru na 9. Rozważ niezależne warianty:

| Zdarzenie | Co można stwierdzić? | Jaką informację wprowadzić do raportu? |
|---|---|---|
| A: druga operacja została odrzucona przez zgodny z RFC serwer; nie wykonano odczytu po próbie. | ? | ? |
| B: po wysłaniu poprawki utracono połączenie, odpowiedź nie dotarła. | ? | ? |
| C: odpowiedź nie dotarła, ale niezależny aktualny odczyt tej samej karty pokazał D,9. | ? | ? |
| D: odpowiedź nie dotarła, a niezależny odczyt pokazał D,8. | ? | ? |

Rozpisz przewidywany lub zaobserwowany stan w każdym przypadku. Czy wolno automatycznie uznać sam brak odpowiedzi za dowód niepowodzenia? Czy odczyt D,9 potwierdza jeszcze, kto i kiedy wykonał zmianę?

## Odpowiedź i uzasadnienie

A: zgodnie z kontraktem oczekujemy C,8, lecz bez odczytu nie potwierdzono aktualnej reprezentacji. B: stan nierozstrzygnięty, nie należy ponawiać poprawki bez ustalenia aktualnego stanu i zakresu zgody. C: potwierdzono stan D,9, nie autorstwo ani dokładny przebieg operacji. D: widoczny stan D,8 nie odpowiada całej planowanej poprawce; zgłaszamy rozbieżność do wyjaśnienia. Bez dodatkowych dowodów nie ustalamy przyczyny (możliwa odrębna modyfikacja, problem odczytu albo niezgodność implementacji). Brak odpowiedzi nie rozstrzyga sukcesu ani porażki.

Źródła techniczne: [RFC 5789, §2](https://www.rfc-editor.org/rfc/rfc5789#section-2), [RFC 6902, §5](https://www.rfc-editor.org/rfc/rfc6902#section-5). To standardy techniczne i przykładowa karta, nie instrukcja obsługi konkretnego systemu medycznego.

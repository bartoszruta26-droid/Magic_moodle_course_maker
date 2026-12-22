# 3.10. Odczyt warunkowy: 304 nie znaczy „nie ma wyniku”

**Cel:** rozróżnisz brak nowej treści, ponowne użycie zachowanej kopii i pełny odczyt dokumentacji.

## Teoria

System, który zapisał kopię zasobu FHIR i jego znacznik ETag, może wskazać znacznik przy kolejnym odczycie w `If-None-Match`. Odpowiedź `304 Not Modified` oznacza, że w tym odczycie nie przesłano nowej treści względem podanego znacznika. Można wtedy użyć odpowiadającej mu lokalnej kopii. Serwer bez obsługi odczytu warunkowego może zwrócić pełną treść nawet wtedy, gdy nic się nie zmieniło. Sam kod `200` nie dowodzi zmiany wyniku.

## Rozwiązany przykład

W fikcyjnym dzienniczku przechowujesz zapis badania z wersji A. Przy sprawdzeniu tej samej pozycji odpowiedź to 304, więc korzystasz z zachowanej kopii A. Jeśli jej treść została utracona, sam kod nie odtwarza wyniku. Potrzebny jest pełny odczyt przed przytoczeniem zapisu. Nie wpisuj „wynik nie istnieje” ani nie podstawiaj zera.

## Ćwiczenie samodzielne

- W X masz zachowaną kopię wersji B oraz pasującą odpowiedź 304.
- W Y masz odpowiedź 304, ale przepadł plik z treścią dotychczasowej kopii.
- W Z pełna odpowiedź 200 ma ten sam identyfikator wersji i tę samą treść co zachowana kopia.

Który przypadek pozwala przytoczyć zachowany zapis? Który wymaga ponownego pełnego odczytu? Czy sam status Z pozwala powiedzieć, że powstała nowa wersja?

## Odpowiedź i uzasadnienie

W X można przytoczyć pasującą kopię. W Y brakuje treści, więc potrzebny jest pełny odczyt; do tego czasu zapisz „treść niepotwierdzona”. W Z porównanie pokazuje ponowny pełny odczyt tej samej wersji. Sam kod 200 nie informuje, że powstał nowy wynik. Odpowiedź z serwera, czas pobrania i czas badania to odrębne informacje.

**Źródło:** [HL7 FHIR R5: REST, read i odczyt warunkowy](https://hl7.org/fhir/R5/http.html#read). Fikcyjne metadane; bez rzeczywistego serwera i bez interpretacji klinicznej.

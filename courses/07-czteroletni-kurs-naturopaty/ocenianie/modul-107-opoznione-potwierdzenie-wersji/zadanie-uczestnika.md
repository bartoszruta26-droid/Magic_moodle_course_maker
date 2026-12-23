# Moduł 107. Potwierdzenie dotyczy wersji, nie całego ekranu (8 pkt)

**Cel:** Dobierz komunikat o zapisie, kiedy odpowiedź dotyczy innej wersji niż aktualny tekst formularza.

## Teoria

Potwierdzenie zapisu należy powiązać z konkretną wysłaną wersją. Gdy po wysłaniu tekst został zmieniony, odpowiedź dotycząca wcześniejszego tekstu nie potwierdza nowszego. Komunikat na ekranie powinien odróżniać potwierdzony zapis od oczekiwania lub nieustalonego wyniku. Nie należy oznaczać poprawnie uzupełnionego pola jako błędnego tylko dlatego, że wynik zapisu jest nieznany.

## Przykład rozwiązany

Gdy serwer potwierdza wysłany wcześniej szkic S3, a edytor pokazuje niewysłany S4, odpowiedni komunikat to „Zapisano S3. Zmiany w S4 nie zostały jeszcze wysłane”. Tekst S4 pozostaje w edytorze. Nie zastępujemy go tekstem S3 ani nie opisujemy S4 jako zapisanego.

## Zadanie

Makieta projektu końcowego zachowuje tekst w otwartym edytorze. Wysłano wersje W7 i W8. Na ekranie jest W8. Najpierw połączenie z żądaniem W8 przerwało się bez odpowiedzi. Następnie nadeszło jednoznaczne, choć spóźnione, potwierdzenie zapisu W7. Przycisk „Sprawdź stan” tylko odczytuje rejestr.

1. Napisz komunikat dla bieżącego ekranu: co jest potwierdzone, a czego jeszcze nie wiadomo? (2 pkt)
2. Sprawdzenie zwróciło zachowaną W7. Rejestr może aktualizować się z opóźnieniem. Wyjaśnij, czy wynik sprawdzenia pozwala ogłosić niepowodzenie W8. Co robisz z jej tekstem? (2 pkt)
3. Zaproponuj następny krok bez ponownego wysłania W8 i powiedz, jaki wynik pozwoliłby potwierdzić jej zapis. (2 pkt)
4. Opisz jedną próbę klawiaturą i jedną z czytnikiem ekranu, które odróżnią komunikat o W7 od fałszywego sukcesu W8. (2 pkt)

Źródło dla dostępności: [W3C WAI, WCAG 2.2, komunikaty statusu](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html). Dane i zachowanie makiety są fikcyjne.

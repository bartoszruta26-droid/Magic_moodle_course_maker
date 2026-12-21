# Moduł 107. Opis błędu a podpowiedź poprawy

**Cel:** oceń oddzielnie, czy komunikat nazywa błąd i czy podpowiada znany sposób poprawy. Maksymalnie 8 punktów.

## Teoria

WCAG 2.2, kryterium 3.3.1 (A): przy automatycznie wykrytym błędzie wskaż pole i opisz problem tekstem. Kryterium 3.3.3 (AA): jeśli znasz sposób poprawy, podaj podpowiedź, o ile nie zagrozi to bezpieczeństwu ani celowi treści. Jedno zdanie może spełnić obie funkcje. Sam czerwony obrys nie zastępuje komunikatu tekstowego.

## Rozwiązany przykład

W fikcyjnym formularzu zapisano 3,5 w polu, które wymaga pełnych godzin. „Czas: wartość nie jest liczbą całkowitą” wskazuje pole i problem. „Czas: wpisz pełne godziny, bez części ułamkowej, np. 3” dodatkowo pokazuje znany sposób poprawy. Przykład nie powinien automatycznie zmieniać odpowiedzi użytkownika.

## Zadanie

Ćwiczebny formularz przyjmuje w polu „Numer karty ćwiczenia” dokładnie cztery cyfry od 0 do 9, także z zerem na początku. Wpisano `12A`, a formularz wykrył błąd. Nie ma ograniczenia bezpieczeństwa w ujawnieniu formatu.

- Wersja A pokazuje czerwony obrys i ogólny tekst „Nie zapisano formularza”.
- Wersja B pokazuje „Numer karty ćwiczenia: wpisano nieprawidłową liczbę znaków oraz literę”.

1. Oceń wersję A według 3.3.1 i wyjaśnij dlaczego.
2. Oceń wersję B według 3.3.1 i wyjaśnij dlaczego.
3. Oceń wersję B według 3.3.3 i podaj, czego brakuje.
4. Napisz komunikat dla danych z zadania, który opisuje problem i pokazuje sposób poprawy bez zgadywania numeru.

Źródła: [W3C: 3.3.1](https://www.w3.org/WAI/WCAG22/Understanding/error-identification.html) i [W3C: 3.3.3](https://www.w3.org/WAI/WCAG22/Understanding/error-suggestion.html).

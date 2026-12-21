# Moduł 107. Tytuł karty powinien opisywać aktualny widok

**Cel:** sprawdzisz tytuł karty przeglądarki po zmianie widoku kursu i odróżnisz go od nagłówka lekcji oraz ścieżki nawigacji. Używamy fikcyjnych widoków.

## Teoria

WCAG 2.2, kryterium 2.4.2 (A), wymaga tytułu opisującego temat lub cel strony. W HTML tytuł dokumentu widnieje zwykle w nazwie karty. Nagłówek wewnątrz strony i ścieżka w kursie pomagają po wejściu do treści, ale nie zastępują opisu karty. W aplikacji, która pod tym samym adresem pokazuje różne samodzielne widoki, tytuł powinien odpowiadać bieżącemu widokowi także po zmianie treści bez przeładowania. Nie wynika z tego, że każde rozwinięcie akapitu wymaga zmiany tytułu.

## Rozwiązany przykład

W fikcyjnym ćwiczeniu uczestnik otwiera „Słownik”, potem „Wyniki quizu”. Zmienia się nagłówek i treść, ale karta nadal ma nazwę „Słownik | Kurs”. Poprawka: po przejściu do drugiego widoku karta ma tytuł „Wyniki quizu | Kurs”. Po cofnięciu do słownika tytuł znowu opisuje słownik. Nagłówek strony służy tu jako punkt porównania, nie jako dowód, że zmieniła się nazwa karty.

## Zadanie

Porównaj trzy sytuacje:

1. Uczestnik przechodzi z „Instrukcja zadania” do samodzielnego widoku „Sprawdź odpowiedzi”. Nagłówek się zmienia, ale karta nadal pokazuje „Instrukcja zadania | Kurs”.
2. Uczestnik rozwija definicję na stronie „Słownik pojęć”. Nadal czyta tę samą stronę, tytuł pozostaje „Słownik pojęć | Kurs”.
3. W osobnej karcie jedyna lekcja o ocenie źródeł ma tytuł „Bez tytułu”, chociaż nad treścią widnieje „Ocena źródeł”.

Które przypadki wymagają poprawy tytułu? Podaj tytuły i zaproponuj próbę odbiorczą, która obejmuje przejście do widoku oraz powrót.

## Odpowiedź i uzasadnienie

- **1:** tak, np. „Sprawdź odpowiedzi | Kurs”. Stary tytuł opisuje inny widok.
- **2:** sam brak zmiany nie jest problemem w tym przykładzie. Tytuł nadal trafnie nazywa stronę.
- **3:** tak, np. „Ocena źródeł | Kurs”. „Bez tytułu” nie opisuje lekcji.
- **Próba:** odczytaj nazwę karty przed zmianą widoku, po zmianie i po Wstecz, za każdym razem porównując ją z faktyczną treścią. Powtórz z dwiema otwartymi kartami i sprawdź, czy same tytuły pomagają je odróżnić. To próba jednego kryterium, nie audyt całego kursu.

Źródło: [W3C WAI, WCAG 2.2, Understanding 2.4.2 Page Titled](https://www.w3.org/WAI/WCAG22/Understanding/page-titled).

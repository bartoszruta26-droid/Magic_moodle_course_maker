# Moduł 107. Zmiana opcji nie powinna bez zapowiedzi przenosić do innej lekcji

**Cel:** odróżnisz aktualizację treści na tej samej stronie od zmiany kontekstu i zaproponujesz przewidywalną obsługę wyboru.

## Teoria

Zgodnie z WCAG 3.2.2 zmiana ustawienia kontrolki nie powinna automatycznie zmieniać kontekstu, chyba że użytkownik został uprzedzony o tym zachowaniu przed skorzystaniem z kontrolki. Przykłady zmiany kontekstu to przejście na inną stronę lub przeniesienie fokusu w niespodziewane miejsce. Nie każda zmiana treści jest zmianą kontekstu: przeliczenie liczby wyników w tym samym widoku może zostawić użytkownika tam, gdzie był.

## Rozwiązany przykład

Lista „Wybierz rozdział” od razu otwiera nową stronę, kiedy użytkownik sprawdza opcje klawiszami. Nie ma informacji, że wybór przenosi do innej lekcji. Zmień działanie: lista służy wyłącznie do wskazania rozdziału, a osobny przycisk „Otwórz wybrany rozdział” wykonuje przejście. Użytkownik może przejrzeć pozycje, nie tracąc bieżącego widoku.

## Ćwiczenie samodzielne

W fikcyjnym panelu kursu zastosowano trzy mechanizmy:

- A: pole „Temat” filtruje karty poniżej. Fokus zostaje na polu, a użytkownik nadal jest na tej samej stronie.
- B: zmiana listy „Wersja lekcji” natychmiast otwiera inną stronę bez uprzedzenia.
- C: po zmianie pola „Poziom” wyświetla się komunikat o liczbie wyników, ale jednocześnie fokus przeskakuje na nagłówek wyników bez uprzedzenia.

1. Wskaż, które mechanizmy zmieniają kontekst, i uzasadnij różnicę między A i C.
2. Zaproponuj zmianę dla B i C.
3. Podaj jedną próbę klawiaturą dla poprawionego B oraz jedną dla poprawionego C.

## Odpowiedź i uzasadnienie

1. A zmienia listę w miejscu; opis nie wskazuje zmiany kontekstu. B otwiera nową stronę, a C przenosi fokus. W C sam tekst komunikatu nie jest problemem; ważny jest niespodziewany skok.
2. B: dodaj „Otwórz wybraną wersję” jako osobną akcję. C: ogłoś krótką liczbę wyników bez zmiany fokusu. Jeżeli przejście jest potrzebne, udostępnij osobną akcję „Przejdź do wyników”.
3. W B zmień opcję klawiaturą i sprawdź, czy strona pozostaje ta sama aż do aktywacji przycisku. W C zmień opcję i sprawdź, czy fokus pozostaje na kontrolce mimo aktualizacji liczby wyników; dopiero osobna akcja powinna przenieść go do wyników.

Ćwiczenie dotyczy jednego kryterium; nie zastępuje testu całego panelu ani testu czytnika ekranu.

Źródło: [W3C WAI, Understanding WCAG 3.2.2: On Input](https://www.w3.org/WAI/WCAG22/Understanding/on-input.html).

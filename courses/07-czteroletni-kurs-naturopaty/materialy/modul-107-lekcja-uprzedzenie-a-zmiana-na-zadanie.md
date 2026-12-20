# Moduł 107. Uprzedzenie o zmianie kontekstu to nie to samo co żądanie zmiany

**Cel:** rozróżnić, czy interfejs uprzedza o skutku zmiany pola, oraz czy użytkownik sam zleca zmianę kontekstu lub może ją wyłączyć.

## Teoria

WCAG 2.2 **3.2.2 (A)** dotyczy zmiany ustawienia kontrolki. Taka zmiana nie może automatycznie powodować zmiany kontekstu bez wcześniejszego uprzedzenia, zanim użytkownik skorzysta z kontrolki. WCAG 2.2 **3.2.5 (AAA)** wymaga, aby zmiany kontekstu odbywały się na żądanie użytkownika albo by można je było wyłączyć. Sam tekst ostrzeżenia nie jest mechanizmem wyłączania. Zmiana kontekstu to np. przejście na inną stronę lub istotna zmiana fokusu; aktualizacja licznika w tym samym formularzu nie musi być taką zmianą.

## Rozwiązany przykład

W fikcyjnym formularzu projektu wybór kategorii „Materiały” otwiera dodatkową zakładkę z zasadami kursu, choć kontrolka służy wyłącznie do wyboru kategorii. Stała informacja przed listą mówi o tym skutku. Uprzedzenie może spełnić warunek dla tej kontrolki z 3.2.2, ale otwarcie nadal nie jest osobno zlecone i nie ma przełącznika wyłączającego tę nawigację. Przykład nie pokazuje spełnienia 3.2.5. Lepszy jest zwykły odsyłacz „Otwórz zasady kursu” obok listy.

## Zadanie samodzielne

Zespół testuje trzy fikcyjne warianty formularza. Zmiany kontekstu w tych wariantach nie są potrzebne do działania samego pola.

- **A:** przed polem jest ostrzeżenie, a zaznaczenie wartości od razu otwiera nową zakładkę; brak sposobu wyłączenia.
- **B:** zaznaczenie aktualizuje tylko liczbę wybranych opcji w tym samym widoku i nie przesuwa fokusu. Dopiero jawny przycisk „Przejdź do podsumowania” otwiera nową stronę.
- **C:** strona przechodzi do nowej sekcji bez polecenia po 30 sekundach, niezależnie od zmiany pól. Przed tym przejściem użytkownik może włączyć ustawienie, które rzeczywiście je wyłącza.

1. Wskaż, której reguły dotyczy uprzedzenie w A i czego nie zapewnia.
2. Wskaż, co w B jest zmianą kontekstu i kto ją zleca.
3. Wyjaśnij różnicę między przełącznikiem w C a samym ostrzeżeniem. Czy ocena 3.2.5 zastępuje test limitów czasu?

### Odpowiedź i uzasadnienie

1. **A:** uprzedzenie przed użyciem pola odpowiada warunkowi 3.2.2 w opisanym przypadku. Nie jest wyłączeniem ani osobnym żądaniem nawigacji z 3.2.5.
2. **B:** aktualizacja licznika nie zmienia opisanego kontekstu. Nawigację uruchamia jawne polecenie użytkownika na przycisku.
3. **C:** działający przełącznik daje kontrolę przewidzianą w 3.2.5, której nie daje samo uprzedzenie. Reguła 3.2.2 nie opisuje tego przejścia, bo nie jest skutkiem zmiany wartości pola. Nadal osobno sprawdza się wymagania dotyczące czasu i cały przebieg klawiaturą.

[W3C: 3.2.2 On Input](https://www.w3.org/WAI/WCAG22/Understanding/on-input.html) · [W3C: 3.2.5 Change on Request](https://www.w3.org/WAI/WCAG22/Understanding/change-on-request.html).

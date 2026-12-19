# Klucz oceniania: pętla fokusu a pułapka klawiatury

Moduł 107 · maksymalnie 8 punktów. Klucz dla prowadzącego; nie dołączać do widoku zadania dla uczestnika jako części treści.

## 1. Rozpoznanie czterech kart (4 punkty)

Przyznaj po 1 punkcie za trafną ocenę z uzasadnieniem:

- **A: spełniono w opisanej próbie.** Standardowy sposób wyjścia klawiaturą działa; pętla Tab sama w sobie nie jest pułapką.
- **B: nie spełniono.** Można wejść klawiaturą, ale do wyjścia trzeba użyć myszy.
- **C: spełniono w zakresie 2.1.2**, gdy opisany skrót rzeczywiście działa z klawiatury i instrukcja jest dostępna. To nie jest poświadczenie całego wzorca dialogu APG ani zgodności strony.
- **D: nie spełniono.** Wyjście wymaga metody niestandardowej, a interfejs nie informuje użytkownika, jak jej użyć.

## 2. Poprawka B (2 punkty)

- **1 pkt:** dodanie realnego wyjścia klawiaturą, np. „Zamknij” osiągalnego przez Tab i aktywowanego Enterem oraz obsługa Escape zgodnie ze wzorcem dialogu. W ocenie samego 2.1.2 wystarczy działająca standardowa droga; nie wymagaj obu dróg, jeżeli uczestnik rozróżnia pełny wzorzec od samego kryterium.
- **1 pkt:** po zamknięciu fokus wraca do elementu otwierającego, który w tym scenariuszu nadal istnieje. Nazwij to osobną weryfikacją użyteczności.

## 3. Test regresji (2 punkty)

- **1 pkt:** dociera Tabem do elementu otwierającego, uruchamia Enterem okno i sprawdza widoczny fokus na jego elemencie oraz przejście między kontrolkami.
- **1 pkt:** zamyka okno bez myszy, sprawdza powrót fokusu do przycisku „Pokaż zasady” oraz możliwość przejścia dalej Tabem.

Przykład informacji zwrotnej: „Sprawdzenie samej pętli Tab nie wykazuje pułapki. Pokaż konkretny sposób wyjścia i odczytaj, gdzie jest fokus po zamknięciu”.

Źródła: [WCAG 2.2, 2.1.2](https://www.w3.org/WAI/WCAG22/Understanding/no-keyboard-trap.html), [WAI-ARIA APG, dialog modalny](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/).

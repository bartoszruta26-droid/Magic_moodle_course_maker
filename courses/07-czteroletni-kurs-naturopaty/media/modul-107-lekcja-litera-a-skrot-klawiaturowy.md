# Moduł 107. Gdy litera staje się skrótem klawiaturowym

**Cel:** rozpoznasz skrót oparty wyłącznie na znaku drukowalnym i sprawdzisz, czy użytkownik może uniknąć jego przypadkowego uruchomienia.

## Teoria

Skróty przyspieszają pracę, ale sam znak, np. litera `p` lub znak `?`, może zostać wpisany też w innym celu. WCAG 2.2, kryterium 2.1.4, przewiduje trzy alternatywy: można wyłączyć taki skrót, zmienić jego przypisanie tak, by wymagał również klawisza niedrukowalnego, albo sprawić, że skrót danego elementu działa tylko wtedy, gdy właśnie ten element ma fokus. Fokus oznacza miejsce, do którego w danym momencie trafia sterowanie klawiaturą. Liczy się znak, nie liczba fizycznych klawiszy potrzebnych do jego wpisania: `?` może wymagać Shift, a mimo to pozostaje znakiem drukowalnym.

## Przykład rozwiązany

W fikcyjnym formularzu projektu pojedyncze `p` otwiera okno podglądu z dowolnego miejsca strony. Nie ma ustawień skrótu. Uczestnik wpisuje „próba” w tytule i podgląd otwiera się w trakcie pisania. Zamiana `p` na samą literę `w` nie zapewnia żadnej z trzech możliwości. Jedna poprawka to przełącznik „Wyłącz skróty znakowe”. Po wyłączeniu sprawdź, czy `p` nie otwiera podglądu, a do podglądu nadal można wejść zwykłym przyciskiem.

## Ćwiczenie samodzielne

Dla każdej karty wskaż, czy opis zapewnia którąś możliwość z kryterium. Jeśli nie, zaproponuj zmianę i jedną próbę sprawdzającą.

| Karta | Opis |
| --- | --- |
| A | Sam znak `?` otwiera pomoc z dowolnego miejsca. Na używanej klawiaturze wpisuje się go z Shift. Skrótu nie da się wyłączyć ani zmienić. |
| B | `n` przewija kartę do następnego elementu tylko wtedy, gdy fokus ma kontrolka listy kart. W polu notatki `n` wpisuje literę. |
| C | Samo `s` otwiera spis. W ustawieniach można zmienić skrót na kombinację z Ctrl; po zmianie samo `s` nie uruchamia spisu. |

## Odpowiedź i uzasadnienie

- **A:** nie. Shift służy tu do wpisania znaku `?`, nie jest niezależnym modyfikatorem skrótu. Dodaj możliwość wyłączenia i sprawdź, że po wyłączeniu wpisanie pytajnika w notatce nie otwiera pomocy.
- **B:** tak, jeśli skrót faktycznie działa wyłącznie z fokusem na tej kontrolce. Przejdź do niej Tabem, naciśnij `n`, a potem powtórz próbę po przejściu do notatki. W notatce nie powinno być przewinięcia.
- **C:** tak, zapewnia zmianę przypisania z klawiszem niedrukowalnym. Po zmianie sprawdź zarówno nową kombinację, jak i brak reakcji na samo `s`. Sama zmiana opisu w ustawieniach bez zmiany zachowania nie wystarczy.

To próba jednego kryterium. Nie przesądza o pełnej dostępności klawiaturowej formularza.

- [Program kursu: semestr VIII, moduł 107](../course.md)
- [W3C: WCAG 2.2, 2.1.4 Skróty klawiaturowe oparte na znakach](https://www.w3.org/TR/WCAG22/#character-key-shortcuts)
- [W3C: objaśnienie i przykłady kryterium 2.1.4](https://www.w3.org/WAI/WCAG22/Understanding/character-key-shortcuts.html)

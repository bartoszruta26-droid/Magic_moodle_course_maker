# Moduł 107. Przechylenie tabletu nie może być jedyną drogą do ćwiczenia

**Cel:** sprawdzisz, czy fikcyjna lekcja z gestem ruchowym ma równoważną kontrolkę i pozwala wyłączyć reakcję na ruch.

## Teoria

Niektóre strony lub aplikacje traktują przechylenie urządzenia albo gest przed kamerą jako polecenie. W typowej lekcji tę samą funkcję trzeba udostępnić także przez kontrolkę interfejsu i pozwolić wyłączyć reagowanie na ruch. Sam przycisk nie rozwiązuje problemu przypadkowej aktywacji; samo wyłączenie gestu nie pomaga, jeśli bez niego nie można wykonać zadania. Kryterium WCAG 2.2, 2.5.4 przewiduje wyjątki dla ruchu niezbędnego do samej czynności lub będącego częścią wspieranego interfejsu dostępności. W poniższych przykładach ruch nie jest istotą zadania.

Źródło: [W3C, WCAG 2.2, Motion Actuation](https://www.w3.org/WAI/WCAG22/Understanding/motion-actuation.html).

## Rozwiązany przykład

W makiecie powtórki potrząśnięcie urządzeniem przechodzi do następnej fiszki. Dodano przycisk **Następna fiszka**, ale gest nadal działa i nie można go wyłączyć. Kontrolka zapewnia drugą drogę, lecz podróż lub mimowolny ruch nadal mogą zmienić fiszkę. Przełącznik **Reaguj na ruch urządzenia** pozwala wyłączyć gest, zostawiając działający przycisk.

## Zadanie samodzielne

W trzech fikcyjnych wersjach tej samej powtórki przechylenie tabletu przewraca kartę z pytania na odpowiedź:

| Wersja | Przycisk „Pokaż odpowiedź” działa | Można wyłączyć gest |
|---|---|---|
| A | tak | nie |
| B | nie | tak |
| C | tak | tak |

Wskaż, której wersji brakuje alternatywy, której możliwości wyłączenia i którą wybierzesz. Zapisz dwa kroki sprawdzenia wersji C w makiecie.

## Odpowiedź i uzasadnienie

W A brakuje sposobu uniknięcia przypadkowego przewrócenia karty. W B po wyłączeniu gestu nie ma drugiej metody. Wybierz C, jeśli kontrolka i przełącznik rzeczywiście działają. Przy włączonym geście sprawdź, czy przechylenie i użycie przycisku na oddzielnych kartach dają taki sam skutek. Wyłącz gest; na nowej karcie przechylenie nie powinno pokazać odpowiedzi, ale przycisk nadal powinien. To próba jednego kryterium, nie cała ocena dostępności kursu.

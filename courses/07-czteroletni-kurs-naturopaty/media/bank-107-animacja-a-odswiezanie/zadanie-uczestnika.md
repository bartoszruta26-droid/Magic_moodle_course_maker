# Moduł 107. Oceniane zadanie: ruch na stronie i automatyczne odświeżanie

**Cel:** rozpoznasz dwa mechanizmy rozpraszające podczas czytania i zaproponujesz sposób ich zatrzymania. Maksymalnie 8 punktów.

## Teoria i rozwiązany przykład

Kryterium W3C WAI 2.2.2 rozróżnia ruch, miganie lub przewijanie od informacji, która sama się aktualizuje. W tym zadaniu żaden element nie jest niezbędny do wykonania ćwiczenia. Przykład: ozdobny pasek porusza się sam przez 12 sekund obok instrukcji. Potrzebny jest mechanizm pozwalający go wstrzymać, zatrzymać lub ukryć. Samo automatyczne odświeżanie informacji obok tekstu to drugi przypadek: nie stosuje się do niego wyjątku pięciu sekund.

## Zadanie

Fikcyjna strona lekcji z tekstem do czytania ma trzy dodatkowe elementy:

| Element | Zachowanie |
| --- | --- |
| A | Ilustracja rozpoczyna ruch po wejściu na stronę i przestaje po dokładnie 5 sekundach; nie zmienia treści. |
| B | Boczna lista komunikatów sama zmienia treść co 4 sekundy. Tekst listy nie porusza się. |
| C | Ozdobna ilustracja rozpoczyna ruch po wejściu na stronę i porusza się przez 8 sekund. |

1. Dla A, B i C napisz, czy z opisu wynika konieczność dodania mechanizmu według tego kryterium. Podaj powód dla każdego elementu.
2. Zaproponuj dwie odrębne kontrolki z nazwami informującymi o ich działaniu: jedną dla B i jedną dla C.
3. Dla każdej zaproponowanej kontrolki opisz próbę klawiaturą i wynik, który uznasz za potwierdzenie. Strona ma nadal umożliwiać czytanie lekcji.

To zadanie dotyczy jednego kryterium. Bez testu pozostałych wymagań nie orzeka o zgodności całej strony.

Źródło: [W3C WAI, Understanding WCAG 2.2.2: Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html).

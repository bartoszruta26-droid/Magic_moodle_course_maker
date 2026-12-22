# Moduł 107. Co dzieje się po puszczeniu wskaźnika? (8 punktów)

**Cel:** rozpoznaj, czy działanie uruchamia się dopiero po zwolnieniu wskaźnika, czy zwolnienie odwraca skutek wcześniejszego naciśnięcia.

## Teoria i przykład
WCAG 2.2, 2.5.2 dopuszcza kilka rozwiązań dla pojedynczego wskaźnika. Jedno nie wykonuje działania przy naciśnięciu. Inne pozwala zakończyć działanie przy zwolnieniu oraz wcześniej je anulować lub później cofnąć. Jeszcze inne odwraca skutek naciśnięcia w chwili zwolnienia. Przykład: przycisk „Wyczyść” uruchamia działanie po puszczeniu wewnątrz, a puszczenie poza kontrolką zachowuje treść.

## Zadanie
W trzech fikcyjnych makietach załóż, że działanie przy naciśnięciu nie jest niezbędne i nie ma innych mechanizmów cofania.

- **A:** „Usuń znacznik” usuwa go dopiero przy puszczeniu myszy wewnątrz przycisku. Puszczenie poza nim niczego nie usuwa.
- **B:** „Pokaż podgląd przez przytrzymanie” wyświetla podgląd od chwili naciśnięcia. Puszczenie zawsze chowa podgląd i przywraca poprzedni stan.
- **C:** „Wyczyść odpowiedź” usuwa ją przy naciśnięciu. Puszczenie wewnątrz lub poza przyciskiem nie przywraca treści.

1. Przypisz do A i B mechanizm, który chroni przed niezamierzonym trwałym skutkiem, i uzasadnij rozróżnienie. (4 pkt)
2. Wskaż problem w C i zaproponuj zmianę. (2 pkt)
3. Opisz jedną próbę myszą dla poprawionego C, łącznie z oczekiwanym stanem odpowiedzi po puszczeniu poza kontrolką. (2 pkt)

Źródło: [W3C, WCAG 2.2, kryterium 2.5.2](https://www.w3.org/WAI/WCAG22/Understanding/pointer-cancellation.html).

# Moduł 107. Czy widzisz, gdzie zadziała klawiatura? (8 pkt)

**Cel:** oceń zapis prób klawiaturowych w fikcyjnym panelu projektu i zaproponuj test poprawki dla dwóch odrębnych problemów.

**Teoria.** Fokus oznacza bieżący cel klawiatury, a wyróżnienie „wybrane” lub „zakończone” opisuje stan treści. WCAG 2.2, kryterium 2.4.7 (AA), wymaga widocznego wskaźnika fokusu klawiatury w co najmniej jednym trybie. Wskaźnik nie powinien znikać na czas, gdy fokus pozostaje na elemencie. [W3C: Focus Visible](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html).

**Przykład rozwiązany.** Przy polu „Tytuł” miga widoczny kursor tekstowy, gdy pole ma fokus. Przy poprzednim kroku pozostaje plakietka „Zakończono”. Plakietka nie oznacza bieżącego fokusu; wskazuje go kursor w polu.

**Ćwiczenie.** To log z jedynego trybu nawigacji klawiaturą w fikcyjnym panelu. Obserwator zanotował rzeczywisty fokus osobno od tego, co widać w widoku. W żadnym wierszu nie wykonano akcji.

| Próba | Faktyczny fokus | Co widać zaraz po Tab | Co widać po trzech sekundach bez naciśnięcia klawisza |
| --- | --- | --- | --- |
| A | „Lista materiałów” | Ramka na „Liście materiałów” | Ta sama ramka |
| B | „Pobierz kryteria” | Ramka na „Pobierz kryteria” | Bez ramki; plakietka „Wybrano” obok „Listy materiałów” |
| C | „Podgląd pracy” | Brak wskaźnika przy „Podglądzie pracy”; plakietka „Wybrano” nadal na liście | Bez zmian |

1. Oceń A, B i C osobno w odniesieniu do widoczności fokusu. (3 pkt)
2. Wyjaśnij różnicę między B i C oraz czy plakietka zastępuje wskaźnik fokusu. (2 pkt)
3. Zaproponuj poprawkę i test ponownego odbioru z klawiatury, bez uruchamiania działania kontrolki. (3 pkt)

Nie oceniaj zgodności całego kursu.

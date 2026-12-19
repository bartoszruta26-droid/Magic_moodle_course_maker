# Moduł 107 · Czy zmiana wyboru przenosi uczestnika?

**Cel:** rozpoznasz zmianę kontekstu wywołaną zmianą wartości pola i zaproponujesz przewidywalną obsługę. **8 pkt.** Oceniaj wyłącznie WCAG 2.2, kryterium 3.2.2.

## Teoria i rozwiązany przykład

Zmiana wartości pola nie powinna automatycznie zmieniać kontekstu, chyba że informacja o tym zachowaniu była dostępna przed użyciem pola. Wybranie pozycji na liście to zmiana ustawienia; świadome użycie przycisku „Przejdź” to aktywacja działania. Zmiana treści nie zawsze jest zmianą kontekstu: samo przeliczenie licznika w tym samym widoku bez przeniesienia fokusu jest czymś innym niż otwarcie nowej strony. [Omówienie W3C](https://www.w3.org/WAI/WCAG22/Understanding/on-input.html).

Wybieram „Ćwiczenia” z listy „Typ materiału”. Zmienia się licznik materiałów, ale strona, fokus i sposób dalszego działania pozostają te same. Samo odświeżenie licznika w tej makiecie nie narusza 3.2.2.

## Samodzielna praktyka

| Makieta | Obserwacja |
|---|---|
| A | Zmiana pozycji na liście modułów natychmiast otwiera inną stronę; nic tego wcześniej nie zapowiada. |
| B | Bezpośrednio przed listą, w jej dostępnym opisie, jest informacja „Zmiana pozycji od razu otworzy nową stronę”. Wybór tak właśnie działa. |
| C | Zaznaczenie filtra ogranicza listę w tym samym miejscu; struktura strony, cel widoku i fokus pozostają bez zmian. |
| D | Zmiana pozycji ustawia wybór; dopiero oddzielny przycisk „Przejdź do modułu” otwiera stronę. |

1. Oceń każdą makietę i krótko uzasadnij ocenę. (4 pkt)
2. Przeprojektuj makietę A, tak aby można było bez przenoszenia porównać co najmniej dwie opcje. Napisz, które działanie ma uruchamiać przejście. (2 pkt)
3. Zaproponuj próbę odbiorczą bez myszy: co zrobisz w polu, jaki ma być stan po wyborze i co sprawdzisz po świadomej aktywacji przejścia? (2 pkt)

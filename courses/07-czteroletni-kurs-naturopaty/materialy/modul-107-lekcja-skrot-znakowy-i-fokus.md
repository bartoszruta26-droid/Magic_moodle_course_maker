# Moduł 107. Skrót z jednej litery nie powinien działać przypadkiem

**Cel:** rozpoznasz skróty objęte WCAG 2.2, kryterium 2.1.4, i zaprojektujesz próbę sprawdzającą wyłączenie lub ograniczenie skrótu.

## Teoria

Skróty złożone wyłącznie ze znaków drukowalnych, na przykład liter, cyfr lub znaków interpunkcyjnych, mogą uruchamiać się przy wpisywaniu albo dyktowaniu. Jeśli treść wdraża taki skrót, WCAG 2.2 na poziomie A wymaga przynajmniej jednej z trzech możliwości: wyłączenia skrótu, zmiany przypisania tak, by obejmowało niedrukowalny klawisz, na przykład Ctrl, albo działania wyłącznie wtedy, gdy odpowiednia kontrolka ma fokus. Zapisanie skrótu w instrukcji nie zastępuje żadnego z tych mechanizmów. Nie każdy skrót z Ctrl podlega temu konkretnemu kryterium; nadal trzeba zadbać o dostępność obsługiwanej funkcji.

## Przykład rozwiązany

W fikcyjnym projekcie edukacyjnym litera K zamyka kartę z komentarzem, gdziekolwiek jest fokus. Uczestnik wpisuje „krok” i traci otwartą kartę. Projektant dodaje ustawienie „Wyłącz skróty jednoliterowe” oraz pozostawia widoczny przycisk „Zamknij”. Po wyłączeniu K nie zamyka karty, ale przycisk nadal działa klawiszem Enter po ustawieniu fokusu. To sprawdza skuteczność wyłączenia i zachowanie alternatywy.

## Ćwiczenie samodzielne

W trzech prototypach:
- A: naciśnięcie 1 otwiera przypis z dowolnego miejsca strony, bez wyłączenia lub zmiany skrótu.
- B: litera N przechodzi do następnego slajdu wyłącznie, gdy fokus jest na odtwarzaczu slajdów.
- C: globalny skrót z literą P jest domyślny, ale można zmienić go na skrót z Ctrl.

Które rozwiązanie wymaga poprawki według 2.1.4? Napisz po jednej krótkiej próbie dla B i C, uwzględniając kiedy akcja nie powinna nastąpić.

## Odpowiedź i uzasadnienie

A wymaga poprawki: globalny skrót znakowy nie ma żadnego z trzech mechanizmów. W B sprawdź N przy fokusie na odtwarzaczu i poza nim; zmiana slajdu ma wystąpić tylko w pierwszym przypadku. W C zmień przypisanie, a potem sprawdź, że samo P nie wykonuje akcji, zaś nowa kombinacja działa. Te próby dotyczą jednego kryterium, nie całej dostępności kursu.

Źródło: [W3C WAI, Understanding WCAG 2.2 SC 2.1.4](https://www.w3.org/WAI/WCAG22/Understanding/character-key-shortcuts).

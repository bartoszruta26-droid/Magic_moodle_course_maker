# Moduł 107. Liczba wyników bez przenoszenia fokusu

**Cel:** rozpoznasz krótki komunikat o zakończeniu filtrowania i sprawdzisz, czy można go odebrać bez opuszczania używanego pola.

## Teoria

Gdy filtr zmienia listę w miejscu, lista jest wynikiem pracy, a dopisek „Znaleziono: 3 materiały” jest komunikatem o wyniku. WCAG 2.2, kryterium 4.1.3, wymaga, aby taki komunikat w treści znacznikowej miał rolę lub właściwości pozwalające technologii asystującej go przedstawić bez przenoszenia na niego fokusu. Dla zwykłego, niepilnego podsumowania można użyć `role="status"`. Tekst pozostaje widoczny, a użytkownik może dalej pisać. Nie oznaczaj całej listy jako jednego komunikatu, jeśli chodzi tylko o krótkie podsumowanie.

## Rozwiązany przykład

W fikcyjnym katalogu materiałów wpisujesz „sen”. Lista zmienia się z 12 pozycji na 3, a klawiatura pozostaje w polu filtra. Już istniejący element statusu otrzymuje tekst „Filtr: sen. Znaleziono 3 materiały”. Nie trzeba przenosić użytkownika do licznika. Gdy wpiszesz „senx”, pole nadal ma fokus, a tekst zmienia się na „Brak materiałów pasujących do: senx”. To nie jest błąd wpisywania: wyszukiwanie zakończyło się poprawnie, tylko nic nie znalazło.

## Ćwiczenie samodzielne

Porównaj trzy wersje podsumowania po wpisaniu „ruch”: A pokazuje „2 materiały” w zwykłym akapicie bez żadnego mechanizmu powiadamiania; B aktualizuje widoczny element `role="status"` tekstem „Filtr: ruch. Znaleziono 2 materiały”, pozostawiając fokus; C przenosi fokus do podsumowania po każdym znaku. Wskaż wersję do wdrożenia w ćwiczeniu. Jak sprawdzisz ją przy przejściu od 2 wyników do 0, używając klawiatury i czytnika ekranu?

## Odpowiedź i uzasadnienie

Wybierz B. W A tekst może być dostępny podczas przeglądania strony, lecz jego zmiana sama w sobie nie jest zgłaszana. C przerywa wpisywanie. W B sprawdź, czy po zmianie zapytania nadal możesz pisać w tym samym polu, czy widoczny komunikat odróżnia „0 wyników” od „wciąż szukam” oraz czy czytnik podaje krótkie podsumowanie bez odczytywania całej listy. Zapisz nazwę i wersję czytnika oraz przeglądarki. Sama obecność roli w kodzie nie zastępuje testu odsłuchu.

Przykład dotyczy fikcyjnych materiałów kursowych, nie indywidualnych porad zdrowotnych.

**Źródła:** [W3C: WCAG 2.2, 4.1.3 Status Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html), [W3C: technika ARIA22](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA22).

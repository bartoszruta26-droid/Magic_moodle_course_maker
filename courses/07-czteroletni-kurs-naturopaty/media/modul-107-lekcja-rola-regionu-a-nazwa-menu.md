# Moduł 107. Rola regionu a nazwa menu

**Cel:** oznacz dwie różne nawigacje tak, by uczestnik mógł wybrać właściwą z listy regionów.

## Teoria

Technologia asystująca może udostępnić listę regionów strony. Rola regionu mówi, *jakiego rodzaju* to część, np. nawigacja albo główna treść. Dostępna nazwa pozwala odróżnić dwa regiony tego samego rodzaju. W HTML element `nav` nadaje rolę nawigacji, a `main` oznacza główną treść. Sama klasa CSS nie zastępuje semantyki, a same dwie role nawigacji nie mówią, które menu prowadzi do lekcji.

## Rozwiązany przykład

Na stronie projektu pierwsza lista prowadzi do semestrów, druga do sekcji bieżącej lekcji. Zamiast dwóch pojemników stylowanych jak menu użyj `<nav aria-label="Semestry kursu">` oraz `<nav aria-label="Na tej stronie">`. Z listy regionów można teraz wybrać „Na tej stronie” i przejść do ćwiczenia bez wchodzenia do menu całego kursu. Treść lekcji pozostaje w `main`. Jeśli menu ma już widoczny nagłówek, można użyć `aria-labelledby` z identyfikatorem tego nagłówka zamiast powtarzać tekst w `aria-label`.

## Zadanie

W makiecie kursu są dwa regiony `nav` bez nazw. Pierwszy prowadzi do modułów, drugi do materiałów do pobrania. Po lewej stronie makiety treść lekcji jest w `<div class="main">`. Popraw trzy regiony i zapisz, jak sprawdzisz wynik bez sugerowania się ich położeniem.

## Odpowiedź i uzasadnienie

Nadaj nawigacjom różne nazwy, np. „Moduły kursu” i „Materiały do pobrania”. Główną treść oznacz elementem `main`. W widoku regionów technologii asystującej sprawdź, czy obie nazwy są rozróżnialne, a skok do głównej treści prowadzi do lekcji. W obu menu wybierz po jednym łączu i porównaj jego cel z nazwą regionu. Sama obecność dwóch pozycji „nawigacja” nie pozwala wybrać menu po nazwie. To ćwiczenie nie zastępuje testu całej strony.

Źródła: [W3C, technika H101](https://www.w3.org/WAI/WCAG22/Techniques/html/H101); [WCAG 2.2, omówienie kryterium 1.3.6](https://www.w3.org/WAI/WCAG22/Understanding/identify-purpose.html).

# Moduł 107. Przesuń wskaźnik poza przycisk, zanim go puścisz

## Cel
Po tej lekcji sprawdzisz, czy fikcyjna kontrolka kursu pozwala wycofać przypadkowe naciśnięcie myszy jeszcze przed uruchomieniem działania.

## Teoria
WCAG 2.2, kryterium 2.5.2, dotyczy działań obsługiwanych pojedynczym wskaźnikiem. Dla zwykłego przycisku dobrym rozwiązaniem jest niewykonywanie działania w chwili naciśnięcia: użytkownik może nacisnąć, przesunąć wskaźnik poza przycisk, a potem puścić bez skutku. Samo pokazanie obrysu lub zmiana wyglądu podczas naciśnięcia nie musi uruchamiać działania. Kryterium dopuszcza także inne rozwiązania, m.in. odpowiednie cofnięcie skutku; w tym ćwiczeniu sprawdzamy tylko zachowanie zwykłego przycisku.

## Przykład rozwiązany
W fikcyjnym formularzu kursu przycisk „Wyczyść odpowiedź” od razu usuwa wpis po wciśnięciu myszy. Wysunięcie wskaźnika przed puszczeniem niczego nie przywraca, a interfejs nie ma cofania. Uczestnik nie może skorygować przypadkowego wskazania. W zmienionej wersji wciśnięcie tylko podświetla przycisk: puszczenie poza nim zachowuje odpowiedź, a świadome kliknięcie wewnątrz ją czyści.

## Zadanie
W makiecie „Usuń znacznik z notatki” obrys pojawia się po wciśnięciu myszy. Przy przeciągnięciu poza przycisk i puszczeniu znacznik zostaje. Przy zwykłym kliknięciu znika. W drugiej makiecie znacznik znika już po wciśnięciu, a puszczenie poza przyciskiem go nie przywraca. Która makieta przechodzi opisaną próbę? Podaj dwie obserwacje, które powinny znaleźć się w raporcie odbioru.

## Odpowiedź i uzasadnienie
Przechodzi pierwsza. W raporcie zanotuj osobno: „naciśnięcie, przesunięcie poza kontrolkę i puszczenie nie usuwa znacznika” oraz „naciśnięcie i puszczenie wewnątrz kontrolki usuwa znacznik”. Obrys informuje o stanie, ale nie jest skutkiem usunięcia. Druga makieta nie przechodzi tej próby: już samo wciśnięcie uruchamia skutek i nie pokazano sposobu jego anulowania. To kontrola jednego scenariusza, nie dowód pełnej zgodności strony.

Źródło: [W3C, WCAG 2.2, objaśnienie kryterium 2.5.2](https://www.w3.org/WAI/WCAG22/Understanding/pointer-cancellation.html).

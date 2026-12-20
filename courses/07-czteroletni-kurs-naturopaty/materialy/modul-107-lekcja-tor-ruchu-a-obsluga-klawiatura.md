# Moduł 107. Tor ruchu a obsługa klawiaturą

**Cel:** rozpoznaj, kiedy wyjątek od obsługi klawiaturą dotyczy samego celu zadania, a kiedy tylko sposobu zaprojektowania kontrolki.

## Teoria

WCAG 2.2, kryterium 2.1.1 (poziom A), wymaga obsługi funkcji przez interfejs klawiaturowy bez narzucania określonego tempa naciśnięć. Wyjątek dotyczy funkcji, w której liczy się **cała trasa ruchu**, a nie tylko jego punkty końcowe. To, że projektant wybrał przeciąganie albo rysowanie jako sposób obsługi, samo nie tworzy wyjątku. Kryterium 2.1.3 (AAA) takiego wyjątku nie przewiduje. Spełnienie jednego kryterium nie potwierdza jeszcze dostępności całej strony.

## Rozwiązany przykład

W projekcie końcowym kursu uczestnik układa trzy karty instrukcji w kolejności odpowiadającej planowi warsztatu. Interfejs pozwala tylko przeciągać karty. Wynik zależy od ich pozycji w liście, nie od drogi przebytej przez wskaźnik. Wyjątek nie obowiązuje. Rozwiązanie: przy każdej karcie dodać dostępne przyciski „Przenieś wyżej” i „Przenieś niżej”. W próbie odbiorczej wykonaj tę samą zmianę klawiaturą i sprawdź uzyskaną kolejność.

## Zadanie samodzielne

Zespół przygotował dwie aktywności:

1. Uczestnik wyznacza prostokąt wokół fragmentu wykresu. Położenie prostokąta określają tylko dwa przeciwległe narożniki. Projekt pozwala jedynie przeciągać myszą.
2. Uczestnik rysuje odręczną linię; w tym konkretnym zadaniu oceniany jest jej przebieg, nie tylko początek i koniec.

Wskaż, gdzie można rozważyć wyjątek 2.1.1. Zaproponuj alternatywę klawiaturową dla pierwszej aktywności. Czy wyjątek z poziomu A wystarczy w drugim zadaniu do spełnienia 2.1.3?

## Odpowiedź i uzasadnienie

1. **Bez wyjątku:** tor wskazania między narożnikami nic nie zmienia. Daj cztery pola współrzędnych dostępne z klawiatury oraz przycisk „Zaznacz obszar”; wynik ma być równoważny przeciąganiu.
2. **Wyjątek można rozważyć w 2.1.1:** w opisanym ćwiczeniu sam tor jest wynikiem. Nie zwalnia to innych funkcji, np. „Zapisz” czy „Wyczyść”. **W 2.1.3 wyjątku nie ma:** taka funkcja dostępna wyłącznie wskaźnikiem nie spełnia tego kryterium AAA.

## Źródła

W3C: [2.1.1 Obsługa klawiaturą](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html) oraz [2.1.3 Obsługa klawiaturą bez wyjątku](https://www.w3.org/WAI/WCAG22/Understanding/keyboard-no-exception.html). Przykłady są fikcyjne; proponowane usprawnienia wymagają odbioru z klawiaturą w gotowej stronie.

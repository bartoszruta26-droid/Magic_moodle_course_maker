# Moduł 107. Ta sama funkcja na kilku stronach: jak ją rozpoznać?

**Cel:** sprawdzić, czy powtarzający się element kursu jest rozpoznawalny po przejściu na inną stronę, i odróżnić zmianę kontekstu od zmiany funkcji.

## Teoria

WCAG 2.2, kryterium 3.2.4 (AA), dotyczy spójnego oznaczania powtarzających się elementów o tej samej funkcji w zestawie stron. Uczestnik powinien móc rozpoznać znany przycisk po etykiecie, nazwie odczytywanej przez czytnik lub innym spójnym oznaczeniu. Nie oznacza to identycznego napisu w każdej sytuacji. Można doprecyzować, do którego rozdziału prowadzi odnośnik, zachowując rozpoznawalną nazwę działania. To kryterium nie wymaga natomiast wspólnego oznaczenia dla odrębnych, niepowtarzających się elementów tylko dlatego, że wynik ich użycia jest podobny.

## Przykład rozwiązany

Na stronie teorii przycisk otwierający wspólny słownik nazywa się „Otwórz słownik”, a w tym samym pasku na stronie praktyki nazwano go „Więcej”. Na obu stronach robi dokładnie to samo. Zmieniamy drugie oznaczenie na „Otwórz słownik” i sprawdzamy, czy po przejściu tabulatorem obie nazwy są też tak udostępniane technologii wspomagającej. Z kolei przyciski „Następna lekcja: podstawy” i „Następna lekcja: ćwiczenie” mogą się różnić nazwą celu, bo działanie pozostaje rozpoznawalne.

## Zadanie do samodzielnego wykonania

Projekt kursu ma dwie strony. Na każdej powtarza się przycisk otwierający ten sam formularz kontaktu. Na pierwszej widać tekst „Kontakt z prowadzącym”, a na drugiej jest tylko ikona opisana dla czytnika jako „Nowe zgłoszenie”. Obok jest inny przycisk, „Wyślij pracę”, który przekazuje plik do oceny.

1. Co poprawisz w powtarzającym się przycisku kontaktu?
2. Czy „Wyślij pracę” należy nazwać tak samo? Uzasadnij.
3. Jak sprawdzisz wynik bez polegania na wyglądzie ikon?

## Odpowiedź i uzasadnienie

1. Na obu stronach użyj rozpoznawalnego tekstu „Kontakt z prowadzącym” i sprawdź, czy nazwa dostępna przekazuje tę samą funkcję. Sam opis „Nowe zgłoszenie” nie wyjaśnia, że to ten sam formularz kontaktu.
2. **Nie.** Przesłanie pracy do oceny jest innym działaniem. Nazwy powinny pomagać odróżnić te dwa skutki.
3. Przejdź do elementów tabulatorem i odczytaj ich dostępne nazwy, np. czytnikiem ekranu lub w drzewie dostępności. Na fikcyjnych danych sprawdź, czy przycisk kontaktu prowadzi do tego samego formularza na obu stronach. Taka próba sprawdza ten przypadek, nie całą zgodność kursu.

Źródło: [W3C, WCAG 2.2: spójne oznaczanie elementów o tej samej funkcji](https://www.w3.org/WAI/WCAG22/Understanding/consistent-identification.html).

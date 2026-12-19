# Moduł 107. Podpowiedź po najechaniu lub ustawieniu fokusu

**Cel:** sprawdzić, czy dodatkowa podpowiedź w lekcji pozostaje dostępna, gdy uczestnik próbuje ją przeczytać.

## Teoria

Gdy przedmiotem oceny jest dodatkowy tekst otwierany przez najechanie wskaźnikiem lub ustawienie fokusu klawiaturą, kryterium WCAG 2.2 **1.4.13 (AA)** każe rozdzielić trzy próby:

1. **Zamknięcie.** Jeśli podpowiedź zasłania lub zastępuje istotną treść i nie jest komunikatem o błędzie wprowadzania danych, uczestnik musi móc ją zamknąć bez przesunięcia wskaźnika lub fokusu. Przykładowy mechanizm: Escape.
2. **Przesunięcie wskaźnika.** Jeśli podpowiedź może się pojawić po najechaniu, musi dać się na nią przesunąć wskaźnik bez jej zniknięcia.
3. **Czas na odczyt.** Podpowiedź nie znika tylko dlatego, że minął ustawiony czas. Pozostaje, dopóki użytkownik nie opuści obszaru wywołującego lub samej podpowiedzi, nie przeniesie fokusu wywołującego, nie zamknie jej albo informacja nie straci aktualności. W konkretnej próbie sprawdzaj sposób, którym została wywołana.

Wizualna podpowiedź kontrolowana wyłącznie przez przeglądarkę, której autor nie zmodyfikował, jest wyjątkiem od tego kryterium. Nie oznacza to, że warto umieszczać w niej jedyny dostęp do ważnej instrukcji.

## Przykład rozwiązany

Obok przycisku „Sprawdź” w fikcyjnej lekcji pojawia się podpowiedź, która zasłania fragment polecenia. Po najechaniu znika, kiedy przesuwasz wskaźnik z przycisku wprost na podpowiedź. Po ustawieniu fokusu znika po dwóch sekundach mimo niezmienionego fokusu. Nie da się jej zamknąć osobno.

To trzy różne problemy: brak zamknięcia bez przeniesienia fokusu lub wskaźnika, brak możliwości najechania na sam tekst i zbyt wczesne znikanie. Można przewidzieć klawisz Escape, zachować widoczność podczas przejścia wskaźnikiem i usunąć automatyczny limit czasu. Jeżeli treść jest niezbędna do wykonania polecenia, prostsza poprawka to umieszczenie jej na stałe obok przycisku.

## Praktyka samodzielna

Dwie podpowiedzi w próbnej lekcji pozostają aktualne:

- **A:** pokazuje się po najechaniu lub ustawieniu fokusu i nie zasłania innej treści. Nie ma przycisku zamknięcia. Da się na nią przesunąć wskaźnik, ale po czterech sekundach znika, choć wskaźnik nadal na niej jest.
- **B:** pokazuje się tylko po ustawieniu fokusu, zasłania sąsiedni akapit, znika po użyciu Escape bez przesunięcia fokusu i poza tym nie znika samoczynnie.

Wypisz dla A i B, które z trzech prób przechodzą, które nie są wymagane, i wskaż najmniejszą zmianę dla A. Czy z pozytywnej oceny B wynika, że cała lekcja jest zgodna z WCAG?

## Odpowiedź i uzasadnienie

- **A:** osobny mechanizm zamknięcia nie jest wymagany, bo niczego nie zasłania ani nie zastępuje. Przesunięcie wskaźnika działa. Warunek czasu nie jest spełniony. Najmniejsza zmiana to usunięcie samoczynnego znikania po czterech sekundach, gdy uczestnik dalej czyta podpowiedź.
- **B:** możliwość zamknięcia jest wymagana i działa. Próba przeniesienia wskaźnika nie jest wymagana, bo najechanie nie wywołuje podpowiedzi. Informacja nie znika przed przeniesieniem fokusu, zamknięciem lub utratą aktualności. Opis pozwala ocenić tylko to zachowanie według 1.4.13, nie zgodność całej lekcji.

**Źródło:** [W3C WAI, objaśnienie WCAG 2.2, kryterium 1.4.13](https://www.w3.org/WAI/WCAG22/Understanding/content-on-hover-or-focus.html).

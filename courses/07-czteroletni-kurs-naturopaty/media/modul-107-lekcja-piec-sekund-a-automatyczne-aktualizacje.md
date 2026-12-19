# Moduł 107. Pięć sekund animacji a automatyczna aktualizacja

[Wróć do programu](../course.md) · Rok IV · około 15 minut  
Powiązana lekcja: [Komunikat stanu bez przenoszenia fokusu](modul-107-lekcja-komunikat-stanu-bez-przenoszenia-fokusu.md).

## Cel

W projekcie strony kursowej rozpoznasz, kiedy limit pięciu sekund dotyczy ruchu, a kiedy potrzebna jest kontrola automatycznych aktualizacji niezależnie od czasu.

## Teoria

WCAG 2.2, kryterium 2.2.2, rozdziela dwa rodzaje treści:

- **Ruch, miganie lub przewijanie:** jeżeli zaczyna się samo, trwa **dłużej niż pięć sekund** i towarzyszy innej treści, użytkownik musi mieć możliwość wstrzymania, zatrzymania albo ukrycia tego elementu, chyba że jest on niezbędny w danej aktywności.
- **Automatyczne aktualizacje:** jeżeli treść zmienia się sama i jest pokazywana obok innej treści, użytkownik musi mieć możliwość wstrzymania, zatrzymania, ukrycia lub ustawienia częstości zmian, chyba że aktualizacja jest niezbędna. Tu nie ma wyjątku pięciu sekund.

Automatyczna podmiana plansz obok tekstu to nie to samo co ręczne naciśnięcie „Następna plansza”. Zaliczenie jednego warunku nie oznacza automatycznie zgodności strony z pozostałymi kryteriami dostępności.

## Rozwiązany przykład

Na ekranie kursu widać instrukcję i dwa przykładowe dodatki. Pierwszy to dekoracyjny wzór przesuwający się sam przez dokładnie pięć sekund. Nie zmienia danych i nie zapętla się. Warunek „dłużej niż pięć sekund” nie jest spełniony. Drugi dodatek sam podmienia nieanimowane karty z definicjami w ciągu czterech sekund i zatrzymuje się. Karty są obok instrukcji i nie są niezbędne: brak ruchu oraz czas poniżej pięciu sekund nie znoszą wymagania kontroli aktualizacji. Można zostawić karty nieruchome i dodać przycisk „Następna definicja” albo dać sterowanie aktualizacją.

## Zadanie do samodzielnego wykonania

Projektujesz stronę podsumowania projektu. Wszystkie elementy poniżej są dodatkami do ciągle widocznego tekstu i nie są niezbędne do zadania.

1. Dekoracyjny pasek przesuwa się sam przez sześć sekund.
2. Statyczna tablica automatycznie trzy razy zmienia wskazówkę i przestaje zmieniać się po trzech sekundach.
3. Nieanimowana wskazówka zmienia się wyłącznie po kliknięciu „Pokaż następną”.

Dla każdego przypadku zapisz, czy z podanych danych wynika potrzeba sterowania na podstawie 2.2.2, i podaj jedną prostą zmianę projektu tam, gdzie jest potrzebna.

## Odpowiedź i uzasadnienie

1. **Tak.** Jest to samoczynny ruch przez ponad pięć sekund, obok tekstu. Dodaj dostępne sterowanie wstrzymaniem albo usuń samoczynny ruch.
2. **Tak.** Jest to automatyczna aktualizacja obok tekstu. Trzy sekundy nie tworzą wyjątku. Zastąp ją ręczną zmianą albo dodaj sterowanie wstrzymaniem, ukryciem, zatrzymaniem lub częstością.
3. **Nie z tego powodu.** Wskazówka nie startuje automatycznie; jest wynikiem osobnego działania użytkownika. Sam przycisk nadal powinien działać także z klawiatury, a jego funkcja powinna być opisana.

Źródło: [W3C, WCAG 2.2, Understanding Success Criterion 2.2.2: Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html).

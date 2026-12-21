# Moduł 107. Pięć sekund animacji a automatyczne odświeżanie

**Cel:** rozpoznasz, kiedy w projekcie kursu trzeba dać użytkownikowi kontrolę nad nieistotną animacją lub samoczynną aktualizacją tekstu.

## Teoria

WCAG 2.2, kryterium 2.2.2, rozdziela ruch od odświeżania informacji. Dla automatycznie zaczynającego się ruchu, migania lub przewijania wyświetlanego obok innej treści wymagana jest możliwość pauzy, zatrzymania albo ukrycia, gdy efekt trwa ponad pięć sekund i nie jest niezbędny. Dla samoczynnie aktualizowanej informacji obok innej treści nie ma progu pięciu sekund. Oprócz pauzy, zatrzymania lub ukrycia można dać użytkownikowi kontrolę częstotliwości aktualizacji. Są to zasady tego jednego kryterium, nie pełna ocena dostępności.

## Rozwiązany przykład

Na stronie fikcyjnego kursu ozdobna ikona porusza się po otwarciu przez sześć sekund. Obok jest instrukcja. Dodaj możliwość zatrzymania, ukrycia albo pauzy lub zrezygnuj z ruchu. Pod instrukcją tabela samoczynnie zmienia liczbę wolnych miejsc, a potem kończy odświeżanie po czterech sekundach. Krótki czas nie jest tu wyjątkiem. Można dać ręczne odświeżanie zamiast samoczynnego albo kontrolkę „Wstrzymaj aktualizację”.

## Zadanie

Na innej stronie kursu obok tekstu są dwa niezależne elementy:
1. Ozdobna strzałka porusza się przez cztery sekundy, po czym już się nie rusza.
2. Nieruchomy napis aktualizuje liczbę prób co sekundę przez cztery sekundy. Aktualizacja nie jest konieczna do wykonania zadania.

Wskaż, któremu elementowi w opisanym przypadku należy zapewnić kontrolę zgodnie z 2.2.2. Zaproponuj mechanizm i krótką próbę odbioru.

## Odpowiedź i uzasadnienie

Pierwszy element nie przekracza pięciu sekund, więc ten fragment 2.2.2 nie wymaga kontrolki dla opisanego ruchu. Drugi automatycznie zmienia informację równolegle z tekstem, więc cztery sekundy nie zwalniają z zapewnienia kontroli. Możesz dać przycisk „Wstrzymaj aktualizację”. W próbie rozpocznij odczyt instrukcji, wstrzymaj licznik i sprawdź, czy przestaje zmieniać treść aż do świadomego wznowienia. Odczyt instrukcji powinien nadal być możliwy. Wynik ćwiczenia nie jest audytem Moodle.

Źródło: [W3C WAI, WCAG 2.2, Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html).

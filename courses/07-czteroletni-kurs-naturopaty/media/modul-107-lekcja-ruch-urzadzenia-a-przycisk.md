# Moduł 107. Przechylenie telefonu nie może być jedynym przyciskiem

**Cel:** sprawdzić, czy funkcja lekcji uruchamiana ruchem jest dostępna także bez ruchu i czy można zapobiec przypadkowemu uruchomieniu.

## Teoria

WCAG 2.2, kryterium 2.5.4 (poziom A), dotyczy funkcji uruchamianych np. przechyleniem telefonu lub ruchem użytkownika rozpoznawanym przez kamerę. Co do zasady potrzebne są dwie rzeczy: odpowiednik w interfejsie oraz możliwość wyłączenia reakcji na ruch. To nie to samo co wyłączenie animacji ani gest wykonywany palcem na ekranie. Są wyjątki, m.in. gdy sam ruch jest niezbędny do działania, jak w krokomierzu. Przewijanie kart kursu nie wymaga z definicji przechylania urządzenia.

## Przykład rozwiązany

Fikcyjna lekcja umożliwia przejście dalej po przechyleniu telefonu. Dodano przycisk „Następna karta”, ale nawet po jego dodaniu każde przypadkowe przechylenie zmienia kartę. Przyciskiem rozwiązano pierwszy problem, lecz nie drugi. Ustawienie wyłączające reakcję na przechylenie powinno pozostawić przycisk dostępny. Może to być ustawienie systemowe, jeżeli aplikacja faktycznie je respektuje.

## Ćwiczenie samodzielne

- **A:** panel otwiera przykładową odpowiedź po machnięciu dłonią przed kamerą. Można wyłączyć gest, ale nie ma innego sposobu otwarcia odpowiedzi.
- **B:** odpowiedź można otworzyć przyciskiem lub gestem. Po wyłączeniu gestu przycisk działa, a machnięcie nic nie zmienia.

Wskaż, czego brakuje w A i jak sprawdzisz oba wymagania w B bez oceniania całej dostępności kursu. Czy do przeglądania odpowiedzi potrzebne jest rozpoznawanie ruchu?

## Odpowiedź i uzasadnienie

A potrzebuje równoważnej kontrolki, np. „Pokaż odpowiedź”, która działa również po wyłączeniu gestu. W B wyłącz gest, sprawdź, że ruch nie otwiera odpowiedzi, a następnie otwórz ją przyciskiem i porównaj rezultat. Sam ruch nie jest tu istotą zadania, dlatego nie stosujemy tego wyjątku. Wynik dotyczy funkcji otwierania odpowiedzi, nie całego kursu.

Źródło: [W3C, WCAG 2.2: uruchamianie ruchem, 2.5.4](https://www.w3.org/WAI/WCAG22/Understanding/motion-actuation.html).

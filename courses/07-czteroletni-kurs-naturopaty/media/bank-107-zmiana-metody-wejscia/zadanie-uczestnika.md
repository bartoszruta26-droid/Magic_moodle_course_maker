# Moduł 107. Czy kurs pozwala zmienić sposób obsługi w trakcie zadania?

**Cel:** sprawdzić, czy formularz nie blokuje metod obsługi dostępnych na urządzeniu, i zaprojektować próbę z przełączeniem w obie strony.

## Teoria i rozwiązany przykład

WCAG 2.2 **2.5.6 (AAA)** dotyczy metod wprowadzania danych dostępnych na platformie. Treść nie powinna ograniczać użytkownika do jednej z nich, chyba że jest to konieczne dla zadania, bezpieczeństwa treści lub respektowania ustawień użytkownika. Nie trzeba naciskać ekranu i klawisza naraz. Chodzi o możliwość wyboru metody i przejścia między nimi w jednym przebiegu.

**Przykład:** na tablecie z klawiaturą użytkownik dotykiem wybiera temat, pisze na klawiaturze, dotykiem przechodzi do następnego kroku i wraca do klawiatury. Kurs nie wymusza ponownego logowania ani nie wyłącza żadnego sposobu obsługi. To korzystny wynik tej próby, nie ocena całego kursu.

## Zadanie (8 pkt)

Na urządzeniu są dostępne dotyk i klawiatura. W trzech fikcyjnych wersjach formularza kursu:

- **A:** pierwszy dotyk wyłącza klawiaturę na resztę sesji; po odświeżeniu i rozpoczęciu wyłącznie klawiaturą formularz działa.
- **B:** metodę można zmieniać bez odświeżania. Po dotknięciu pola można pisać na klawiaturze, a przycisk „Dalej” działa zarówno po dotknięciu, jak i z klawiatury.
- **C:** sam użytkownik włączył ustawienie platformy ograniczające określony sposób obsługi. Treść respektuje dokładnie to ustawienie i po jego wyłączeniu nie nakłada własnej blokady.

1. Oceń każdy przypadek w zakresie 2.5.6. Dla A wyjaśnij, dlaczego samo przejście osobnego testu wyłącznie klawiaturą nie wystarcza.
2. Zaproponuj zmianę dla A.
3. Opisz próbę odbiorczą, która sprawdza oba kierunki przełączania w jednej sesji i upewnia się, że nie zginęła odpowiedź.

Nie oceniaj zgodności całej strony ani ustawień sprzętu spoza przykładu.

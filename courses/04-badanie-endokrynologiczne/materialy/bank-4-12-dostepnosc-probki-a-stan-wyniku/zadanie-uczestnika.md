# Endokrynologia 4.12. Dostępność próbki a stan wyniku

**Cel:** rozdzielić informację o dostępności próbki od stanu zapisu obserwacji. **Maksimum: 8 pkt.**

## Teoria i przykład rozwiązany

W FHIR R5 `Specimen.status` opisuje stan dostępności próbki, a `Observation.status` status obserwacji, np. to, czy wynik jest wstępny lub końcowy. Próbka może być dostępna, choć wynik nie jest jeszcze końcowy. Późniejszy brak dostępności próbki nie oznacza sam przez się cofnięcia wcześniejszego wyniku.

Przykład: w fikcyjnej karcie P-8 ma potwierdzony stan `available`, a powiązany wynik W-8 ma stan `preliminary`. Przepisujemy te dwa statusy osobno. Z tego zapisu nie wynika, że wynik jest już końcowy.

## Zadanie

Wszystkie wpisy są fikcyjne. W tabeli podano tylko potwierdzone informacje, nie wyznaczamy statusu na podstawie wartości liczbowej.

| Karta | Stan próbki | Stan obserwacji |
| --- | --- | --- |
| A | próbka obecnie niedostępna | wcześniej zapisano wynik końcowy |
| B | próbka dostępna | wynik wstępny |
| C | brak informacji o stanie próbki | wynik końcowy |

1. Dla A i B wybierz i podpisz oba pola. Użyj oznaczeń `available`, `unavailable`, `preliminary`, `final`. **(4 pkt)**
2. Dla C wpisz potwierdzony status i wskaż, którego nie można ustalić. **(2 pkt)**
3. Oceń zdania „A trzeba automatycznie oznaczyć jako wynik błędny” i „B jest już wynikiem końcowym, bo próbka jest dostępna”. Uzasadnij każde. **(2 pkt)**

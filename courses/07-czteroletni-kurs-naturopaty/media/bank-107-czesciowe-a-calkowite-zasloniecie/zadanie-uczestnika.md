# Moduł 107. Czy element z fokusem został zasłonięty?

**Cel:** rozróżnij częściowe i całkowite zasłonięcie elementu podczas obsługi klawiaturą.

## Przypomnienie

WCAG 2.2, 2.4.11 (AA), wymaga, by element, który otrzymał fokus klawiatury, nie był całkowicie ukryty przez treść dodaną przez autora. Kryterium 2.4.12 (AAA) wymaga, by żadna część elementu nie była zasłonięta. Oceniasz sam element, nie tylko obrys fokusu. To dwa kryteria, nie pełna kontrola zgodności strony.

## Rozwiązany przykład

Stały pasek na stronie zakrywa dolne 8 px przycisku o wysokości 32 px, ale pozostałe 24 px są widoczne. Ta sytuacja spełnia 2.4.11, lecz nie 2.4.12. Nie ma reguły „połowa musi być widoczna”.

## Zadanie (8 pkt)

Na fikcyjnej stronie zadania stały, nieprzezroczysty pasek zasłania elementy automatycznie; użytkownik go nie otwierał ani nie może go przesunąć. Przejdź w wyobrażonej próbie klawiszem Tab przez trzy elementy. Dla każdego podaj wynik według obu kryteriów.

| Element po otrzymaniu fokusu | Obserwacja |
| --- | --- |
| A: „Otwórz arkusz” | Pasek zakrywa całą powierzchnię przycisku. |
| B: „Zobacz wskazówkę” | Pasek zakrywa 3 px dolnej krawędzi elementu. |
| C: „Zapisz odpowiedź” | Pasek nie zakrywa żadnej części elementu. |

Zaproponuj jedną poprawkę układu i opisz, jak sprawdzisz ją samą klawiaturą przy węższym oknie.

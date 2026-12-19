# Bank zadań 107: fokus klawiatury pod przyklejoną stopką

**Cel:** w papierowej makiecie rozpoznasz zasłonięty element i zaproponujesz sposób sprawdzenia poprawki. Zobacz [moduł 107](../../course.md).

## Teoria i przykład

Fokus oznacza element, na którym zadziała następne naciśnięcie klawisza. Można do niego dotrzeć poprawnie klawiszem Tab, a mimo to go nie zobaczyć, bo zasłania go np. nieruchoma stopka. W tym ćwiczeniu mówimy o stałej, nieprzezroczystej stopce projektanta. [WCAG 2.2, 2.4.11](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html) odróżnia całkowite zasłonięcie od częściowego, a [2.4.12](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-enhanced.html) wymaga, by żaden fragment kontrolki nie był zasłonięty. Widoczność samego wskaźnika fokusu sprawdza się osobno.

**Przykład:** użytkownik przechodzi Tabem do „Następnej lekcji”, ale przycisk jest w całości pod stopką. Zmiana kolejności Tab nie musi pomóc: problem polega na położeniu kontrolki w widoku. Można na przykład przewidzieć miejsce na stopkę, żeby strona odsłaniała cały przycisk po przejściu fokusu.

## Zadanie oceniane (8 pkt)

W trzech fikcyjnych widokach naciskasz Tab i przechodzisz do tego samego przycisku „Sprawdź odpowiedź”. Stopka jest elementem strony, pojawia się bez udziału użytkownika i pozostaje nieruchoma.

| Widok | Przycisk | Zewnętrzny wskaźnik fokusu |
| --- | --- | --- |
| A | Cały przycisk pod stopką | Niewidoczny |
| B | Widać górną połowę przycisku | Widać fragment górnej krawędzi |
| C | Cały przycisk jest widoczny | Nie widać żadnego wskazania, że przycisk ma fokus |

1. Dla A i B oceń osobno wyłącznie warunek zasłonięcia w 2.4.11 i 2.4.12. (4 pkt)
2. Co w C działa pod względem zasłonięcia, a co trzeba sprawdzić w zakresie widoczności fokusu? (2 pkt)
3. Zaproponuj jedną poprawkę dla A oraz jeden test po poprawce. (2 pkt)

Nie oceniaj zgodności całej strony na podstawie tych trzech makiet.

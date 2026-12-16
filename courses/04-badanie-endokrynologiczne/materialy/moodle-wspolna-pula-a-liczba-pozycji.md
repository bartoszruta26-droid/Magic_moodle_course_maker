# Karta Moodle: duża pula ogólna nie gwarantuje przydziału

**Cel:** sprawdzić na papierze, czy cztery pozycje quizu mogą otrzymać cztery różne pytania. To fikcyjny model kwalifikacji pytań, nie opis algorytmu Moodle ani test konkretnej konfiguracji systemu.

| Pozycja | Wariant 1 | Wariant 2 |
| --- | --- | --- |
| A | Q1, Q2 | Q1, Q2 |
| B | Q1, Q2 | Q1, Q2 |
| C | Q1, Q2 | Q1, Q3 |
| D | Q3, Q4, Q5 | Q3, Q4, Q5 |

## Zadanie

1. W obu wariantach w całej tabeli jest pięć różnych pytań na cztery pozycje. Czy w obu da się uniknąć powtórzeń?
2. Czy w wariancie 1 pomogłoby dopisanie Q6 tylko do pozycji D?
3. Pokaż konkretny przydział, jeśli jest możliwy.

## Klucz

- **Wariant 1:** nie da się. A, B i C potrzebują trzech różnych pytań, a razem mają dostęp tylko do dwóch. Dodanie Q6 do D tego nie zmienia.
- **Wariant 2:** da się, np. A→Q1, B→Q2, C→Q3, D→Q4. Q5 nie musi być wykorzystane.
- **Wniosek do przeglądu banku:** sprawdzaj nie tylko łączną liczbę pytań i to, czy każda pozycja ma kandydatów. Sprawdź też, czy kilka pozycji nie zależy od tej samej zbyt małej puli. To odrębne zadanie od obserwacji zachowania rzeczywistego quizu.

Materiał poprzedzający: [wykonalny przydział a kolejność wyboru](moodle-wykonalny-przydzial-a-kolejnosc-wyboru.md).

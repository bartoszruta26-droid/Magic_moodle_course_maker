# 5.11. DICOM SR: pusty wynik liczbowy nie jest wynikiem 0

**Cel:** rozpoznać, kiedy element `NUM` przekazuje wartość, kiedy przekazuje powód jej braku i kiedy zapis jest niekompletny.

## Teoria i rozwiązany przykład

W makrze pomiaru liczbowego DICOM pole `Measured Value Sequence (0040,A300)` typu 2 jest obecne i zawiera zero lub jeden element. Jeśli element z pomiarem występuje, niesie wartość liczbową oraz jednostkę. Zero jest wtedy konkretną liczbą, a nie znacznikiem braku. Gdy sekwencja jest pusta, nie wysyła się ani wartości, ani jednostki pomiaru. Wtedy wymagany jest `Numeric Value Qualifier Code Sequence (0040,A301)` z powodem lub kwalifikatorem. Używany szablon raportu może dodatkowo wymagać elementu z wartością mimo ogólnej możliwości pustej sekwencji.

**Przykład:** fikcyjny pomiar przemieszczenia zapisany jako 0 mm należy pokazać jako „0 mm”. Nieudany pomiar z pustą sekwencją i kwalifikatorem oznacza „brak wartości: pomiar nieudany”, a nie „0 mm”.

## Zadanie (8 pkt)

W trzech uproszczonych fragmentach fikcyjnego raportu wszystkie inne reguły pomijamy:

| Atrybut | A | B | C |
|---|---|---|---|
| Measured Value Sequence | 1 element: 0 mm | pusta | pusta |
| Numeric Value Qualifier Code Sequence | nie podano | 1 element: powód „pomiar nieudany” | nie podano |

1. Co należy pokazać użytkownikowi w A i w B? Wyjaśnij różnicę między tymi dwoma przypadkami.
2. Co jest niekompletne w C? Jeśli także nie przekazano by w ogóle pola `Measured Value Sequence`, czy byłoby to to samo co jego pusta postać?
3. Czy w B wolno dopisać jednostkę z A do brakującego pomiaru, skoro opis obu liczb dotyczy przemieszczenia?
4. Dlaczego ocena zgodności B z samym makrem nie wystarcza do uznania pełnej zgodności z konkretnym raportem?

Odpowiedz na podstawie modelu danych. Nie jest to ćwiczenie diagnostyczne.

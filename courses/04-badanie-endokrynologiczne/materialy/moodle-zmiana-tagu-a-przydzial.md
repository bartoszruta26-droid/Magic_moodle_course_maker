# Moodle: tag może zmienić przydział bez zmiany liczby pytań

**Cel:** sprawdzić, czy brak unikalnego przydziału wynika z liczby pytań w kategorii, czy z kwalifikacji do konkretnej pozycji. To papierowy model, nie opis algorytmu Moodle.

W kategorii są cztery pytania Q1–Q4. Pozycja A dopuszcza Q1 lub Q2 niezależnie od tagu, B dopuszcza tylko Q2, a C dopuszcza pytania z tagiem „interpretacja”. Nie wolno użyć jednego pytania dwa razy.

| Stan | Pytania kwalifikujące się do C | Czy jest przydział bez powtórzeń? |
| --- | --- | --- |
| 1. Przed zmianą tagu. | Q2 i Q3. | Tak: A→Q1, B→Q2, C→Q3. |
| 2. Usunięto tag z Q3. Q3 wciąż jest w kategorii. | Tylko Q2. | Nie: B i C potrzebują tego samego pytania. |
| 3. Dodano ten tag do Q4 bez przywracania tagu Q3. | Q2 i Q4. | Tak: A→Q1, B→Q2, C→Q4. |

**Pytanie kontrolne:** Czy przywrócenie wykonalności w stanie 3 dowodzi, że C zawiera takie samo pytanie jak wcześniej? Nie. Można obsadzić wszystkie pozycje, ale Q4 zastąpiło Q3. Osobno oceń zgodność treści z celem C.

Zobacz też: [duża pula ogólna a wykonalny przydział](moodle-wspolna-pula-a-liczba-pozycji.md) oraz [tag a zakres puli](moodle-tag-a-zakres-puli-losowej.md).

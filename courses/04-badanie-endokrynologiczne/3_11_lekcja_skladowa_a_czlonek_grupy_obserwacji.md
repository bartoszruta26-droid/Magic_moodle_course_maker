# 3.11. Dwie wartości w formularzu: jedna obserwacja czy dwa powiązane wyniki?

**Cel:** rozpoznasz, kiedy wartość jest składową jednego zapisu, a kiedy odnośnik grupy prowadzi do osobnej obserwacji z własnym czasem.

## Teoria

W HL7 FHIR R5 `Observation.component` przechowuje składowe jako pary typu obserwacji i wartości w jednym rekordzie. Składowe są częścią tej obserwacji i korzystają z jej wspólnego kontekstu, np. czasu; nie są odrębnymi zasobami. Przy opisie grupy `Observation.hasMember` może wskazywać osobne rekordy `Observation`. Taki odnośnik mówi o członkostwie w grupie, nie o tym, że wszystkie rekordy powstały w tej samej chwili. Zawsze najpierw sprawdź, co rzeczywiście oznacza każda liczba.

## Przykład rozwiązany

Fikcyjne stanowisko zapisało dwie etykiety, X = 18 i Y = 12 jednostek, jako składowe jednego odczytu o 09:00. Odczyt X i Y przedstawiasz z kontekstem tego samego rekordu. Natomiast karta podsumowująca stację wskazuje dwie osobne obserwacje: `Observation/a` z 09:00 i `Observation/b` z 09:18. Tu wspólny nagłówek nie pozwala zastąpić obu godzin czasem umieszczenia karty w dokumentacji.

## Zadanie samodzielne

- Zapis A: jedna obserwacja `Q` z 10:04, której składowe mają wartości „wymiar X: 24 mm” i „wymiar Y: 16 mm”.
- Zapis B: grupa `G` zawiera odnośniki do dwóch osobnych obserwacji; `P1` ma czas 10:04, a `P2` czas 10:26. Obie mają wartość 24 mm.

Wskaż pasujące pole dla A i B. Czy równe liczby w B pozwalają potraktować zapisy jako jedną obserwację z 10:04? Jak krótko opiszesz tę grupę?

## Odpowiedź i uzasadnienie

A używa `component`: są dwie składowe w jednym rekordzie i jego wspólny czas to 10:04. B używa `hasMember`: są to dwie powiązane, ale osobne obserwacje. Odpowiedni zapis to „dwa wyniki po 24 mm: o 10:04 i 10:26”. Równa liczba nie jest dowodem wspólnego czasu ani powielonego rekordu. To ćwiczenie z dokumentacji fikcyjnego badania, bez interpretacji zdrowotnej.

Źródło: [HL7 FHIR R5 – Observation, definicje pól](https://hl7.org/fhir/R5/observation-definitions.html#Observation.hasMember).

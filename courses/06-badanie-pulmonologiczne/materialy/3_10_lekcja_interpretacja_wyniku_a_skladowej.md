# 3.10. Flaga wyniku głównego nie opisuje automatycznie składowych

**Cel:** przepiszesz wartość i flagę z właściwego poziomu fikcyjnej obserwacji, bez przenoszenia flagi między składowymi.

## Teoria

W FHIR R5 pole `Observation.interpretation` opisuje ocenę kategorii wyniku obserwacji, np. „poniżej”, „powyżej” lub „w zakresie”. Poszczególne składowe mogą mieć własną wartość `component.value[x]` oraz własną ocenę `component.interpretation`. Gdy przygotowujesz zestawienie, przywiąż flagę do tego samego elementu, z którego pochodzi wartość. Brak flagi w wyciągu to nie flaga „w zakresie”. [HL7 FHIR R5: definicje Observation](https://hl7.org/fhir/R5/observation-definitions.html).

## Przykład rozwiązany

Fikcyjna karta ma wynik główny 50 z flagą „w zakresie”, składową A = 12 z flagą „poniżej” i składową B = 7 bez flagi. Poprawny skrót brzmi: „Wynik główny 50 — w zakresie; A 12 — poniżej; B 7 — flagi nie podano”. Nie zastępujemy flagi A flagą wyniku głównego i nie zgadujemy flagi B.

## Ćwiczenie samodzielne

Z dwóch technicznych wyciągów o różnych identyfikatorach przygotuj ostrożne zestawienie. Nazwy i liczby są umowne, a flagi pochodzą z fikcyjnego systemu.

| Wyciąg | Wynik główny | Składowa A | Składowa B |
| --- | --- | --- | --- |
| X | 40, bez flagi | 9, „poniżej” | 20, „w zakresie” |
| Y | 40, „w zakresie” | 9, bez flagi | 20, „powyżej” |

1. Podaj wartość i flagę wyniku głównego oraz każdej składowej osobno dla obu wyciągów.
2. Czy można dopisać „poniżej” przy składowej A w Y, bo ma tę samą liczbę co A w X?
3. Czy identyczna liczba dla B w dwóch wyciągach dowodzi, że oceny są sprzeczne?

## Odpowiedź i uzasadnienie

1. **X:** główny 40 — brak flagi; A 9 — „poniżej”; B 20 — „w zakresie”. **Y:** główny 40 — „w zakresie”; A 9 — brak flagi; B 20 — „powyżej”.
2. **Nie.** Wyciągi są odrębne. Ani równa wartość, ani flaga przy wyniku głównym Y nie jest zapisaną flagą składowej A w Y.
3. **Nie rozstrzygamy tego z tabeli.** Można opisać różnicę w zapisanych ocenach i wskazać, że do ich porównania brakuje kontekstu, np. reguły lub zakresu użytego dla każdej składowej. Nie wyprowadzamy rozpoznania z flagi.

Dokumentacja wyłącznie dydaktyczna, bez wartości referencyjnych, procedur i diagnozy. [Program kursu](../course.md).

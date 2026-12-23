# 3.10. Gdy oczekiwany wynik jest w składowej obserwacji

**Cel:** W fikcyjnym rekordzie odróżnij wynik przekazany w składowej od rekordu, w którym rzeczywiście nie ma wartości.

## Teoria
Kod obserwacji opisuje, czego dotyczy rekord. Składowa ma własną parę kod–wartość. Gdy ta sama para identyfikująca kod (system kodowania i kod) występuje w obserwacji i jej składowej, reguła FHIR R5 `obs-7` wymaga pominięcia głównego `value[x]`: wynik tej składowej pozostaje w niej. Nie wolno więc uznać braku pola głównego za brak wszelkich wyników. Sama zbieżna etykieta w dwóch różnych systemach nie potwierdza zgodności kodu.

## Przykład rozwiązany
Fikcyjny rekord ma główny kod `LAB:E1`, bez wartości głównej. Składowa z kodem `LAB:E1` ma wartość 18 jednostek ćwiczeniowych. W notatce zapisz „18 w składowej LAB:E1”, nie „brak wartości 18”. Nie kopiuj 18 do pola głównego, ponieważ powielenie naruszyłoby regułę.

## Ćwiczenie samodzielne
Trzy rekordy zostały odczytane w szkolnym systemie. W opisach `LAB` i `DEMO` oznaczają różne fikcyjne systemy kodowania.
1. A: główny kod LAB:E1, brak głównej wartości, składowa LAB:E1 = 21.
2. B: główny kod LAB:E1, brak głównej wartości, składowa DEMO:E1 = 0. Wyświetlana nazwa jest taka sama jak dla głównego kodu; nie podano mapowania systemów.
3. C: główny kod LAB:E1, brak wartości głównej i składowych, powód braku „nie wykonano”.

Dla każdego zapisz, czy dostępna jest liczbowa wartość LAB:E1 i gdzie ją odczytano. Wskaż, czy brak liczby oznacza nieudane pobranie dokumentu.

## Odpowiedź i uzasadnienie
- **A:** tak, 21 z właściwej składowej.
- **B:** 0 jest zapisaną wartością DEMO:E1. Nie używaj jej jako wyniku LAB:E1 bez potwierdzonego związku obu systemów.
- **C:** rekordu nie należy traktować jako niepobranego. Jest dostępny i odnotowuje powód braku liczby; nie zastępuj jej zerem.

Źródło: [HL7 FHIR R5, Observation definitions, obs-7](https://hl7.org/fhir/R5/observation-definitions.html#Observation.component.code). Przykłady nie zawierają rzeczywistych badań ani danych pacjentów.

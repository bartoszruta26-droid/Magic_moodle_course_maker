# 3.10. Dwa kanały pomiaru nie oznaczają dwa razy więcej chwil

## Cel
Po tej lekcji odtworzysz z fikcyjnego zapisu FHIR SampledData pary próbek przypisane do wspólnych chwil i sprawdzisz, czy na końcu nie brakuje wartości.

## Teoria
FHIR R5 `SampledData.dimensions` podaje liczbę próbek przypadających **na jedną chwilę**. Gdy kanałów jest więcej niż jeden, wartości zapisuje się naprzemiennie: najpierw wszystkie kanały pierwszej chwili, potem wszystkie kanały następnej. Odstęp `interval`, jeśli użyto stałego kroku, dotyczy kolejnych chwil, a nie sąsiadujących liczb z różnych kanałów. Żeby przeliczyć indeks na czas, potrzebna jest też jednostka odstępu.

## Przykład rozwiązany
W ćwiczeniu `dimensions = 2`, kolejność kanałów to A, B, a `interval = 100` ms. Dane to `2 20 3 30 4 40`. W chwili 0 ms mamy A=2 i B=20, po 100 ms A=3 i B=30, po 200 ms A=4 i B=40. To sześć liczb, lecz tylko trzy chwile. 2 i 20 nie dzieli 100 ms: należą do jednego kroku.

## Zadanie
Fikcyjny zapis ma `dimensions = 2`, `interval = 50` ms i tekst `6 60 7 70 8`. Wypisz pełne pary z czasami względnymi. Co wiadomo o ostatniej liczbie? Czy można brakującą wartość zastąpić zerem albo przesunąć 8 do drugiego kanału poprzedniej chwili?

## Odpowiedź i uzasadnienie
Pełne pary to A=6/B=60 w 0 ms i A=7/B=70 w 50 ms. Według zadanej kolejności 8 należy do kanału A oczekiwanej trzeciej chwili (100 ms); brakuje kolejnej pozycji dla B. Fragment nie daje trzeciej kompletnej pary. Nie wpisujemy zera i nie przesuwamy wartości do poprzedniego wiersza: oba działania zmieniłyby sens zapisu. Trzeba odnotować niekompletność i sprawdzić materiał źródłowy.

Źródło: [HL7 FHIR R5: SampledData, w tym interval i dimensions](https://hl7.org/fhir/R5/datatypes-definitions.html#SampledData). To fikcyjne liczby do ćwiczenia dokumentacji, nie interpretacja kliniczna.

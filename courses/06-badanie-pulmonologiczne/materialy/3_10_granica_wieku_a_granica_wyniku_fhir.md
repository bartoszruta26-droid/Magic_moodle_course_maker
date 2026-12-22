# 3.10. Wiek kwalifikuje zakres, ale nie jest granicą wyniku

**Cel:** sprawdzisz dwie granice wieku w fikcyjnym rekordzie FHIR R5 i odróżnisz niejednoznaczność wyboru zakresu od porównania wyniku z zakresem.

## Teoria

Pole **Observation.referenceRange.age** informuje, dla jakiego wieku przewidziano dany zakres. Wiek jest zapisany jako typ **Range**, którego granice są włączone. Granice samego wyniku znajdują się osobno w `referenceRange.low` i `referenceRange.high`. Przed porównaniem sprawdź, czy jednostki wieku są porównywalne i czy kontekst zgadza się z rekordem. Gdy dwa zakresy wieku nakładają się, nie pozwalamy, aby liczba pomiaru wybrała wygodniejszy zakres.

## Rozwiązany przykład

W fikcyjnym materiale szkoleniowym zakres pomiaru A to 10–14 jednostek dla wieku od 18 do 30 lat, a B to 20–24 jednostki dla wieku od 30 do 50 lat. Dokładnie 30 lat trafia do obu opisanych przedziałów wieku, bo końce są włączone. Jeśli wynik wynosi 22, pasuje liczbowo do B, ale nie dowodzi, że B ma pierwszeństwo. Weryfikujemy z autorem danych sposób przedstawienia granicy lub inny warunek wyboru.

## Samodzielna praktyka

Na fikcyjnej karcie zapisano zakres wieku C 10–15 lat z granicami wyniku 4–8 jednostek oraz zakres wieku D 15–19 lat z granicami wyniku 7–9 jednostek. Wszystkie jednostki wieku to lata. Dwie osoby z modelu mają dokładnie 15 i 16 lat, a obie uzyskały 9 jednostek. Wskaż dopasowania na podstawie wieku. Czy fakt, że 9 mieści się w D, rozstrzyga wybór zakresu dla wieku 15 lat?

## Odpowiedź i uzasadnienie

Dokładnie 15 lat należy do C i D; 16 lat należy tylko do D. Dla wieku 15 lat zgodność liczby 9 z D nie usuwa niejednoznaczności. Zapisujemy nakładanie się przedziałów wieku i sprawdzamy regułę u źródła. Dla wieku 16 lat D jest jedynym pasującym z tych dwóch opisów, a 9 równa się jego górnej granicy pomiaru. Żaden przypadek nie stanowi rozpoznania ani decyzji o leczeniu.

Źródła: [HL7 FHIR R5, Observation.referenceRange.age](https://hl7.org/fhir/R5/observation-definitions.html#Observation.referenceRange.age) i [typ Range](https://hl7.org/fhir/R5/datatypes-definitions.html#Range). Wiek i przedziały są fikcyjne, nie są normami badań pulmonologicznych.

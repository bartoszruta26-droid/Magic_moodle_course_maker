# 3.11 · Zlecenie pomiaru a źródło obliczonego wyniku

**Cel:** w fikcyjnej karcie rozpoznasz, który odsyłacz wskazuje przyczynę wykonania pomiaru, a który dane użyte do obliczenia liczby.

## Teoria

W zapisie FHIR R4 `Observation.basedOn` może wskazywać zlecenie lub plan, który wykonanie obserwacji realizuje w całości lub części. `Observation.derivedFrom` wskazuje źródło wyniku pochodnego, np. obserwacje użyte do obliczeń. Jedno pole odpowiada na pytanie „na podstawie jakiego zlecenia to wykonano?”, a drugie „z jakich danych uzyskano ten wynik?”. Dwa pomiary mogą realizować to samo zlecenie i nadal być osobnymi odczytami.

## Rozwiązany przykład

W symulacji zlecenie Z-1 dotyczy dwóch odczytów długości na fantomie i średniej kontrolnej. Odczyty P-1 i P-2 mają 18 i 22 cm. Średnia M wynosi 20 cm. W M odsyłacz do Z-1 należy do `basedOn`, a odsyłacze do P-1 i P-2 do `derivedFrom`. Zlecenie nie jest źródłową liczbą, a średnia nie jest trzecim niezależnym odczytem.

## Zadanie

Karta szkoleniowa mówi: „Z-4: dwa odczyty tej samej odległości na modelu i średnia. K-1 = 26 cm, K-2 = 30 cm. W tym samym formularzu jest też odczyt K-3 = 40 cm, wykonany w innym miejscu; formularz nie wymaga uwzględnienia go w średniej”. Oblicz średnią i wskaż odsyłacze, które należy zapisać. Czy sama obecność K-3 w formularzu dowodzi, że użyto go do obliczenia?

## Odpowiedź i uzasadnienie

Średnia K-1 i K-2 wynosi **28 cm**. Jej zapis może wskazać Z-4 jako `basedOn`, a K-1 i K-2 jako `derivedFrom`. K-3 nie dopisujemy do źródeł: znajdowanie się w tym samym formularzu nie oznacza użycia w obliczeniu. Gdyby nie było wiadomo, których odczytów użyto, trzeba byłoby to wyjaśnić zamiast zgadywać.

Źródło: [HL7 FHIR R4 – definicje Observation.basedOn i Observation.derivedFrom](https://hl7.org/fhir/R4/observation-definitions.html). To ćwiczenie dokumentacyjne na fikcyjnym modelu, nie instrukcja pomiarów klinicznych.

# 4.12. Lekcja: średnia z odczytem poniżej granicy

**Cel:** na fikcyjnych danych określisz, jakie wartości prostej średniej są zgodne z zapisem „mniej niż”, i odróżnisz to od przypadku zupełnego braku zapisu.

## Teoria

Zapis „<2” nie jest ani zerem, ani liczbą 2. W tym papierowym modelu odczyty są nieujemne, nie ma błędu pomiarowego, a „<2” opisuje liczbę od 0 włącznie do 2 bez wartości 2. Można wtedy obliczyć granice możliwej średniej, ale nie jej jedną dokładną wartość. Granice w tym modelu nie są przedziałem ufności, oceną jakości laboratorium ani propozycją zastępowania wyników wartościami granicznymi.

## Rozwiązany przykład

Trzy karty to **4, 6, <2**. Najniższa możliwa suma to **10** (gdy trzeci wpis odpowiada zeru). Każda suma jest mniejsza niż **12**. Średnia jest co najmniej **10/3**, ale mniejsza niż **4**. Odrzucenie trzeciej karty dałoby 5, czyli średnią dwóch odczytów, a nie możliwą średnią trzech.

## Ćwiczenie samodzielne

- Zestaw A: **3, 5, <4**.
- Zestaw B: **3, 5, brak zapisu**; nie podano ograniczenia górnego.
- Zestaw C: **3, 5, 0**, gdzie zero jest w ćwiczeniu dokładną liczbą.

1. Dla A wyznacz dolną i górną granicę średniej, podając, czy każda należy do zakresu.
2. Czy w B możesz uzasadnić tę samą granicę górną?
3. Oblicz średnią C. Czy taki sam najniższy możliwy wynik w A dowodzi, że A ma właśnie tę średnią?

## Odpowiedź i uzasadnienie

1. **Od 8/3 włącznie do 4 bez 4.** Dopuszczalny trzeci odczyt zaczyna się od zera, ale nie może być równy 4, więc suma jest co najmniej 8 i mniejsza niż 12.
2. **Nie.** Dla brakującego wpisu nie podano ograniczenia górnego. Można obliczyć średnią dwóch dostępnych odczytów (4), ale trzeba ją tak nazwać; nie jest potwierdzoną średnią trzech.
3. **8/3.** W C znamy wartość trzecią. W A zero jest jedną z możliwości, a nie odczytem.

Przykład uczy opisu niepełnego zapisu na papierze. Nie proponuje metody interpretacji wyników pacjentów ani podstawiania wartości w prawdziwych badaniach.

- [Program kursu: rozdział 4.12](../course.md#412-dokumentacja-i-interpretacja-wyników-badań-laboratoryjnych)
- [EPA: znaczenie wyników cenzurowanych i granic raportowania](https://www.epa.gov/n-steps-online/data-considerations) (źródło metodyczne spoza medycyny).

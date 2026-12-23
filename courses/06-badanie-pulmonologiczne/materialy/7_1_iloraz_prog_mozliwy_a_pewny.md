# 7.1. Iloraz może przekroczyć próg, ale czy przekracza go zawsze?

**Cel:** rozpoznać, kiedy przedział możliwych ilorazów dowodzi przekroczenia progu, kiedy tylko na nie pozwala, a kiedy je wyklucza.

## Teoria

„Może przekroczyć 4” oznacza, że w dozwolonym zbiorze istnieje choć jedna wartość większa niż 4. „Na pewno przekracza 4” oznacza, że wszystkie dozwolone wartości są większe niż 4. Gdy granica wynosi dokładnie 4, musimy wiedzieć, czy jest osiągalna oraz czy reguła używa `>`, czy `≥`. W papierowym modelu z dodatnim mianownikiem i ustalonym dodatnim licznikiem większy mianownik daje mniejszy iloraz.

## Rozwiązany przykład

Jeżeli fikcyjny iloraz może przyjąć dowolną wartość od 3 do 5, to 5 przekracza 4, ale 3 nie. Zatem iloraz może przekroczyć próg, ale dane nie dają pewności. Jeżeli możliwy zbiór to (4; 5], próg 4 jest przekroczony zawsze, bo dokładne 4 jest wykluczone.

## Ćwiczenie

Papierowa makieta daje iloraz 12/d. Rozpatrz trzy osobne informacje o dodatnim d:

- A: 2 ≤ d ≤ 3;
- B: 2 ≤ d < 3;
- C: 3 ≤ d ≤ 4.

Dla każdej wyznacz możliwy zbiór ilorazów i odpowiedz, czy wynik **może** być większy od 4 oraz czy **zawsze** jest większy od 4. Na koniec opisz, co zmienia reguła „wynosi co najmniej 4” dla A i C.

## Odpowiedź i uzasadnienie

- A: [4; 6]. Przekroczenie jest możliwe, np. przy d = 2, lecz nie gwarantowane, bo przy d = 3 wynik to 4.
- B: (4; 6]. Przekroczenie jest możliwe i gwarantowane. Dozwolony d może się dowolnie zbliżyć do 3 od dołu, ale nie może być równy 3.
- C: [3; 4]. Przekroczenie jest niemożliwe; przy d = 3 występuje równość.

Dla reguły `≥ 4` każdy wynik A spełnia warunek, natomiast w C spełnia go tylko wartość dokładnie 4. To próg z ćwiczenia rachunkowego, nie kryterium kliniczne.

Źródło: [OpenStax, zapis przedziałów i nierówności](https://openstax.org/books/algebra-and-trigonometry/pages/2-key-concepts).

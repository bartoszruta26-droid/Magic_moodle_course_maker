# Moduł 10. Częstotliwość rezonansu nie musi leżeć w środku pasma na osi liniowej

**Cel:** wyznaczyć częstotliwość rezonansową i szerokość pasma z dwóch częstotliwości połowy mocy w szeregowym modelu RLC.

## Teoria

W idealizowanym szeregowym obwodzie RLC z liniowymi elementami i stałą amplitudą napięcia moc wydzielana na rezystorze osiąga maksimum, gdy reaktancje cewki i kondensatora się znoszą. Dwie wartości częstości kołowej, przy których moc spada do połowy maksimum, oznaczmy ω₁ i ω₂ (ω₁ < ω₂). Szerokość pasma to **ω₂ − ω₁**. Rezonans to **ω₀ = √(ω₁·ω₂)**, czyli średnia geometryczna, nie arytmetyczna. W tym modelu warunek połowy mocy odpowiada równaniom ω₁L − 1/(ω₁C) = −R oraz ω₂L − 1/(ω₂C) = R. Rozwiązując te dwa równania kwadratowe, otrzymujemy dodatnie pierwiastki mają postać √(1/(LC) + (R/(2L))²) ± R/(2L), a ich iloczyn to 1/(LC).

## Rozwiązany przykład

Jeżeli ω₁ = 160 rad/s, a ω₂ = 250 rad/s, to pasmo ma szerokość **90 rad/s**. Rezonans wypada przy **√(160 × 250) = 200 rad/s**. Środek arytmetyczny to **205 rad/s**. Od rezonansu do brzegów jest odpowiednio 40 i 50 rad/s, choć oba brzegi odpowiadają tej samej mocy.

## Zadanie samodzielne

Dla drugiego fikcyjnego obwodu brzegi połowy mocy to 90 i 160 rad/s.

1. Oblicz rezonans i szerokość pasma.
2. Oblicz środek arytmetyczny. O ile różni się od rezonansu?
3. Czy z tych dwóch częstości można odczytać maksymalną moc w watach?

### Odpowiedź i uzasadnienie

1. **ω₀ = √14 400 = 120 rad/s**; szerokość **70 rad/s**. Jedna liczba opisuje położenie maksimum w modelu, druga szerokość.
2. **125 rad/s**, czyli o **5 rad/s** więcej od rezonansu. Od maksymalnej mocy do brzegów na tej osi są odległości 30 i 40 rad/s.
3. **Nie.** Częstości określają położenie i szerokość pasma, nie wysokość maksimum. Bez dalszych danych, takich jak napięcie skuteczne i rezystancja, nie znamy mocy w watach.

[Źródło: Alexander i Sadiku, *Fundamentals of Electric Circuits*, rozdział 14, materiały dydaktyczne METU](https://users.metu.edu.tr/ccandan/ee202/EE202_Spring201819/Chapter_14_Frequency_Response_Sadiku_and_Alexander.pdf#page=19). Ćwiczenie rachunkowe, bez budowania układu ani zastosowań medycznych.

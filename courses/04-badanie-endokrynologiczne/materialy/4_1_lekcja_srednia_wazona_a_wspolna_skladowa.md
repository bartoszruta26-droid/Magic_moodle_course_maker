# 4.1. Średnia ważona dwóch odczytów a wspólna niepewność

**Cel:** połączyć dwa fikcyjne odczyty tej samej wielkości i policzyć, której składowej niepewności takie połączenie nie zmniejsza.

## Teoria

Załóż dwa skorygowane odczyty tej samej wielkości, z niezależnymi składowymi niepewności standardowej `u₁` i `u₂`. W uproszczonym modelu przypisz im wagi proporcjonalne do odwrotności **wariancji**, czyli `1/uᵢ²`, i podziel je przez sumę, aby `w₁ + w₂ = 1`. Odczyt o mniejszej niezależnej niepewności ma większą wagę. Składowa niezależna w średniej wynosi `u_n = √[(w₁u₁)² + (w₂u₂)²]`.

Jeśli w obu odczytach występuje także ta sama addytywna składowa kalibracji o niepewności `u_w`, niezależna od indywidualnych odchyleń, wpływa ona na średnią z łącznym współczynnikiem `w₁ + w₂ = 1`. W tym modelu stosujemy do wag **składowe niezależne**, a wspólną dodajemy raz do bilansu wariancji: `u = √(u_n² + u_w²)`. Nie wrzucamy jej osobno do obu wag tak, jakby była niezależna.

## Rozwiązany przykład

Dwa fikcyjne odczyty to 10 i 15 jednostek, a niezależne niepewności wynoszą odpowiednio 1 i 2. Surowe wagi 1 i 1/4 dają po normalizacji 0,8 i 0,2. Średnia wynosi **11**, `u_n = √0,8 ≈ 0,89`. Przy wspólnej składowej `u_w = 2` końcowa niepewność wynosi **√4,8 ≈ 2,19**, nie 0,89.

## Zadanie

Drugie ćwiczenie ma odczyty 20 i 30 z niezależnymi składowymi 3 i 1. Obie wartości mają tę samą addytywną składową kalibracji o `u_w = 2`.

1. Wyznacz wagi i średnią ważoną.
2. Oblicz niezależną i końcową niepewność standardową.
3. Czy samo powtórzenie pomiarów przy niezmienionej wspólnej kalibracji może zmniejszyć tę wspólną składową do zera?

## Odpowiedź i uzasadnienie

1. Wagi wynoszą **0,1 i 0,9**, więc średnia to **29**.
2. `u_n = √[(0,1 × 3)² + (0,9 × 1)²] = √0,90 ≈ 0,95`. Końcowa `u = √(0,90 + 4) = √4,90 ≈ 2,21`.
3. **Nie w tym modelu.** Zwiększanie liczby niezależnych powtórzeń może zmniejszać składową niezależną, ale w każdym odczycie nadal występuje ten sam wkład kalibracyjny. Potrzeba osobnej informacji o tym wkładzie.

Podane wielkości są fikcyjne. Nie łącz wyników różnych wielkości lub metod z niewyjaśnioną rozbieżnością tylko dlatego, że można obliczyć średnią. Niepewność standardowa nie jest progiem klinicznym ani automatycznie przedziałem ufności.

Źródła: [NIST: Weighted Means Statistics in Interlaboratory Studies](https://www.nist.gov/publications/weighted-means-statistics-interlaboratory-studies) oraz [NIST TN 1297, łączenie składowych niepewności](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty).

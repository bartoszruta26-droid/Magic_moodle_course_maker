# Klucz: trzy sposoby liczenia błędów (8 pkt)

- Udziały dla A–D wynoszą **0, 1/2, 1/3, 0**. FDR = (1/2 + 1/3)/4 = **5/24 ≈ 20,83%**.
- Błąd występuje w B i C, więc FWER = **2/4 = 50%**.
- Zbiorczy udział wynosi **(1 + 2)/(2 + 6 + 4) = 3/12 = 25%**. Każde odrzucenie ma równą wagę w zbiorze, więc C z sześcioma odrzuceniami waży trzy razy tyle co B z dwoma. Natomiast przy FDR oba scenariusze mają wagę 1/4.
- Jeśli wszystkie hipotezy zerowe są prawdziwe, każde odrzucenie jest błędne: dla R > 0 mamy V = R i udział 1, a przy R = 0 umownie 0. Średnia tej zmiennej jest wtedy prawdopodobieństwem co najmniej jednego błędu, czyli FDR = FWER. Scenariusz bez odrzuceń wnosi zero do obu miar.

## Kryteria

- 2 pkt: udziały B i C (1 pkt) i oba zera z uwzględnieniem umowy dla A (1 pkt).
- 1 pkt: FDR 5/24.
- 1 pkt: FWER 1/2.
- 1 pkt: zbiorczy iloraz 1/4.
- 1 pkt: różnica między ważeniem scenariuszy i odrzuceń.
- 2 pkt: wyjaśnienie przypadku wszystkich prawdziwych hipotez zerowych, osobno dla R > 0 i R = 0.

[Źródło: Benjamini i Hochberg, 1995, §2](https://www.math.tau.ac.il/~ybenja/MyPapers/benjamini_hochberg1995.pdf#page=4).

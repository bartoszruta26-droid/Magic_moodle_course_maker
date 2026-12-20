# Moduł 10. Połowa napięcia nie oznacza połowy energii

**Cel:** obliczyć, jaka część energii pozostaje pomiędzy kolejnymi ekstremami napięcia kondensatora w modelu tłumionego obwodu RLC.

## Teoria

Rozpatrz papierowy model obwodu szeregowego RLC bez zewnętrznego zasilania w trakcie drgań. Rezystor rozprasza energię, a kondensator i cewka na przemian ją magazynują. W chwili lokalnego maksimum lub minimum napięcia kondensatora jego napięcie na moment przestaje rosnąć albo maleć, więc prąd w obwodzie wynosi zero. W tej chwili cewka nie magazynuje energii. Cała pozostała energia jest w kondensatorze: `E = C × U² / 2`.

Dla tej samej pojemności porównuj **kwadraty** napięć, niezależnie od znaku. Reguła dotyczy porównania ekstremów: w dowolnej innej chwili cewka może przechowywać część energii, więc samo napięcie kondensatora nie wystarcza do ustalenia całkowitej energii.

## Rozwiązany przykład

W modelu kondensator ma 2 µF. Dwa kolejne ekstrema wynoszą +8 mV oraz −4 mV. W pierwszej chwili energia wynosi 64 pJ, w drugiej 16 pJ. Napięcie co do wartości spadło do połowy, ale pozostała jedna czwarta energii: `(4/8)² = 1/4`. Różnica 48 pJ została rozproszona w rezystorze między tymi chwilami. Minus przy drugim napięciu nie oznacza ujemnej energii.

## Zadanie

W innym fikcyjnym przebiegu ten sam kondensator ma kolejne ekstrema +10 mV, −5 mV oraz +2,5 mV.

1. Oblicz energię pozostałą w każdej z trzech chwil oraz jej procent po dwóch przejściach względem pierwszej chwili.
2. Ile energii rozproszyło się w pierwszym, a ile w drugim odstępie?
3. Czy w chwili, gdy napięcie pomiędzy ekstremami przechodzi przez zero, cały obwód musi mieć zerową energię? Uzasadnij.

## Odpowiedź i uzasadnienie

1. Kolejno **100 pJ, 25 pJ i 6,25 pJ**. Po dwóch przejściach pozostało 6,25% energii początkowej względem pierwszego ekstremum.
2. Rozproszyło się odpowiednio **75 pJ i 18,75 pJ**. Udział rozproszony względem początku każdego odstępu jest taki sam (75%), ale początkowe energie tych odstępów są różne.
3. Nie. Zerowe napięcie kondensatora oznacza brak energii w jego polu, ale prąd może wtedy płynąć, a cewka może magazynować energię.

To ćwiczenie rachunkowe, bez podłączania układów lub odnoszenia obliczeń do aparatury medycznej.

Źródła: OpenStax, [Oscillations in an LC Circuit](https://openstax.org/books/university-physics-volume-2/pages/14-5-oscillations-in-an-lc-circuit) oraz [RLC Series Circuits](https://openstax.org/books/university-physics-volume-2/pages/14-6-rlc-series-circuits).

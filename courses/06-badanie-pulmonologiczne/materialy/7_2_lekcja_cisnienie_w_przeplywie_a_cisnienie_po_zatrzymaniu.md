# 7.2. Taki sam odczyt ciśnienia może zawierać różne składniki

**Cel:** rozdzielić część sprężystą i oporową odczytu w umownym modelu, porównując dwie chwile o tej samej objętości.

## Teoria

W prostym liniowym modelu płuca jako sprężystego zbiornika z kanałem przyrost ciśnienia względem poziomu odniesienia to **ΔP = E·ΔV + R·Q**. E opisuje sprężystość w tym modelu, ΔV to przyrost objętości, R to opór, a Q to przepływ. Jeżeli porównamy dwie chwile o tej samej objętości i tym samym poziomie odniesienia, to w chwili bez przepływu składnik **R·Q = 0**. Różnica odczytów wyodrębnia składnik oporowy tylko w tych założeniach. Nie wolno odejmować odczytów z różnych objętości tak, jakby część sprężysta była identyczna.

## Rozwiązany przykład

W dwóch fikcyjnych modelach odczyt podczas przepływu wynosi **12 jednostek ciśnienia**, a Q = **2 jednostki objętości na sekundę**. Po zatrzymaniu przepływu przy tej samej objętości odczyty to **8** w A i **4** w B. Części oporowe wynoszą 12 − 8 = **4** i 12 − 4 = **8**. W modelu A R = 4/2 = **2**, a w B R = 8/2 = **4** w umownych jednostkach. Identyczny pierwszy odczyt nie oznacza identycznego oporu.

## Zadanie samodzielne

W dwóch dalszych modelach odczyt w przepływie to 15 jednostek, a przepływ 0,5 jednostki objętości na sekundę. Odczyty przy przepływie równym zeru i niezmienionej objętości to 6 dla C oraz 9 dla D.

1. Oblicz części oporowe i modelowe R w C i D.
2. Który model ma większy składnik sprężysty przy rozpatrywanej objętości?
3. Czy można tak samo obliczyć R, jeśli odczyt bez przepływu wykonano przy mniejszej objętości i nie znamy E?

### Odpowiedź i uzasadnienie

1. **C: 9 jednostek ciśnienia, R = 18. D: 6 jednostek ciśnienia, R = 12.**
2. **D**, bo po zniknięciu składnika oporowego pozostaje 9 zamiast 6.
3. **Nie.** Różnica odczytów zawierałaby również zmianę E·ΔV; bez dalszych danych nie można oddzielić obu składników. To ćwiczenie rachunkowe, a nie instrukcja pomiaru u osoby ani ocena choroby.

[Źródło równania: model jednoprzestrzenny mechaniki oddechowej, § 3.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2644217/).

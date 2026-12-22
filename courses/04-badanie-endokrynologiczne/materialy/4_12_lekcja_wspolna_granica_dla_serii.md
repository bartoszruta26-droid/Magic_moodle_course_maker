# 4.12 · Czy wspólna granica obejmie wszystkie przyszłe odczyty?

**Cel:** odróżnij trafność górnej granicy dla jednego nowego odczytu od trafności tej samej granicy dla całej nowej serii.

## Teoria

Niech `M` będzie największym wynikiem z `n` wcześniejszych odczytów. W lekcji przyjmujemy, że wszystkie wcześniejsze i przyszłe odczyty są niezależne, z tej samej populacji o rozkładzie ciągłym. Wtedy każda z `n + m` pozycji ma tę samą szansę być największą. Aby **wszystkie** `m` przyszłych odczytów znalazły się poniżej `M`, największy odczyt w połączonej serii musi pochodzić z części wcześniejszej. Trafność reguły w powtórzeniach całej procedury to `n/(n+m)`. Nie jest to obliczenie prawdopodobieństwa po ustaleniu konkretnego wyniku `M`.

Przyszłe odczyty mogą być niezależne, a mimo to zdarzenia „odczyt nie przekracza granicy” korzystają z **tego samego losowego maksimum**. Nie mnożymy więc mechanicznie trafności dla jednego odczytu.

## Rozwiązany przykład

Mamy 9 fikcyjnych wcześniejszych odczytów. Dla jednego przyszłego odczytu trafność wynosi `9/10 = 90%`. Dla wszystkich trzech nowych odczytów naraz wynosi `9/12 = 75%`, nie `0,9³ = 72,9%`. Drugi rachunek zakładałby niezależne zdarzenia pokrycia, a w tej próbie granica jest wspólna.

## Samodzielna praktyka

W innej fikcyjnej karcie zapisano 16 wcześniejszych odczytów. Porównaj trafność reguły dla jednego nowego odczytu i dla czterech nowych odczytów naraz. Czy reguła dla czterech spełnia umowny wymóg 90%? Czy cztery identyczne kopie jednego przyszłego zapisu wolno potraktować jak cztery nowe niezależne odczyty?

## Odpowiedź i uzasadnienie

Dla jednego: `16/17 ≈ 94,12%`. Dla czterech: `16/20 = 80%`, więc wspólna granica nie osiąga przyjętych 90%. Cztery kopie jednego zapisu to jedna obserwacja, a nie cztery losowania. Wymóg odnosi się do trafności procedury, nie do oceny ustalonej granicy klinicznej ani do średniej czterech wyników.

Źródło metody: [US EPA, Statistical Training Course for Ground-Water Monitoring Data Analysis, nieparametryczna granica predykcji](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=10000RIL.TXT). Przeliczenia i dane są edukacyjne, niezwiązane z wynikami pacjentów.

# 4.1. Różnice logarytmów dają granice na skali ilorazu

**Cel:** Rozpoznasz, jak odczytać granice zgodności po powrocie ze skali logarytmicznej do ilorazu dwóch dodatnich pomiarów.

## Teoria

Jeśli typowa rozbieżność między metodami rośnie wraz z wielkością odczytu, można rozważyć porównanie względne zamiast oceny samych różnic w jednostkach. Dla każdej dodatniej pary liczmy d = ln(B) − ln(A) = ln(B/A). Na skali logarytmicznej prosty model granic zgodności daje średnią d ± 1,96 odchylenia standardowego różnic d. Podniesienie e do każdej z tych granic daje **mnożniki dla B/A**, a nie różnice B − A. Przed użyciem tej metody w badaniu trzeba sprawdzić, czy skala logarytmiczna odpowiednio stabilizuje rozrzut i czy założenia są rozsądne.

## Rozwiązany przykład

Trzy fikcyjne ilorazy B/A to 0,80, 1,00 i 1,25. Pierwszy i ostatni są wzajemnie odwrotne, więc ich logarytmy są przeciwne. Średnia różnic logarytmów wynosi 0, a odchylenie standardowe próby wynosi około 0,223. Po przeliczeniu granice to **e^(−1,96 × 0,223) ≈ 0,65** i **e^(1,96 × 0,223) ≈ 1,55**. Środek na skali ilorazu to e⁰ = 1, ale granice nie oznaczają symetrycznego „± tyle samo procent” w zwykłej skali.

## Zadanie samodzielne

Trzy ilorazy w innym fikcyjnym zestawie to 0,50, 1,00 i 2,00. Wykorzystaj ln(2) ≈ 0,693. Oblicz środek i przybliżone granice ilorazu. Porównaj rozrzut z przykładem. Czy można tak samo potraktować zestaw, w którym B wynosi 0 dla jednej pary?

### Odpowiedź i uzasadnienie

Logarytmy to około −0,693, 0 i +0,693. Średnia wynosi 0, odchylenie standardowe próby 0,693. Środek po przeliczeniu to **1**, a granice wynoszą około **0,26 i 3,89**. Rozrzut jest większy niż w przykładzie, mimo tego samego środka. Jeśli B = 0, logarytm nie istnieje; nie należy zastępować zera dowolną stałą tylko po to, by zastosować tę metodę.

Trzy pary służą wyłącznie do nauki obliczeń i nie dowodzą zamienności metod ani nie określają klinicznych progów.

Źródło: [Bland i Altman, Measuring agreement in method comparison studies](https://pubmed.ncbi.nlm.nih.gov/10501650/).

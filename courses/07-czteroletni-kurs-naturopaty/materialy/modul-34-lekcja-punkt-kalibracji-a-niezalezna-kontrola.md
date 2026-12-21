# Moduł 34. Punkt kalibracji to nie niezależna kontrola

**Cel:** rozpoznasz, kiedy zgodność wyniku jest skutkiem dopasowania, i sprawdzisz wskazanie na punkcie niewykorzystanym do tego dopasowania.

## Teoria

Kalibracja określa sposób przejścia od wskazania do oszacowanej wartości. Sprawdzenie na punktach, które posłużyły do ustawienia prostej, nie jest niezależnym testem tej prostej. Inny punkt o znanej wartości, niewykorzystany do dopasowania, pozwala porównać wynik z oczekiwaniem. Kontrola w jednym miejscu nie gwarantuje poprawności w całym zakresie. W ćwiczeniu wybieramy umowne wymaganie przed sprawdzeniem; nie jest to próg dla badań medycznych.

## Przykład rozwiązany

Papierowa makieta czytnika pokazuje 3 dla wartości 0 i 23 dla wartości 10. Ustalamy więc na papierze przeliczenie: odejmij 3, a następnie podziel przez 2. Oba punkty użyte do kalibracji wracają dokładnie do 0 i 10. Osobna karta kontrolna o wartości 5, której nie użyto do dopasowania, daje wskazanie 16. Po przeliczeniu uzyskujemy 6,5 zamiast 5. Różnica +1,5 przekracza umowny dopuszczalny błąd ±1. Zgodność obu punktów dopasowania nie uzasadnia zaakceptowania tego wyniku kontrolnego.

## Ćwiczenie samodzielne

Zachowaj to samo przeliczenie. Niezależna karta A o wartości 2 daje wskazanie 7, a karta B o wartości 8 daje wskazanie 22. Przelicz wskazania i porównaj je z wartościami kart. Którą kontrolę uznasz za zgodną przy kryterium ±1 i co odpowiesz osobie, która proponuje zaakceptować całą serię, bo jedna karta przeszła?

## Odpowiedź i uzasadnienie

A: (7 − 3) ÷ 2 = **2**, błąd **0**. B: (22 − 3) ÷ 2 = **9,5**, błąd **+1,5**. Według umownego kryterium A przechodzi, a B nie. Dodatni wynik A dotyczy tylko tego sprawdzenia i nie unieważnia rozbieżności dla B. Odnotuj oba wyniki i w tym ćwiczeniu nie zatwierdzaj serii. To symulacja bez próbek, aparatury i decyzji klinicznych.

Źródła pojęć: [NIST, What is a check standard?](https://itl.nist.gov/div898/handbook/mpc/section1/mpc12.htm) oraz [Eurachem, The Fitness for Purpose of Analytical Methods](https://www.eurachem.org/index.php/3-publications/guides/144-gdmv2014).

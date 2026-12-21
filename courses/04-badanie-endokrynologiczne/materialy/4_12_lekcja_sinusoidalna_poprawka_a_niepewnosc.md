# 4.12. Lekcja: ten sam zakres, ale odczyty częściej blisko krańców

**Cel:** rozpoznać, kiedy dla sinusoidalnej poprawki o nieznanej fazie uzasadniony jest model U-kształtny, i porównać jego niepewność z modelem jednostajnym.

## Teoria

Niepewność standardowa u to odchylenie standardowe przyjętego modelu. Jeżeli poprawka oscyluje sinusoidalnie wokół środka, a chwila obserwacji jest jednakowo prawdopodobna w całym cyklu, wartości poprawki nie są jednostajne. Sinusoida zmienia się wolniej w pobliżu szczytu i dołka, więc losowy odczyt częściej wypada bliżej jednego z krańców niż w pobliżu środka. Model rozkładu ma kształt litery U. Przy połowie szerokości zakresu a otrzymujemy **u = a/√2**, ponieważ średnia kwadratu sinusa w pełnym cyklu wynosi 1/2. Model jednostajny tych samych wartości poprawki daje **u = a/√3**. Jednakowo prawdopodobna faza nie oznacza jednakowo prawdopodobnych wartości poprawki.

## Przykład rozwiązany

Fikcyjna poprawka zawiera się między −4 a +4 jednostki. Środek to 0, a połowa szerokości a = 4. Jeżeli dokumentacja mówi o cyklu sinusoidalnym i niezależnym losowaniu chwili, u = 4/√2 ≈ **2,83** jednostki. Gdyby zamiast cyklu istniały przesłanki, że wartości są jednostajne, u = 4/√3 ≈ **2,31**. Oba modele mają ten sam środek i granice.

## Zadanie do samodzielnego wykonania

W karcie B fikcyjna poprawka ma granice od −1 do +7 jednostek. Potwierdzono powtarzalny cykl sinusoidalny i założono jednostajną fazę. Podaj środek, połowę szerokości i niepewność standardową. Czy ten sam model wynikałby z samych granic, gdyby dokumentacja nie zawierała informacji o cyklu ani o chwili obserwacji?

## Odpowiedź i uzasadnienie

Środek wynosi (−1 + 7)/2 = **+3**, połowa szerokości to (7 − (−1))/2 = **4**, a u ≈ **2,83** jednostki. Umiemy oddzielić najlepsze oszacowanie poprawki +3 od rozrzutu wokół niego. Nie wolno przyjąć rozkładu U-kształtnego z samych granic. Nawet przy znanej sinusoidzie, lecz odczytach zawsze w tej samej fazie, założenie o jednostajnej fazie nie byłoby uzasadnione.

Źródła: [JCGM 101:2008, §6.4.6 o rozkładzie U-kształtnym](https://www.bipm.org/documents/20126/2071204/JCGM_101_2008_E.pdf) i [NIST TN 1297, dodatek A o modelu jednostajnym](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty). Liczby są fikcyjne i nie są wynikiem oznaczenia laboratoryjnego.

# 4.12. Niepewność przyrządu to nie cały budżet pomiaru

## Cel
Po tej lekcji rozpoznasz składową od przyrządu i obliczysz łączną niepewność standardową w prostym, fikcyjnym modelu z dwiema niezależnymi składowymi.

## Teoria
Niepewność przyrządowa dotyczy składowej pochodzącej od przyrządu lub układu pomiarowego. Wynik może zależeć także od innych źródeł. W prostym modelu addytywnym, gdy dwie składowe standardowe są niezależne, wyrażone w jednostce wyniku i każda działa z mnożnikiem 1, niepewność łączna to pierwiastek z sumy ich kwadratów. To nie jest ogólna instrukcja dodawania dowolnych wartości „±”: gdy składowe są zależne, rozszerzone lub już zawierają tę samą przyczynę, ten prosty rachunek nie jest uzasadniony.

## Przykład rozwiązany
W fikcyjnym arkuszu składowa przyrządowa wynosi 3 jednostki, a druga niezależna składowa wynosi 4. Cały uproszczony budżet zawiera tylko te dwie. Łączna niepewność standardowa wynosi √(3² + 4²) = 5 jednostek. Sam zapis 3 jednostek opisuje przyrząd, nie wynik końcowy.

## Zadanie
W innym fikcyjnym arkuszu składowe standardowe wynoszą 5 i 12 jednostek; model i warunki są takie jak w przykładzie. Policz wartość łączną. Następnie zapisz, czy powtórzysz rachunek, gdy w opisie arkusza nie wiadomo, czy obie składowe obejmują ten sam wpływ wzorcowania.

## Odpowiedź i uzasadnienie
Przy podanych założeniach √(5² + 12²) = 13 jednostek. Jeśli opis składowych jest niepełny, nie potwierdzamy wyniku 13 jako niepewności łącznej: najpierw ustalamy, czy nie policzono tej samej przyczyny dwa razy i czy założenie o niezależności jest zasadne. Ćwiczenie nie dotyczy rzeczywistego wyniku klinicznego.

Źródła: [JCGM VIM 4.24: niepewność przyrządowa](https://jcgm.bipm.org/vim/en/4.24.html) i [JCGM GUM, §5.1: nieskorelowane wielkości wejściowe](https://www.bipm.org/documents/20126/20763265/JCGM_100_2008_E.pdf/cb0ef43f-baa5-11cf-3f85-4dcd86f77bd6#page=30).

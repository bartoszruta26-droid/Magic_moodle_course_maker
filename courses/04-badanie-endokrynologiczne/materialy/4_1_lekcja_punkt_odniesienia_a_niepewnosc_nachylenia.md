# 4.1. Ta sama niepewność nachylenia: inny wpływ blisko i daleko od punktu odniesienia

**Cel:** obliczyć wkład niepewności nachylenia do przewidywanego sygnału i nie mylić go z całkowitą niepewnością oznaczenia.

## Teoria

W prostym modelu kalibracji zapisujemy **y = y₀ + b(x − x₀)**. Punkt (x₀, y₀) jest wspólnym punktem odniesienia. Linie o różnych nachyleniach przecinają się w tym punkcie, a dalej od niego oddalają się od siebie. Jeśli w modelu ćwiczeniowym x, x₀ i y₀ są znane dokładnie, a jedynym niepewnym składnikiem jest nachylenie b, jego wkład do standardowej niepewności sygnału wynosi **u(y) = |x − x₀| × u(b)**. Wartość bezwzględna jest potrzebna, bo niepewność nie ma kierunku.

## Przykład rozwiązany

Fikcyjna krzywa ma x₀ = 10 jednostek stężenia, y₀ = 30 jednostek sygnału, b = 2 i u(b) = 0,2 jednostki sygnału na jednostkę stężenia. Dla x = 12 przewidywany sygnał to **34**, a wkład nachylenia do niepewności **0,4**. Dla x = 18 sygnał to **46**, a wkład niepewności **1,6**. Odległość od punktu odniesienia jest cztery razy większa i ten składnik niepewności rośnie czterokrotnie. Zakładamy, że oba punkty mieszczą się w sprawdzonym zakresie kalibracji.

## Zadanie samodzielne

Laboratorium ćwiczeniowe używa innego modelu: x₀ = 20, y₀ = 50, b = 3 i u(b) = 0,25. Wszystkie podane punkty mieszczą się w zakresie modelu.

1. Oblicz przewidywany sygnał i wkład niepewności nachylenia dla x = 16 i x = 24.
2. Jaki jest wkład nachylenia dla x = 20? Czy taki wynik oznacza, że rzeczywisty pomiar przy x = 20 nie może mieć żadnej niepewności?

### Odpowiedź i uzasadnienie

1. Dla x = 16 sygnał to **38**, dla x = 24 to **62**. W obu przypadkach wkład niepewności nachylenia wynosi **1 jednostkę sygnału**, bo odległość od 20 jest taka sama.
2. W x = 20 przewidywany sygnał to **50**, a wkład nachylenia **0**. W rzeczywistym pomiarze pozostają inne możliwe źródła, m.in. niepewność y₀, materiałów odniesienia i rozrzut kolejnych odczytów. Współczynniki po dopasowaniu mogą też być skorelowane. Wynik ćwiczenia dotyczy jednego składnika i nie służy wyznaczaniu stężenia z sygnału ani interpretacji wyniku klinicznego.

**Źródła:** [JCGM 100:2008 (GUM), pkt 5.1, współczynniki wrażliwości](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf/cb0ef43f-baa5-11cf-3f85-4dcd86f77bd6); [NIST, niepewność kalibracji liniowej](https://itl.nist.gov/div898/handbook/mpc/section3/mpc3672.htm).

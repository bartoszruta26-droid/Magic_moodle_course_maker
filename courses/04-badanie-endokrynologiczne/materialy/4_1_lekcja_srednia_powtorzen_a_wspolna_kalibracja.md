# 4.1. Co uśrednianie poprawia, a czego nie zmienia?

**Cel:** policzyć, jak liczba powtórzeń wpływa na niepewność średniej, gdy pomiary korzystają z tej samej kalibracji.

## Teoria

Wyobraź sobie serię odczytów tej samej fikcyjnej próbki kontrolnej. Poszczególne odczyty mają niezależny rozrzut, ale wszystkim może towarzyszyć to samo przesunięcie wynikające z niepewnej poprawki kalibracyjnej. Więcej odczytów pomaga uśrednić pierwszy efekt, nie drugi: wspólne przesunięcie zostaje w średniej z wagą jeden.

Jeżeli odchylenie standardowe niezależnej części jednego odczytu wynosi s, a wspólna poprawka ma standardową niepewność u₀, to w tym modelu standardowa niepewność średniej z n odczytów wynosi **√(s²/n + u₀²)**. Pod pierwiastkiem dodajemy wariancje, ponieważ zakładamy niezależność wspólnej poprawki od losowego rozrzutu odczytów. Wspólna poprawka nie staje się jednak niezależna w kolejnych odczytach.

## Przykład rozwiązany

W fikcyjnym modelu s = 6 jednostek, a u₀ = 4 jednostki. Przy 4 odczytach składnik niezależny średniej wynosi 6/√4 = 3, więc całość wynosi √(9 + 16) = **5 jednostek**. Przy 16 odczytach składnik niezależny maleje do 1,5, ale całość wynosi √(2,25 + 16) ≈ **4,27 jednostki**. Cztery razy więcej odczytów zmniejszyło niezależny składnik o połowę, nie całą niepewność.

## Zadanie samodzielne

W drugim modelu s = 8 jednostek, a u₀ = 3 jednostki. Wszystkie odczyty korzystają z jednej kalibracji. Oblicz całkowitą standardową niepewność średniej dla 4 i 16 powtórzeń. Czy przy jeszcze większej liczbie powtórzeń można zejść poniżej 3 jednostek bez zmiany modelu?

### Odpowiedź i uzasadnienie

- **4 powtórzenia:** √(16 + 9) = **5 jednostek**.
- **16 powtórzeń:** √(4 + 9) ≈ **3,61 jednostki**.
- **Nie.** Tylko s²/n dąży do zera. Żeby zejść poniżej tej granicy, trzeba byłoby zmniejszyć wspólną składową, a nie tylko dołożyć odczytów do tej samej serii.

W realnym laboratorium trzeba sprawdzić, które składowe rzeczywiście są wspólne, czy odczyty są niezależne i czy model obejmuje pozostałe istotne źródła niepewności. Liczby z ćwiczenia nie są progami klinicznymi ani przedziałami odniesienia.

**Źródła:** [JCGM 100:2008 (GUM), pkt 4.2 i 5.2 oraz załącznik F.1.1](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf/cb0ef43f-baa5-11cf-3f85-4dcd86f77bd6); [NIST TN 1297, łączenie standardowych niepewności](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty).

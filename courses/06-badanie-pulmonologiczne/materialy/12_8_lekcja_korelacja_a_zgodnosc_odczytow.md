# Lekcja 12.8: korelacja a zgodność dwóch odczytów

**Cel:** rozpoznać, kiedy dwa przyrządy podobnie porządkują wyniki, ale nie dają na tyle zbliżonych odczytów, by uznać je za zamienne.

## Teoria

Korelacja odpowiada na pytanie, czy wartości zmieniają się razem. Zgodność odpowiada na pytanie, jak podobne są dwa odczyty tego samego obiektu. Jeśli przyrząd B zawsze dodaje 5 jednostek do wskazania A, wzrost A oznacza wzrost B, ale ich odczyty zawsze różnią się o 5. Dlatego przy porównaniu metod liczymy różnice w parach, a nie tylko korelację. W ocenie praktycznej przed porównaniem trzeba określić, jaka różnica jest dopuszczalna do konkretnego zastosowania.

## Przykład rozwiązany

Fikcyjny test techniczny porównuje umowne wartości na dwóch przyrządach. Dla wzorców P, Q i R A odczytał 10, 20, 30, a B 15, 25, 35. Kolejność jest taka sama, lecz wszystkie różnice B − A wynoszą +5. Jeżeli przyjęta przed testem granica techniczna to maksymalnie 2 jednostki w dowolną stronę, żadna para jej nie spełnia. Korelacja w tym przykładzie jest idealna, ale odczyty nie spełniają warunku zamienności.

## Zrób samodzielnie

W drugim przykładzie granica techniczna nadal wynosi 2 umowne jednostki w dowolną stronę. Dane nie są pomiarami ludzi.

| Wzorzec | Przyrząd A | Przyrząd B |
| --- | ---: | ---: |
| K | 8 | 9 |
| L | 16 | 19 |
| M | 24 | 23 |

1. Oblicz różnice B − A i wskaż, które pary mieszczą się w granicy.
2. Czy oba przyrządy porządkują wzorce tak samo? Czy to wystarcza do zaliczenia testu, jeśli kryterium wymaga zgodności wszystkich par?
3. Oblicz średnią różnicę. Czy sama średnia poniżej granicy usuwa problem znaleziony w jednej parze?

## Odpowiedź i uzasadnienie

K: +1, L: +3, M: −1. W granicy mieszczą się K i M, ale nie L. Oba przyrządy porządkują wzorce K, L, M w tej samej kolejności, a jednak zestaw nie spełnił umownego kryterium wszystkich par. Średnia różnica wynosi (1 + 3 − 1)/3 = 1 jednostkę: nie unieważnia przekroczenia o jeden w parze L. Trzy wzorce uczą zasady, lecz nie wystarczają do formalnej walidacji metody ani wyznaczenia klinicznie dopuszczalnej różnicy.

**Źródło:** [Bland i Altman, Lancet 1986, porównanie metod pomiarowych](https://pubmed.ncbi.nlm.nih.gov/2868172/). Granica z zadania jest fikcyjna i nie jest progiem medycznym.

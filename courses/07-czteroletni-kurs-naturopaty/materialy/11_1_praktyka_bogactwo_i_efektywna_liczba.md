# 11.1 · Bogactwo kategorii, równomierność i efektywna różnorodność

## 🎯 Samodzielna praktyka formująca

W module mikrobiologii i parazytologii uczymy się krytycznie czytać opisy złożonych zbiorów. Poniższe ćwiczenie wyjaśnia matematyczne pojęcie różnorodności zbioru kategorii. Zamiast rzeczywistych społeczności drobnoustrojów stosuje wyłącznie fikcyjne kartonowe figury z wystawy. Nie zawiera danych o osobach, materiału biologicznego, instrukcji pobierania lub analizy próbek, progów klinicznych ani zaleceń leczenia. Wszystkie liczby odnoszą się do papierowych kart. Nie można z nich wyprowadzić wniosku o czyimkolwiek zdrowiu, jakości mikrobiomu czy potrzebie interwencji.

Po przejściu sześciu stacji potrafisz odróżnić całkowitą liczebność od bogactwa kategorii, opisać rozkład udziałów bez zgubienia tożsamości kategorii, obliczyć koncentrację i odpowiadającą jej efektywną liczbę kategorii, rozpoznać zmianę wyniku po zmianie definicji kategorii oraz odróżnić różnorodność lokalną od różnorodności zbioru połączonego. Potrafisz też uczciwie czytać brak przyporządkowania zamiast dopowiadać nieznaną etykietę. W każdym ćwiczeniu zapiszesz regułę, wynik i ograniczenie. Wystarczy kartka, ołówek i ewentualnie kalkulator.

## 📘 Cztery różne pytania o jeden zbiór

Na fikcyjnej wystawie każda karta przedstawia pojedynczą figurę. Kategorie A, B, C i D są rozłączne i zadeklarowane przez autora katalogu. Zbiór ma liczebność N, każda kategoria liczebność n, a jej udział p to n/N. Bogactwo S oznacza liczbę aktualnie reprezentowanych kategorii. Gdy wszystkie kategorie mają po tyle samo kart, rozkład jest równomierny. Gdy jedna kategoria skupia znaczną część kart, rozkład jest skoncentrowany. Cztery pojęcia: liczebność, bogactwo, równomierność, koncentracja nie opisują tego samego.

Wyobraź sobie dwanaście kart, po cztery w A, B i C. N wynosi dwanaście, S trzy. Inny katalog może mieć dziesięć kart A, jedną B i jedną C. N oraz S nie zmieniają się, ale jeżeli ktoś sięgnąłby myślowo po losową kartę, kategoria A pojawiałaby się znacznie częściej. Nie wykonujemy żadnego rzeczywistego losowania. Liczymy udział kategorii jako model całej znanej kolekcji.

Koncentrację Simpsonowską w tej wersji oznaczamy K i liczymy K = suma kwadratów udziałów. W modelu dwóch niezależnych wyborów z tego samego utrwalonego rozkładu odpowiada prawdopodobieństwu, że wybrane etykiety są identyczne. Nie chodzi o dwa różne obiekty wybrane bez zwracania. W takim przypadku wzór byłby inny. Liczba K jest bezwymiarowa. Wartość odwrotna D2 = 1/K to efektywna liczba kategorii rzędu drugiego, czyli liczba jednakowo licznych kategorii równoważnych pod względem tej miary. Wartość D2 może nie być całkowita. Nie oznacza odkrycia ułamka nowego gatunku ani brakującej karty.

W literaturze nazwa indeks Simpsona bywa stosowana zarówno do koncentracji K, jak i do jej dopełnienia 1−K albo odwrotności 1/K. Nie porównuj samych liczb, jeżeli podpis nie określa wzoru. Wysoka wartość koncentracji i wysoka wartość różnorodności nie są synonimami. Jost przedstawia interpretację efektywnych liczb kategorii jako sposób ułatwiający porównywanie miar [1]. W tym warsztacie korzystamy z jednego prostego rzędu, nie twierdzimy, że zastępuje on pełny profil ekologiczny.

### Właściwe pytanie przed obliczeniem

Jeżeli kataloger chce wiedzieć, czy w zbiorze jest rzadka kategoria D, potrzebuje listy kategorii i ich obecności. Jeżeli chce opisać dominację A, potrzebuje udziału A i rozkładu, nie tylko S. Jeżeli jego pytanie brzmi, jak rozkłada się reprezentacja, może użyć K i D2, lecz musi zachować definicję zbioru. Żadna pojedyncza miara nie podaje nazw kategorii ani ich wartości. Dwa zbiory o identycznych udziałach mogą mieć całkowicie różne kategorie. Sam wynik liczbowy nie mówi, czy zbiór jest pożądany, bezpieczny, stabilny lub korzystny.

Najpierw deklarujemy jednostkę, listę kategorii i poziom szczegółowości, dopiero potem miarę. Przepisanie karty do nowej kategorii, podział kategorii na dwie oraz dodanie kart to różne operacje. Zmiana wyniku indeksu nie rozstrzyga, która zaszła. W tym celu trzeba porównać pełne tabele i zasady przyporządkowania.

## 🧩 Rozwiązany przykład

| Katalog | A | B | C | Razem N | Bogactwo S |
|---|---:|---:|---:|---:|---:|
| R | 4 | 4 | 4 | 12 | 3 |
| Z | 10 | 1 | 1 | 12 | 3 |
| M | 8 | 8 | 8 | 24 | 3 |

R: udziały wynoszą 4/12 = 1/3 dla wszystkich trzech kategorii. K = 1/9 + 1/9 + 1/9 = 1/3. D2 = 3. Z: udziały wynoszą 10/12, 1/12, 1/12. K = (100+1+1)/144 = 102/144 = 17/24, czyli około 0,7083. D2 = 24/17, około 1,41. Katalog Z zawiera wciąż trzy kategorie, ale przy dominacji A jego efektywna liczba kategorii rzędu drugiego odpowiada mniejszej wartości.

M: po podwojeniu wszystkich liczebności udziały pozostają takie same jak w R. K i D2 są identyczne, choć N jest dwa razy większe. Wniosek: indeks D2 reaguje na skład względny, nie na jednolitą zmianę wielkości kolekcji. Jeżeli raport podaje jedynie wynik D2 = 3, nie odróżnimy R od M bez liczebności. Jeżeli podaje wyłącznie N i S, nie odróżnimy R od Z pod względem koncentracji.

Odpowiedzialne podsumowanie przykładu: „W katalogu R i Z odnotowano tę samą liczebność oraz bogactwo, ale R ma znacznie bardziej wyrównane udziały. M ma większą liczebność niż R przy takim samym rozkładzie udziałów. Wyniki opisują wyłącznie kolekcje kart”. Nie twierdzimy, że któryś z katalogów jest lepszy w każdym znaczeniu.

## 🖼️ Mapa pojęć

[Statyczna infografika SVG](11_1_praktyka_bogactwo_i_efektywna_liczba.svg) · [Interaktywna mapa H5P](../h5p/11_1_praktyka_bogactwo_i_efektywna_liczba.h5p) · [Klucz do ćwiczeń](11_1_praktyka_bogactwo_i_efektywna_liczba_klucz.md) · [Samosprawdzenie](11_1_praktyka_bogactwo_i_efektywna_liczba_samosprawdzenie.gift).

```mermaid
flowchart TD
A["Zadeklaruj model kategorii"] --> B["N: liczba kart"]
B --> C["S: obecne kategorie"]
C --> D["p: udziały kategorii"]
D --> E["K: suma kwadratów udziałów"]
E --> F["D2: odwrotność K"]
F --> G["Zachowaj pełną tabelę i ograniczenia"]
```

Alternatywa tekstowa: najpierw ustal, co reprezentuje karta i etykieta, potem policz N i S, następnie p, K i D2. Wynik opisz razem z pełną tabelą. W H5P odsłoń cztery pola N, S, K i D2, przejrzyj cztery nieruchome etapy lub jednorazową animację czterosekundową, odpowiedz na dwa pytania. Nie potrzeba dźwięku, automatycznego odtwarzania ani rozróżniania barwy. Tekst i SVG zastępują animację. Pakiet sprawdzono statycznie, bez importu do Moodle.

## 🧪 Sześć stacji papierowych

### 1 · Identyczne bogactwo, różny rozkład

Na dwóch planszach znajdują się karty: P zawiera A4 B4 C4 D4; Q zawiera A13 B1 C1 D1. Wszystkie karty obu plansz opisano na podstawie takiego samego regulaminu, który przewiduje cztery rozłączne kategorie. Nie ma innych kart. Kataloger napisał: „Obie plansze są identycznie różnorodne, ponieważ mamy cztery kategorie”. Inny dopisał, że Q zawiera więcej kart A, ale nie zna pojęcia udziału.

a) Oblicz N i S obu plansz. b) Rozpisz kwadraty udziałów przy wspólnym mianowniku 256, policz K i D2. c) Napisz, pod jakim względem plansze są równoważne, a pod jakim nie. d) Popraw wypowiedź katalogera bez zastępowania bogactwa odwrotnością koncentracji. Napisz, dlaczego żaden z tych wyników nie opisuje funkcji ani jakości figur.

### 2 · Dwie konwencje indeksu

Karta katalogowa X zawiera A6 B2. Raport L nazywa swój indeks „Simpson”, podaje 0,625 i wzór sumy kwadratów. Raport M używa nazwy „różnorodność Simpsona” i podaje 0,375 jako dopełnienie K. Raport N podaje 1,6 i mówi, że stosuje odwrotność K. Wszystkie dotyczą tej samej fikcyjnej kolekcji i mają tę samą wersję klasyfikacji.

a) Wykonaj rachunek na liczebnościach i sprawdź każdą wartość. b) Wyjaśnij dlaczego rosnąca wartość K oznacza większą koncentrację, podczas gdy D2 maleje. c) Ktoś porównuje M z innym raportem podającym 0,5 bez wzoru i ogłasza, że X jest mniej różnorodny. Wskaż, czego brakuje do uzasadnienia porównania. d) Przygotuj nagłówek tabeli, który pozwala odróżnić konwencje bez znajomości artykułu.

### 3 · Podział kategorii nie jest dodaniem karty

Katalog V1 ma A8 B4 C4. W V2 autor rozdzielił A na A1 i A2, po cztery karty. Nie zmieniono żadnej figury, położenia ani liczebności zbioru. W pozostałych kategoriach zapis pozostaje bez zmian. W V3 autor scala B i C w kategorię BC, pozostawiając A1 i A2. Jedna osoba opisuje przejście V1 do V2 jako wzrost liczby przedmiotów.

a) Dla wszystkich wersji zapisz N, S i D2. b) Wyjaśnij osobno, co rzeczywiście zmieniło się między V1 a V2 oraz V2 a V3. c) Czy D2 w V1 i V3 rozróżnia nazwy dominujących kategorii? Wskaż różnicę w składzie mimo równości wyniku. d) Zaproponuj porównanie V1 i V2 na wspólnej klasyfikacji, zachowując znane przyporządkowanie. Nie wymyślaj podtypu A dla kart, jeśli nie masz jego opisu.

### 4 · Lokalne i łączne bogactwo

W gablocie G1 jest A4 B4, w gablocie G2 C4 D4, a w G3 A4 B4. Porównujemy dwa zbiory ekspozycji: W to G1 razem z G2, Z to G1 razem z G3. Wszystkie gabloty zawierają odrębne fizyczne karty; nie ma kopii wpisów. Każda gablota ma tę samą wielkość.

a) Oblicz S i D2 każdej gabloty oddzielnie. b) Zapisz tabelę połączonych liczebności W i Z oraz oblicz ich S i D2. c) Wyjaśnij, dlaczego średnia lokalnego bogactwa nie wystarcza do wyznaczenia całkowitego bogactwa. d) Napisz, czego nie dowiemy się o tożsamości figur wyłącznie z D2. Nie interpretuj różnicy jako dowodu pochodzenia lub kontaktu między gablotami.

### 5 · Karty bez etykiety

W zbiorze T jest dwanaście kart. Osiem ma przypisaną A, dwie B, dwie nieczytelną etykietę. Regulamin dopuszcza kategorie A, B oraz C, a każda karta może należeć dokładnie do jednej z nich. Nie wiadomo, do jakich kategorii należą dwie ostatnie karty. Model obejmuje wszystkie dwanaście kart.

a) Policz S dla potwierdzonych etykiet i podaj zakres możliwego S dla pełnej kolekcji. b) Rozważ trzy hipotetyczne uzupełnienia: obie nieczytelne karty do A, obie do B, obie do C. Dla każdej zapisz N, rozkład i D2. c) Czy te trzy założenia obejmują wszystkie możliwe uzupełnienia? Podaj przykład mieszany. d) Uzasadnij, dlaczego nie wolno wybrać najwyższego albo najniższego wyniku jako ustalonego faktu. Zapisz różnicę między wynikiem podzbioru odczytanego a wynikiem całego zbioru.

### 6 · Tożsamość a rozkład

Katalog U zawiera A5 B3, katalog V zawiera C5 D3, katalog W zawiera A3 B5. Wszystkie są ośmioelementowe. Porównujemy podpisy zgłoszone przez autora przy tej samej, stałej definicji kategorii. Nikt nie zmieniał nazw. Opis analityczny mówi, że wszystkie trzy kolekcje są identyczne, ponieważ mają ten sam D2.

a) Sprawdź D2 dla trzech zestawów. b) Porównaj tożsamości kategorii i dominację. c) Uzasadnij, dlaczego zamiana udziałów między A i B nie zmienia D2, a mimo to zmienia skład opisany nazwami. d) Przygotuj krótkie podsumowanie, w którym odróżnisz równość koncentracji od równości kategorii i ich udziałów. Jeżeli chciałbyś porównać wspólną obecność, wskaż, jakiej dodatkowej tabeli potrzebujesz.

## 📚 Źródła

1. [Lou Jost, Entropy and diversity, Oikos 113 (2006)](https://doi.org/10.1111/j.2006.0030-1299.14714.x), EN, publikacja pierwotna i abstrakt; pojęcie równoważnej liczby kategorii.
2. [Hokkaido University, Diversity](https://hosho.ees.hokudai.ac.jp/tsuyu/top/dct/div.html), Japonia, EN, akademicki opis miar, publiczna strona.
3. [Anne Chao, Part 2: Species diversity Hill numbers](https://www.youtube.com/watch?v=7GwepERbL-M), 2019 chaolab, Tajwan, 28.09.2021, metadane angielskie i chińskie, język mowy niepotwierdzony.
4. [Khan Academy, Simpson's index of diversity](https://www.youtube.com/watch?v=bfxhh7l-LQw), USA, EN, 22.10.2020, pojęcie wpływu bogactwa i udziałów.
5. [Shomu's Biology, Shannon index and Simpson index explained](https://www.youtube.com/watch?v=MAmmmGn6tx8), Indie, 24.11.2024, EN według opisu, dodatkowe objaśnienie; kanał oferuje też płatne nauczanie, nie traktujemy go jako głównego dowodu.

Sprawdzono publiczne metadane, bez odtwarzania nagrań. Licencji ponownego użycia nie potwierdzono; podano tylko linki. Nie potwierdzono równie trafnych źródeł PL/CZ/SK/RU/JA z nagraniami. Nie skopiowano żadnych grafik ani nagrań; ilustracje i liczby są własne. Materiał dotyczy pojęć i rachunków, nie interpretacji klinicznej.

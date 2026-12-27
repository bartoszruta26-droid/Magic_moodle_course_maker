# 3.2 • Praktyka formująca: współczynnik skali, wykładnik i proporcja

## Cel i granica ćwiczenia 📐

Uzupełnienie [tematu 3.2](../3_2_ogolna_ocena_wygladu_pacjenta.md) poświęcone jest jednej umiejętności pojęciowej: rozumieniu, jak zmienia się iloraz dwóch liczb, jeżeli ich relację opisuje funkcja potęgowa. Używamy wyłącznie wymyślonych katalogów liczbowych papierowych makiet, nie danych odnoszących się do ludzi, narządów, ciała, wymiarów anatomicznych, BMI, zdrowia, rzeczywistych pomiarów, rozpoznania lub leczenia. Wszystkie liczby są bez jednostek fizycznych. Nie wykonujemy żadnych rzeczywistych badań ani nie dobieramy wskaźników medycznych. Ćwiczenie nie jest oceniane i nie prowadzi do klasyfikacji kursantów. Wynik jest opisem formalnego modelu, a nie poradą lub normą.

Po wykonaniu stacji odróżnisz współczynnik skali od wykładnika potęgi, rozpoznasz kiedy iloraz Y/X jest stały, a kiedy zależy od X. Porównasz dwie wartości tego samego modelu po przemnożeniu X przez wspólny czynnik, odróżnisz tę operację od zmiany sposobu kodowania X, a także zobaczysz, dlaczego dopasowanie jednej pary nie wyznacza obu parametrów. Nauczysz się sprawdzać model na trzeciej parze danych, nie wymuszać stałego wykładnika i podawać zakres wnioskowania także przy brakującej informacji o serii. To konkretny cel matematyczny, nie analiza geometrii rzeczywistej.

## 1. Katalog znaków X i Y

Fikcyjna pracownia zapisuje na kartach makiet dwa dodatnie bezwymiarowe indeksy X i Y. Przepis katalogowy może mieć postać:

Y = a · X^b,

gdzie a jest dodatnim współczynnikiem skali, a b wykładnikiem. W tym ćwiczeniu posługujemy się przede wszystkim b równym 1, 2, 1/2 lub 0. Nie interpretujemy ich jako parametrów biologicznych. Nazwiemy przepis, który zachowuje Y/X przy zmianie X, proporcjonalnym. Termin „izometria” w formalnym przykładzie porównania dwóch indeksów odpowiada przypadkowi wykładnika jeden; w literaturze dotyczącej wielkości różnych wymiarów oczekiwany wykładnik izometryczny może mieć inną wartość. Nie wolno przenosić tej uproszczonej konwencji na wielkości fizyczne.

Kiedy X ma wartość 1, Y ma wartość a. Liczba a określa poziom modelu w tym punkcie odniesienia. Gdy X zostanie przemnożone przez dodatni czynnik r, przewidywane Y zostaje przemnożone przez r^b:

Y(rX) / Y(X) = r^b.

W tym ilorazie a się skraca. Właśnie dlatego porównanie, jak zmienia się Y wewnątrz jednego przepisu przy tej samej zmianie X, pozwala rozpoznać wykładnik, choć porównanie samych poziomów Y nie wystarcza. Przykład: dla b=2 podwojenie X daje czterokrotne Y, bez względu na a; dla b=1 podwojenie X daje dwukrotne Y; b=0 pozostawia Y stałe. Przepis b=1/2 daje podwojenie Y, jeżeli X rośnie czterokrotnie. Nie są to procenty odnoszące się do rzeczywistych pomiarów, tylko operacje na zdefiniowanych liczbach.

Iloraz Y/X ma postać a·X^(b−1). Jeśli b=1, iloraz zawsze wynosi a. Dla b większego od 1 iloraz rośnie razem z X; dla b mniejszego od 1 maleje. Jeśli dwukrotnie zwiększymy X przy b=2, Y rośnie czterokrotnie, lecz Y/X tylko dwukrotnie. To różne zdania. Dla b=1/2 Y rośnie wraz z X, mimo że Y/X maleje. Nie należy utożsamiać zmiany ilorazu ze zmianą samego licznika. Gdy X oraz Y przedstawiają inne rodzaje indeksów niż zadane w modelu, przed porównaniem niezbędna jest nowa definicja odniesienia. Nie wprowadzamy nowych jednostek medycznych.

### 2. Skala logarytmiczna, wspólne odniesienie

Dla dodatnich X,Y,a można przekształcić model do postaci log(Y)=log(a)+b log(X), korzystając z tego samego rodzaju logarytmu po obu stronach. Wykładnik b staje się nachyleniem prostej w układzie log–log. Nie jest różnicą zwykłych wartości Y. W zadaniach nie potrzeba kalkulatora logarytmów: gdy X wzrasta dwa albo cztery razy, dobieramy całkowite lub proste ułamkowe wykładniki. Na przykład dwie pary z relacją X2/X1=2 i Y2/Y1=4 dają b=2, jeżeli przyjmiemy jeden wspólny model. Wystarczy odnaleźć potęgę czynnika dwa dającą cztery. 

Jedna para (X0,Y0) nie wyznacza obu parametrów. Dla dowolnego wybranego b można dobrać a=Y0/(X0^b), o ile X0 oraz Y0 są dodatnie. Otrzymamy nieskończenie wiele przepisów przechodzących przez tę samą parę. Dwie różne wartości X z dodatnimi Y wyznaczają model w rodzinie potęgowej, lecz sam fakt dopasowania dwóch punktów nie dowodzi, że ten przepis obowiązuje dla wszystkich innych wartości. Trzeci punkt może być niezgodny. Nie wolno przyjąć stałego wykładnika tylko dlatego, że dwa zapisy udało się połączyć.

Jeżeli sposób kodowania X zmienia się na X′=cX, a Y i obiekty pozostają te same, zapis otrzymuje współczynnik a′=a/c^b. Wykładnik pozostaje b. Odróżnij zmianę kodu tego samego obiektu od zmiany X wewnątrz starego przepisu. W pierwszej operacji ta sama karta otrzymuje nową etykietę X′ i nie zmienia się jej Y. W drugiej rozważamy inną kartę z innym X i stosujemy pierwotny przepis. To nie są dwa sposoby wyrażenia tego samego eksperymentu.

| Przepis | X rośnie czterokrotnie | Y/X |
|---|---:|---|
| Y=aX | Y cztery razy | stały |
| Y=aX² | Y szesnaście razy | rośnie cztery razy |
| Y=a√X | Y dwa razy | maleje dwa razy |
| Y=a | Y bez zmiany | maleje cztery razy |

Wszystkie wartości dotyczą tego samego dodatniego a w obrębie danego przepisu.

![Cztery karty: współczynnik w X=1, wykładnik zmiany czynnika, różne przepisy przecinające jeden punkt, zmiana kodu X bez zmiany Y.](3_2_praktyka_potega_i_wspolczynnik_skali.svg)

```mermaid
flowchart TD
 A["📦 Wybierz jedną serię kart"] --> B["Sprawdź dodatnie X i Y"]
 B --> C{"Ile różnych X?"}
 C -->|Jedno| D["❓ Wiele par parametrów a,b"]
 C -->|Dwa lub więcej| E["Porównaj czynniki X2/X1 i Y2/Y1"]
 E --> F["📐 Wykładnik w przyjętym modelu"]
 F --> G["📝 Sprawdź trzecią parę, kod i zakres"]
 D --> G
```
Alternatywa: najpierw sprawdź tożsamość serii i dodatni zakres. Jedna para dopuszcza wiele przepisów. Dla dwóch różnych X porównaj stosunki wewnątrz serii w rodzinie potęgowej, następnie sprawdź następną parę oraz ewentualną zmianę kodu. Nie przedstawiaj zgodności wybranych punktów jako uniwersalnej prawidłowości.

## Rozwiązany przykład W 🔍

Model W ma a=3, b=2. Dla kart o X=1,2,4 otrzymujemy Y=3,12,48. Ilorazy Y/X to 3,6,12. Porównując pierwszą i drugą kartę, X rośnie dwa razy, Y cztery razy; podobnie między drugą i trzecią. Oba porównania są zgodne z b=2, ponieważ 2²=4. Z kolei wartość a można odtworzyć z dowolnej pary przy znanym b: przy X=2, Y=12 otrzymamy 12/4=3.

Gdyby udostępniono jedynie X=2 i Y=12, alternatywny przepis Y=6X również zgadzałby się z tym punktem. Albo Y=12X^0. Dopiero pozostałe karty pozwalają odróżnić te trzy propozycje: przy X=4 przewidują odpowiednio 48,24 i 12. Jedna para nie ujawnia wykładnika i poziomu niezależnie.

Teraz zmieńmy jedynie zapis kodu X na X′=2X. Te same trzy karty mają X′=2,4,8 oraz Y=3,12,48. Nowy współczynnik wynosi 3/2²=3/4, wykładnik pozostaje dwa. Sprawdź środkową kartę: (3/4)·4²=12. Nie dodano żadnej nowej karty ani nowego X w starym przepisie. Zmieniono kod X. W szczególności Y/X′ wynosi połowę starego Y/X; iloraz odwołuje się do innej definicji kodu. Nie wolno uznać zmiany współczynnika a za dowód zmiany samych kart.

## Stacje samodzielne ✏️

Pracuj na papierowej kopii, zapisując osobno stosunek Y/X, stosunki pomiędzy kartami i współczynnik a. Pisz, kiedy rozważasz nowe obiekty przy stałym przepisie, a kiedy nowe oznaczenie istniejącego obiektu. Nie potrzeba żadnych realnych pomiarów ani narzędzi. Po zakończeniu zajrzyj do [klucza](3_2_praktyka_potega_i_wspolczynnik_skali_klucz.md).

### A. Stałość i zmienność proporcji

| X | K: Y | L: Y | M: Y |
|---:|---:|---:|---:|
| 1 | 2 | 2 | 2 |
| 4 | 8 | 32 | 4 |
| 16 | 32 | 512 | 8 |

A1. Rozpoznaj współczynnik a w każdym katalogu. Z kolejnych par oblicz czynniki zmiany Y przy czterokrotnej zmianie X. Ustal b z zestawu 1,2,1/2, zamiast wnioskować o nim z bezwzględnego Y.

A2. Zapisz po trzy ilorazy Y/X dla K, L i M. Który jest stały? Który rośnie, a który maleje? Czy malejący Y/X w M oznacza, że Y maleje? Podaj liczby uzasadniające odpowiedź.

A3. Dla innego przykładu X=4, Y=8, zaproponuj dwa różne modele Y=aX^b, jeden z b=1, drugi z b=2. Porównaj je przy X=1 oraz X=16. Wskaż wartość, która wyznacza wspólny punkt, ale nie odróżnia przyszłych wartości.

A4. Rozważ katalog L przy X przechodzącym z 4 do 16. Oblicz zmianę bezwzględną Y, czynnik zmiany Y oraz czynnik zmiany Y/X. Dlaczego te trzy liczby nie są wymienne?

A5. W M zastąp X=16 nową kartą o X=64, przy niezmienionym przepisie. Oblicz Y oraz Y/X. Porównaj z wcześniejszą kartą X=16, wskazując odpowiednio wzrost i spadek różnych wielkości.

A6. Napisz podpis do trzech serii, rozdzielając wspólną wartość odniesienia a, odmienny wykładnik i zmianę ilorazu. Nie używaj nazw sugerujących poprawność lub stan obiektu.

### B. Dwie pary i trzeci sprawdzian

| Seria | (X1,Y1) | (X2,Y2) | (X3,Y3) |
| --- | --- | --- | --- |
| P | (2,6) | (4,24) | (8,96) |
| Q | (2,6) | (4,24) | (8,48) |
| R | (2,6) | (4,12) | (8,24) |

B1. Korzystając z dwóch pierwszych par każdej serii, oblicz b oraz a. Sprawdź, czy początkowa para była jednakowa i czy to prowadzi automatycznie do jednakowych parametrów.

B2. Przewidź Y dla X=8 na podstawie modeli z B1. Porównaj z trzecią parą. W której serii zgodność się kończy? Nie usuwaj trzeciego zapisu ani nie zaokrąglaj go do przewidywanej wartości.

B3. W Q policz wykładnik sugerowany tylko przez drugą i trzecią parę. Czym różni się od wykładnika z pierwszej i drugiej? Czy można zachować jednocześnie stały model i wszystkie trzy dokładne pary? Uzasadnij.

B4. Jeżeli w P druga para miałaby X=2 i Y=6, czyli powtórzenie pierwszej, a brakowałoby trzeciej, czy można ustalić b? Podaj trzy różne a przy b równym 0,1,2. Wyjaśnij, czemu powielona para nie daje drugiej niezależnej informacji o zależności.

B5. W serii R wpisano nową parę (0,0). Czy można stosować przekształcenie log–log dla tej pary? Rozróżnij przyjętą dodatnią dziedzinę od rozszerzenia konkretnego wzoru do zera.

B6. Sformułuj notatkę o serii Q, która nie przypisuje przyczyny rozbieżności, tylko stwierdza zakres zgodności i niezgodności z przyjętym modelem.

### C. Kod X i zmiana liczby kart

Model U ma a=4, b=2, a opisane karty X=1,2,4.

C1. Oblicz Y dla trzech X i sprawdź a z każdej pary. Zapisz stosunki pomiędzy kolejnymi X i Y.

C2. Te same karty otrzymują nowy kod X′=2X. Przelicz współczynnik a′, zachowaj wykładnik b i sprawdź wszystkie trzy Y. Co się zmienia w ilorazie Y/X′?

C3. Wróć do starego zapisu. Ustal Y nowej karty o X=8 według pierwotnego przepisu. Porównaj z kartą o X′=8 w nowym kodzie: czy oznaczają to samo X pierwotne i czy mają to samo Y?

C4. Teraz sposób kodowania Y zmienia się na Y′=3Y, przy starym X. Ustal a′ i b′. Wypisz trzy nowe pary. Wyjaśnij, dlaczego sama zmiana a nie jest dowodem zmiany funkcji względem dawnej definicji Y.

C5. Zastosuj obie zmiany kodu jednocześnie: X′=2X, Y′=3Y. Wyprowadź a′ oraz sprawdź je na środkowej karcie. Sprawdź, co dzieje się z ilorazem Y′/X′ względem wartości Y/X.

C6. Przygotuj tabelę wersji, w której oddzielisz pierwotny model, zmieniony kod X, zmieniony kod Y i obie zmiany. Zapisz, które dane oznaczają różne etykiety tych samych trzech obiektów, a która operacja C3 tworzy nową kartę w starym modelu.

### D. Połączony katalog

Dwa katalogi V oraz Z mają te same wykładniki wewnętrzne, ale inne poziomy. V: Y=2X²; Z: Y=8X².

D1. Dla X=1,2,4 w obu katalogach oblicz sześć wartości Y oraz stosunek Y(Z)/Y(V) przy tej samej wartości X. Czy ten stosunek jest stały?

D2. Porównaj kartę V o X=2 oraz kartę Z o X=4. Oblicz czynniki zmiany X i Y. Jaki wykładnik sugerowałoby mylne przyjęcie, że to jedna seria? Dlaczego nie jest wykładnikiem żadnej z dwóch pierwotnych serii?

D3. Złącz po jednej karcie V i Z dla każdego z X=1,2,4. Oblicz umowną średnią Y pary kart, a następnie znajdź a i b przepisu opisującego tę nową średnią. Dlaczego to nie jest przepis na żadną pojedynczą kartę?

D4. Zmień skład średniej: przy X=1 i X=2 uwzględniaj tylko V, przy X=4 tylko Z. Oblicz trzy liczby i wykładniki sugerowane przez pierwszą–drugą i drugą–trzecią parę. Wskaż, dlaczego zmienny skład nie ustala prawa pojedynczej serii.

D5. Otrzymano kartę X=2, Y=32, ale zabrakło informacji, jaki przepis katalogowy zastosowano. Sprawdź zgodność z V oraz Z przy tej samej wartości X. Czy stwierdzenie zgodności z jednym katalogiem identyfikuje pochodzenie karty bez dodatkowej metryki? Wymyśl jeszcze jeden model potęgowy zgodny z parą.

D6. Napisz notatkę wyjaśniającą, że porównywanie poziomów wymaga wspólnego X, a wykładnika — porównania wewnątrz jednego modelu przy różnych X. Zapisz ograniczenie dla mieszanej serii i odrębne ograniczenie dla brakującej metryki karty.

## Interaktywna powtórka i źródła

[Pakiet H5P](../h5p/3_2_praktyka_potega_i_wspolczynnik_skali.h5p) zawiera cztery hotspoty, cztery plansze, autorski czteroklatkowy GIF bez pętli, alternatywę tekstową i trzy pytania z feedback. Nie używa cudzych ilustracji. Struktura wg zweryfikowanego wzorca, statyczna kontrola manifestu, ZIP/CRC oraz klatek, bez importu lub testu renderowania Moodle. Tekst i klucz są pełną alternatywą bez animacji. [12 pytań samosprawdzenia](3_2_praktyka_potega_i_wspolczynnik_skali_samosprawdzenie.gift) stanowi odrębny nieoceniany zestaw GIFT.

Źródła do pojęcia: [Darwin and Huxley revisited: the origin of allometry, 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2687774/) oraz [Size, shape, and form: concepts of allometry in geometric morphometrics, C. P. Klingenberg, 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC4896994/) (angielski, publiczne artykuły omawiające potęgową relację indeksów i rozróżnienie skali). [Allometric constraints and the evolution of allometry](https://onlinelibrary.wiley.com/doi/full/10.1111/evo.12312) (angielski, badanie źródłowe, potęga i przekształcenie logarytmiczne). Nie wykorzystujemy opisanych tam rzeczywistych danych biologicznych ani żadnych wartości stosowanych klinicznie.

Materiały multimedialne: [Allometric and Isometric Scaling, prof. Raghu Murtugudde, Science Media Centre IISER Pune, ok. 2018](https://www.youtube.com/watch?v=JePQNb7jVlY), angielski, Indie; [Scaling Law & Isometric and Allometric, wykład 02R NTHU OCW, 2025 według metadanych](https://ocw.nthu.edu.tw/chapter/140/4860?lang=tw), Tajwan, strona w chińskim tradycyjnym, język samego nagrania niepotwierdzony; [Slide Set 03: Allometric scaling, University of Vermont, Peter Dodds, zasoby z 2019 zawierające osobne klipy o niezmienniczości skali](https://pdodds.w3.uvm.edu/teaching/courses/2019-01UVM-300/slides/scaling/), angielski USA, wybierz wyłącznie materiał o definicji skali, bez zastosowań niezwiązanych z ćwiczeniem. Sprawdzono publiczne metadane 27.12.2026, nie odtwarzano materiałów. Brak potwierdzenia licencji do powielania lub modyfikacji, dlatego wyłącznie linki. Nie użyto cudzych obrazów, muzyki ani fragmentów wykładów.

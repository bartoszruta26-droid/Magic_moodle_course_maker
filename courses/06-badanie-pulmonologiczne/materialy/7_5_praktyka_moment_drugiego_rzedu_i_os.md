# 7.5 • Praktyka formująca: moment drugiego rzędu i wybór osi

## Cel i ograniczenia 🧩

Materiał uzupełnia [temat 7.5](../7_5_choroby_sciany_klatki_piersiowej_i_miesni_oddechowych.md) poprzez pojedyncze zagadnienie z rozumowania ilościowego: ważoną sumę kwadratów odległości od określonej osi. Nie jest opisem mechaniki ciała, układu kostnego, narządów, sił, rzeczywistych obciążeń ani badania, diagnostyki lub terapii. Wszystkie przykłady to bezwymiarowe konfiguracje punktów na papierze o wymyślonych współrzędnych i wagach. Wagi są współczynnikami w rachunku, nie masami fizycznymi. Nie wolno stosować tego materiału do realnych ludzi, przedmiotów, pomiarów, urządzeń lub decyzji klinicznych. Nie analizujemy ruchu ani naprężeń. Ćwiczenie jest nieoceniane, służy wyłącznie czytaniu informacji formalnej.

Po wykonaniu stacji odróżnisz całkowitą wagę punktów, ich pierwszy moment i moment drugiego rzędu względem nazwanej osi. Zobaczysz, że ten sam środek ważony i ta sama całkowita waga pozwalają otrzymać różne drugie momenty, oraz że zmiana osi może zmienić wynik bez zmiany punktów. Przeprowadzisz wyprowadzenie tożsamości osi równoległych dla papierowych współrzędnych i sprawdzisz, dlaczego nie wolno stosować jej przy obrocie osi albo dowolnej translacji bez informacji o środku. Rozróżnisz obliczenia dla części zbioru i całości, a przy brakującym punkcie zapiszesz zakres możliwych wyników. Nie będziesz ustalać żadnych rzeczywistych cech obiektów na podstawie tych liczb.

## 1. Punkty i podpisana oś

Na kartce rysujemy układ o abstrakcyjnych współrzędnych x,y. Każdy punkt j ma dodatnią wagę w_j, ustaloną w opisie. Nie mierzymy długości na rysunku; współrzędne są dokładnie zadane. Interesuje nas podpisana prosta. Na przykład dla pionowej osi oznaczonej x=c odległość prostopadła od punktu (x_j,y_j) do osi ma wartość bezwzględną |x_j−c|. Moment drugiego rzędu w naszym modelu oznaczamy I(c):

I(c) = suma w_j · (x_j − c)².

Można go policzyć w trzech krokach: odjąć położenie osi od x, podnieść różnicę do kwadratu, pomnożyć przez wagę. Następnie zsumować wkłady wszystkich punktów. Różnice dodatnie i ujemne po podniesieniu do kwadratu nie znoszą się. Jest to zupełnie inna operacja niż suma ważonych przemieszczeń ze znakiem. Zwiększenie bezwzględnej odległości punktu od osi dwukrotnie zwiększa jego wkład czterokrotnie przy tej samej wadze. Wzór nie zawiera siły, wektora obciążenia, kierunku działania ani wielkości fizycznych.

Środek ważony współrzędnej x oznaczmy przez g. W=(suma w_j) i g=(suma w_j x_j)/W. W zbiorze o dodatnich wagach W>0. Suma różnic ze znakiem odniesionych do g wynosi zero, czyli suma w_j(x_j−g)=0. Nie wynika z tego, że suma kwadratów odległości również wynosi zero. Dwa punkty mogą leżeć symetrycznie po obu stronach wybranej osi, ich wkłady pierwszego rzędu znoszą się, zaś wkłady drugiego rzędu są dodatnie. Tylko gdy każdy punkt leży na danej osi (przy wszystkich wagach dodatnich), I względem tej osi wynosi zero.

Rozważmy teraz przesunięcie pionowej osi z x=g do x=c. Zapis x_j−c = (x_j−g)+(g−c) po podniesieniu do kwadratu daje trzy składniki: kwadrat pierwszej różnicy, dwa razy iloczyn różnic, kwadrat przesunięcia. Po pomnożeniu przez wagi i zsumowaniu środkowy składnik znika, bo ważona suma(x_j−g) jest zerowa. Dostajemy:

I(c) = I(g) + W(c−g)².

Jest to formalny analog twierdzenia o osiach równoległych. Warunki mają znaczenie: porównujemy równoległe osie w tym samym zbiorze punktów, z którego znamy g. Oś początkowa x=g przechodzi przez ważony środek. Nie można dodawać składnika W razy kwadrat każdej różnicy położeń osi, jeżeli punkt początkowy nie był osią centralną. Należy odwołać się do g albo obliczyć sumę bezpośrednio. Dla dowolnego c I(c) jest co najmniej tak duże jak I(g), bo dodajemy nieujemny składnik. To własność papierowej sumy kwadratów, a nie ocena bezpieczeństwa, stabilności lub jakości rzeczywistego obiektu.

### 2. Kierunek osi ma znaczenie

Dla osi poziomej y=k liczymy analogicznie sumę w_j(y_j−k)². Wybór osi pionowej lub poziomej nie jest zmianą jednostki: opisuje odległość prostopadłą w innym kierunku. Jednakowy środek (g_x,g_y) nie oznacza jednakowych wartości względem wszystkich osi przechodzących przez niego.

Dla dwóch przekątnych przechodzących przez początek układu, y=x i y=−x, w modelu mamy odpowiednio kwadraty odległości (x−y)²/2 oraz (x+y)²/2. Oba wzory wynikają z projekcji na kierunek prostopadły do odpowiedniej prostej. Nie stosujemy samej różnicy x−y bez dzielnika dwa, gdyż nie byłby to kwadrat odległości prostopadłej. Gdy w zadaniu zmieniana jest orientacja osi, nie stosujemy wzoru dla przesunięcia równoległego. W części przykładów osie mają wspólny punkt, a mimo to I się zmienia. Podpis „oś przez środek” bez określenia kierunku może być niepełny.

| Informacja | Co rzeczywiście oznacza |
|---|---|
| W | suma wag wszystkich punktów |
| g_x | współrzędna ważonego środka |
| I(x=c) | suma kwadratów odległości prostopadłej do osi pionowej |
| I(y=k) | suma względem osi poziomej |
| I(g)+W(c−g)² | zmiana osi równoległej pionowej od centrum |
| I/W | ważony średni kwadrat odległości, inna jednostka podsumowania |

![Cztery karty: różny drugi moment przy tym samym środku, przesunięcie osi równoległej, różne przekątne i suma podzbiorów przy wspólnej osi.](7_5_praktyka_moment_drugiego_rzedu_i_os.svg)

```mermaid
flowchart TD
 A["📍 Zapisz punkty i wagi"] --> B["Nazwa i kierunek osi"]
 B --> C["Oblicz odległość prostopadłą"]
 C --> D["Kwadrat odległości razy waga"]
 D --> E["Zsumuj względem wspólnej osi"]
 E --> F{"Czy zmieniamy oś równoległą od centrum?"}
 F -->|Tak| G["I centrum plus W razy kwadrat przesunięcia"]
 F -->|Nie| H["Przelicz dla nowej osi"]
 G --> J["📝 Podaj zakres i konwencję"]
 H --> J
```
Alternatywa: najpierw ustal punkty wraz z wagami i dokładnie nazwij oś. Wyznacz odległości prostopadłe, pomnóż ich kwadraty przez wagi i dodaj. Wzór osi równoległych stosuj przy znanym środku i niezmienionym kierunku; w innych przypadkach jawnie przelicz odległości.

## Rozwiązany przykład W 🔍

Trzy umowne punkty mają współrzędne (−2,0), (0,0), (2,0), a każdy ma wagę jeden. W=3, g_x=0. Względem osi x=0 ich wkłady wynoszą 4,0,4 i I(0)=8. Suma ważonych różnic ze znakiem to −2+0+2=0, lecz I nie jest zerowe.

Względem osi równoległej x=1 wkłady są inne: (−2−1)²=9, (0−1)²=1 oraz (2−1)²=1, zatem I(1)=11. To samo wynika z I(0)+W(1−0)²=8+3=11. Oś x=−1 daje identyczny wynik względem tej samej centralnej osi; w naszym przykładzie istnieje symetria, ale sama zgodność sumy kwadratów dla osi po przeciwnych stronach centrum wynika także z kwadratu przesunięcia.

Względem poziomej osi y=0 każdy punkt ma odległość zero, a zatem I=0. Obie osie x=0 i y=0 przechodzą przez ten sam punkt (0,0), ale mają różną orientację. Nie jest to przesunięcie równoległe. Nie można wyprowadzić drugiego wyniku przez podstawienie do wzoru I(0)+3·0², bo kierunek uległ zmianie. Wszystkie trzy liczby pochodzą z identycznego zbioru punktów, a mimo to różnią się przez wybór osi. Rysowanie tego samego modelu większą czcionką nie zmienia współrzędnych zapisanych w tabeli ani wyniku.

## Cztery stacje samodzielne ✏️

Wszystko wykonaj na kartce, bez urządzeń i bez realnych danych. Przy każdej stacji przygotuj tabelę: punkt, waga, odległość ze znakiem, kwadrat, wkład. Jeżeli porównujesz osie, nie mieszaj ich nazw. Po wykonaniu zadań przeczytaj [osobny klucz](7_5_praktyka_moment_drugiego_rzedu_i_os_klucz.md).

### A. Ten sam środek, dwa momenty

Model A1: współrzędne x=−2,+2, wagi po 1, y=0. Model A2: x=−1,+1, wagi po 1, y=0.

A1. Oblicz W, g_x i sumę ważonych różnic względem x=0 w obu modelach. Następnie policz I dla obu. Dlaczego jednakowy pierwszy moment i W nie wystarczą do ustalenia I?

A2. Oblicz I/W dla obu modeli. Jeżeli pierwotny I różnił się czterokrotnie, sprawdź stosunek średnich kwadratów. Rozdziel nazwy zmiennych: W to waga, I to suma, I/W to średni kwadrat.

A3. Przesuń oś do x=1 dla każdego modelu bez zmiany punktów. Wylicz I metodą bezpośrednią oraz wzorem osi równoległych. Co pozostaje niezmienne między modelami, a co zależy od położenia osi?

A4. Dla A1 oblicz I przy x=2. Następnie sprawdź błędne zastosowanie I(2)=I(1)+W(2−1)². Podaj poprawny wzór od centrum i wyjaśnij, dlaczego oś x=1 nie jest właściwą osią początkową tego twierdzenia.

A5. Do A1 dodaj w jednym nowym punkcie wagę 2 przy x=0, y=0. Oblicz W, g_x, I(0) oraz I/W. Które podsumowania zmieniły się mimo tego, że moment względem centrum pozostał taki sam?

A6. Napisz dwa zdania do katalogu modeli A1 i A2: o wspólnym środku oraz o różnym drugim momencie. Nie wprowadzaj twierdzeń o sile, ruchu czy zachowaniu rzeczywistego obiektu.

### B. Różne kierunki osi

Model B1: punkty (2,1) oraz (−2,−1), wagi po 1. Model B2: punkty (2,−1) oraz (−2,1), wagi po 1.

B1. Wylicz g_x,g_y w obu modelach oraz I względem x=0 i y=0. Czy na podstawie tych dwóch osi można odróżnić oba modele? Porównaj oddzielnie wyniki dla każdej orientacji.

B2. Oblicz I obu modeli względem osi y=x. Zastosuj (x−y)²/2 dla każdego punktu. Wyjaśnij, co się stało, mimo że środki i poprzednie dwa wyniki były zgodne.

B3. Oblicz I obu modeli względem y=−x, używając (x+y)²/2. Porównaj z B2. Czy zamiana orientacji zmienia wniosek o tym, który model ma większy moment względem danej przekątnej?

B4. W B1 wylicz sumę kwadratów odległości od obu przekątnych oraz sumę kwadratów odległości od osi x=0 i y=0 (każda ważona). Sprawdź zgodność. Pokaż ją także dla B2 i wyjaśnij, dlaczego zgodna suma dwóch liczb nie oznacza zgodności każdej z nich.

B5. Przesuń wszystkie punkty B1 i oś x=0 o trzy w dodatnim kierunku x. Nowa oś jest x=3. Oblicz I względem tej osi oraz względem starej osi x=0, korzystając z nowych punktów. Rozdziel zmianę współrzędnych związaną z całym wspólnym przesunięciem od zmiany relacji punktów do nieprzesuniętej osi.

B6. Ułóż podpis dla B1 i B2, który wskazuje zarówno zgodność wyników dla osi pionowej i poziomej, jak i niezgodność dla jednej z przekątnych. Nie przypisuj modelom właściwości, których rysunek nie opisuje.

### C. Podzbiory i wspólny układ odniesienia

Model C składa się z dwóch rozłącznych zbiorów punktów, wszystkie y=0, wagi po 1. G ma x=−4,−2, H ma x=1,3.

C1. Osobno wyznacz W i g_x dla G i H, oraz I względem własnej osi centralnej każdego podzbioru. Zapisz nazwy obu osi; nie dodawaj jeszcze liczb.

C2. Oblicz wspólny g_x wszystkich czterech punktów oraz I(c) względem x=0, bezpośrednio z tabeli. Czy x=0 przechodzi przez środek całości?

C3. Policz drugi moment względem wspólnej osi centralnej, używając twierdzenia osi równoległych od x=0 do g_x we właściwym kierunku lub bezpośredniego rachunku. Wyjaśnij, dlaczego suma samych dwóch lokalnych centralnych momentów z C1 nie jest tą wartością.

C4. Oblicz moment każdego podzbioru względem wspólnej osi x=g_x całości, startując od jego własnego centralnego momentu. Dodaj wyniki. Sprawdź, czy zgadzają się z C3. Wskaż składniki między środkami, których brakowało w prostym dodawaniu centralnych momentów.

C5. Oblicz moment całego C względem x=2, na dwa sposoby: z bezpośredniej tabeli odległości i z I(g_x)+W(2−g_x)². Jeśli wyniki są różne, skontroluj znak różnicy i kwadrat przesunięcia.

C6. Przygotuj tabelę porównawczą: lokalna oś G, lokalna oś H, wspólna oś x=0, wspólna oś centralna. Oznacz, które wartości można dodawać, a które opisują różne osie. Nie zastępuj momentu dla wspólnej osi sumą twoich ulubionych lokalnych liczb.

### D. Nieznana współrzędna, dostępna informacja ograniczona

W modelu D mamy dwa znane punkty x=−1,+1 o wagach po 1, wszystkie y=0. Trzeci punkt o wadze 2 ma nieznane x=t, przy czym w fikcyjnej karcie zapisano, że t jest jedną z wartości −2,0,+2.

D1. Wyznacz W dla całego D niezależnie od t. Oblicz g_x w zależności od t. Czy znajomość W pozwala ustalić g_x?

D2. Wylicz I(0) jako funkcję t i trzy możliwe wyniki. Porównaj scenariusze −2 i +2. Czy identyczny I(0) odtwarza znak nieznanej współrzędnej?

D3. Oblicz wartość I(g_x) w każdym scenariuszu, korzystając ze wzoru osi równoległych, a następnie sprawdź co najmniej jeden wynik bezpośrednio. Czy I(g_x) i I(0) są tutaj tym samym?

D4. W nowej wersji raportu podano, że I(0)=10, lecz nadal nie znamy znaku t. Wypisz wszystkie t zgodne z tym drugim momentem i oba odpowiadające środki. Wyjaśnij, dlaczego jeden wynik nie pozwala wybrać między nimi.

D5. Załóż teraz, że brak dotyczy zarówno współrzędnej t, jak i jej wagi, zamiast jawnie podanego 2. Czy można zachować wcześniej obliczoną W i zakres I(0)? Wymyśl nową poprawną kartę demonstracyjną o t=2 i wadze 3. Porównaj jej I z pierwotnym zakresem.

D6. Napisz metrykę D z polami „oś, punkty znane, ograniczenie, wyniki możliwe, czego nie ustalono”. Nie podawaj pojedynczej wartości bez wskazania warunków.

## Powtórka interaktywna oraz źródła

[Pakiet H5P](../h5p/7_5_praktyka_moment_drugiego_rzedu_i_os.h5p) zawiera cztery hotspoty, cztery progresywne plansze, oryginalny czteroklatkowy GIF bez pętli, alternatywę tekstową i trzy pytania z feedback. Wszystkie wizualizacje własne. Struktura zgodna z potwierdzonym lokalnym wzorcem, statyczna kontrola manifestu, ZIP/CRC oraz klatek, bez importu do Moodle i bez testu renderowania. Tekst i klucz pełnią funkcję równoważnego ćwiczenia bez animacji i bez zależności od koloru. [Zestaw 12 pytań samosprawdzenia](7_5_praktyka_moment_drugiego_rzedu_i_os_samosprawdzenie.gift) stanowi odrębny nieoceniany plik GIFT.

Źródła matematyczne: [OpenStax University Physics, §10.5, Calculating Moments of Inertia](https://openstax.org/books/university-physics-volume-1/pages/10-5-calculating-moments-of-inertia) (angielski USA, 2016, rozdział przedstawia sumę ważonych kwadratów odległości i twierdzenie osi równoległych); [MIT OCW, Definition of moment of inertia matrix, 2011](https://www.ocw.mit.edu/courses/2-003sc-engineering-dynamics-fall-2011/resources/definition-of-moment-of-inertia-matrix/) (angielski, wykład matematyczny o zależności od orientacji). Nie przenosimy rzeczywistej mechaniki do przykładów medycznych. 

Publiczne multimedia pomocnicze, tylko do wyprowadzenia wzoru: [Politechnika Warszawska, Wydział Fizyki, Zależność momentu bezwładności od położenia osi obrotu — twierdzenie Steinera, film samouczek ZPE](https://zpe.gov.pl/a/film-samouczek/D8PyMraaw), polski, data nie podana w katalogu; [MIT OCW 8.01SC, 29.6 Derivation of the Parallel Axis Theorem, Fall 2016](https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-10-rotational-motion/29-6-derivation-of-the-parallel-axis-theorem/), angielski USA; [Puentes de Acero ASCE FI UNAM, Momentos de Inercia | Teorema de los Ejes Paralelos, ok. 2022](https://www.youtube.com/watch?v=SlyAK52SGY4), hiszpański, Meksyk, wyłącznie materiał o algebraicznej zależności. Zweryfikowano publiczne adresy i metadane 27.12.2026, bez odtwarzania lub kopiowania. Nie potwierdzono indywidualnych licencji do powielania i modyfikacji, dlatego zamieszczamy linki i własne ilustracje. Nie wykorzystano cudzej grafiki, muzyki ani fragmentów wykładów.

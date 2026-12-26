# 🧊 3.5. Praktyka formująca: widok, przesłonięcie i mapa wysokości

**Moduł 3, temat 3.5: badanie klatki piersiowej i tułowia.** Odrębne ćwiczenie przygotowawcze dotyczące precyzyjnego opisu przestrzennego i jego ograniczeń. Wszystkie przykłady to papierowe modele z umownych sześcianów, nie są modelami anatomii, przedstawieniami ciała, badaniami fizykalnymi ani obrazami medycznymi. Nie wykonujemy oględzin człowieka, nie badamy symetrii ciała, nie opisujemy objawów, nie uczymy procedur i nie wyciągamy wniosków o stanie zdrowia. Zadanie nieoceniane, bez limitu czasu, do samodzielnej pracy na fikcyjnych siatkach.

## 🎯 Co będziesz umieć?

Zbudujesz z tabeli wysokości trzy niezależne opisy: widok z przodu, widok z boku oraz uproszczony obrys zajętych pól z góry. Wyjaśnisz, dlaczego przesłonięcie sprawia, że identyczny widok nie musi oznaczać identycznej bryły. Rozdzielisz wysokość widoku od liczby elementów w całym obiekcie, a także obecność pola od jego pełnej wysokości. Przećwiczysz opisywanie nieodczytanego pola, podpisanie orientacji i porównanie dwóch obrazów bez bezpodstawnego wnioskowania o ich zawartości. Umiejętności te wspierają krytyczne rozumienie ograniczeń obserwacji w edukacji, ale nie są nauką wykonywania ani interpretacji rzeczywistego badania.

## 📖 Teoria: co rzut zachowuje i czego nie zachowuje

Rzutowanie prostokątne w geometrii pozwala przedstawić obiekt przestrzenny na płaskiej rzutni, przy kierunku rzutowania prostopadłym do niej. W rysunku technicznym można sporządzić osobne widoki z przodu, z boku i z góry. Takie podejście opisują materiały Zintegrowanej Platformy Edukacyjnej oraz otwarte zasoby edukacyjne NRICH. W naszym modelu wprowadzamy dodatkowe uproszczenie: wszystkie kolumny składają się z jednostkowych papierowych kostek, zaczynają się od umownej podstawy i nie mają przerw między kostkami. Nie odtwarzamy rysunku technicznego z liniami ukrytymi, szczegółami powierzchni oraz pomiarami. Obliczamy tylko zarysy. Nie wykorzystujemy tej metody do opisu klatki piersiowej lub tułowia człowieka.

Zapis H(x,y) opisuje liczbę kostek w stosie na danym polu papierowej siatki. Współrzędna x rośnie od lewej do prawej na kartce, współrzędna y od pierwszego wiersza do ostatniego. Żeby zachować jednoznaczność podpisów, w naszym ćwiczeniu widok F („przód”) jest wektorem wysokości dla kolejnych kolumn x, obliczanych jako największa liczba w danej kolumnie tabeli H. Widok S („bok”) jest wektorem maksymalnych wysokości dla kolejnych wierszy y, uporządkowanych według rosnącego y. To konwencja tej lekcji; nie utożsamiamy jej z oznaczeniami perspektywy obserwatora ani z prawą/lewą stroną ciała. Gdy w kolumnie x stoją stosy o wysokości 1 i 3, ich uproszczony wspólny obrys ma wysokość 3; mniejszy stos nie zwiększa wysokości widoku. Nie oznacza to jego nieobecności.

Widok T („góra”) w naszej lekcji zawiera dla każdego pola 1, gdy stoi przynajmniej jedna kostka, i 0, gdy pole jest puste. Nie zapisuje wysokości stosów. To celowo gorsza informacja niż mapa H. Pełna mapa H obejmuje wszystkie parametry naszego prostego modelu bez szczelin; z niej można obliczyć F, S oraz T. W odwrotną stronę nie zawsze da się z tych trzech uproszczonych widoków odtworzyć pełne H. Aby rozpoznać ten problem, można przedstawić dwie konkretne różne mapy wysokości, które dają identyczne F, S i T. Takie uzasadnienie jest bardziej przekonujące niż ogólne zdanie „rzuty mogą być mylące”.

Liczba kostek w całym obiekcie to suma pól H. Nie jest równa sumie wysokości F, jeśli wzdłuż tej samej linii rzutowania stoi więcej niż jeden stos. Nie jest też równa liczbie pól T, chyba że każdy zajęty stos ma wysokość dokładnie jeden. W naszej sztucznej przestrzeni przyjęto jednostkę jednego klocka, nie milimetry, centymetry, objętości ciała ani amplitudę ruchu. Podanie jednostki i definicji opisu jest elementem rzetelnej komunikacji.

![Cztery kroki: mapa wysokości, przód, bok i obrys górny](3_5_praktyka_rzuty_i_przesloniecie.svg)

```mermaid
flowchart TD
 H["🧊 H: pełna mapa wysokości"] --> F["F: maksima kolumn"]
 H --> S["S: maksima wierszy"]
 H --> T["T: zajęte pola 0/1"]
 H --> N["N: suma wszystkich stosów"]
 F --> W["Opis częściowy"]
 S --> W
 T --> W
 W --> D["Nie zakładaj jednoznacznego odtworzenia H"]
```

Alternatywa tekstowa: z pełnej mapy tworzymy maksima kolumn, maksima wierszy, binarny obrys i oddzielną sumę kostek. Z uproszczonych opisów nie zawsze odzyskamy pełną mapę. Wszystkie liczby odnoszą się do fikcyjnych sześcianów.

## 🧪 Rozwiązany przykład

| Model A | x1 | x2 |
|---|---:|---:|
| y1 | 2 | 1 |
| y2 | 1 | 0 |

F=(2,1): w x1 widzimy maksimum wartości 2 i 1, w x2 maksimum 1 i 0. S=(2,1): w y1 najwyższy stos to 2, w y2 najwyższy to 1. T=wiersze (1,1)/(1,0). N=2+1+1+0=4. Suma F to 3, nie 4. Trzy zajęte pola T również nie są liczbą kostek, gdyż jedno pole zawiera dwie kostki. Informacja F nie mówi, czy przy x1 obydwa stosy istnieją, czy drugi jest pusty.

Weźmy model B: H=(2,0)/(0,1). F=(2,1), S=(2,1), tak samo jak A. T=wiersze (1,0)/(0,1), N=3. Widzimy, że dwa uproszczone widoki nie wystarczą do rozróżnienia A i B, natomiast dodatkowy obrys T już tak. W kolejnej stacji pokażemy jeszcze trudniejszą sytuację, kiedy nawet T nie wystarcza do odtworzenia całej H.

Należy zwrócić uwagę na poprawne uzasadnienie: „w naszej konwencji przód i bok A i B mają ten sam zarys, ale obrysy z góry oraz liczby kostek są różne”. Nie piszemy „obie bryły są takie same” ani nie zakładamy, że któraś jest wadliwa. Jeśli mamy wyłącznie F, nie wiemy nawet, czy H spełnia wszystkie założenia przykładu. W przypadku rzeczywistych obiektów obserwacja może zawierać dodatkowe cechy, których nasz uproszczony zapis celowo pomija.

## ✍️ Pięć stacji papierowych

Przepisz każdą tabelę wysokości; nie musisz budować fizycznych modeli. Możesz obliczać F, S, T oraz N słownie i zapisać maksima w nawiasach. Od początku zachowuj orientację: kolumny x w kolejności rosnącej, wiersze y w kolejności rosnącej. Nie stosuj tych obliczeń do zdjęć osób, ich anatomii, wyników medycznych lub badań. Samodzielnie przygotuj po cztery odpowiedzi a–d, następnie sprawdź tok rozumowania w osobnym kluczu.

### Stacja 1. Trzy rzuty i suma

| Model C | x1 | x2 | x3 |
|---|---:|---:|---:|
| y1 | 1 | 2 | 0 |
| y2 | 3 | 1 | 1 |

a. Oblicz F w kolejności x1–x3. Dla każdej wartości wskaż, z których dwóch pól wybierasz maksimum. Nie dodawaj wartości kolumn, ponieważ F jest uproszczonym obrysem wysokości.

b. Oblicz S w kolejności y1–y2. Porównaj liczbę składowych F i S. Wytłumacz, dlaczego długości tych wektorów różnią się w prostokątnej siatce.

c. Przepisz T jako mapę zer i jedynek. Policz zajęte pola, a następnie N. Czy zajętych pól jest tyle, ile kostek? Wymień stosy, które powodują różnicę między tymi liczbami.

d. Kolega uznaje sumę F za liczbę kostek. Podaj tę sumę, porównaj ją z N i wyjaśnij różnicę. Zaproponuj jedno precyzyjne zdanie do podpisu pod widokiem F, by zapobiec takiemu myleniu wielkości.

### Stacja 2. Dwa podobne widoki, różny obrys

| Model D1 | x1 | x2 |
|---|---:|---:|
| y1 | 3 | 1 |
| y2 | 0 | 2 |

| Model D2 | x1 | x2 |
|---|---:|---:|
| y1 | 3 | 0 |
| y2 | 1 | 2 |

a. Oblicz F, S, T i N dla obydwu modeli. Osobno zaznacz, gdzie widok jest taki sam, a gdzie inny. Nie domyślaj się, w jaki sposób powstały modele.

b. Jeśli opisano jedynie F i S, czy można odróżnić D1 od D2? Przedstaw argument na podstawie konkretnych wektorów i wskaż, czego jeszcze potrzeba w ramach naszego modelu.

c. Czy równość liczby kostek pozwala jednoznacznie ustalić rozmieszczenie? Porównaj N oraz adresy pól z wartością 1 w D1/D2. Nie opisuj nieznanej zmiany w czasie, ponieważ porównujemy dwie hipotetyczne bryły.

d. Napisz po jednym zdaniu o zgodności i różnicy między modelami. Wymień konwencję T, żeby odbiorca wiedział, czy T jest pełną mapą wysokości, czy tylko obrysem zajętości.

### Stacja 3. Trzy rzuty i nadal niepełna odpowiedź

| Model E1 | x1 | x2 |
|---|---:|---:|
| y1 | 2 | 2 |
| y2 | 2 | 1 |

| Model E2 | x1 | x2 |
|---|---:|---:|
| y1 | 2 | 1 |
| y2 | 1 | 2 |

a. Oblicz F oraz S dla dwóch modeli. Czy jakakolwiek składowa różni się? Uzasadnij odpowiedź na podstawie maksymalnych wysokości, nie na podstawie wrażenia z rysunku.

b. Oblicz T i N. Stwierdź, jakie konkretne informacje utracił uproszczony obrys T. Czy liczba kostek jest identyczna dla E1 i E2?

c. Wymyśl jeszcze jeden model E3, który ma identyczne F,S,T jak E1 i E2, a inną liczbę kostek niż E1 i E2. Wszystkie wysokości mogą być 1 lub 2. Sprawdź każdy z trzech opisów oraz N.

d. Jeśli ktoś uzna, że trzy widoki zawsze pozwalają ustalić całą bryłę, przedstaw te przykłady jako kontrargument. Uwzględnij ograniczenie: dotyczy to tylko zdefiniowanych tutaj uproszczonych obrysów, nie całego fachowego rysunku technicznego zawierającego dodatkową informację.

### Stacja 4. Nieznana wysokość a puste pole

| Model U | x1 | x2 |
|---|---:|---:|
| y1 | 2 | ? |
| y2 | 1 | 1 |

Znak ? oznacza jedną nieodczytaną wysokość; wiadomo tylko, że dopuszczalne w tej zagadce są liczby 0,1,2. Nie utożsamiamy ? z 0.

a. Wypisz trzy znane wysokości, policz ich sumę, a pełne N oznacz jako nieznane. Które składowe F i S są jednoznaczne niezależnie od brakującego pola? Wyjaśnij swój wybór.

b. Dla każdego wariantu U-0, U-1, U-2 oblicz F, S, T i N. Zestaw je w tabeli i zaznacz wspólne oraz różne składowe. Nie traktuj tych wersji jako różnych rzeczywiście zaobserwowanych obiektów.

c. Jeżeli otrzymasz jedynie podpis F=(2,2), czy w ramach zadanych możliwości da się wskazać brakującą wysokość? A jeżeli F=(2,1)? Podaj uzasadnienie, nie wybierając wersji bez podanego dodatkowego zapisu.

d. Przygotuj ostrożny podpis do niepełnej mapy U: co wiadomo, jaka informacja nie została odczytana, które opisy zależą od niej, oraz jaką rolę mają warianty. Zaznacz, że to ograniczenia papierowej zagadki, nie sposób ustalania nieznanego stanu ciała.

### Stacja 5. Orientacja podpisu

| Model V | x1 | x2 | x3 |
|---|---:|---:|---:|
| y1 | 1 | 2 | 0 |
| y2 | 2 | 0 | 1 |

Opis F został drugi raz przepisany od prawej do lewej, a opis S od ostatniego wiersza do pierwszego. Nie przestawiono żadnej kostki; zmieniono tylko kolejność zapisu.

a. Oblicz poprawne F i S zgodnie z konwencją lekcji. Następnie zapisz ich odwrócone wersje. Który wektor pozostaje identyczny mimo odwrócenia, a który ujawnia zmianę kolejności?

b. Narysuj T w oryginalnym porządku. Zbuduj jego lustrzane przepisanie względem kolumn, pozostawiając kolejność wierszy. Czy obydwie tabelki zapisują tę samą geometrię pod tym samym podpisem osi? Wyjaśnij, co trzeba dopisać do odwróconej tabelki.

c. Oblicz N dla oryginalnego V oraz lustrzanej tabelki wysokości H (odwrócone kolumny). Dlaczego N jest niezmienne? Wskaż jedną wielkość zależną od orientacji i jedną niezależną w tym modelu.

d. Ułóż krótki czteroelementowy opis katalogowy V: definicja metody opisu (maksimum, obrys), kolejność osi, wyniki F/S/T, suma N. Nie twierdź, że zmiana widoku jest dowodem zmiany obiektu; przy różnicach sprawdź podpis, nie przypisuj przyczyny. Zakończ zdaniem, czego nie da się ustalić z samych uproszczonych widoków.

## 🌍 Źródła i materiały uzupełniające

- [ZPE, Kreślę, szkicuję, rysuję](https://zpe.gov.pl/a/kresle-szkicuje-rysuje-materialy-rysunkowe-i-sposob-ich-wykorzystania/Dd5JxK2V8?prevProjects=PCGLVPTF3), PL, publiczne materiały o rzutowaniu; strona identyfikuje ilustrację UMK CC BY 3.0, nie kopiujemy jej.
- [ZPE, Prosta przebijająca płaszczyznę](https://zpe.gov.pl/a/przeczytaj/DnZIY2FkT), PL, opis matematyczny rzutu prostokątnego.
- [NRICH, Building With Cubes](https://nrich.maths.org/problems/building-cubes), EN, edukacja przestrzenna, słownictwo relacji położenia. Nie kopiujemy zadania ani ilustracji.
- [Technika, Rzuty prostokątne](https://www.youtube.com/watch?v=t1ir_TWt69w), 08.04.2020, PL, odsyłacz do materiału edukacyjnego według metadanych.
- [Kanał Politechnika, Dokumentacja Techniczna – rzutowanie prostokątne bryły](https://www.youtube.com/watch?v=WkCmQ1sFGwY), 30.09.2024, PL, według opisu trzy rzuty przedmiotu.
- [Teach Engineering, Seeing All Sides: Orthographic Drawing](https://www.youtube.com/watch?v=X5QNaxTVW74), 22.03.2021, EN, opis edukacji o sześcianach i widokach. Nie odtwarzamy eksperymentów, nagrania ani muzyki, wyłącznie link.
- [Adriana explica!, Dimensioning Orthographic Views](https://www.youtube.com/watch?v=iYjRfJsNypA), 25.05.2021, publiczna metadana o wymiarowaniu rzutów, języka nagrania nie potwierdzono.

Publiczne strony i opisy zweryfikowano, nie odtwarzano wideo ani nie potwierdzono licencji do powielania. Nie korzystamy z obrazów źródłowych ani fragmentów nagrań. Brak trafnych potwierdzonych filmów CZ/RU/ZH w tym przebiegu. Wszystkie siatki i grafiki są autorskie; przed wykorzystaniem wymagana recenzja dydaktyczna. Nie są materiałem klinicznym.

## 🔄 Dalej

Otwórz [klucz](3_5_praktyka_rzuty_i_przesloniecie_klucz.md), wykonaj [12 pytań](3_5_praktyka_rzuty_i_przesloniecie_samosprawdzenie.md). Skorzystaj z opcjonalnego [H5P](../h5p/3_5_praktyka_rzuty_i_przesloniecie.h5p); jeśli animacja jest niedostępna, opis tekstowy wystarcza. Nie dokonano importu do Moodle, ćwiczenie nie trafia do ocen.

# 6.4 | 🌿 Pusta plansza i średnia: papierowy proces rozgałęziania

Samodzielny materiał formujący do modułu 6, powiązany z [tematem 6.4](../6_4_gruzlica_pluc.md) wyłącznie na poziomie ogólnego kształcenia matematycznego: rozróżniania reguły generowania kolejnych zbiorów, wartości oczekiwanej i niepewności co do pojedynczej realizacji. **Nie modelujemy zakażeń, chorób, rozmnażania organizmów, osób, kontaktów, środowiska, ekspozycji czy ryzyka medycznego.** Wszystkie symbole są fikcyjnymi kartonikami z abstrakcyjnej gry drukarskiej, pozbawionymi odpowiedników biologicznych. Nie ma danych zdrowotnych, parametrów rzeczywistych, procedur pomiaru ani interpretacji klinicznej. Nie przenosimy obliczeń na rzeczywiste problemy zdrowotne.

## 🎯 Efekty i organizacja nauki

Po wykonaniu stacji odróżnisz średnią liczbę znaków w pojedynczej abstrakcyjnej regule od prawdopodobieństwa powstania pustej planszy. Obliczysz kilka kolejnych wartości funkcji generującej dla skończonych etapów; pokażesz, dlaczego w różnych grach równe wartości oczekiwane nie narzucają równych szans na pusty arkusz. Rozróżnisz zdarzenie braku znaków w ustalonym etapie od braku znaków kiedykolwiek w całym późniejszym przebiegu. Wyjaśnisz znaczenie niezależnych reguł przypisanych kartom, porównasz model odrębnych linii z modelem wspólnego losu i uczciwie wskażesz, co zmienia się po wprowadzeniu nowej reguły w następnej rundzie.

Pracuj wyłącznie z podanymi fikcyjnymi tabelami. Przygotuj cztery arkusze i prosty rachunek ułamków. Nie musisz uruchamiać symulatora, tworzyć programu ani naprawdę losować. Przeczytaj rozwiązany przykład W, a następnie wykonaj cztery stacje. W każdej najpierw zapisuj równania i znaczenie liter, dopiero potem liczby. [Osobny klucz](6_4_praktyka_pusta_plansza_i_srednia_klucz.md) pomaga samodzielnie odnaleźć pomyłkę. [Samosprawdzenie](6_4_praktyka_pusta_plansza_i_srednia_samosprawdzenie.gift) zawiera dwanaście pytań z informacją zwrotną. Nie wykorzystujemy punktów, stopni ani progu zaliczenia.

## 🧠 Model gry znaków

Wymyślona pracownia projektuje serię arkuszy oznaczonych numerami 0,1,2,... W arkuszu początkowym jest jeden znak kwadratu. W każdym etapie każdy znak jest zastępowany pewną liczbą nowych kwadratów zgodnie z umowną regułą. Te znaki nie są kopiami dokumentu tożsamości, nie mają właścicieli, nie reprezentują organizmów. Jeśli reguła dla pojedynczego kwadratu przypisuje prawdopodobieństwo p_k liczbie k nowych kwadratów, suma p_k wynosi jeden. W modelu podstawowym reguła jest stała dla wszystkich etapów, a każdemu kwadratowi przypisujemy niezależny wynik tej samej fikcyjnej reguły. Odróżniamy założenie o niezależności od wyglądu rysunku. Papierowy diagram nie potwierdza niezależności; określa ją treść zadania.

Niech X oznacza liczbę znaków przypisanych pojedynczemu znakowi na następnej planszy. Jeżeli możliwe są liczby 0,1,2, to wartość oczekiwana m wynosi 0·p_0+1·p_1+2·p_2. Jest to średnia w rozkładzie modelowym, a nie liczba wymagana w każdej rundzie. Możliwa jest wartość ułamkowa m, chociaż na każdym arkuszu istnieje wyłącznie całkowita liczba znaków. Jeżeli Z_n oznacza wszystkie znaki w arkuszu n, to przy podanych założeniach i jednym znaku początkowym E[Z_n]=m^n. Wartość ta nie jest opisem pojedynczego arkusza, a sama znajomość średniej nie wyznacza rozkładu liczby znaków.

Inna własność: jeżeli plansza raz jest pusta, następna również jest pusta, bo w tej grze nie ma zewnętrznego dopływu. Pusty arkusz jest stanem pochłaniającym. Przy jednym znaku początkowym definiujemy q_n=P(Z_n=0). Znane q_0 wynosi zero. Aby znaleźć q_1, wystarczy znać p_0. Dla q_2 rozpatrujemy wszystkie możliwości pierwszego etapu: jeżeli nie wygenerował żadnego znaku, druga plansza również jest pusta; jeżeli pojawił się jeden znak, musi on wygenerować zero; jeżeli pojawiły się dwa, oba niezależnie muszą wygenerować zero.

Wygodnie wprowadzić funkcję generującą f(s)=p_0+p_1·s+p_2·s²+... . Dla skończonego zbioru możliwych liczb znaków jest to zwykły wielomian. Interpretujemy f(0)=p_0, przy czym wyraz stały nie wymaga obliczania potęgi 0⁰. Wartość f(1) musi wynosić jeden. Przy X=2 w pierwszym etapie pusta plansza po n+1 etapach oznacza pusty arkusz w obu niezależnych podgrach po n dalszych etapach. To dlatego ich wspólne prawdopodobieństwo wynosi q_n², a po uwzględnieniu wszystkich pierwszych możliwości otrzymujemy rekurencję q_(n+1)=f(q_n). Jest to konstrukcja **wyłącznie umownej gry**.

Kolejne q_n nie maleją, ponieważ pustka jest pochłaniająca: zdarzenie pustki w etapie n zawiera się w zdarzeniu pustki w etapie n+1. Ułamki są ograniczone od góry przez jeden, więc mają granicę q. Dla rozważanych wielomianów ciągłość daje q=f(q). Iteracja zaczynająca się od zera zmierza do najmniejszego rozwiązania tego równania w przedziale od zera do jeden. Dlaczego najmniejszego? Każdy punkt stały a z tego przedziału jest nie mniejszy od zera. Monotoniczność funkcji generującej zapewnia, że f(0)≤f(a)=a; powtarzając, każda iteracja pozostaje nie większa od a. Jej granica jest zatem sama rozwiązaniem, nie większym od każdego innego. Rozwiązanie równe jeden zawsze istnieje, lecz nie należy automatycznie go wybierać.

Pamiętaj o rozróżnieniu horyzontów: q_3 jest właściwością konkretnej trzeciej planszy w modelu. q jest granicą dla nieskończonego ciągu umownych rund, a nie tym samym co q_3 ani praktyczną prognozą. Nie oszacowano żadnej rzeczywistej wartości, nie przeprowadzono żadnego doświadczenia. Formalny model Galtona–Watsona opisany w materiałach Chicago, Illinois i Cambridge pozwala ćwiczyć te konstrukcje. Używamy tylko fikcyjnych papierowych zbiorów.

![Cztery panele: te same średnie przy innych regułach; rekurencja pustki; dwie odrębne linie i wspólny los; zmiana reguły w kolejnych etapach](6_4_praktyka_pusta_plansza_i_srednia.svg)

```mermaid
flowchart TD
 A["🔲 Jeden początkowy znak"] --> B["Reguła liczby nowych znaków"]
 B --> C["Oblicz m i f"]
 C --> D["q0 to zero"]
 D --> E["Kolejna wartość to f od poprzedniej"]
 E --> F{"Czy analizujemy skończoną planszę?"}
 F -->|Tak| G["Zapisz numer i q danego etapu"]
 F -->|Nie| H["Najmniejszy punkt stały tylko dla modelu stałego"]
```

Alternatywa tekstowa: z podanego rozkładu odczytaj dwa różne obiekty matematyczne, średnią m oraz funkcję generującą f. Zaczynając od niepustej planszy o jednym znaku, oblicz q_0, q_1, q_2,... . Przy stałej regule i niezależności granica jest najmniejszym punktem stałym. Wynik dla określonej planszy wymaga jej numeru; w grze ze zmiennymi regułami nie wolno bez uzasadnienia korzystać z jednej stałej funkcji.

## ✅ W. Przykład rozwiązany: stałe jeden i losowe zero albo dwa

Dwa warianty gry mają rozkłady J: zawsze dokładnie jeden nowy kwadrat; K: zero albo dwa, każde z prawdopodobieństwem 1/2. Oba mają m=1, zatem E[Z_n]=1. Nie oznacza to, że pojedyncza plansza ma zawsze jeden znak.

Dla J funkcja f_J(s)=s. Zaczynając od q_0=0, otrzymujemy q_n=0 dla każdego n. Każda plansza ma jeden znak. Dla K funkcja f_K(s)=(1+s²)/2. Pierwsze wartości to q_0=0, q_1=1/2, q_2=(1+1/4)/2=5/8. Następna to q_3=(1+25/64)/2=89/128. Jedno równanie f_K(s)=s prowadzi do (s−1)²=0, więc granica wynosi jeden. Dla J każdy s jest punktem stałym, najmniejszy jest zero. To pokazuje, dlaczego ogólne hasło o jednakowym wyniku dla wszystkich gier ze średnią jeden byłoby fałszywe: wariant J jest deterministycznym wyjątkiem.

| Model | m | q_1 | q_2 | q_3 | Granica q |
|---|---:|---:|---:|---:|---:|
| J | 1 | 0 | 0 | 0 | 0 |
| K | 1 | 1/2 | 5/8 | 89/128 | 1 |

Dla przykładowego n=2 w grze K zdarzenie „pusta plansza” składa się z przypadku bez znaków na pierwszej planszy (1/2) oraz przypadku dwóch znaków na pierwszej, z których oba dają pustkę w drugim etapie (1/2·1/4). Zdarzenia są rozłączne. Ich suma to 5/8, zgodnie z rekurencją. Dla kontroli można odtworzyć pełny rozkład Z_2: zero z 5/8, dwa z 1/4, cztery z 1/8, ponieważ przy dwóch znakach wyniki 0/2 z obu linii są niezależne. Średnia wynosi 0·5/8+2·1/4+4·1/8=1. Rzadziej spotykane niepuste arkusze mogą mieć więcej kwadratów; wciąż nie dowodzi to, że każdy arkusz musi zawierać tyle co średnia.

## 🧪 Stacja A. Jedna średnia, trzy różne funkcje

Katalog ma trzy reguły. W A zawsze tworzy się jeden nowy znak. W B rozkład liczby nowych znaków to 0 z wagą 1/2 i 2 z wagą 1/2. W C rozkład to 0 z wagą 2/3 i 3 z wagą 1/3. Założenia niezależności i stałości dotyczą wszystkich trzech wariantów. Start to pojedynczy znak.

A1. Wyznacz m dla każdej reguły oraz wartość E[Z_2] i E[Z_3]. Zapisz wyniki w tabeli i zaznacz, że są to wartości oczekiwane, nie gwarantowane liczby znaków. Porównaj sytuację A z C: czy wartości dopuszczalne na pierwszej planszy są takie same?

A2. Zapisz funkcje generujące f_A, f_B i f_C. Sprawdź, czy każda przy argumencie jeden daje jeden oraz czy f(0) jest zgodne z wartością p_0. Wyjaśnij własnymi słowami, dlaczego nie wolno zamiast potęgi trzeciej w C wstawić współczynnika trzy razy s. Wskaż, której wielkości dotyczy współczynnik trzy w obliczeniu średniej.

A3. Oblicz q_1 i q_2 dla każdej reguły. Dla C zachowaj ułamek i pokaż, z jakich rozłącznych przypadków składa się pustka na drugiej planszy. Narysuj jedną gałąź bez nowych znaków i drugą z trzema niezależnymi liniami; nie rysuj historii rzeczywistych ludzi ani organizmów.

A4. Porównaj B oraz C w drugim etapie przez dokładne porównanie ułamków. Czy przy tej samej wartości oczekiwanej jedna gra częściej daje pustą planszę w tym etapie? Uzasadnij odpowiedź rachunkiem, nie podobieństwem rysunku.

A5. Oblicz, jaka byłaby średnia liczba znaków na pierwszej planszy pod warunkiem, że jest niepusta, dla A, B i C. Zapisz również udział niepustych plansz. Pokaż, jak większa liczba znaków w rzadszych niepustych arkuszach może dać tę samą średnią całkowitą. Nie myl średniej dla warunku „niepusta” z wartością dla całego katalogu.

A6. Wymyśl czwartą regułę, w której zawsze występuje zero albo cztery znaki, o średniej równej jeden. Podaj oba prawdopodobieństwa, funkcję generującą i q_1. Zredaguj krótkie zdanie pod porównaniem czterech wariantów, które pozostaje prawdziwe także wówczas, gdy jeden z nich w każdej realizacji ma zawsze jeden znak.

## 🧪 Stacja B. Granica to nie pierwsza liczba

Wariant D ma rozkład 0 z prawdopodobieństwem 1/4, 2 z prawdopodobieństwem 3/4. Wariant E ma rozkład 1 z prawdopodobieństwem 1/2, 2 z prawdopodobieństwem 1/2. Zaczynamy od jednego znaku, stosujemy stałą regułę i niezależność. Niech horyzontem będzie numer planszy, a nie rzeczywisty czas.

B1. Wyznacz m i funkcję generującą dla obu wariantów. Następnie wypisz wartości oczekiwane Z_1, Z_2 i Z_3. Czy z dokładnie równych średnich da się przewidzieć, że oba warianty mają identyczne q_1? Pokaż rachunek.

B2. Dla D oblicz q_1, q_2, q_3 w postaci ułamków. Jeżeli trzecia wartość ma duży mianownik, zapisz ją dokładnie jako wyrażenie z kwadratem poprzedniego ułamka. Zaznacz, które zdarzenie jest zawarte w którym, jeżeli plansza n jest pusta.

B3. Rozwiąż równanie f_D(s)=s, a następnie uzasadnij wybór najmniejszego rozwiązania od zera do jeden. Sprawdź przez podstawienie oba rozwiązania, nie traktując ich jako dwóch liczb właściwych jednemu i temu samemu rozpoczęciu procesu. Obok każdej wpisz, czy jest punktem stałym, a następnie wskaż, która odpowiada iteracji od zera.

B4. Dla E wyjaśnij, czemu q_n wynosi zero dla każdego skończonego n. Oblicz granicę bez wykonywania wielu iteracji. Porównaj z D mimo identycznej wartości m. Wskaż konkretny składnik rozkładu, którego obecność odróżnia wariant D od E.

B5. Przeczytaj zdanie redaktora „q_1 równe jednej czwartej oznacza dokładnie jedną czwartą dla całego późniejszego ciągu plansz”. Popraw to zdanie, odróżniając q_1, q_2 i granicę. Podaj dwie wartości liczbowo i nazwij odpowiadające im zdarzenia. W tym celu nie musisz tworzyć nowych założeń o grze.

B6. Zaproponuj odpowiedni podpis do osi diagramu q_n. Oś pozioma opisuje wyłącznie całkowity indeks planszy; oś pionowa jest prawdopodobieństwem w modelu D. Dlaczego gładka linia pomiędzy kolejnymi punktami może być tylko ilustracją graficzną, a nie dowodem, że zdefiniowano proces w pośrednich etapach ułamkowych?

## 🧪 Stacja C. Kilka znaków początkowych

W nowym opisie katalog ma początkowo dwa znaki. Reguła K z przykładu W obowiązuje każdą linię. Rozważamy dwa światy. W I wszystkie decyzje dotyczące tworzenia znaków w obu liniach są niezależne. W S obie początkowe linie mają wspólny zapis reguły, a ich całe historie są identycznymi kopiami pod względem liczby nowych znaków. Każda linia osobno zachowuje prawo K. Te dwie konstrukcje są jawnie podane, nie wywnioskowane z fotografii.

C1. Oblicz prawdopodobieństwo pustej planszy na etapie pierwszym dla I i S. W I wypisz cztery możliwości pary wyników 0 lub 2 przy równych prawdopodobieństwach. W S wskaż, które pary są niemożliwe według podanej konstrukcji. Porównaj sumę znaków w każdej możliwej parze.

C2. Wyznacz wartość oczekiwaną całego Z_1 w I oraz S. Obie wartości otrzymasz przez dodanie średnich obu linii. Zbadaj, czy ta operacja wykorzystuje niezależność. Osobno zaznacz, która operacja w C1 zależała od niezależności.

C3. W etapie drugim prawo jednej linii to q_2=5/8. Oblicz prawdopodobieństwo pustego wspólnego arkusza w I i S. Zapisz dokładny ułamek dla I i porównaj go z q_2 pojedynczej linii. Uzasadnij, dlaczego przy dwóch liniach nie wystarcza dodanie dwóch liczb q_2: interesuje nas wspólna nieobecność znaków, nie oczekiwana liczba pustych linii.

C4. Przy trzech niezależnych początkowych znakach oblicz odpowiednią wartość q_2 dla całego arkusza. Zastanów się, jaką informację daje liczba początkowych znaków, a jakiej nie daje bez dodatkowego założenia o relacji między liniami. Napisz, którą potęgę zastosujesz tylko w określonym modelu.

C5. Konstruktor podaje jedynie dwa marginalne prawa, każde z prawdopodobieństwem pustki 5/8, ale nie mówi nic o zależności. Podaj górną i dolną granicę wspólnej pustki, korzystając z faktu, że prawdopodobieństwo przecięcia nie może przekroczyć mniejszej z wartości marginalnych, a suma dwóch zdarzeń po odjęciu przecięcia nie przekracza jedności. Sprawdź, czy wartości I i S mieszczą się w tych granicach.

C6. Przygotuj krótką notatkę do fikcyjnej instrukcji gry, rozróżniając początkową liczbę znaków, identyczne marginalne prawo oraz relację między liniami. Nie twierdź, że brak deklaracji niezależności oznacza zależność doskonałą; opisz obie konstrukcje jako jawne przypadki alternatywne.

## 🧪 Stacja D. Zmiana reguły między planszami

Ostatnia gra nie ma jednej funkcji na wszystkie etapy. Pierwszy zapis D1 wykorzystuje regułę U: 0 z prawdopodobieństwem 1/2, 2 z prawdopodobieństwem 1/2. Drugi zapis D2 wykorzystuje regułę V: dokładnie jeden z prawdopodobieństwem 1/2 lub dwa z prawdopodobieństwem 1/2. W obu przypadkach linie w danym etapie są niezależne. Porównujemy katalog UV, gdzie pierwszy etap stosuje U, drugi V, z katalogiem VU, gdzie kolejność jest odwrotna.

D1. Zapisz funkcje f_U(s) i f_V(s), wartości m_U i m_V. Wyznacz oczekiwaną liczbę znaków po dwóch etapach dla obu porządków, zaczynając od jednego znaku. Czy identyczny iloczyn średnich informuje o identycznym prawdopodobieństwie pustej planszy?

D2. Dla UV oblicz q_1 i q_2 z definicji, rozpatrując najpierw liczbę znaków przypisaną etapowi U. Jeżeli pierwszy arkusz jest pusty, drugi pozostaje pusty. Jeżeli pierwszy ma dwa znaki, czy reguła V może stworzyć pustą planszę? Pokaż to także przez f_U(f_V(0)).

D3. Dla VU rozpisz dwa możliwe pierwsze wyniki V, a następnie prawdopodobieństwa pustej planszy po U, warunkowe wobec każdego pierwszego wyniku. Oblicz sumę ważoną i sprawdź przez f_V(f_U(0)). Zwróć uwagę, że w formule funkcja pierwszego etapu jest funkcją zewnętrzną. Wynika to z warunkowania na liczbę znaków pierwszej planszy.

D4. Redaktor mówi „obie gry stosują dokładnie te same reguły, więc końcowe rozkłady są takie same”. Oceń to twierdzenie na podstawie q_2, nie potrzebujesz pełnego rozkładu wszystkich wyników. Gdyby dwie funkcje były identyczne w obu etapach, sama zamiana ich kolejności nie wprowadziłaby zmiany. Wyjaśnij, czemu w podanym przykładzie zachodzi inna sytuacja.

D5. Po etapie drugim plan gry się kończy, dalszych reguł nie określono. Czy można obliczyć prawdopodobieństwo pustki w etapie trzecim, podając jedną z dwóch wcześniejszych funkcji jako stałą? Zaproponuj dwie różne hipotetyczne kontynuacje dla UV: w jednej każdy istniejący znak zawsze tworzy jeden nowy, w drugiej każdy zawsze tworzy zero nowych. Podaj obie wartości q_3 jako wynik warunkowy, nie obserwację.

D6. Sporządź podpis dla dwóch wykresów UV i VU: identyczne m dla dwóch etapów łącznie, inne q_2, zakres zdefiniowany do planszy 2. Dopisz ostrzeżenie przed użyciem równania jednej stałej funkcji do wyznaczania granicy bez podanego dalszego prawa. Nie przechodzimy od abstrakcyjnej gry do modeli rzeczywistych.

## 🎬 H5P

[Animowana infografika H5P](../h5p/6_4_praktyka_pusta_plansza_i_srednia.h5p) zawiera cztery hotspoty, cztery fazy odsłaniania z własnymi obrazami, niemą animację GIF 300×160 (cztery klatki po 1,8 sekundy, bez pętli), tekstową alternatywę i trzy pytania z feedback. Kliknij interesujący obszar lub przejdź kolejno przez porównanie reguł, punkt stały, wspólną pustkę i zmienny porządek etapów. Oglądanie GIF nie jest wymagane, wszystkie informacje dostępne są w alternatywie tekstowej oraz nieruchomej planszy. Pakiet treści statycznie zweryfikowano według lokalnego wzorca; nie importowano go i nie sprawdzano renderu ani obsługi klawiaturą w Moodle.

## 📚 Źródła i multimedia

Źródła matematyczne, na podstawie których przygotowano oryginalną grę: [Steve Lalley, University of Chicago, Branching Processes](https://galton.uchicago.edu/~lalley/Courses/312/Branching.pdf), EN, publiczne notatki bez potwierdzonej licencji do przedruku; [University of Illinois, Applied Stochastic Processes, lecture 24](https://psdey.web.illinois.edu/MATH466SP24/lec24.pdf), EN, 2024; [Cambridge, Probability, rozdział 14 Branching processes](https://www.statslab.cam.ac.uk/~jrn10/Lectures/p.pdf), EN, data PDF niepodana. Te źródła uzasadniają formalną rekurencję i wartość oczekiwaną, nie są instrukcjami medycznymi.

Publiczne metadane dydaktyczne, bez odtwarzania lub kopiowania multimediów, licencje do ponownego użycia niepotwierdzone:
1. Professor Lanchier, The probability channel, [Galton-Watson branching processes](https://www.youtube.com/watch?v=WclduSp4QFc), EN, 25.06.2024, wykład matematyczny z funkcją generującą.
2. Dr S. Dharmaraja, IIT Delhi/NPTEL, [Mod-09 Lec-01 Galton-Watson Process](https://www.youtube.com/watch?v=nHllRxAfwDM), EN, 20.06.2013; także [oficjalna strona wykładu NPTEL](https://nptel.ac.in/courses/111102014/lesson/73098).
3. Kanał DrBrainWalton, [Branching Processes and Probability Generating Functions](https://www.youtube.com/watch?v=lkC_tZo7T94), EN, 15.02.2014, opis kursu JMU; metadane wyszukiwania dostępne, bezpośrednia strona niedostępna w odczycie, możliwość odtworzenia niepotwierdzona.
4. Tóth Imre Péter, BME, [Sztochasztika 2024 ősz](https://math.bme.hu/~mogy/oktatas/VillamosMSc_Sztoch/VillamosMSc_Sztoch_2024osz.html), HU, jesień 2024, katalog wykładów 017–019 o procesach rozgałęziania; nagrania linkowane przez SharePoint, dostęp może wymagać uprawnień, nie otwierano ich. 

Nie pobieraj ani nie przekazuj dalej nagrań bez właściwej licencji. Wszystkie ilustracje i zadania w niniejszym dodatku są autorskie; używamy wyłącznie abstrakcyjnej matematyki papierowych znaków.

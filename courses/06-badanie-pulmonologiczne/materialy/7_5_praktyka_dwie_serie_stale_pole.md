# 7.5. Dwie serie papierowe i stałe pole 📊

**Samodzielny materiał formujący, nieoceniany**, uzupełniający [7.5 Choroby ściany klatki piersiowej i mięśni oddechowych](../7_5_choroby_sciany_klatki_piersiowej_i_miesni_oddechowych.md) wyłącznie w zakresie krytycznego czytania informacji o dwóch odmiennie zdefiniowanych relacjach. Wszystkie liczby, indeksy i pola są wymyślonymi znakami na gotowych kartkach. Nie reprezentują sił, obciążeń, odkształceń, materiałów, mechaniki ciała, pacjentów, urządzeń ani pomiarów. Żadne zadanie nie jest instrukcją badania lub działania na obiekcie rzeczywistym.

## 1. Cel i organizacja

Po tym warsztacie potrafisz odczytać z opisu, które z dwóch pól X i Y jest umownie stałe w danej serii i które podlega porównaniu. Oddzielisz obliczanie ilorazu Y/X od obliczania odwrotnego ilorazu X/Y z tego samego wiersza, a także od porównania ilorazów pochodzących z dwóch różnych serii. Rozpoznasz, dlaczego identyczny kształt listy liczb nie identyfikuje tego, jakie pole pozostawiono niezmienne. Nauczysz się odróżniać warunek zadany dla całej planszy, stałość wartości w dostępnych wierszach oraz niepełną informację. Wykonasz konkretne kontrprzykłady, zamiast stosować regułę odwrotności poza jej dziedziną.

Pracuj wyłącznie na podanych tabelach. Wszystkie pary liczb wydrukowano wcześniej. Nie wybieraj ich jako parametrów jakiegokolwiek rzeczywistego doświadczenia, nie modeluj fizycznej pracy obiektów. Oznacz literami S, W, O trzy statusy: zadane stałe pole, zmienne pole opisane w tabeli, odczyt poszczególnego wiersza. W osobnej kolumnie zapisuj symbol R, gdy prezentujesz iloraz obliczony z odczytu, i znak „?”, jeżeli brakuje którejś liczby. Najpierw wykonaj rozwiązany przykład, później cztery stacje. W każdej stacji zachowaj oznaczenie serii obok indeksu wiersza. Indeksy to tylko numery kolejności w papierowej grze, nie sekundy ani rzeczywisty czas.

## 2. Teoria w czterech krokach

### 2.1. Dwie umowy o zapisie

W pierwszej fikcyjnej umowie C autor mówi, że wszystkie wiersze mają to samo pole X. Za to Y może zmieniać się między wierszami. W drugiej umowie R autor mówi, że stałe pozostaje Y, natomiast X może się zmieniać. W obu tabelach występują te same nazwy pól, lecz różna jest rola każdej kolumny. Zaznaczamy to wyraźnie przed czytaniem liczb, ponieważ zdanie „wartość wzrosła o dwa” ma różne znaczenie, zależnie od tego, którego pola dotyczy.

W literaturze matematycznej i historii nauki rozróżnienie dwóch odmiennych warunków porównania pojawia się m.in. w pojęciach pełzania i relaksacji. Ich rzeczywiste definicje należą do mechaniki materiałów, a nie do niniejszej łamigłówki. W tym kursie korzystamy wyłącznie z abstrakcyjnego schematu logicznego: nie można zamienić miejscami dwóch warunków, zachowując automatycznie wszystkie wnioski. Nie definiujemy badań, nie przykładamy sił ani nie interpretujemy organizmu. Właściwe zastosowania pojęć fizycznych obejmują dalsze zależności, których nie kodujemy w papierowych symbolach.

### 2.2. Ilorazy w pojedynczym wierszu

W naszych tabelach X i Y są dodatnimi liczbami umownymi, chyba że wyraźnie podano odrębną kartę z zerem lub brakującym polem. Definiujemy dwa ilorazy:

- Q=Y/X, o ile X≠0;
- K=X/Y, o ile Y≠0.

Gdy w **tym samym wierszu** obie liczby są niezerowe, Q·K=1. Dowód jest prosty: Y/X pomnożone przez X/Y skraca się do jedności. To własność arytmetyczna danej pary, a nie wynik dodatkowego odczytu. Jeżeli w wierszu X=0, Y>0, Q jest niezdefiniowane, choć K=0. Jeżeli Y=0, X>0, K jest niezdefiniowane, choć Q=0. Nie traktujemy dwóch możliwych typów zera jako tej samej sytuacji.

Teraz wprowadźmy indeksy i nazwy serii. Niech Q_C(n) oznacza Y/X w n-tym wierszu serii C, a K_R(n) oznacza X/Y w n-tym wierszu odrębnej serii R. Nawet przy równych indeksach n nie ma powodu, by te dwa wyrażenia były odwrotnościami. Mają bowiem różne pary liczb licznika i mianownika. Wspólny numer wiersza nie czyni z dwóch wierszy jednego odczytu. Iloczyn może wynosić 1 w jednej chwili, a inną liczbę w kolejnej. Jeżeli Q_C i K_R przypadkowo są odwrotnościami w kilku miejscach, nadal nie oznacza to identyczności definicji obu umów.

| Zapis | Co wolno stwierdzić |
|---|---|
| Q_C(n)·K_C(n) | jedność dla niezerowego X,Y w tym samym wierszu C |
| Q_R(n)·K_R(n) | jedność dla niezerowego X,Y w tym samym wierszu R |
| Q_C(n)·K_R(n) | wynik zależny od obu par, bez ogólnej reguły jedności |

W specjalistycznej literaturze o zależnościach lepkosprężystych istnieją dodatkowe relacje pomiędzy funkcjami odpowiedzi, ale nie są one prostą regułą odwracania dwóch niezależnych list punkt po punkcie. Nasza pracownia nie odtwarza tych funkcji ani modeli, jedynie wykorzystuje logiczną różnicę między odwrotnością jednej pary a relacją różnych warunków.

### 2.3. Stałość zadana i stałość odczytana

Jeżeli autor karty C jawnie podał, że X ma wynosić 4 we wszystkich czterech wierszach, możemy kontrolować zgodność wpisów z tą umową. Jeśli czwarty wpis ma X=5, wykrywamy niezgodność, nie wiemy jednak z samej tablicy, dlaczego powstała. Nie poprawiamy samowolnie X na 4 ani nie uznajemy ostatniego wiersza za pełnoprawną kontynuację tej samej umowy. Możemy zachować odczyt wraz z adnotacją o niespójności.

Czym innym jest sytuacja, gdy autor nie określił stałego pola i widzimy w dwóch wierszach tę samą wartość X. Możemy stwierdzić, że te dwa dostępne odczyty są równe. Nie dowodzi to formalnej reguły obowiązującej dla niewidocznych wierszy. Równość w konkretnej tabeli jest faktem, a umowa o stałym polu jest warunkiem opisu. Jeżeli obydwie kolumny są stałe we wszystkich dostępnych wierszach, sam odczyt jest zgodny zarówno z umową C, jak i z umową R. Nie wybieramy jednej z nich bez dokumentacji.

### 2.4. Przepisanie nazw i przeliczenie liczb

Prawidłowe przestawienie kolumn w tabeli nie zmienia tego, co zapisano w danej parze. Jeśli nagłówki podążają za danymi, pozostaje ta sama umowa i te same ilorazy. Jeżeli zmienimy jedynie znaczenie nazw X i Y, zmienimy definicję Q i K — ich role zamienią się w obrębie tego wiersza. W nowej wersji trzeba jednak spójnie opisać, które pole jest umownie stałe. Nie możemy używać starego podpisu C z zamienioną definicją pól.

Z kolei pomnożenie X przez dodatnią liczbę a i Y przez dodatnią liczbę b zmienia Q na bQ/a i K na aK/b. W tym samym wierszu iloczyn pozostaje 1. Jeżeli dwie serie mają odmienne konwencje zapisu, porównanie ich liczb wymaga ujawnienia tej różnicy. W ćwiczeniu nie dobieramy żadnych rzeczywistych jednostek i nie przeliczamy parametrów fizycznych; są to wyłącznie wskazane przez autora operacje na liczbach.

![Dwie serie: w C stałe X i rosnące Y, w R stałe Y i malejące X, ilorazy tej samej pary i odrębnej pary](7_5_praktyka_dwie_serie_stale_pole.svg)

```mermaid
flowchart TD
 A["📄 ustal oznaczenie serii i indeks"] --> B{"Które pole jest zadane jako stałe?"}
 B --> C["C: X stałe, opisz Y"]
 B --> D["R: Y stałe, opisz X"]
 C --> E["Oblicz Y/X w danym wierszu"]
 D --> F["Oblicz X/Y w danym wierszu"]
 E --> G["🧭 porównanie różnych wierszy: nie zakładaj odwrotności"]
 F --> G
```

Alternatywa: najpierw ustalamy regułę opisu serii. Dopiero potem obliczamy iloraz z odpowiedniej pary wiersza. Porównanie różnych serii wymaga zachowania odrębnych par, nie podstawienia z jednej listy do drugiej bez uzasadnienia.

## 3. Rozwiązany przykład W

Dwie gotowe kartki mają następujące wartości:

| Indeks | X w C | Y w C | Q_C | X w R | Y w R | K_R | Q_C·K_R |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 2 | 4 | 2 | 2 | 4 | 1/2 | 1 |
| 1 | 2 | 6 | 3 | 1 | 4 | 1/4 | 3/4 |
| 2 | 2 | 8 | 4 | 1 | 4 | 1/4 | 1 |

Na C stałe X=2, na R stałe Y=4. W wierszu 1 pierwszego spisu Q_C=6/2=3 i K_C=2/6=1/3, a zatem Q_C·K_C=1. Wiersz 1 drugiego spisu ma K_R=1/4, ponieważ tam podano inną parę (1,4). Dlatego Q_C·K_R=3/4. Jedność z wierszy 0 i 2 nie wystarczy do uzasadnienia odwracalności całych serii. Zauważmy przy tym, że nie interpretujemy różnicy 3/4 jako właściwości materiału, organizmu ani jako wyniku badania. Jest jedynie iloczynem dwóch liczb z jawnie różnych par papierowych.

## 4. Stacje praktyczne 📝

### A. Od nazwy serii do ilorazu

Na planszy A wydawca zadeklarował C z X=3 i trzy wartości Y: 3,6,9. Na planszy B zadeklarował R z Y=6 i wartości X: 6,3,2. Indeksy wynoszą 0,1,2. Każdy wiersz jest osobnym zapisem, nie przekształcamy go w fizyczne działanie.

1. Wypisz całe pary (X,Y) obu serii, oznacz kolumnę z warunkiem stałości i kolumnę z odczytywanymi zmianami. Zapisz, które pole jest faktycznie takie samo między wierszami.
2. Oblicz Q oraz K w każdym z sześciu wierszy. Podaj iloczyn pary ilorazów z każdego tego samego wiersza i uzasadnij jedność.
3. Dla każdej wspólnej liczby indeksu oblicz Q_C·K_R. Czy wyniki są zawsze identyczne? Podaj konkretną parę wierszy, w której iloczyn odbiega od jedności albo wykaż, że w tym przykładzie wszystkie są równe.
4. Porównaj tę planszę z W. Czy nawet gdyby wszystkie iloczyny dwóch serii były równe 1, dowodziłoby to, że obie umowy są identyczne? Wskaż różnicę w polach X i Y oraz ich rolach.
5. Zmień tylko ostatni wpis X na planszy B z 2 na 1, zachowując stałe Y=6. Oblicz nowy K_R i nowy iloczyn dwóch serii w ostatnim wierszu. Co pozostaje prawdziwe o iloczynie w obrębie tej samej pary?
6. Przygotuj dwuzdaniowy podpis pod planszą: pierwsze zdanie o własności ilorazów z jednego wiersza, drugie o dwóch odrębnych seriach. Nie opisuj tego jako zmiany cech prawdziwego obiektu.

### B. Jednakowy wykres, inne pole

W planszy L: X=(2,2,2,2), Y=(1,2,3,4). W planszy M: X=(1,2,3,4), Y=(2,2,2,2). W obu tabela ma cztery indeksy. Autor L oznaczył C, autor M oznaczył R. Trzecia kartka N pokazuje tylko poziomą linię „2,2,2,2” bez nazwy pola i bez drugiej kolumny.

1. Które pole zmienia się w L i w M? Wskaż dokładnie, w której tablicy rośnie X, a w której Y. Wyjaśnij różnicę między samym ciągiem 1,2,3,4 a jego etykietą.
2. Oblicz Q_L i K_L oraz Q_M i K_M dla wszystkich indeksów. Które dwie listy wartości są identyczne? Wskaż też, które dwie listy są od nich odwrotne.
3. Czy identyczność Q_L i K_M oznacza, że Q i K są zawsze sobie równe niezależnie od serii? Zapisz dokładny warunek z L i M, który doprowadził w tym przypadku do identyczności, oraz jeden wiersz jako uzasadnienie.
4. Kartka N zawiera tylko stałą listę bez etykiety. Zaproponuj dwie jawnie hipotetyczne kompletacje zgodne z N, jedną typu C, jedną typu R. Czy z samej linii N można było wybrać konkretną umowę?
5. Uzupełnij dwa podpisy, z których jeden poprawnie nazywa serię L, a drugi omyłkowo przypisuje L nazwę R. Wyjaśnij, które pole obala drugi podpis przy podanej definicji R.
6. Zapisz własny wniosek, określając, jakie informacje mogłyby pomóc przypisać linię N do konkretnego pola bez zgadywania. Nie traktuj samej wizualnej regularności jako wystarczającego dowodu.

### C. Brak, zero i niezgodność

W planszy P autor umieścił opis C: X=4 na wszystkich czterech kartach. Odczyty przedstawiają (4,8), (4,?), (5,10), (4,0). W planszy Q nie ma deklaracji, które pole jest stałe. Odczyty: (3,6),(3,6),(?,6),(3,6). Prawdziwy status „?” nie jest znany.

1. Dla każdej pary P rozpoznaj, czy pola są zgodne z deklarowanym warunkiem stałości X. Wskaż niezgodny wiersz, ale zachowaj odczytaną liczbę. Czego nie wiemy o przyczynie niezgodności?
2. Oblicz Q i K w każdym wierszu P, gdzie ilorazy są określone z dostępnych pól. Rozróżnij wiersz z brakiem od wiersza z zerem. W którym przypadku tylko jeden iloraz jest niezdefiniowany względem jawnych liczb?
3. Dla wiersza (5,10) P oblicz ilorazy zgodnie z odczytem i zgodnie z hipotetyczną korektą X na 4. Czy którakolwiek korekta jest uzasadniona bez dodatkowego źródła? Zapisz obie wartości jako odrębne przypadki.
4. W planszy Q zaznacz, które zaobserwowane wartości X są równe, a które Y są znane. Czy można potwierdzić stałość X we wszystkich czterech wierszach? Czy obserwacja stałego Y wystarcza do ustalenia, że autor przyjął umowę R?
5. Zbuduj dwie możliwe pełne wersje Q: X brakujące równe 3 lub 4. W obu zachowaj Y=6. Oblicz w trzecim wierszu Q i K oraz pokaż, które zdanie o kompletnej stałości X rozróżnia te dwie wersje.
6. Napisz trzyzdaniową notę: o znanej wartości 0 w P, niezgodności w trzeciej parze P oraz nieodczytanym X w Q. Każdy problem wymaga innego opisu. Nie zmieniaj braku na zero tylko dlatego, że oba bywają zapisywane jako puste pole na wykresie.

### D. Konwencje zapisu i odrębne serie

Plansza U zawiera X=(2,2,2), Y=(4,6,8) i opis C. Plansza V jest jej przepisaniem z jawną nową konwencją: X'=2X, Y'=3Y. Plansza W ma zamienione znaczenia nazw X i Y, tj. X''=Y, Y''=X. Nie są to kolejne fazy jednego procesu: każda tablica to inny opis tych samych trzech fikcyjnych par.

1. Oblicz wartości Q_U,K_U. Następnie wypisz pełne pary dla V i oblicz Q_V,K_V. Jak zmienił się każdy iloraz, mimo że liczby w V powstały z tego samego opisu?
2. Sprawdź iloczyn Q_V·K_V w każdym wierszu i porównaj go z U. Która właściwość zachowała się mimo zmiany konwencji?
3. Oblicz Q_W,K_W. Wskaż, które pole w W jest stałe według nowej definicji. Czy wolno przepisać opis C bez wyjaśnienia zamiany nazw?
4. Porównaj Q_U z K_W; zauważ, że W powstało przez jawną zamianę nazw. Wyjaśnij, dlaczego ten wynik jest szczególną własnością zadanej operacji, nie ogólną relacją między dowolną serią C i dowolną R.
5. Dla n=1 (drugi wiersz) oblicz Q_U·K_V. Czy iloczyn jest równy 1 bez sprowadzenia liczb do tej samej konwencji? Wykonaj następnie kontrolę po odtworzeniu pierwotnych X,Y z V.
6. Sporządź podpis pod trzema tabelami. Opisz oddzielnie niezmienny indeks, zmianę liczbową konwencji w V, zamianę nazw w W oraz granicę przenoszenia prostych ilorazów pomiędzy odrębnymi kartami.

## 5. Źródła i materiały uzupełniające

- David Roylance, [Engineering Viscoelasticity](https://web.mit.edu/course/3/3.11/www/modules/visco.pdf), MIT, 2001, EN — kontekst pojęciowy różnicy między funkcjami zależnymi od odmiennych warunków. Nie odtwarzamy modeli mechanicznych, procedur ani parametrów.
- [Relations between Creep Compliance and Relaxation Modulus](https://zeus.plmsc.psu.edu/~manias/MatSE447/05_LinearViscoelasticity.pdf), Penn State, materiały akademickie, EN — relacja funkcji nie sprowadza się do prostej odwrotności punktowej. W ćwiczeniu wyłącznie arytmetyka na fikcyjnych parach.
- [Viscoelastic Behavior of Plastic Materials | 37/93](https://www.youtube.com/watch?v=HkwgS9sLq7U), Universitat Politècnica de València, ok. 2011, ES, publiczne metadane; kontekst terminologii, nie zadanie do odtworzenia działania.
- [Lec 25: Overview of Linear Viscoelastic Models](https://www.nptel.ac.in/courses/102106820/lesson/273082), NPTEL, Indie, EN, karta wykładu; data nagrania nieustalona, tylko kontekst pojęciowy.
- [Viscoelasticity: Mechanical Models and Polymer Behavior](https://graphsearch.epfl.ch/en/lecture/0_rq8apeio), EPFL, publiczna karta wykładu, EN, autor i data nagrania nieustalone w metadanych. Kontekst terminologii odmiennych funkcji, nie materiał do odtwarzania modeli.

Odnośniki i metadane sprawdzono 27.12.2026. Nagrania nie były odtwarzane, licencji ponownego użycia nie potwierdzono — tylko linki. Nie odtwarzamy eksperymentów, modeli materiałów, procesów mechanicznych lub klinicznych. Tabele, SVG i animacja są autorskimi abstrakcyjnymi schematami.

## 6. H5P i samosprawdzenie

[Pakiet H5P](../h5p/7_5_praktyka_dwie_serie_stale_pole.h5p): cztery hotspoty, cztery ręcznie przełączane plansze, oryginalny czteroklatkowy GIF (1,8 s na klatkę, bez zapętlenia), trzy pytania z feedback. Dostępny odpowiednik tekstowy pod animacją i w tabelach. Pakiet sprawdzono statycznie, bez importowania i potwierdzania renderu w Moodle. Zadania można rozwiązać bez obrazu ani animacji.

[Osobny klucz z rubryką samooceny](7_5_praktyka_dwie_serie_stale_pole_klucz.md), [12 pytań samosprawdzenia](7_5_praktyka_dwie_serie_stale_pole_samosprawdzenie.gift), nie jest to bank oceniania.

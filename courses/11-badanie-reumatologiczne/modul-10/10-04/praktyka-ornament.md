# 10.4. Pracownia pojęciowa: sieć, motyw i komórka elementarna

> Samodzielne, nieoceniane ćwiczenie uzupełniające pojęcia związane z punktem „Mikroskopia kryształów” w spisie treści modułu 10. Nie jest pełną lekcją diagnostyki zabiegowej. 

## 🎯 Zakres i efekty uczenia

Czy kwadratowy zewnętrzny obrys oznacza kwadratową strukturę powtarzania? Czy każde dwa najbliższe symbole są równoważne w strukturze? Czy większy prostokąt, którego kopie pokrywają wzór, dowodzi istnienia większej komórki prymitywnej? Te pytania pozwalają odróżnić kilka pojęć przestrzennych, które można mylić podczas czytania podręczników. Materiał dotyczy wyłącznie idealizowanych, całkowicie fikcyjnych ornamentów papierowych. Nie występują w nim tkanki, płyny, rzeczywiste kryształy, obrazy, próbki ani dane pacjentów. Nie uczymy pobierania materiału, przygotowywania preparatu, posługiwania się optyką, identyfikowania substancji, rozpoznawania choroby ani podejmowania jakiejkolwiek decyzji klinicznej. Nie stosujemy jednostek fizycznych. Wszystkie współrzędne są arbitralnymi jednostkami kratki. Ćwiczenie wymaga recenzji specjalisty przed zastosowaniem w rzeczywistym nauczaniu.

Po ukończeniu pracy potrafisz:

- opisać osobno regułę przesunięć i motyw fikcyjnego ornamentu;
- odróżnić zachowanie samych miejsc od zachowania rodzaju umieszczonego w nich symbolu;
- wskazać, kiedy dana komórka jest prymitywna, a kiedy wielokrotna względem zadanej idealnej sieci;
- uzasadnić brak jednego rozstrzygnięcia o całym wzorze na podstawie skończonego obrysu;
- napisać ograniczony wniosek matematyczny bez przypisywania papierowym cechom własności rzeczywistych materiałów.

## 1. Fundament: powtarzanie motywu nie jest samym motywem

International Union of Crystallography rozróżnia sieć, bazę prymitywną oraz komórkę zbudowaną na wektorach bazy. W pracowni użyjemy analogii dwuwymiarowej, dużo prostszej od opisu przestrzennego struktur krystalicznych. Sieć idealna jest tu nieskończonym zbiorem równoważnych punktów z regularnymi przesunięciami. Ustalenie równoważności punktów nie oznacza, że rysujemy w nich wszystkie pojedyncze znaki ornamentu. Punkt sieci jest abstrakcyjnym początkiem kopii, a nie konkretną cząstką. Motyw to kompletny układ znaków związany z każdym punktem sieci. Tę samą sieć można wypełnić rozmaitymi motywami, a taki sam motyw można powtarzać w różnych sieciach.

W szczególnym przypadku na płaszczyźnie punkty mają współrzędne postaci n·a + m·b, gdzie n i m są całkowite, a a i b to dwa niezależne wektory. Dla a=(2,0), b=(0,1) dostajemy siatkę punktów o pierwszej współrzędnej parzystej i drugiej dowolnej całkowitej. Z motywem zawierającym literę A w początku i B w przesunięciu (1,0) powstaje ornament o naprzemiennych kolumnach A i B. Gdy czysto geometrycznie zignorujemy litery, znaki zajmują wszystkie całkowite współrzędne. Nie znaczy to, że przesunięcie (1,0) zachowuje cały ornament: zamienia A z B. Przesunięcie (2,0) zachowuje zarówno miejsca, jak i litery.

| Pojęcie | Co opisuje | Czego nie przesądza |
|---|---|---|
| Sieć translacji | przesunięcia, które zachowują pełny idealny ornament | kształt i znaczenie każdego motywu |
| Motyw | zestaw znaków i ich położenia względne | odległości między początkami kopii bez podania sieci |
| Komórka | obszar powiązany z dwoma niezależnymi wektorami sieci | że obszar jest najmniejszy albo że jego obrys jest jedyny |
| Komórka prymitywna | obszar odpowiadający jednemu punktowi sieci, z uwzględnieniem wspólnych brzegów | że mieści tylko jeden dekoracyjny znak |
| Komórka wielokrotna | obszar powielający całkowitą liczbę komórek prymitywnych | że zmieniła się sieć lub motyw |
| Wycinek | skończona maska, w której pokazano część idealnej konstrukcji | co się dzieje poza wycinkiem |

W tym zadaniu oceniamy wyłącznie ornamenty zadane algebraicznie lub opisane słownie. Nie próbujemy odkrywać faktycznej struktury materii. Pojęcie komórki prymitywnej ma ścisłe znaczenie: jej wektory pozwalają opisać każdy punkt sieci przy użyciu współczynników całkowitych. W modelu prostokątnej siatki (2,0),(0,1) pole komórki wynosi 2 jednostki kwadratowe. Wektory (4,0),(0,1) również wyznaczają komórkę powtarzalnego ornamentu, ale obejmują dwa okresy poziome. Generują podzbiór punktów pierwotnej sieci, a nie wszystkie. To komórka wielokrotna o polu 4. 

Nie chodzi o to, że komórka musi być prostokątem. Wektory (2,0) i (2,1) także generują pierwotną sieć: pionowe przesunięcie (0,1) można zapisać jako różnicę tych dwóch wektorów. Pole równoległoboku wynosi nadal 2. Zmienia się opis, nie zestaw punktów. 

### Wspólny brzeg

W prostokącie, którego cztery narożniki są punktami sieci, każdy narożnik jest wspólny dla czterech sąsiednich kopii. W sumie cztery udziały po jednej czwartej dają jeden punkt. Punkt na otwartej krawędzi jest wspólny dla dwóch kopii, więc jego udział wynosi połowę. Wnętrze komórki nie jest współdzielone. To wyłącznie konwencja rachunkowa dla podziału całej płaszczyzny; kartka oczywiście nie dzieli fizycznych obiektów na ćwiartki. Jeżeli umowny punkt sieci jest opatrzony całym dwuelementowym motywem, przypisanie jednego punktu na komórkę prymitywną nie zmienia faktu, że motyw ma dwa znaki.

![Cztery aspekty ornamentu: punkty sieci, dwuznakowy motyw, komórka prymitywna i wielokrotna, dwa wycinki tego samego wzoru.](mapa.svg)

~~~mermaid
flowchart TD
 L["📐 Sieć: pełne translacje"] --> O["🧩 Idealny ornament"]
 M["🔷 Motyw: rodzaj i położenie znaków"] --> O
 L --> C["▱ Komórka prymitywna lub wielokrotna"]
 O --> W["▧ Skończony wycinek"]
~~~

Alternatywa tekstowa: sieć i motyw wspólnie określają ornament. To, jak wybrano komórkę, jest osobną decyzją opisu, a wycinek ogranicza tylko to, co pokazano. Powyższa mapa nie jest schematem działania przyrządu.

## 2. Rozwiązany przykład

Na papierze podano nieskończony ornament A/B. Każdy punkt sieci ma współrzędne (2n, m). Motyw składa się z A w (0,0) oraz B w (1,0) względem punktu sieci. 

Pytanie pierwsze: czy (1,0) jest translacją pełnego ornamentu? Nie, bo przesuwa wszystkie A na miejsca B, a znaki mają różne nazwy. Jest to translacja samego zbioru zajętych miejsc, bez zachowania etykiet. Pytanie drugie: czy (2,0) i (0,1) są translacjami? Tak; każda z nich zachowuje typ symbolu. 

Pytanie trzecie: porównaj komórki u=(2,0), v=(0,1) oraz U=(4,0), V=(0,1). Pierwsza generuje wszystkie (2n,m). Druga generuje (4n,m), więc nie obejmuje na przykład punktu (2,0), choć prostokąt da się powtarzać jako blok dwóch motywów. Pierwsza jest prymitywna, druga wielokrotna. Pole pierwszej to 2, drugiej 4. Komórka wielokrotna ma po dwa A i B w konwencji półotwartego prostokąta. Nie zmieniliśmy ani kolorów, ani odległości, jedynie opis.

Pytanie czwarte: autor wyciął z ornamentu trójkątny fragment. Czy sieć stała się trójkątna? Nie. W tym przykładzie znamy pełną regułę i wiemy, że maska nie zmienia wektorów translacji idealnego ornamentu. Gdybyśmy znali tylko wycinek i nie mieli podanej reguły, tego wniosku nie moglibyśmy uzyskać w drugą stronę. Na skończonym fragmencie różne idealne wzory mogą się zgadzać. 

Takie rozdzielenie czterech odpowiedzi jest celem pracowni. Nie przypisujemy znakom rzeczywistego składu, nie wnioskujemy o biologii, nie używamy obrazu do żadnych decyzji zdrowotnych.

## 3. Sześć stacji papierowych

### Stacja I — jeden motyw, różne wzory; jedna sieć, różne motywy

Wyobraź sobie trzy niezależne, idealizowane ornamenty. W P i Q tworzymy punkty (3n,2m). W P motyw to A w początku oraz B w przesunięciu (1,0). W Q motyw to A w początku oraz C w (0,1). W R punkty to (4n,2m), a motyw jest identyczny jak w P. Wszystkie współrzędne są liczbami z fikcyjnego papierowego układu.

Uzupełnij tabelę trzech par: P–Q, P–R, Q–R. Dla każdej zaznacz osobno „ta sama sieć?” i „ten sam motyw?”. Następnie wypisz współrzędne pierwszych dwóch motywów na linii y=0 oraz ich kopii na linii y=2, uwzględniając dodatkowy znak każdego motywu. Nie zmieniaj nazw symboli, ponieważ są częścią wzoru.

Narysuj po jednym prostokącie generującym każdą sieć. Podaj ich pola. Wyjaśnij, dlaczego równość pól P i Q nie oznacza identyczności ornamentów. Czy P i R różnią się liczbą symboli w jednym motywie? Czy w obu ich kopie występują równie często wzdłuż osi poziomej? Sformułuj wniosek, w którym każde „to samo” ma jawny przedmiot: sieć, motyw albo cały ornament. Nie używaj nazw rzeczywistych substancji.

### Stacja II — translacje pełnego układu, a nie jego szkieletu

Podano z góry idealny model: w każdej parzystej kolumnie x stoją litery A; w każdej nieparzystej kolumnie x stoją litery B. Każdy wiersz powtarza tę samą zasadę. Autor gwarantuje, że reguła obowiązuje dla wszystkich całkowitych współrzędnych. Nie jest to obserwacja fragmentu.

Sprawdź na symbolach pięć przesunięć: (1,0), (2,0), (0,1), (3,1), (-2,2). Wpisz dwie odpowiedzi w każdym wierszu: czy zachowuje zbiór zajętych miejsc oraz czy zachowuje wszystkie etykiety. Wystarczy sprawdzić, co dzieje się z parzystą i nieparzystą kolumną. Nie próbujemy tutaj odczytywać przesunięć z fotografii.

Rozważ drugi ornament, w którym wszystkie A i B zastąpiono identycznym znakiem X. Podaj translacje pełnego ornamentu dla drugiego modelu. Co stało się z motywem i jakie nowe przesunięcie stało się dopuszczalne? Następnie przywróć A i B, lecz zmień wyłącznie ozdobne kolory tła całej kartki. Jeżeli kolory nie należą do definicji znaków, czy wynik analizy translacji się zmieni? Jeżeli tak zdefiniowano tło jako część ornamentu, jakie dodatkowe informacje byłyby potrzebne? Rozdziel jawnie te dwa przypadki.

### Stacja III — prymitywna czy tylko powtarzalna?

Sieć jest z góry wyznaczona przez wszystkie punkty (2n,m). Porównaj cztery zestawy wektorów.

| Zestaw | Wektory |
|---|---|
| A | (2,0), (0,1) |
| B | (4,0), (0,1) |
| C | (2,1), (0,1) |
| D | (2,0), (0,2) |

Oblicz pole każdego równoległoboku jako bezwzględną wartość wyznacznika: dla wektorów (a,b), (c,d) jest to |ad-bc|. Wyniki pozostają jednostkami papieru. Czy wszystkie pary mają wektory należące do sieci? Czy każda para pozwala wygenerować każdy punkt sieci? Dla B znajdź konkretny punkt (2,0) i wyjaśnij, dlaczego nie jest całkowitą kombinacją jej wektorów. Dla D rozważ punkt (0,1). Dla C pokaż, jak otrzymać (2,0) za pomocą różnicy wektorów.

Podziel zestawy na dwa rodzaje komórek i zapisz argument, który jest niezależny od ich wizualnego kształtu. Czy C jest prymitywna, mimo że nie wyznacza prostokąta? Czy B jest dozwolonym prostokątem do grupowania wzoru, choć nie jest prymitywna? Podaj konkretną sytuację, w której dwa razy większe pole opisu nie zmienia ornamentu. Nie przedstawiaj wyniku jako cechy rzeczywistego kryształu.

### Stacja IV — wspólne narożniki a liczba znaków

W umownej sieci są punkty (2n,2m). Każdy punkt sieci reprezentuje jeden identyczny motyw z literami A, B i C. Rozpatrz prostokąt o narożnikach (0,0), (2,0), (2,2), (0,2). Następnie prostokąt o narożnikach (0,0), (4,0), (4,2), (0,2). 

W obu tabelach oddziel punkty znajdujące się w narożnikach, punkty na otwartych krawędziach i punkty w środku. Przydziel im odpowiednio udziały 1/4, 1/2 oraz 1. Dodaj udziały. W pierwszym prostokącie nie ma punktu na otwartej krawędzi, a w drugim dwa takie punkty leżą w połowie górnej i dolnej krawędzi. Ile efektywnie punktów sieci przypada na każdą komórkę?

Zapisz dwie osobne liczby: liczbę punktów sieci i liczbę znaków motywów przypisanych do komórki (z uwzględnieniem tej samej konwencji przydziału). Czy komórka prymitywna musi mieć tylko jeden symbol? Wyjaśnij, dlaczego liczenie czterech narożników bez uwzględnienia udziałów nie opisuje liczby punktów przypadających na komórkę. Narysuj cztery kopie pierwszego prostokąta spotykające się w jednym narożniku. Każda kopia przypisuje temu punktowi jedną czwartą; suma wynosi jeden. Karta jest wyłącznie ilustracją konwencji geometrycznej.

### Stacja V — obrys nie jest siecią

Poniższe dwa idealne ornamenty są podane jako reguły. Wzór F ma A dla każdego punktu o parzystym x, zaś B dla nieparzystego x. Wzór G powtarza poziomy ciąg A B A C o okresie 4. W obu przypadkach każdy całkowity wiersz y jest identyczny. Rozpatrujemy papierowy wycinek obejmujący wyłącznie kolumny x=0, 1, 2 i dwa wiersze.

Zapisz zawartość obu wycinków. Następnie dopisz obok treść brakującej kolumny x=3 w pełnym F i pełnym G. Czy wycinki są takie same? Czy reguły pełnego ornamentu są takie same? Podaj konkretną translację zachowującą F, która nie zachowuje G. Podkreśl, że kształt ramki w obu przypadkach jest prostokątny, chociaż reguły pełnej struktury są różne.

Wyobraź sobie ponadto trójkątną maskę nakładaną na pełny ornament F. Nie zmieniamy żadnego znaku F, a jedynie ograniczamy widoczne miejsce. Czy przestała obowiązywać jego podana reguła? Czy sam trójkątny obrys wycinka stanowi dowód o układzie translacji? Zapisz dwa zdania: pierwsze o znanej regule idealnej w tym zadaniu, drugie o sytuacji, w której znamy wyłącznie skończony wycinek. Nie proponuj sposobów badania materiału; skup się na logicznych granicach wniosku.

### Stacja VI — redakcja notatki pojęciowej

W podręczniku fikcyjnej wystawy cztery zdania brzmią:

1. „W komórce prymitywnej zawsze znajduje się jeden dekoracyjny znak.”
2. „Jeśli dwa rysunki mają identyczne pole prostokątnej ramki, mają tę samą sieć.”
3. „Ten sam zbiór zajętych miejsc gwarantuje te same translacje całego ornamentu.”
4. „Większa komórka oznacza nowy ornament.”

Dla każdego zdania wskaż pojęcia, które zostały utożsamione, a następnie użyj konkretnego kontrprzykładu z jednej z poprzednich stacji. Napisz poprawioną wersję każdego zdania. W trzecim zapisz różnicę między translacją miejsc i translacją zachowującą etykiety. W czwartym określ, kiedy powiększenie komórki jedynie grupuje całkowitą liczbę motywów.

Na koniec przygotuj cztery pola karty katalogowej dla wzoru ze stacji II: reguła translacji, motyw, przykład komórki prymitywnej, przykład komórki wielokrotnej. Piąte pole przeznacz na granice wniosku. Zapisz, dlaczego ćwiczenie nie mówi nic o składzie, właściwościach lub identyfikacji jakichkolwiek realnych materiałów. Porównaj kartę z rozwiązanym przykładem i sprawdź, czy podawane wektory, symbole i pola mają wyłącznie znaczenie umowne.

## 4. Słownik i samosprawdzenie

**Translacja** to przesunięcie wszystkich elementów o ten sam wektor. **Pełna równoważność** wymaga zachowania elementu z jego określonymi cechami w definicji ornamentu. **Baza prymitywna** pozwala wygenerować wszystkie punkty sieci kombinacjami całkowitymi. **Komórka wielokrotna** ma całkowitą wielokrotność pola komórki prymitywnej. **Motyw** jest powtarzanym układem, a nie samym miejscem jego umieszczenia. **Wycinek** to część idealnego wzoru. 

Otwórz [H5P: cztery pola ornamentu](ornament.h5p), jeśli pakiet jest dostępny na używanej platformie. Cztery etapy i punkty interaktywne pokazują sieć, motyw, komórkę i maskę; pytania mają własną informację zwrotną. Pakiet został sprawdzony statycznie, nie importowano go do Moodle. Tekstowa alternatywa jest już zawarta w tej lekcji oraz [kluczu](klucz-ornament.md). Wszystkie grafiki opracowano od podstaw, nie na podstawie obrazów próbek.

Podstawowe definicje: [IUCr — Direct lattice](https://dictionary.iucr.org/Direct_lattice), [Primitive basis](https://dictionary.iucr.org/Primitive_basis), [Primitive cell](https://dictionary.iucr.org/Primitive_cell), [Unit cell](https://dictionary.iucr.org/Unit_cell). Dodatkowe źródła i materiały znajdują się w [karcie mediów](media-ornament.md). To odniesienia do pojęć matematycznych i krystalograficznych, nie do diagnostyki. 

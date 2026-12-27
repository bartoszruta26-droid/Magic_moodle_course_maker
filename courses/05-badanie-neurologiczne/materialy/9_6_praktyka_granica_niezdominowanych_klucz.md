# 9.6. Granica niezdominowanych — klucz i informacja zwrotna 

To niezależna pomoc do samodzielnej pracy, nieoceniana punktowo. Przed lekturą spróbuj rozwiązać każdą stację. Jeśli błędna okazała się jedna relacja, wróć do dwóch pierwotnych pól zamiast zmieniać całą tabelę. Wszelkie dane są wymyślonymi znakami w katalogu teczek; nie odnosimy wyników do ludzi, sprawności, zdrowia, rzeczywistych badań ani zaleceń.

## 1. Katalog z remisem sumy

G dominuje I, ponieważ liczba kwadratów jest równa, a liczba kół większa o jeden. I dominuje J: ma o jeden kwadrat więcej przy równej liczbie kół. Wynika stąd również dominacja G nad J, której można dowieść bezpośrednio porównując oba pola. F kontra H daje konflikt: F przeważa w pierwszym polu, H w drugim. K i G mają po cztery kwadraty i koła, a więc identyczny profil bez ścisłej dominacji między nimi.

Niezdominowane są F, G, H i K. Profile odrębne to (7,1), (4,4) oraz (1,7). W raporcie katalogowym liczba opraw wynosi cztery, liczba odrębnych profili trzy. G i K mogą być różnymi kartami, a ich dwie wartości nie mówią nic o pozostałych właściwościach. Zatem nie wolno połączyć ich identyfikatorów bez odrębnej dokumentacji. Wykaz dominacji jest wystarczający do wykazania, iż I i J nie są na granicy, ale nie jest wystarczający do odtworzenia całego katalogu. 

F, G, H i K dają sumę osiem. F i G mają różne rozłożenie miejsc, a suma nie pokazuje, która karta daje przewagę w którym polu. Czytelnik potrzebuje oryginalnego zapisu (lub dodatkowej niezależnej informacji umożliwiającej jego jednoznaczne odzyskanie). Lepszy napis: „Cztery karty mają równą sumę według tej konwencji; zachowują trzy różne profile dwóch miejsc”. Nie używaj opisu „są identyczne”, ponieważ zmienia zakres twierdzenia.

**Sprawdź samodzielnie:** gdyby I miało jeszcze jedno koło, jego profil byłby równy G. Wtedy nie można byłoby usunąć I na podstawie ścisłej dominacji G. To samo rozumowanie obowiązuje niezależnie od nazwy wariantu. Jeśli wykluczyłeś I po zmianie tylko dlatego, że wcześniej było zdominowane, pomyliłeś poprzednią kartę z aktualnym wydaniem.

## 2. Zmiana katalogu bez zmiany kart

| Wydanie | Niezdominowane identyfikatory |
|---|---|
| Pierwsze | L, M, N |
| Drugie | L, N, O, P, Q |
| Trzecie | L, M, N, P |

W pierwszym wszystkie trzy profile mają konflikt korzyści: wzrost pierwszej współrzędnej oznacza w tym zestawie spadek drugiej. W drugim O i Q są lepsze od M w obu cechach. Ich tożsamy profil nie pozwala stwierdzić ścisłej przewagi jednego nad drugim. L zachowuje więcej kół niż O i Q, lecz mniej kwadratów, podobnie N zachowuje przewagę w kwadratach. P ma dziewięć kół w porównaniu z ośmioma L, lecz tylko jeden kwadrat w porównaniu z dwoma L. Brak dominacji P nad L i odwrotnie. Każdy z czterech różnych profili pozostających na granicy w drugim wydaniu ma co najmniej jedną przewagę względem każdego innego profilu na tej granicy (poza parą identycznych wpisów O i Q). 

W trzecim wydaniu M odzyskuje status niezdominowanej w tej dziedzinie, mimo że nadal zapisano pięć i pięć. Nie zmieniono oprawy; zmieniono katalog. Ważne jest wyraźne oznaczenie, że wycofano obie karty O i Q. Wycofanie tylko O pozostawiłoby Q, a M nadal byłaby względem tego katalogu zdominowana. Nazwa wydania jest więc istotnym składnikiem raportu.

Możliwe zdanie: „M w wydaniu pierwszym i trzecim jest niezdominowana, natomiast w drugim dominują ją O i Q; liczby M nie zostały skorygowane”. Nie pisz „M poprawiła się”, skoro nic nie wiadomo o nowej wartości którejkolwiek cechy. 

## 3. Jedna liczba i zależność od wag

| Karta | Równe wagi | Dwie na kwadrat | Dwie na koło |
|---|---:|---:|---:|
| R | 10 | 18 | 12 |
| S | 10 | 15 | 15 |
| T | 10 | 12 | 18 |
| U | 8 | 12 | 12 |

W pierwszej konwencji R, S i T remisują. W drugiej najwyższy wynik ma R. W trzeciej najwyższy wynik ma T. U jest zdominowana przez S, niezależnie od dodatnich wag. R i T mają wyższą sumę od U przy równych wagach, ale żadna z nich nie dominuje U, ponieważ obie mają jedno pole mniejsze niż odpowiednie pole U. Niezdominowane są R, S, T. Żadna ze zmian wag nie zmienia kart źródłowych ani relacji dominacji. 

Przy drugiej konwencji R ma wyższy wynik niż S, mimo że S zapewnia więcej miejsc na koła. To poprawny wynik obliczenia pod warunkiem przyjęcia dodatkowej reguły, a nie twierdzenie o wyższości R we wszystkich wymiarach. R ma o trzy miejsca więcej w jednym polu, trzy mniej w drugim. Nadana różnym polom waga przesądza o kierunku oceny sumy. W szczególności nie jest uzasadnione twierdzenie, że same liczby opisują rzeczywisty przelicznik kwadratu na koło. Taki przelicznik należałoby wprowadzić jawnie jako oddzielną konwencję. 

Rozróżnij też przewagę w sumie i równość w sumie. U i T remisują przy podwójnej wadze kwadratów, lecz U ma więcej kwadratów i mniej kół. To odrębne profile, mimo identycznej liczby końcowej. Dodatkowe obliczenie nie zastępuje źródłowej dwuwymiarowej informacji.

## 4. Niezdominowana karta nigdy nie wygrywa sumy

W ma cztery kwadraty i cztery koła. V ma dziesięć kół, ale zero kwadratów. X ma dziesięć kwadratów, ale zero kół. Wobec W oba skrajne warianty tracą w jednej cesze, więc żaden jej nie dominuje. Analogicznie W nie dominuje żadnego z nich. Wszystkie trzy karty są niezdominowane.

| Karta | Równe wagi | Dwie na kwadrat | Dwie na koło |
|---|---:|---:|---:|
| V | 10 | 10 | 20 |
| W | 8 | 12 | 12 |
| X | 10 | 20 | 10 |

Dla dowolnych dodatnich wag p i q wynik W wynosi cztery razy ich sumę. Oznacz większą wagę literą m. Obie wagi są nie większe od m, dlatego ich suma nie przekracza dwóch m. Wynik W nie przekracza ośmiu m. Jeżeli większą wagą jest p, X ma wynik dziesięć m; jeżeli większą wagą jest q, taki wynik uzyskuje V. Ponieważ m jest dodatnie, dziesięć m jest ściśle większe od ośmiu m. W nie może być maksymalizatorem żadnej takiej sumy. Nie wynika z tego, że w katalogu jest zbędna lub zdominowana. 

Można na papierze narysować prostą pomiędzy V i X. Jej środek miałby profil (5,5), który dominowałby W. Ale środek nie jest zapisanym wariantem w tym katalogu. Nie wolno dopisywać go jako istniejącej oprawy. Własność danego zbioru skończonego nie jest własnością zbioru poszerzonego o wszystkie hipotetyczne kombinacje. Jeżeli w innym modelu wolno byłoby dodać wariant (5,5), zmieniłaby się granica. Tego nie zakładamy.

Ta stacja wykazuje różnicę między zbiorem wszystkich niezdominowanych profili a podzbiorem tych, które maksymalizują dodatnią sumę ważoną. Nie jest to twierdzenie, że sumy ważone są zawsze niewłaściwe; ich znaczenie zależy od celu raportu. W katalogu zachowujemy W jako możliwość nieobjętą taką regułą maksymalizacji.

## 5. Niepełna karta

| Uzupełnienie kół Z | Relacja Y wobec Z | Relacja AA wobec Z | Niezdominowane |
|---|---|---|---|
| 2 | Y dominuje Z | konflikt | Y, AA |
| 4 | Y dominuje Z | konflikt | Y, AA |
| 9 | konflikt | Z dominuje AA | Y, Z |

Y ma sześć kwadratów, cztery koła i niezależnie od wariantu dominuje AB z pięcioma kwadratami oraz dwoma kołami. Przy wpisie Z równym dwa Z ma profil równy AB, więc oba są zdominowane przez Y. Przy wpisie cztery Z traci wobec Y w pierwszym polu, drugie jest równe. AA ma więcej kół i mniej kwadratów niż Z w tych dwóch wariantach. Przy dziewięciu kołach Z przewyższa AA w obu polach, lecz nie Y, która zachowuje przewagę w kwadratach. 

Warunek ogólny: Y dominuje Z wtedy, gdy wpis kół Z jest co najwyżej cztery; przewaga w kwadratach jest już ścisła. Przy wartości większej od czterech brak dominacji w obie strony między Z a Y. Porównanie Z z AA zależy od tego, czy wartość kół Z jest co najmniej osiem: wtedy Z ją dominuje. Jeśli jest mniejsza, ich przewagi się krzyżują. 

Przy nieznanym polu pojedynczy wniosek o niezdominowaniu Z nie jest uzasadniony. Można zachować jednoznaczny lokalny wniosek Y dominuje AB i warunkowe relacje w zależności od wpisu Z. Trzy przedstawione uzupełnienia są kontrprzykładami tezy, że brak nie może zmienić granicy. Nie dowodzą, że tylko takie liczby są możliwe. Gdy ktoś pozostawił pole puste, przepisanie go jako zera nie jest korektą dokumentu, lecz wymyśleniem nowej informacji.

## 6. Wybór cech i kierunków

W pełnym katalogu AE i AG mają identyczne profile (6,4,3), lecz nie dominują się ściśle. Każda z nich dominuje AC, bo pierwsze dwa pola są równe, a liczba kartek mniejsza, oraz AD, bo liczba kwadratów większa przy równej liczbie kół i kartek. AF ma mniej kwadratów, więcej kół i mniej kartek od AE/AG, więc nieporównywalność jest zachowana. Pełny zbiór niezdominowanych: AE, AF, AG.

Fragment AC, AD i AF bez trzeciego pola: AC dominuje AD, ponieważ ma więcej kwadratów i tyle samo kół. AF ma od AC więcej kół, mniej kwadratów. Granica zawiera AC i AF. Po dodaniu trzeciej cechy do tego fragmentu AC ma wobec AD więcej kwadratów, ale potrzebuje więcej kartek. AD z kolei ma więcej kwadratów niż AF, ale mniej kół i potrzebuje więcej kartek. AC też nie dominuje AF, a AF nie dominuje AC. Wszystkie trzy karty fragmentu są niezdominowane. Nie zmieniły się dotychczasowe wartości; zmieniła się dziedzina porównania. 

Przykładowy raport: „Porównano pięć kart w pełnym katalogu. Maksymalizowano obie liczby miejsc i minimalizowano umowną liczbę kartek. AE oraz AG dominują AC i AD w tych kierunkach. AF zachowuje konflikt cech względem AE i AG. Identyczność trójki liczb nie potwierdza identyczności obiektów ani nie ustanawia bezwarunkowego rankingu”. W wersji ograniczonej do fragmentu trzeba dokładnie wymienić jego członków i kierunki, żeby czytelnik nie uznał różnicy za błąd arytmetyczny. 

## Samoocena bez punktów

| Umiejętność | Już potrafię | Chcę powtórzyć |
|---|---|---|
| Wskazuję przewagę i równość każdej cechy | opisuję oba pola osobno | wracam do stacji 1 |
| Rozróżniam kartę, profil i granicę katalogu | zachowuję identyfikatory | wracam do stacji 2 |
| Rozpoznaję konwencję sumy | nie nazywam jej cechą obserwowaną | wracam do stacji 3 |
| Wyjaśniam kontrprzykład dla wszystkich dodatnich wag | potrafię użyć większej wagi | wracam do stacji 4 |
| Nie zastępuję brakującego pola zerem | podaję warunki | wracam do stacji 5 |
| Wskazuję kierunek i zakres porównania | opisuję zmianę dziedziny bez zmiany kart | wracam do stacji 6 |

Nie sumuj tych rubryk, nie ma progu zaliczenia. Po sprawdzeniu odpowiedzi zaproponuj nowy papierowy zestaw trzech kart, w którym wszystkie trzy profile są niezdominowane, a dwa mają tę samą sumę. Dopisz odrębną kartę zdominowaną przez dokładnie jedną z nich. Wyjaśnij rozwiązanie samemu sobie i zachowaj pełny zapis pól. Jeśli nie potrafisz zbudować przykładu, zacznij od par o przeciwnych przewagach i sprawdź każdy nowy wariant w obu kierunkach. Nie przenoś ćwiczenia na faktyczne rozstrzygnięcia dotyczące zdrowia, osób lub ich możliwości.

**Wersja tekstowa animacji:** kolejno widoczne są dwa pola każdej karty, para ze wspólną przewagą, trzy punkty których przewagi się krzyżują, następnie zaznaczenie dwóch arbitralnych konwencji sumy. Wszystkie informacje można uzyskać bez ruchu obrazu, w powyższych tabelach. Odpowiedzi do mapy: zachowaj oba pola, wykaż jedną ścisłą przewagę przy braku straty, wskaż wszystkie niezdominowane, jawnie oznacz wagi. Oryginalny GIF ma cztery fazy bez dźwięku; odtwarzanie w Moodle nie zostało sprawdzone.

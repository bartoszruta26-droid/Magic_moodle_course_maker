# 25.1 • Klucz samodzielny: wykrycie zmiany a rozstrzygnięcie

Nie jest to narzędzie do odtwarzania rzeczywistych danych ani wdrażania przepisów bezpieczeństwa. Odpowiedzi odnoszą się wyłącznie do fikcyjnych liter na kartkach. Najważniejsze jest uzasadnienie, które pola porównałeś, jaka lista obowiązuje i jaka granica liczby różnic została podana. Rozpoznanie niejednoznaczności jest wynikiem. Nie wpisuj żadnych informacji medycznych lub osobowych.

## A. Zgodność z listą i kandydaci

**A1.** Sześć par i ich odległości:

| Para | Odległość |
|---|---:|
| AAA — ABB | 2 |
| AAA — BAB | 2 |
| AAA — BBA | 2 |
| ABB — BAB | 2 |
| ABB — BBA | 2 |
| BAB — BBA | 2 |

Minimalna odległość D wynosi dwa. Zauważ, że wszystkie pary mają odmienny układ dwóch pozycji, a niekoniecznie odmienną całkowitą liczbę znaków. Rachunek polegał na porównywaniu tych samych numerów pól, nie na porządkowaniu liter alfabetycznie. Dwie różne kopie listy można opisać taką samą macierzą, jeżeli zawierają ten sam zbiór słów, niezależnie od kolejności ich wymienienia.

**A2.** AAB ma odległość jeden od AAA (pole 3), jeden od ABB (pole 2), jeden od BAB (pole 1) i trzy od BBA (pola 1,2,3). Nie należy do listy, lecz przy granicy jednej zmienionej pozycji ma trzech kandydatów. Nie wolno wybrać AAA tylko dlatego, że jako pierwsze występuje w katalogu. Zauważona zmiana jest zgodna z trzema różnymi możliwymi historiami. Zadanie nie zawiera dodatkowego warunku, który wyróżniałby jedną.

**A3.** ABB jest zgodny z C1. Od AAA dzielą go dwie różnice, więc przy najwyżej jednej zmianie początek AAA jest wykluczony. Przy granicy dwóch zmian jest możliwy. Ponadto od pozostałych różnych słów listy ABB również jest oddalony o dwa. Nie wolno utożsamić faktu, że ABB jest na liście, z pewnością, że zapis zawsze wyglądał ABB. Dopiero jawne ograniczenie pozwala rozważyć możliwe historie w modelu.

**A4.** W ABB jest jedna litera A, w BAB także jedna. Na pierwszym i drugim polu litery są różne, trzecie pole jest jednakowe. Odległość wynosi dwa. Histogram liter opisuje skład, ale usuwa pozycje. Zmienienie kolejności liter zachowując ich liczbę może zmienić d. Jeżeli uczestnik policzy jedynie różnicę liczby A, otrzyma zero; nie będzie to odległość Hamminga.

**A5.** Kopia identycznego słowa nie powiększa zbioru odrębnych słów i nie zmienia minimalnej odległości dwóch różnych elementów. Dopisanie AAB powoduje pojawienie się odległości jeden do AAA, ABB i BAB. D spada z dwóch do jednego; żadne dwa różne pełne słowa w tej długości nie mają odległości zero. Rozróżnij kopię istniejącego zapisu i rozszerzenie zbioru dopuszczalnych słów.

**A6.** „Otrzymany AAB nie należy do C1. Przy granicy jednej zmienionej pozycji zgodni kandydaci to AAA, ABB i BAB; brak rozstrzygnięcia”. Pierwsze zdanie odnosi się do bieżącego zapisu, drugie do modelu możliwej historii. Oba są prawdziwe pod zadanymi warunkami. Żadnego z kandydatów nie przypisujemy do realnej informacji, nie zastępujemy nim otrzymanego napisu.

## B. Rozstrzygnięcie zależne od ograniczenia

**B1.** AAAA i BBBB różnią się we wszystkich czterech polach, więc D=4. AAAB ma odległość jeden od AAAA i trzy od BBBB. Przy najwyżej jednej różnicy jest jeden kandydat, AAAA. Dla tej konkretnej kartki również przy najwyżej dwóch różnicach pozostaje tylko AAAA, ponieważ odległość trzy jest większa niż dwa. Nie dowodzi to jednak, że każdy zapis C2 będzie jednoznaczny dla granicy dwóch różnic. Szczególne zachowanie jednego napisu nie jest twierdzeniem o całej rodzinie.

**B2.** AABB jest oddalony o dwa pola od AAAA i o dwa od BBBB. Przy granicy dwóch oba są możliwe, przy granicy jednej żaden. Ten zapis przedstawia położenie pośrednie względem dwóch słów. Zwróć uwagę, że wykrycie niezgodności z katalogiem jest nadal możliwe, mimo że nie ma podstawy do wyboru jednego z dwóch kandydatów. W szczególności nie należy przy błędnej granicy t=1 automatycznie podnosić t i wybierać pierwszego zapisu.

**B3.** D=4 i t=1 dają nierówność 4>2, zatem przy tym ograniczeniu co najwyżej jeden kandydat może być zgodny z dowolnym odbieranym słowem. Dla t=2 warunek 4>4 nie jest spełniony. B1 przy dwóch różnicach jest nadal jednoznaczny, lecz B2 pokazuje, że nie ma ogólnej gwarancji. Znalezienie jednego kandydata po ręcznym sprawdzeniu konkretnego zapisu jest odrębnym faktem od dowodu, że dwa kandydaty nigdy nie będą mogły współistnieć.

**B4.** BBBA różni się od AAAA w trzech pierwszych polach, od BBBB tylko w ostatnim. Błędne założenie o najwyżej jednej zmianie wskazałoby BBBB, mimo że w opisie demonstracyjnym podano początek AAAA i trzy rzeczywiste różnice końcowe. To właśnie naruszenie założenia prowadzi do niewłaściwego wniosku. Gdy historia jest dana w zadaniu, nie zastępuj jej rachunkiem najbliższego napisu. W nieznanej historii również sama bliskość nie dowodzi poprawności przyjętej granicy.

**B5.** ABBA ma dwa B w środku, więc od AAAA dzielą ją dwie różnice, od BBBB również dwie (pierwsze i czwarte miejsce). Stara para AAAA i BBBB nadal ma odległość cztery, a nowy D wynosi dwa. Możliwy napis AABA jest oddalony o jedno pole od AAAA (trzecie) i o jedno od ABBA (drugie). Obie możliwości są zgodne z granicą jednej różnicy, chociaż AABA nie jest na liście. Wystarczy sprawdzić jedną parę o najmniejszej odległości, aby znaleźć kontrprzykład dla jednoznaczności.

**B6.** „W zamianach pozycyjnych tego modelu D wyznacza granicę, poniżej której dopuszczalne słowo nie zmieni się w inne dopuszczalne słowo. Jednoznaczność możliwego początku wymaga silniejszego ograniczenia: D>2t. Wynik dotyczy wyłącznie listy, długości, pozycji i podanej granicy”. Nie jest to zalecenie do wdrażania kodowania ani ocena rzeczywistych mechanizmów komunikacji.

## C. Brakująca litera to nie potwierdzona zgodność

**C1.** W AAA? brak znajduje się na czwartym miejscu, f=1. AAAA zgadza się na trzech widocznych pozycjach; BBBB różni się na każdej z nich. Przy t=0 jedynym kandydatem jest AAAA. Nie oznacza to, że mamy faktycznie zapisane czwarte A; jest ono jedynym warunkowym uzupełnieniem przy przyjętej liście i ograniczeniu. Zachowujemy oryginalny znak zapytania w opisie.

**C2.** A?A? ma dwa jawne braki, na pozycjach 2 i 4. AAAA ma zero różnic w widocznych polach 1 i 3, BBBB dwie. Przy t=0 jedynym zgodnym kandydatem jest AAAA; wskazanie pochodzi z porównania zachowanych liter z jawną listą, nie z obserwacji brakujących liter. Ograniczenie D=4 pozostaje większe niż 2·0+2. Żadna z nieznanych pozycji nie jest samodzielnie odczytana.

**C3.** W AA?B pola zachowane to 1,2,4. AAAA ma jedną różnicę, w polu 4; BBBB dwie, w polach 1 i 2. Przy t=1 tylko AAAA spełnia granicę. f=1 i 2t+f=3, co jest mniejsze od D=4. Zatem nie tylko ten przykład, lecz wszystkie tak określone scenariusze mają co najwyżej jednego kandydata. Warunek nie oznacza jednak, że kandydat zawsze istnieje; jeśli brak zgodności, raportujemy brak rozwiązania.

**C4.** A??B pokazuje pole 1 z A i pole 4 z B. AAAA ma jedną różnicę na polu 4, BBBB jedną na polu 1. Oba są możliwe przy t=1 i f=2. Teraz 2t+f=4, a więc D nie jest od tej liczby większe. C2 pokazało jednak, że przy dwóch brakach i odpowiednio innych literach konkretny napis może dać pojedynczego kandydata. Niespełnienie warunku ogólnej jednoznaczności nie znaczy, że każdy konkretny odczyt jest wieloznaczny.

**C5.** ???? wskazuje długość cztery oraz miejsca 1–4 jako brakujące. Nie ma zachowanych liter. Liczba zauważonych różnic z oboma kandydatami na pustym zbiorze widocznych miejsc wynosi zero. To oznacza brak podstaw do rozróżnienia, a nie potwierdzenie żadnego pełnego słowa. Przy t=0 oba pozostają zgodne z pustą obserwacją. Nie należy zastępować całego zapisu wybranym napisem na podstawie liczby zero.

**C6.** AAA może oznaczać trzy pola albo skrócony pasek, bez informacji o pozycji utraty. Odległość Hamminga między trzypolowym AAA i czteropolowym AAAA nie jest określona w zadanej konwencji. AAA? ma wyraźnie określone czwarte miejsce, więc można sprawdzić trzy zachowane pozycje, jak w C1. Metryka pierwszego przypadku: „długość obserwowana trzy, numer utraty nieznany”. Drugiego: „długość modelowa cztery, brak w miejscu czwartym”. Nie trzeba stosować nowych miar; wystarczy uznać ograniczenie tej definicji.

## D. Wersja listy

**D1.** Dla Z1 otrzymane AAAA należy do zbioru: od AAAA odległość zero, od BBBB cztery. Dla Z2 nie należy do zbioru: od AABB dwa, od BBAA dwa. Ten sam napis może być zgodny z jedną listą i niezgodny z drugą. Wniosek „napis poprawny” jest niepełny, jeśli nie określono wersji katalogu.

**D2.** Przy t=1 dla Z1 mamy AAAA, dla Z2 brak kandydata. Jeżeli jawnie przyjęto, że jedna z dwóch list rzeczywiście obowiązuje, obie listy są kompletne i granica jednej zmiany jest pewna, Z2 odpada. Bez tego założenia nie możemy wywnioskować wersji tylko z napisu. Mogły istnieć inne listy lub większa liczba różnic. Nie dopisuj domniemanej informacji o źródle do katalogu.

**D3.** Przy t=2 w Z1 nadal jedno AAAA. W Z2 dwa słowa AABB i BBAA. Liczba kandydatów w Z2 zmienia się z zera do dwóch, a nie z jednego do dwóch. Wersja Z1 zachowuje jednego kandydata dla tej kartki. Zmiana granicy nie zmieniła samego napisu, zmieniła zakres hipotez, które rozważamy. 

**D4.** Dwie kopie tego samego obiektu nie dodają nowych pozycji i nie potwierdzają niezależnie pierwowzoru. Każda kopia AAAA różni się od BBBB na wszystkich czterech polach; to dwa zapisy tego samego porównania. Nie sumujemy ich do ośmiu różnych miejsc na jednym pasku. Kopia może zachować informację o dacie lub sposobie zapisu, ale w zadaniu takich metadanych dodatkowych nie podano.

**D5.** Jawnie zmieniona lista Z3 to {AAAA,BBAA}. Słowa te różnią się w pierwszym i drugim polu, więc D=2. Zgodność AAAA z Z3 nie potwierdza zgodności z poprzednią Z2, gdzie tego słowa nie było. Z3 jest odrębną wersją, której znaczenie określa nazwa. Nie podmieniamy poprzedniego katalogu na nowy, jeśli pytanie dotyczy poprzedniej wersji.

**D6.** Przykładowa metryka: „Odbierany napis AAAA. Wersja listy nieustalona; rozważono Z1 i Z2, granica dwóch różnic. Z1: kandydat AAAA, Z2: AABB i BBAA. Nie ustalono wersji katalogu ani pierwotnego słowa w Z2. Wynik jest warunkowy i nie dostarcza metody zabezpieczania żadnych rzeczywistych informacji”. Nie da się zastąpić brakującej informacji o tym, jaka lista obowiązuje, samym dystansem.

## Rubryka samouczenia

| Obszar | Wyjaśniam samodzielnie | Potrzebuję przykładu | Wracam do teorii |
|---|---|---|---|
| Pozycja | Porównuję odpowiadające pola | Korzystam z W | Liczę wyłącznie litery bez pozycji |
| Zakres zmian | Rozróżniam niezgodność, jednoznaczność i brak | Wracam do B | Zawsze wybieram najbliższy napis |
| Brak | Rozróżniam jawne miejsce od skrócenia | Korzystam z C | Traktuję brak jako zgodność |
| Metryka | Podaję wersję i ograniczenie | Sprawdzam D | Stwierdzam historię bez założeń |

Nie sumuj rubryki do punktów. Przejdź do samosprawdzenia, a przy pomyłce dopisz poprawkę z uzasadnieniem. Nie odnosimy wyników do rzeczywistych komunikatów, medycyny lub danych.

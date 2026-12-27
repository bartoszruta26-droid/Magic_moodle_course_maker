# 4.12. Klucz samodzielny — centrowanie i ograniczenia

Materiał wyłącznie algebraiczny, nieoceniany, bez progu. Wszystkie liczby są fikcyjnymi zapisami papierowymi. Nie odnosimy ich do ludzi, rzeczywistych danych, aparatury, projektowania badań, parametrów klinicznych lub statystycznych testów. Dopuszczamy równoważne zapisy wzorów i przykłady własne, jeśli są zgodne z jawnie określonym zakresem. Nie wprowadzaj zaokrągleń w poniższych obliczeniach. Tam, gdzie brakuje informacji, zachowujemy stan nierozstrzygnięty.

## A. Zestawienie dwóch rodzajów odchyleń

| Karta | M | D | Suma D | R | Suma R |
|---|---:|---|---:|---|---:|
| A1 | 6 | (−1,2,5) | 6 | (−3,0,3) | 0 |
| A2 | 6 | (−4,−4,2) | −6 | (−2,−2,4) | 0 |
| A3 | 0 | (−4,0,4) | 0 | (−4,0,4) | 0 |
| A4 | 7 | (6) | 6 | (0) | 0 |

A3 ma sumę D zero, gdyż zadane K=0 równa się średniej własnej. W A1 i A2 suma różnic względem zewnętrznego odniesienia ma przeciwne znaki, choć obie listy mają M=6. Dla każdej niepustej listy suma R=0 wynika z definicji, lecz dla D wynika to dopiero z warunku K=M. Nie dowodzi to, że odniesienie zewnętrzne zostało wyznaczone z tych samych kart; może być równe średniej w tym jednym przykładzie. Szukamy różnicy w definicjach, nie tylko wynikach.

A4: własna średnia jednopolowej listy jest jej jedyną liczbą, więc jedyna R równa się 0. D względem K=1 wynosi 6. Gdyby zmienić pierwotną liczbę na 9, R nadal 0, ale D wynosiłaby 8, przy niezmienionym K. Zatem zero stopni swobody w reprezentacji reszt nie oznacza, że nieznana pierwotna liczba miała jedną możliwą wartość.

Własne przykłady: X=(2,3,4), K=5, D=(−3,−2,−1), suma −6, M=3, R=(−1,0,1). Y=(6,7,8), K=5, D=(1,2,3), suma 6, M=7, R=(−1,0,1). Odchylenia względem tego samego K są odmienne, reszty względem własnych środków identyczne. Nie przypisujemy znakom dodatnim i ujemnym żadnych ocen poza arytmetyką.

## B. Kiedy można wyznaczyć brakujące pole w modelu?
B1: r3=−(−3+5)=−2. R pełne to (−3,5,−2). B2: r1=−(1−2+4)=−3, pełne R=(−3,1,−2,4). W obu zadaniach obowiązuje ta sama jawna tożsamość dla określonej pełnej listy. Nie ma znaczenia, czy brakujące pole leży na końcu czy na początku kolejności. Każde pojedyncze pole można w tym modelu wyznaczyć z pozostałych dokładnych reszt, nie z dowolnej części zestawu.

B3: d3 może wynosić na przykład 0 albo 2. D=(−1,3,0) oznacza fikcyjne X=(1,5,2) przy K=2; D=(−1,3,2) oznacza X=(1,5,4). Obie listy zachowują pierwsze dwa pola i to samo zewnętrzne K. Nie ma warunku sumy D równej zero. Nieznana własna średnia X nie została użyta do zdefiniowania D. Wybór d3 jako −2 byłby tylko trzecią możliwą sytuacją, a nie jedynym rozwiązaniem wynikającym z umowy.

B4: znany fragment (−3,5) może należeć do pełnej trójki (−3,5,−2) albo czwórki (−3,5,0,−2). Może też należeć do dłuższych list, jeśli ich suma będzie zerowa. Dlatego nie wolno stwierdzić, że trzecia pozycja musi wynosić −2 bez znajomości długości i pełnego zakresu. W tabeli B1/B2 dopisujemy pole „wyznaczono z umowy”. Dla B3/B4 wpisujemy możliwe hipotetyczne warianty, nie przypisujemy im statusu źródłowo potwierdzonych liczb. W żadnym z przypadków nie dotyczy to odtwarzania brakującej informacji medycznej lub ingerencji w prawdziwy dokument.

## C. Reszty i wspólny poziom
C1: m=4, r=(−3,−1,4). C2: m=14, r=(−3,−1,4). C3: m=−1, r=(−3,−1,4). Mimo różnic wszystkich trzech średnich otrzymaliśmy identyczne listy reszt. Gdy od każdej pozycji X+t odejmuje się jego własną średnią m+t, różnica wynosi (x_i+t)−(m+t)=x_i−m. Każde wspólne przesunięcie listy pozostawia jej R w tej umowie. Nie świadczy to o identyczności wartości źródłowych ani o ich porównywalności dla dowolnych innych kryteriów.

Dla R=(−2,1,1):
- przy M=0: X=(−2,1,1);
- przy M=5: X=(3,6,6);
- przy M=2: X=(0,3,3).

Każda lista ma dokładnie podaną własną średnią i te same reszty. W tym modelu pełna para (M,R) określa pierwotny wektor, ponieważ x_i=m+r_i. R sama nie przechowuje m. Dla n=3 R ma dwa swobodne pola, a trzecie wyznacza równość sumy. Dodatkowe M może być dowolną liczbą niezależnie od wyboru R, więc kompletna reprezentacja wymaga trzech swobodnych liczb. Przy n ogólnym jest ich n: n−1 dla R oraz jedna dla M. Nie oznacza to, że zniknął jeden fizyczny przedmiot lub karta. Zależność pojawia się wyłącznie w nowej reprezentacji.

## D. Oddzielne i wspólne centra
Łączna lista to (2,4,6,8,10,12), suma 42 i wspólna średnia 7. Reszty wspólne P=(−5,−3,−1), Q=(1,3,5). Suma P=−9, suma Q=9, suma globalna=0. Wspólny środek nie wymusza oddzielnej zerowej sumy każdej grupy. Może się to zdarzyć przy innych listach, na przykład gdy średnie grup są jednakowe, ale nie jest to warunek wynikający z definicji wspólnej średniej.

W centrowaniu oddzielnym średnie P=4, Q=10. R-P=(−2,0,2), R-Q=(−2,0,2). Obie sumy wynoszą 0. W modelu wspólnym sześć współrzędnych ma jedno ograniczenie, więc pięć swobodnych. W modelu oddzielnym sześć współrzędnych i dwie niezależne równości (po jednej na rozłączną niepustą grupę) daje cztery swobodne pola. Dodanie równania globalnego nie odejmuje jeszcze jednej współrzędnej: równanie to jest sumą dwóch już istniejących. Przykład wspólnych reszt wyżej dowodzi, że globalna suma zero sama nie wymusza obu lokalnych sum zero. Nie wolno zastępować jednego modelu drugim tylko dlatego, że oba dają sumę końcową zero.

## E. Rząd układu prostych ograniczeń
Przy E1 r4=−(r1+r2+r3); trzy pola mogą być dowolne. E2 brzmi 2(r1+r2+r3+r4)=0, czyli jest niezerową wielokrotnością równania E1. Nie zmienia zbioru dopuszczalnych rozwiązań. Można je zapisać nawet wielokrotnie, lecz nie należy liczyć każdej kopii jako nowego niezależnego ograniczenia. Nadal mamy trzy swobodne współrzędne.

Po dodaniu E3 mamy r1+r2=0, czyli r2=−r1. Z E1 wynika wtedy r3+r4=0, a zatem r4=−r3. Przy r1=4 i r3=7 pełny wektor to (4,−4,7,−7). Dowolne r1 i r3 określają pozostałe dwa. E1 i E3 są niezależnymi ograniczeniami: przykładowo (2,1,−1,−2) spełnia E1, ponieważ suma jest zerowa, lecz nie spełnia E3, gdyż r1+r2=3. Nie jest możliwe uzyskanie E3 przez samo mnożenie E1 przez stałą. E3 rzeczywiście zawęża zbiór rozwiązań. Natomiast r3+r4=0 wynika już z E1 i E3 i nie zmniejsza dalej liczby swobodnych pól.

Ogólna tożsamość centrowania: suma_i r_i = suma_i(x_i−m) = suma_i x_i−n·m. Z definicji m=(suma_i x_i)/n otrzymujemy 0. Uwaga: wymaga n>0 i tej samej pełnej listy, nie dowolnej średniej nazwanej M. W całym zadaniu nie korzystamy z własności statystycznych, żadnego modelu losowania, rozkładu ani estymatora. Liczba swobodnych współrzędnych jest właściwością konkretnego jawnego układu algebraicznego.

## Rubryka samooceny (12 punktów informacyjnych, bez zaliczenia)
- **2 pkt:** poprawna tabela A i wyjaśnienie tożsamości R versus D.
- **2 pkt:** B1/B2 wyznaczone z jawnego ograniczenia i dwa nierozstrzygnięte warianty B3/B4.
- **2 pkt:** identyczne reszty C oraz poprawne odtworzenie X dla podanego M, bez imputowania.
- **2 pkt:** wspólne i oddzielne reszty D oraz dwie relacje, trzecia zależna.
- **2 pkt:** E1/E2 bez dodatkowego ograniczenia, E3 z rzeczywistym zawężeniem, własny kontrprzykład.
- **2 pkt:** wyprowadzenie sumy R=0 i jednoznaczne ograniczenie interpretacji do modelu.

Przy każdej pozycji przyznaj sobie jeden punkt za częściowe uzasadnienie. Nie ma progu, wyniku zaliczenia, oceny źródła ani statystycznej niepewności. Jeśli mylisz D i R, wróć do pola pochodzenia średniej. Jeśli nie zgadzają się stopnie swobody, sprawdź, czy równości są niezależne, a grupy niepuste i rozłączne. Jeśli znasz jedynie R, nie wpisuj samodzielnie wspólnego poziomu. Wszelkie wnioski ogranicz do tych jawnych fikcyjnych list.

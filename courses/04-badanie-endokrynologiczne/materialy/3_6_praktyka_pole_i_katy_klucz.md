# 3.6. Klucz samodzielny — pole, kąty i orientacja

Materiał wyłącznie matematyczny, formujący, bez oceniania i progu. Wszystkie odpowiedzi odnoszą się do fikcyjnej przestrzeni płaskiej z jawnymi współrzędnymi. Nie ma związku z rzeczywistą kartografią, obrazami, ciałem, danymi medycznymi, urządzeniami czy procedurami. Wymaga jedynie porównania abstrakcyjnych reguł. Równoważne dowody algebraiczne są dopuszczalne; nie trzeba rysować figur w dokładnej skali ani podawać przybliżonej wartości kąta, jeżeli iloczyn skalarny wystarcza do wykazania własności.

## A. Zestawienie czterech reguł

| Karta | Kolumny | det | moduł det | długości kolumn | P | K | orientacja | pole obrazu figury o polu 6 |
|---|---|---:|---:|---|---|---|---|---:|
| A1 | (3,0),(0,3) | 9 | 9 | 3,3 | nie | tak | zachowana | 54 |
| A2 | (4,0),(0,1/4) | 1 | 1 | 4,1/4 | tak | nie | zachowana | 6 |
| A3 | (−1,0),(0,1) | −1 | 1 | 1,1 | tak | tak | odwrócona | 6 |
| A4 | (2,0),(0,3) | 6 | 6 | 2,3 | nie | nie | zachowana | 36 |

Każda para kolumn jest prostopadła. Różnica dotyczy jednak równości ich długości i modułu wyznacznika. A2: obrazy ukośnych wektorów to (4,1/4) oraz (4,−1/4), ich iloczyn skalarny wynosi 16−1/16=255/16. W A4 obrazy (2,3) i (2,−3) dają iloczyn 4−9=−5. W obu przypadkach para prostopadła na wejściu nie jest prostopadła po przekształceniu, więc K nie zachodzi. Nie należy z ujemnego iloczynu skalarnego wyciągać wniosku o ujemnym polu. W A3 determinantę −1 interpretujemy jako odwrócenie orientacji, a pole mnożymy przez moduł 1. K jest tu rozumiane jako zachowanie zwykłych niezorientowanych kątów.

Przykładowe zdania: A1 zachowuje wszystkie zwykłe kąty, ale mnoży pole przez 9; A2 zachowuje pole, ale nie każdy kąt; A3 zachowuje oba, odwracając orientację; A4 nie zachowuje ani P, ani K. Nie wynika z nich ranking jakości ani ocena rzeczywistych zastosowań.

## B. Ścinanie, kolumny i normy

| Karta | Kolumny | det | iloczyn kolumn | kwadraty norm | P/K | pole trójkąta |
|---|---|---:|---:|---|---|---:|
| B1 | (1,0),(1,1) | 1 | 1 | 1,2 | tak/nie | 2 |
| B2 | (2,2),(−2,2) | 8 | 0 | 8,8 | nie/tak | 16 |
| B3 | (1,1),(1,−1) | −2 | 0 | 2,2 | nie/tak | 4 |

B1: osie stają się nieprostopadłymi kolumnami, co już obala K. Zachowanie pola wynika z wyznacznika 1, mimo że jedna kolumna jest dłuższa od drugiej i nie tworzy z nią kąta prostego. B2: iloczyn skalarny 2·(−2)+2·2=0, obie długości to √8. Reguła zachowuje zwykłe kąty, lecz pole mnoży przez 8. B3: iloczyn skalarny 1·1+1·(−1)=0, obie długości √2; pole mnoży przez 2, a orientacja ulega odwróceniu. W B3 ujemny wyznacznik nie jest powodem odrzucenia K według przyjętej definicji zwykłych kątów; kolumny są prostopadłe i o równych normach.

Własny przykład P bez K: T(x,y)=(6x,y/6). Det=1. Kolumny (6,0), (0,1/6) są prostopadłe, ale długości nierówne. Dla pary ukośnej docelowy iloczyn skalarny to 36−1/36, dodatni i różny od zera. Inne rozwiązanie może użyć ścinania zachowującego pole z nieprostopadłymi kolumnami. W obu przypadkach wniosek dotyczy jawnego przekształcenia papierowej płaszczyzny.

## C. Ograniczony kontrprzykład, niewystarczający dowód
C1: obrazy osi e i f wynoszą (5,0) oraz (0,1/5). Ich iloczyn skalarny jest zerem. Jednak ukośne wektory (1,1) oraz (1,−1), prostopadłe na wejściu, dają (5,1/5) oraz (5,−1/5). Ich iloczyn skalarny wynosi 25−1/25=624/25. Nie są prostopadłe. Poprawka: „C1 zachowuje prostopadłość osi. Nie zachowuje wszystkich zwykłych kątów, czego kontrprzykładem są przekątne”. Właściwość K jest uniwersalna; jej obalenie wymaga jednego poprawnego kontrprzykładu, ale jej dowód nie może opierać się jedynie na jednej sprawdzonej parze.

C2: pierwsza kolumna jest wektorem zerowym, druga f. Norma obrazu e wynosi zero. Iloczyn norm w mianowniku definicji cosinusa jest zerowy, więc kąt docelowy w tym porównaniu nie istnieje w przyjętym rachunku. Nie przyjmujemy przez to kąta zero ani kąta prostego. Det=0, współczynnik zmiany zwykłego pola zero; obraz nie ma zwykłego dwuwymiarowego pola dodatniego. To formalna własność funkcji liniowej na płaszczyźnie.

C3: moduł determinanty równy 1 określa P, lecz nie K. Przykład reguły z K: identyczność (x,y)→(x,y). Przykład bez K: (x,y)→(2x,y/2). Obie mają moduł det 1. Nieznana reguła może należeć do dowolnej z tych klas, toteż C3 ma potwierdzone P i nierozstrzygnięte K. Własności niezależne trzeba oznaczyć osobno, nie dopisywać jednej do drugiej.

## D. Złożenie nie kopiuje automatycznie cech składników
D1 i D2 mają moduł det 1, więc P, ale nierówne długości prostopadłych kolumn, więc nie K. Ich złożenie D2(D1(x,y))=(x,y) jest identycznością i spełnia P oraz K. To kontrprzykład do zdania „dwie reguły bez K nie mogą dać K po złożeniu”.

D3 ma determinantę 9 i K, lecz nie P. D4 ma determinantę 1/9 i K, lecz także nie P. Złożenie D4(D3(x,y))=(x,y) spełnia oba. Współczynniki zmiany pola mnożą się; 9·1/9=1. Reguły składają się tutaj do identyczności nie dlatego, że wszystkie ich własności się pokrywają, lecz dlatego, że konkretne współrzędne mnożone są kolejno przez odwrotne czynniki.

D1 po D3: D1(3x,3y)=(6x,3y/2). Det=6·3/2=9, moduł 9, długości kolumn 6 i 3/2. Obraz osi ma iloczyn skalarny zero, lecz długości różne. Zatem nie P, nie K. Wcześniejsze złożenie D2 po D1 zachowywało P i K, ale było inną regułą. Wniosek nie dotyczy wszystkich złożeń zawierających D1. Nie opisuje też żadnego rzeczywistego odzyskania utraconych danych; w każdym przypadku wejście i obie funkcje są jawnie podane.

## E. Pełne uzasadnienie
Jeśli M ma K, obrazy prostopadłych wektorów e i f są prostopadłe, czyli p·q=0. Ponadto obrazy e+f i e−f są p+q oraz p−q. Ich iloczyn skalarny wynosi p·p−p·q+q·p−q·q, czyli ||p||²−||q||². Prostopadłość tych obrazów, konieczna przy K, oznacza równość norm. Obie kolumny muszą mieć dodatnie długości, gdyż kąt między obrazem wektora zerowego i drugim wektorem nie jest zdefiniowany.

W drugą stronę: niech wspólna długość kolumn wynosi s>0, a p·q=0. Podzielmy kolumny przez s, tworząc Q o ortonormalnych kolumnach. M=sQ i Q zachowuje iloczyn skalarny i normy. W szczególności (Mu)·(Mv)=s²(u·v), ||Mu||=s||u|| i ||Mv||=s||v||. Zatem cosinus kąta po przekształceniu równa się s²(u·v)/(s²||u||||v||), co daje ten sam co przed przekształceniem. Jest to dowód K dla wszystkich par niezerowych, nie wyłącznie dla dwóch osi lub jednej przekątnej.

Jeżeli dodatkowo M ma P, to |det(M)|=s²|det(Q)|. Ponieważ Q jest ortogonalna, |det(Q)|=1, więc s²=1 i s=1. Odwzorowanie jest w tej płaskiej liniowej umowie izometrią; nadal może zachowywać lub odwracać orientację. Odbicie (x,y)→(−x,y) ma det −1 i zachowuje P i K. Obrót (x,y)→(−y,x) ma det 1, również zachowuje oba, lecz e przechodzi w f, a nie w e. Równość własności P i K nie wyznacza jednego odwzorowania ani identyczności wszystkich współrzędnych. Nie wolno z tego modelu wyprowadzać wniosków o realnych mapach, obrazach, pomiarach czy jakimkolwiek badaniu.

## Rubryka samooceny (12 punktów informacyjnych, bez zaliczenia)
- **2 pkt:** poprawna tabela A, pole i orientacja oraz dwa kontrprzykłady ukośne.
- **2 pkt:** poprawna tabela B wraz z niejednostkowym własnym przykładem P bez K.
- **2 pkt:** C1 kontrprzykład, C2 niezdefiniowany kąt oraz C3 niezależne potwierdzenie P i U dla K.
- **2 pkt:** trzy poprawne złożenia D i oddzielna interpretacja ich własności.
- **2 pkt:** E kierunek konieczny i wystarczający dla K oraz równość s=1 przy P.
- **2 pkt:** jawne rozróżnienie orientacji, pola, kąta i tożsamości reguły oraz ograniczenie odniesienia do modelu.

Przy każdej pozycji można przyznać sobie jeden punkt za częściowe rozwiązanie z uzasadnieniem. Nie ma progu, wyniku kursowego ani interpretacji dotyczącej osoby. Jeżeli pomyliłeś determinantę z polem, wróć do modułu. Przy nieuzasadnionej K zestaw obrazy osi z obrazami przekątnych. Przy regule osobliwej sprawdź, czy obie normy są dodatnie. Jeżeli zdarza się przenosić wynik jednego złożenia na inne, rozpisz ich pełne formuły. Ograniczenie do fikcyjnej matematycznej płaszczyzny jest częścią zadania, nie osobnym kryterium klinicznym.

# 4.4 — Dwie osie i kolejność: klucz i samoocena

Sprawdź po własnym rozwiązaniu. Poniższe wektory i ramy są uporządkowanymi papierowymi symbolami. Nie są opisami położenia części ciała, ruchów ani czynności medycznych. Każdy etap używa jawnie ustalonej bazy X,Y,Z, z wyjątkiem oznaczonych zadań zmiany słownika.

## A — nieprzemienność

| Karta | P(v) | Q(v) | Q(P(v)) | P(Q(v)) |
|---|---|---|---|---|
| A1 | (2,0,1) | (0,1,−2) | (1,0,−2) | (0,2,1) |
| A2 | (−1,−1,1) | (1,1,1) | (1,−1,1) | (1,−1,1) |
| A3 | (0,−1,0) | (1,0,0) | (0,−1,0) | (1,0,0) |
| A4 | (3,−4,−2) | (4,−2,−3) | (−2,−4,−3) | (4,3,−2) |

1. Tylko A2 z podanych kart daje ten sam wynik w obu kolejnościach. Sprawdź każdy etap przez bezpośrednią definicję P(x,y,z)=(x,−z,y), Q(x,y,z)=(z,y,−x). Dla A1 w drugim kroku Q bierze trzeci wpis z P jako pierwszy, a w innej kolejności P bierze pierwszy wpis Q i zachowuje go. Nie wolno przenosić znaków między kolumnami bez reguły. Równość A2 jest szczególną własnością tej trójki, a nie twierdzeniem o operatorach.
2. A1: 2²+1²+0²=5. Wyniki (1,0,−2) oraz (0,2,1) mają również sumę kwadratów 5. A4: 9+4+16=29. Wyniki (−2,−4,−3) oraz (4,3,−2) mają sumę 29. Zachowana jest suma kwadratów; nie jest zachowany zapis poszczególnych współrzędnych. Co więcej, długość jest zachowana przez każdą z dwóch reguł oddzielnie. Weryfikacja długości daje więc użyteczny test kontrolny rachunku, ale nie identyfikuje kolejności.
3. Porównujemy (y,−z,−x) i (z,x,y). Równość wymaga y=z, −z=x, −x=y. Trzecie równanie wynika z dwóch pierwszych. Rozwiązaniem są wszystkie trójki (−t,t,t) z dowolnym t. Dla t=2 mamy (−2,2,2), obie kolejności dają (2,−2,2). Wektor eX nie jest w tej rodzinie i daje odpowiednio −eZ oraz eY. Jeden kierunek, wraz ze wszystkimi jego wielokrotnościami, może dawać zgodne wyniki bez zapewniania przemienności operatorów na całej przestrzeni.
4. A3=eZ: Q(P(eZ))=−eY, P(Q(eZ))=eX. To jeden jednoznaczny kontrprzykład, wystarczający do obalenia równości uniwersalnej. A2 leży w rodzinie rozwiązań poprzedniego równania; wykazuje tylko lokalną zgodność na tej konkretnej trójce. Nie należy zamieniać zdania „istnieje v, dla którego wyniki są równe” na „dla każdego v wyniki są równe”.
5. P²(v)=(x,−y,−z), więc P²(A4)=(3,2,−4), a następnie Q daje (−4,2,−3). Q(A4)=(4,−2,−3), następnie P² daje (4,2,3). Nadal różne, choć suma kwadratów obu wynosi 29. Powtórzenie P dwukrotnie nie daje identyczności dla dowolnej trójki. Nie wynika z liczby użyć operatora automatycznie jego przemienność z Q.
6. P²=(x,−y,−z); trzecie P daje (x,z,−y), czwarte (x,y,z). P⁴=I dla każdej trójki. P²(eX)=eX, ale P²(eY)=−eY. P² jest innym operatorem niż I, mimo że zachowuje kierunek eX. Jeżeli obserwacja zawiera tylko ten kierunek, nie rozstrzyga pomiędzy nimi. Kontrprzykład eY pokazuje ograniczenie pojedynczego testu.

## B — obrazy pełnej bazy

1. P: eX→eX, eY→eZ, eZ→−eY. Rama (eX,eZ,−eY). Q: eX→−eZ, eY→eY, eZ→eX. Rama (−eZ,eY,eX). P zachowuje kierunek eX, Q kierunek eY. Zapis kolejności obrazów jest kluczowy: pierwsza pozycja odnosi się do pierwotnego eX, nie do pierwszej osi w przypadkowym spisie.
2. Q po P: eX→Q(eX)=−eZ, eY→Q(eZ)=eX, eZ→Q(−eY)=−eY. Rama (−eZ,eX,−eY). P po Q: eX→P(−eZ)=eY, eY→P(eY)=eZ, eZ→P(eX)=eX. Rama (eY,eZ,eX). Wszystkie trzy odpowiadające sobie pozycje są różne. Nieuporządkowany spis „X,Y,Z” bez znaków utraciłby tę informację. Obie operacje zachowują długości wektorów bazowych oraz wzajemną prostopadłość, więc te własności również nie pozwalają wybrać między pełnymi ramami.
3. I(eX)=eX, P(eX)=eX, więc znany obraz zgodny jest z oboma operatorami. Dodatkowy eY rozróżnia: I(eY)=eY, P(eY)=eZ. Również eZ wystarczyłby, bo I(eZ)=eZ i P(eZ)=−eY. Nie twierdzimy, że jeden dodatkowy kierunek rozstrzyga dowolny operator; wystarcza do rozróżnienia dwóch jawnie podanych możliwości.
4. Po wymazaniu nazw pozycji źródłowych i znaków z ramy P zostaje zbiór {X,Y,Z}. Identyczny zbiór otrzymujemy dla I oraz Q po P. Zatem nie można wskazać pierwotnego obrazu eY ani odtworzyć znaku obrazu eZ. Do odtworzenia działania liniowego potrzebujemy przypisania trzech wektorów bazowych do ich pełnych obrazów. Sama obecność trzech nazw nie dokumentuje przekształcenia.
5. Q po P ma obrazy (−eZ,eX,−eY). Wektor w=(2,−1,3) daje 2(−eZ)−1(eX)+3(−eY)=−eX−3eY−2eZ, czyli (−1,−3,−2). Kontrola bezpośrednia: P(w)=(2,−3,−1), Q daje (−1,−3,−2). Otrzymaliśmy identyczne wyniki z dwóch sposobów użycia tej samej definicji liniowej; nie dowodzi to przemienności, bo oba rachunki dotyczą tej samej kolejności.
6. Przykład ramy I=(eX,eY,eZ) oraz P=(eX,eZ,−eY). Każdy wektor w obu ramach ma długość jeden. Zapis długości pozbawiono orientacji i znaków; nie wiemy, gdzie skierowano każdy z trzech pierwotnych wektorów bazowych. Inną poprawną parą są dwie pełne ramy z B.2. Kryterium długości jest warunkiem kontrolnym, a nie pełnym opisem.

## C — kolejność cofania

1. P(u)=(1,−2,0), a Q daje f=(0,−2,−1). To wynik kolejności P potem Q; f zachowujemy jako punkt wyjścia obu dalszych porównań. Nie podstawiamy ponownie u do jednej z operacji odwrotnych, ponieważ zadanie dotyczy cofnięcia złożenia.
2. Q odwrotne z f to (1,−2,0). P odwrotne z tego wyniku daje (1,0,2), czyli u. Najpierw cofnięto ostatni Q, dzięki czemu wróciliśmy do P(u); następnie cofnięto P. Dla dowolnego v działanie odwrotne Q zastosowane do Q(P(v)) daje P(v), a kolejne odwrócenie P daje v.
3. P odwrotne z f=(0,−1,2), następnie Q odwrotne daje (−2,−1,0). To inna trójka niż u. Oba użyte operatory były właściwymi odwrotnościami osobno, ale kolejność była niewłaściwa dla cofnięcia tego złożenia. W innym szczególnym przypadku mogłoby dojść do przypadkowej równości; nie daje to ogólnej reguły.
4. Jeśli końcowe (a,b,c)=(y,−z,−x), to x=−c, y=a, z=−b. Wzór odwrotny to (−c,a,−b). Po podstawieniu Q(P(v)) otrzymujemy (−(−x),y,−(−z))=(x,y,z). Możemy sprawdzić także odwrotnie: Q po P dla (−c,a,−b) daje (a,b,c). Równość dla wszystkich symbolicznych trójek jest mocniejsza niż sprawdzenie na jednej karcie.
5. eX po P pozostaje eX. Następnie Q daje −eZ. P odwrotne z −eZ daje −eY. Q odwrotne ustala kierunek eY, więc pozostaje −eY. Wynik nie jest eX. Lista zawiera operator i jego odwrotność dla obu P,Q, ale takie ułożenie nie zapewnia wzajemnego skrócenia funkcji. Dla wykazania nieidentyczności listy wystarczy jedna trójka, na której wynik jest różny od wejścia.
6. Lista chronologiczna P,Q,Q odwrotne,P odwrotne daje I, ponieważ para Q i Q odwrotne występuje kolejno, a po ich skróceniu pozostaje P i P odwrotne. Lista P,Q,P odwrotne,Q odwrotne nie daje I, co wykazano na eX. Obie listy składają się z tych samych typów operatorów. Nie wolno ich traktować jako nieuporządkowanego zestawu i wnioskować o skróceniu na podstawie samej liczności wystąpień.

## D — zmiana ramy a zmiana etykiety

1. P(eY)=eZ=(0,0,1). W nowej bazie z obrazami przez P współrzędne dawnego eY są P odwrotne(eY)=(0,0,−1)=−eZ na poziomie liczb współrzędnych nowej bazy. Etykieta trzeciej osi nowej bazy odnosi się do dawnego −eY; dlatego ujemna trzecia współrzędna opisuje dawny eY. Nie oznacza to przekształcenia wektora w jego przeciwieństwo w przestrzeni danych; wykonaliśmy inną operację na opisie.
2. Q(eX)=−eZ=(0,0,−1). Dawny eX w bazie Q to Q odwrotne(eX)=(0,0,1). Trzecia oś nowej bazy jest dawnym eX. Zatem dodatnia współrzędna trzecia w nowym słowniku dobrze opisuje niezmieniony dawny wektor. Oba rachunki wymagają jawnego wskazania, czy zmieniamy wektor w starej bazie, czy bazę służącą do opisu tego samego wektora.
3. Nowa baza P=(eX,eZ,−eY). Rekord (2,3,1) w tej bazie oznacza 2eX+3eZ−eY=(2,−1,3) w starej. P(2,3,1)=(2,−1,3), jak w kombinacji, a P odwrotne z (2,−1,3)=(2,3,1). Zapis działa tylko z właściwie podanym kierunkiem przekształcenia bazy. Nie używamy bez uzasadnienia P zamiast P odwrotnego przy wyznaczaniu nowych współrzędnych ze starych.
4. Wektor u=(-1,1,1) leży w rodzinie równości z A.3. Minimalny dodatkowy przykład rozróżniający parę: eX, wynik −eZ przy Q po P lub eY przy P po Q. Gdy obserwowany wynik jest jednym z nich, rozróżnia tę parę reguł przy założeniu ich definicji. Nie dowodzi jedyności operatora w zbiorze wszystkich możliwych przekształceń. Inny poprawny przykład: eY z obrazami eX albo eZ.
5. A1=(2,1,0). Chronologiczne P,Q: (2,0,1), następnie (1,0,−2). Jeśli napis P,Q oznacza P(Q(v)), czyli składanie od prawej, pierwszy krok Q daje (0,1,−2), następnie P daje (0,2,1). Jednoznaczny zapis „Q(P(v)) [najpierw P]” albo „P(Q(v)) [najpierw Q]” zapobiega nieporozumieniu; same litery w spisie nie wyznaczają konwencji.
6. Przykładowy katalog: „A1, baza początkowa X,Y,Z, wektor (2,1,0), definicja P(x,y,z)=(x,−z,y); Q(x,y,z)=(z,y,−x), operacje na wektorze, stała baza, najpierw P potem Q, obrazy bazy (−eZ,eX,−eY)”. Wtedy wynik (1,0,−2) wynika z jednoznacznej kombinacji obrazów. Jeżeli zachowamy tylko sumę kwadratów 5, zbiór osi {X,Y,Z} i zestaw {P,Q}, to wciąż zgodna jest inna kolejność z wynikiem (0,2,1). Utracono informację o przypisaniu i kolejności, a nie wielkości długości.

## ✅ Samoocena bez punktów

- **Wyjaśniam samodzielnie:** potrafię obliczyć obie kompozycje i podać kontrprzykład przemienności, wyznaczyć rodzinę trójek zgodnych w obu kolejnościach, opisać pełną ramę i poprawnie cofać złożenie.
- **Potrzebuję jednego przykładu:** wracam do W i jednej z kart A.1 albo C.3, obliczam etapami i sprawdzam sumę kwadratów jako warunek kontrolny, nie dowód tożsamości.
- **Wracam do teorii:** gdy utożsamiam zgodność jednego kierunku z równością operatorów, mylę kolejność funkcji ze spisem albo mylę zmianę bazy z przekształceniem wektora, powtarzam B i D. Nie przenoszę reguł na ruch lub procedurę rzeczywistą.
- Zadanie końcowe: zaproponuj inny niezerowy v z rodziny równości, a następnie jeden wektor bazowy, na którym obie kompozycje różnią się. Wyjaśnij, dlaczego te dwa przypadki nie są sprzeczne.

Przejdź do [12 pytań samosprawdzenia](4_4_praktyka_dwie_osie_i_kolejnosc_samosprawdzenie.gift).

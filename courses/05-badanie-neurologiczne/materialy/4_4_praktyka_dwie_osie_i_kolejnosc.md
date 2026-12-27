# 4.4 — Praktyka formująca: dwie osie i nieprzemienność operatorów

**Powiązanie:** [4.4 temat kursu](../4_4_zakres_ruchu_i_kontrola_ruchu.md). Samodzielna praktyka nieoceniana. Cel jest wyłącznie matematyczny: wykazać na papierowych trójkach symboli, że kolejność dwóch operatorów może zmieniać końcową ramę, mimo zachowania długości i użycia tych samych dwóch operatorów. Nie są to pozycje ani ruchy ciała, biomechanika, pomiary, testy osób czy procedury neurologiczne. Nie symulujemy urządzeń ani sprzętu. Wszystkie liczby i trójki to fikcyjne etykiety, nie rzeczywiste parametry. Nie wolno ich interpretować klinicznie.

## 🔍 Teoria: dwa odrębne przepisy w trzech współrzędnych

Narysowana na papierze rama odniesienia ma trzy umowne kierunki oznaczone X,Y,Z. Zapis (x,y,z) oznacza uporządkowaną trójkę liczb w tym słowniku. Trzy szczególne wektory eX=(1,0,0), eY=(0,1,0), eZ=(0,0,1) są nazwami jednostkowych trójek. Minus eX oznacza trójkę (-1,0,0), a nie ruch żadnego obiektu w realnym otoczeniu. Rozpatrujemy wyłącznie rachunki w ustalonej przestrzeni symboli.

Dwie reguły przekształcenia papierowych trójek to:

**P(x,y,z) = (x,−z,y).**

**Q(x,y,z) = (z,y,−x).**

W geometrii abstrakcyjnej mogą one odpowiadać ćwierćobrotom względem dwóch różnych, stałych osi, lecz w ćwiczeniu nie wykonujemy żadnego fizycznego obrotu. W P pierwsza współrzędna jest zachowana; druga i trzecia są zamienione z odpowiednią zmianą znaku. W Q druga współrzędna pozostaje stała. Reguła P ustala eX, przekształca eY w eZ, eZ w −eY. Reguła Q ustala eY, przekształca eX w −eZ, eZ w eX. Każdy przepis działa w tym samym, ustalonym słowniku X,Y,Z nawet wtedy, gdy poprzednio użyto innego przepisu. Nie zmieniamy nazw osi po żadnym kroku.

Kompozycja zapisana Q(P(v)) oznacza najpierw P, potem Q. Jej wynik to (y,−z,−x). Odwrotna kolejność P(Q(v)) ma wynik (z,x,y). Te dwie formuły nie są równe jako funkcje wszystkich trójek. Można to wykazać na jednym kontrprzykładzie, np. v=eX: Q(P(eX))=−eZ, P(Q(eX))=eY. Nie oznacza to, że każda pojedyncza trójka daje różne wyniki w obu kolejnościach. Przykładowo v=(-1,1,1) prowadzi w obu przypadkach do (1,-1,1). Równość na pojedynczym wektorze nie dowodzi równości operatorów. Nieprzemienność dotyczy funkcji jako całości; istnieje co najmniej jeden kontrprzykład ich równości.

Warto zauważyć, że każda z tych reguł zachowuje sumę kwadratów współrzędnych x²+y²+z². Zmieniają wyłącznie położenie współrzędnych oraz znaki. Obie zamiany są odwracalne: P odwrotne daje (x,z,−y), Q odwrotne daje (−z,y,x). W geometrii obie są obrotami, nie odbiciami: zachowują orientację trójki osi. W zadaniu nie potrzebujemy obliczać kąta ani opisywać fizycznej osi. Sprawdzamy jawne przepisy. Jeżeli ktoś zachowa tylko sumę kwadratów, żadnej z dwóch kolejności nie rozróżni na podstawie tej informacji, bo obie zachowują tę wartość dla wszystkich trójek.

Pełna rama jest uporządkowaną trójką obrazów eX,eY,eZ, zawsze w tej kolejności. Jeśli znamy obrazy wszystkich trzech wektorów bazowych dla operatora liniowego, znamy jego działanie na każdej trójce: dowolne v=(x,y,z) jest kombinacją x·eX+y·eY+z·eZ. Obserwacja samego jednego obrazu nie musi być wystarczająca. Na przykład eX pozostaje identyczne po P oraz po działaniu identycznościowym I, ale eY nie pozostaje identyczne po P. Zatem równość jednego kierunku nie oznacza równości pełnej ramy. Jeśli zachowujemy tylko nieuporządkowany zbiór trzech kierunków, możemy również utracić informację, który obraz należał do której pozycji bazowej.

Opis obrotu względem stałego słownika i opis zmiany samego słownika to różne operacje. Przy naszym P przekształcamy trójkę w stałej bazie. Gdy zamiast tego pozostawimy abstrakcyjny wektor i zmienimy samą bazę na jej obrazy przez P, współrzędne tego samego wektora względem nowej bazy uzyskujemy, w naszym modelu, przez P odwrotne. Dzisiejsze ćwiczenie nie dotyczy doboru rzeczywistych układów odniesienia ani orientacji urządzeń. Porównujemy algebraiczne skutki jednoznacznych definicji, aby nie pomylić ruchu znacznika z nowym podpisem jego dokumentu.

## 🧩 Rozwiązany przykład W

Dla v=(1,2,3) obliczamy krok po kroku:

| Kolejność | Po pierwszym operatorze | Po drugim operatorze |
|---|---|---|
| P potem Q | (1,−3,2) | (2,−3,−1) |
| Q potem P | (3,2,−1) | (3,1,2) |

W obu wynikach suma kwadratów wynosi 14, jak w wyjściowej trójce. Długość samej trójki nie odróżnia efektu kolejności, podczas gdy pełne współrzędne go odróżniają. Obie sekwencje użyły dokładnie tych samych dwóch przepisów, a mimo to wynik nie jest ten sam. Jeżeli archiwista zapisze tylko I_etap={P,Q}, nie wystarczy to do odtworzenia końcowego wyniku dla ogólnej trójki.

Pełna rama operatora Q po P ma kolejno (−eZ, eX, −eY). Sprawdźmy eY: P(eY)=eZ, Q(eZ)=eX. Pełna rama operatora P po Q ma kolejno (eY,eZ,eX). Sprawdźmy eY w tej kolejności: Q ją zachowuje, P zmienia eY w eZ. Obie ramy są uporządkowanymi trójkami różnych, prostopadłych kierunków jednostkowych, ale mają odmienną orientację w ustalonym słowniku. Jeżeli obserwujemy tylko pozycje bez znaków, możemy utracić kolejny wymiar informacji. Nie wolno zatem redukować pełnej ramy do zbioru samych osi tylko dlatego, że wszystkie jej wektory mają długość jeden.

Odwracanie złożenia również wymaga kolejności. Jeśli zaczęliśmy od P potem Q, cofamy najpierw Q, potem P, używając odpowiednich operatorów odwrotnych. Wynik v z przykładu: (2,−3,−1) po Q odwrotnym daje (1,−3,2); po P odwrotnym daje (1,2,3). Próba użycia najpierw P odwrotnego nie zaczyna od odwrócenia ostatniego kroku. I choć każda pojedyncza reguła jest odwracalna, odwracalność nie czyni złożeń przemiennymi. Zaznaczmy, że nie opisujemy żadnego fizycznego cofania ruchów, tylko algebraiczne odwrócenia funkcji na trójkach.

![Cztery karty papierowe: P po pierwszym kroku, Q po pierwszym kroku, wynik Q po P, wynik P po Q](4_4_praktyka_dwie_osie_i_kolejnosc.svg)

Alternatywa: A=(1,−3,2) po P; B=(3,2,−1) po Q; C=(2,−3,−1) po P,Q; D=(3,1,2) po Q,P. Wszystkie mają tę samą sumę kwadratów 14, ale C i D są różne.

```mermaid
flowchart TD
    V["📝 Trójka v=(1,2,3)"] --> P["P: (1,-3,2)"]
    V --> Q["Q: (3,2,-1)"]
    P --> PQ["Q po P: (2,-3,-1)"]
    Q --> QP["P po Q: (3,1,2)"]
    PQ --> W["Równa długość, odmienne współrzędne"]
    QP --> W
```

Alternatywa diagramu: od v prowadzimy dwie niezależne ścieżki, P potem Q oraz Q potem P; końcowe trójki mają tę samą sumę kwadratów, ale odmienny zapis.

## ✍️ Cztery stacje papierowe

Na każdej stacji oblicz etapy, zachowaj kolejność i podpisz wszystkie użyte operatory. Nie wykonuj rzeczywistych ruchów ani nie modeluj urządzeń. Zapis „nie wiem” jest wystarczający po wskazaniu brakującej informacji lub dwóch konkretnych dopuszczalnych modeli.

### A — nieprzemienność na wybranych trójkach

| Karta | v |
|---|---|
| A1 | (2,1,0) |
| A2 | (−1,1,1) |
| A3 | eZ |
| A4 | (3,−2,4) |

A.1. Dla każdej karty oblicz P(v), Q(v), Q(P(v)) oraz P(Q(v)). Porównaj końcowe współrzędne, nie tylko wielkości bez znaków. Wskaż kartę, dla której obie kolejności dają identyczny wynik.

A.2. Dla A1 oraz A4 oblicz sumę kwadratów przed przekształceniem i po obu złożeniach. Wyjaśnij, dlaczego równość sum nie jest dowodem przemienności. Wskaż jedną zachowaną właściwość i jedną niezachowaną informację.

A.3. Rozwiąż równanie Q(P(v))=P(Q(v)) dla ogólnej trójki v. Wykaż, że może zachodzić dla całej rodziny trójek. Podaj po jednym przykładzie niezerowym spełniającym równanie i niespełniającym go.

A.4. Na podstawie A2 ktoś napisał P i Q się przemieniają. Sformułuj krótkie obalenie tego wniosku za pomocą A3. Wyjaśnij różnicę między równością na pojedynczej trójce a równością funkcji dla wszystkich trójek.

A.5. Dla A4 oblicz Q(P(P(v))) i P(P(Q(v))). Uzasadnij, czy użycie P dwukrotnie zamiast raz wystarcza do zapewnienia przemienności. Zachowaj wszystkie znaki.

A.6. Wykaż, że P wykonane czterokrotnie przywraca dowolną trójkę. Porównaj z powtórzeniem dwukrotnym. Zapisz jawnie dwa przypadki v, jeden dla którego dwukrotne P pozostawia v niezmienione i jeden, w którym nie.

### B — pełna rama i część informacji

B.1. Oblicz obrazy eX,eY,eZ kolejno dla P i Q. Ułóż dwie uporządkowane ramy. Wskaż, który wektor bazowy pozostaje bez zmiany w każdym operatorze.

B.2. Oblicz pełne ramy Q po P oraz P po Q. Porównaj pozycję każdego elementu w tabeli. Czy są różne wszystkie obrazy bazowe, czy tylko niektóre? Nie porównuj nieuporządkowanych list.

B.3. Autor zapisał tylko, że obraz eX pozostał eX. Porównaj dwa możliwe operatory I i P, gdzie I(v)=v. Podaj dodatkowy obraz wektora bazowego rozróżniający te dwie możliwości oraz jego wartości.

B.4. W osobnej karcie zapisano pełną ramę (eX,eZ,−eY), lecz usunięto oznaczenia źródłowych pozycji i znaki, pozostawiając tylko zbiór nazw osi. Porównaj to z ramą I i Q po P. Wyjaśnij, dlaczego taki katalog nie wystarczy do odtworzenia operatora.

B.5. Dla w=(2,−1,3) odtwórz Q(P(w)) przez kombinację obrazów bazowych z B.2, bez bezpośredniego podstawiania do złożonej formuły. Następnie zweryfikuj przez podstawienie obu reguł. Wyniki muszą być jednakowe.

B.6. Na tablicy zachowano wyłącznie długości obrazów eX,eY,eZ, wszystkie równe jeden. Zaproponuj dwie różne pełne ramy zgodne z tym rekordem spośród operatorów ćwiczenia. Wytłumacz, która informacja została utracona.

### C — odwrócenie i zmiana kolejności

Dla u=(1,0,2) oraz ustalonych P,Q rozpatrz kolejność P potem Q.

C.1. Oblicz P(u), a następnie Q(P(u)). Zapisz osobno końcową trójkę f, która będzie punktem wyjścia dalszych rachunków.

C.2. Oblicz Q odwrotne z f i P odwrotne z tego wyniku. Sprawdź, czy odzyskałeś u. Wyjaśnij, dlaczego cofnięcie zaczyna się od ostatniego operatora.

C.3. Dla tego samego f zastosuj najpierw P odwrotne, potem Q odwrotne. Oblicz oba etapy. Porównaj z u i wyjaśnij, dlaczego znajomość obu operatorów odwrotnych nie wystarcza bez informacji o ich kolejności.

C.4. Zapisz wzór odwrotności złożenia Q(P(v)) korzystając z bezpośredniego wzoru (y,−z,−x). Wykaż, że podstawienie dowolnej wyjściowej trójki do złożenia i jego odwrotności odtwarza kolejno jej trzy współrzędne. Nie wystarczy sprawdzić tylko jednego przypadku.

C.5. Na karcie eX zastosuj kolejność P,Q,P odwrotne,Q odwrotne. Oblicz każdy etap. Czy obecność każdego operatora i jego odwrotności w zbiorze operacji algebraicznych bez informacji o układzie gwarantuje wynik I?

C.6. Zapisz dwie czteroelementowe listy P,Q oraz ich odwrotności, jedną prowadzącą do identyczności dla wszystkich v, drugą, której nieidentyczność wykazałeś w C.5. Uzasadnij różnicę między przestawieniem listy a poprawnym cofnięciem sekwencji.

### D — zmieniona baza a identyczność opisu

D.1. W stałym słowniku wektor v=(0,1,0) przekształcono bez zmiany definicji osi przez P. Oblicz nową trójkę. Następnie pozostaw v i zastosuj bazę z obrazów eX,eY,eZ po P; jaka trójka opisze tę samą wyjściową kartę w nowej bazie (czyli P odwrotne z v)?

D.2. Sprawdź analogicznie dla Q i v=eX. W każdym przypadku oblicz osobno zmianę kartki w stałym słowniku i zmianę podpisu osi bez zmiany kartki. Uzasadnij różnicę znaków.

D.3. Ustal pełną ramę nowej bazy P. Rekord w nowej bazie ma współrzędne (2,3,1). Przepisz go do starej bazy przez kombinację nowo zdefiniowanych osi. Sprawdź przez bezpośrednie P, a następnie przez odwrócenie.

D.4. Rozpatrz u=(-1,1,1), dla którego Q po P i P po Q dają taki sam wynik. Katalog zawiera tylko tę parę u i końcową trójkę. Zaproponuj minimalną dodatkową kartę (wektor bazowy i wynik), która rozróżnia obie kolejności. Nie twierdź, że wyczerpuje wszystkie możliwe operatory.

D.5. Zapisano sekwencję „P,Q”, lecz nie ustalono, czy to kolejność chronologiczna, czy zapis złożenia funkcji czytanego od prawej. Na A1 oblicz przewidywania obu konwencji. Wypisz dokładnie dokumentowane etapy i zalecany jednoznaczny zapis matematyczny, bez wypowiadania się o jakimkolwiek realnym sterowaniu.

D.6. Zaproponuj krótki słownik papierowej ramy: identyfikator wektora, baza źródłowa i docelowa, definicje P,Q, jawna kolejność, pełne trzy obrazy bazowe oraz informacja, czy zapisano zmianę wektora czy współrzędnych. Napisz, dlaczego zachowanie tylko sumy kwadratów, zbioru osi i zbioru użytych operatorów nie wystarcza do odtworzenia końcowego wektora.

## 📱 Interaktywny odpowiednik

[Pakiet H5P](../h5p/4_4_praktyka_dwie_osie_i_kolejnosc.h5p): cztery hotspoty, cztery fazy odkrywania plansz, oryginalny czteroklatkowy GIF (po 1,8 sekundy, bez pętli), trzy pytania z feedbackiem oraz wersja tekstowa. Animacja przedstawia wyłącznie kolejne karty symboli, nie rzeczywisty ruch. Można ją pominąć. Statyczna weryfikacja pakietu nie zastępuje testu renderu w Moodle.

## 📚 Źródła

- Vladimir Dobrushkin, Brown University, [Linear Algebra: 3D Rotations](https://www.cfm.brown.edu/people/dobrush/cs52/Mathematica/Part1/rot3.html), EN, materiał akademicki, data publikacji niepotwierdzona; definicje operatorów. Nie wykorzystujemy programu ani zastosowań technicznych.
- Brown University, [Linear Algebra: Rotations](https://www.cfm.brown.edu/people/dobrush/cs52/Mathematica/Part1/rotation.html), EN, nieprzemienność obrotów.
- Robert G. Littlejohn, University of California Berkeley, [Classical Rotations](https://bohr.physics.berkeley.edu/classes/221/1112/notes/classrot.pdf), EN, copyright 2019 wg dokumentu; kontekst matematyczny.
- MathTheBeautiful, [Linear Algebra 21f: Rotation Matrices in 3D](https://www.youtube.com/watch?v=fIHgznIttvk), EN, 2015-03-01.
- Wrath of Math, [Use Matrix Multiplication to Rotate a Vector](https://www.youtube.com/watch?v=gmj1R4zgKA0), EN, 2024-04-14; poprzedzający dwuwymiarowy kontekst matematyczny, nie odtwarza naszego trójwymiarowego ćwiczenia.
- Proyectos JC, [Matriz de rotación en 2d y sistemas de coordenadas](https://www.youtube.com/watch?v=79q02IJL7Y8), ES, 2021-09-15; uzupełniające słownictwo matematyczne, wyłącznie kontekst.

Sprawdzono publiczne metadane 27.12.2026. Nie odtwarzano nagrań, nie pobierano chronionych fragmentów; licencji ponownego użycia, kraju nadawcy, napisów ani regionalnej dostępności odtwarzania nie potwierdzono. Diagramy i animacja są autorskimi symbolicznymi ilustracjami.

Po własnej próbie przejdź do [klucza](4_4_praktyka_dwie_osie_i_kolejnosc_klucz.md) i [samosprawdzenia](4_4_praktyka_dwie_osie_i_kolejnosc_samosprawdzenie.gift).

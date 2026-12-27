# 3.6. Praktyka formująca: zachowanie pola a zachowanie kąta w papierowej mapie

📐 **Moduł 3, powiązanie programowe 3.6.** Niezależny warsztat matematyczny, nieoceniany, do samodzielnej pracy, bez progu zaliczenia. Pracujemy na abstrakcyjnych siatkach matematycznych dwóch wymiarów i fikcyjnych mapach papierowego katalogu figur. Nie są to mapy anatomiczne, rzeczywiste mapy geograficzne, obrazy, pomiary, dane medyczne, schemat badania, ciało ani urządzenia. Nie wykonujemy żadnych rzeczywistych badań, procedur, pomiarów, przekształceń klinicznych obrazów ani korekcji danych. Liczby są wyłącznie bezwymiarowymi współrzędnymi z umowy matematycznej.

**Czas orientacyjny 150 minut**, z czego 105 minut pięciu praktycznych stacji. Wystarczą jawne tabele i ołówek. [Klucz do samodzielnej pracy](3_6_praktyka_pole_i_katy_klucz.md), [12 pytań samosprawdzenia](3_6_praktyka_pole_i_katy.gift).

## 🎯 Oczekiwane efekty
- Rozróżniam zachowanie pola wszystkich figur od zachowania kątów wszystkich par niezerowych wektorów.
- Wykorzystuję wyznacznik dwuwymiarowego przekształcenia liniowego jako współczynnik zmiany pola, oddzielając jego moduł i znak.
- Sprawdzam kąty przez iloczyn skalarny i normy, nie przez sam wygląd prostokątów na papierze.
- Rozpoznaję cztery kombinacje dwóch niezależnych własności, podając przekonujące kontrprzykłady.
- Odróżniam równoważność dwóch przekształceń w ramach sprawdzonej właściwości od pełnej identyczności ich reguł.

## 1. Dwie własności jednego odwzorowania
Różne reprezentacje przestrzeni mogą zachowywać różne relacje. W matematyce i teorii odwzorowań odróżnia się na przykład zachowanie pola od zachowania kątów. W kartografii rzeczywiste odwzorowania powierzchni zakrzywionych wprowadzają dodatkowe pojęcia lokalności, skali i zniekształcenia; nie korzystamy z tych odwzorowań w ćwiczeniu. Pozostajemy przy jednej idealnej płaszczyźnie źródłowej i jednej idealnej płaszczyźnie docelowej o tych samych abstrakcyjnych osiach. Nie chodzi o wybór rzeczywistej projekcji, rekonstrukcję ciała, odkształcanie rzeczywistego obrazu czy parametry sprzętu.

Niech punkt źródłowy będzie parą (x,y). Papierowa reguła T przypisuje mu parę (ax+by,cx+dy), gdzie a,b,c,d są podanymi liczbami. W matematyce zapisuje się ją macierzą M z wierszami (a,b) i (c,d). Nie jest to przepis działania urządzenia ani programu, tylko opis zależności współrzędnych w zadaniu o dwóch abstrakcyjnych płaszczyznach. Dwa wektory e=(1,0) oraz f=(0,1) są osiowymi jednostkami modelu. Po przekształceniu stają się odpowiednio (a,c) i (b,d), czyli kolumnami M.

Wyznacznik det(M)=ad−bc. Jego moduł oznacza współczynnik zmiany zwykłego pola figur w modelu liniowym. Pole źródłowego równoległoboku rozpiętego na e i f wynosi 1; pole docelowe wynosi |det(M)|. Jeżeli wartość bezwzględna wynosi 1, wszystkie zwykłe pola w tej umowie są zachowane. Znak wyznacznika dotyczy orientacji, nie ujemnego pola: −1 nadal oznacza współczynnik zwykłego pola równy 1. Wyznacznik zero oznacza, że w tym liniowym modelu płaszczyzna zostaje odwzorowana do zbioru o polu zero, zwykle prostej lub punktu. Nie jest to stwierdzenie o jakimkolwiek rzeczywistym obiekcie.

Drugą właściwością jest zachowanie kąta między każdą parą niezerowych wektorów. W warsztacie chodzi o zwykły kąt od 0 do 180 stopni, niezorientowany; pod tym względem odbicie może zachować wszystkie kąty, choć odwraca orientację. W zorientowanej definicji konforemności rozważa się również kierunek orientacji. Nie mieszamy tych dwóch definicji. Używamy kodu K dla własności zachowania zwykłych kątów. Dla wektorów u=(u1,u2), v=(v1,v2) iloczyn skalarny to u·v=u1v1+u2v2, norma u to √(u·u). Cosinus kąta to iloczyn skalarny podzielony przez iloczyn norm, o ile oba wektory są niezerowe. Można porównać cosinusy bez obliczania samych kątów; gdy jeden wektor staje się zerem, taki kąt docelowy nie jest zdefiniowany.

Wszystkie zwykłe kąty są zachowane przez obrót, odbicie i dodatnie jednakowe przemnożenie obu osi, a także przez złożenia tych operacji. Sama równość pól nie gwarantuje zachowania kąta, podobnie jak sama obserwacja kąta prostego między dwiema osiami nie gwarantuje zachowania każdego kąta. Na przykład przekształcenie T(x,y)=(2x,y/2) ma wyznacznik 1, a osiowe wektory pozostają prostopadłe. Jednak ukośne wektory u=(1,1) i v=(1,−1), które na wejściu były prostopadłe, stają się (2,1/2) oraz (2,−1/2). Ich docelowy iloczyn skalarny wynosi 4−1/4=15/4 i nie jest zerem. Zatem nie są już prostopadłe. Jeden kontrprzykład wystarcza do obalenia własności zachowania wszystkich kątów. Nie wystarczy natomiast jedna zgodna para, aby dowieść zachowania każdego kąta.

W przyjętym modelu właściwość K dla nieosobliwego M można sprawdzić wprost: kolumny M muszą być prostopadłe i mieć taką samą dodatnią długość. Dlaczego? Jeżeli kolumny spełniają warunek, M mnoży iloczyny skalarne przez jeden dodatni współczynnik, a normy przez jego pierwiastek, dlatego stosunek tworzący cosinus jest zachowany. Odwrotnie, zachowanie kąta między osiami wymaga ich prostopadłości, a zachowanie prostopadłości między przekątnymi e+f oraz e−f wymaga równości kwadratów długości obu kolumn. Jest to matematyczna kontrola dwóch własności niezależna od wybranego przykładu prostokąta.

| Kod | Warunek w tej umowie | Znaczenie |
|---|---|---|
| P | moduł det(M)=1 | zachowanie zwykłego pola |
| K | prostopadłe kolumny o równej dodatniej długości | zachowanie każdego zwykłego kąta |
| O | det(M)>0 | zachowanie orientacji przy nieosobliwej regule |
| U | niepodana reguła lub niepełne dane | nie dopisujemy brakującego potwierdzenia |

Są to trzy różne własności: P i K oraz orientacja. W szczególności nie utożsamiamy zachowania obszaru jednego przykładowego prostokąta z zachowaniem każdej relacji jego boków. Nie porównujemy wybranych odcinków przesuniętych na osi ani tego, czy dwa czworokąty mają taką samą długość przekątnych. Nasz cel dotyczy globalnych własności określonej reguły liniowej dla wszystkich figur i par wektorów.

## 2. Rozwiązany przykład
Rozpatrzmy T1(x,y)=(2x,2y), T2(x,y)=(2x,y/2), T3(x,y)=(−y,x) oraz T4(x,y)=(3x,y). Dla każdej reguły obliczamy determinant i sprawdzamy prostopadłość oraz długość kolumn:

| Reguła | det | moduł det | długości kolumn | P | K |
|---|---:|---:|---|---|---|
| T1 | 4 | 4 | 2,2; prostopadłe | nie | tak |
| T2 | 1 | 1 | 2,1/2; prostopadłe | tak | nie |
| T3 | 1 | 1 | 1,1; prostopadłe | tak | tak |
| T4 | 3 | 3 | 3,1; prostopadłe | nie | nie |

Prostokąt źródłowy [0,2]×[0,1] ma pole 2. Po T1 ma wymiary 4 i 2, pole 8. Po T2 wymiary 4 i 1/2, pole 2. Po T3 jest obrócony o ćwierć pełnego obrotu i ma to samo pole 2, ale współrzędne wierzchołków są inne. Po T4 jego pole wynosi 6.

Dla T4 sprawdźmy parę ukośnych u=(1,1), v=(1,−1): ich przekształcenia to (3,1), (3,−1), iloczyn skalarny 8. Kąt prosty wejściowy zmienia się. Nie potrzebujemy przybliżonej wartości w stopniach, aby wykazać naruszenie K. W T1 obrazy tej samej pary są (2,2), (2,−2) i pozostają prostopadłe; jednak dowód K dla wszystkich par wynika z właściwości kolumn, nie tylko z tej pary.

![Cztery kombinacje zachowania pola i kąta](../assets/3_6_praktyka_pole_i_katy.svg)
Rysunek autorski, abstrakcyjny. Alternatywa: T1 zachowuje K, nie P; T2 zachowuje P, nie K; T3 zachowuje oba; T4 nie zachowuje żadnego.

```mermaid
flowchart TD
 A["📐 Jawna reguła liniowa M"] --> B["P: moduł wyznacznika = 1?"]
 A --> C["K: kolumny prostopadłe i równe dodatnie normy?"]
 A --> D["Orientacja: znak wyznacznika"]
 B --> E["Zapisz oddzielne P i K"]
 C --> E
 D --> F["Nie utożsamiaj znaku z polem"]
```
Alternatywa: pole klasyfikujemy przez moduł det, kąty przez warunek kolumn, orientację przez znak det. Wyniki są odrębnymi własnościami.

## 🧩 3. Pięć stacji praktycznych

### A. Cztery kombinacje P/K (20 minut)
| Karta | Reguła |
|---|---|
| A1 | (x,y)→(3x,3y) |
| A2 | (x,y)→(4x,y/4) |
| A3 | (x,y)→(−x,y) |
| A4 | (x,y)→(2x,3y) |

Dla każdej zapisz macierz, wyznacznik, moduł, długości kolumn i iloczyn skalarny. Określ P, K oraz znak orientacji. Podaj pole obrazu papierowego prostokąta o polu 6 i uzasadnij wynik bez odrysowywania wszystkich wierzchołków. W A3 wyjaśnij różnicę między polem zwykłym a znakiem determinanty. Dla A2 i A4 przedstaw jawny kontrprzykład z ukośną parą e+f, e−f. Nie opieraj odpowiedzi tylko na tym, że obrazy osi pozostają prostopadłe.

Dla każdej karty zapisz jedno neutralne zdanie „reguła zachowuje …, nie zachowuje …”. Nie wprowadzaj oceny wartościującej. W przypadku A1 dodatni współczynnik zmiany pola nie świadczy o utracie wszystkich relacji; K pozostaje zachowane. W A2 zachowanie pola nie jest równoznaczne z zachowaniem kształtu każdego obiektu.

### B. Ścinanie i prostopadłość (20 minut)
Rozpatrz B1(x,y)=(x+y,y), B2(x,y)=(2x−2y,2x+2y), B3(x,y)=(x+y,x−y). Dla każdej oblicz det, P i K. W B1 sprawdź obrazy e i f. Czy nadal są prostopadłe? Jeżeli nie, nie potrzebujesz dalszego kontrprzykładu do K. W B2 i B3 wykaż prostopadłość kolumn, oblicz ich kwadraty długości i określ, czy są równe. Porównaj znak determinanty, nie przypisując znaku do zwykłego pola. Podaj pole obrazu trójkąta źródłowego o wierzchołkach (0,0), (2,0), (0,2), którego pole wynosi 2. W każdym przypadku pokaż mnożnik pola.

Następnie zbuduj własną niejednostkową regułę, która ma P i nie ma K. Udowodnij obie właściwości na podstawie jej macierzy. Wybierz niewielkie, bezwymiarowe liczby, jawnie podaj definicję i sprawdź co najmniej jedną ukośną parę. Nie konstruuj rzeczywistych map, nie stosuj tych reguł do danych ani rzeczywistych obiektów.

### C. Jedna zgoda a wszystkie pary (20 minut)
W rejestrze papierowego modelu opisano regułę C1(x,y)=(5x,y/5). Osoba redagująca fikcyjną etykietę zapisała „zachowuje kąt prosty między osiami, więc ma K”. Sprawdź obrazy e i f, następnie obrazy e+f, e−f. Porównaj iloczyny skalarne. Zapisz poprawkę twierdzenia w dwóch zdaniach, oddzielając prawdziwe stwierdzenie o osiach i nieprawdziwy wniosek o wszystkich kątach.

Reguła C2(x,y)=(0,y) ma determinantę zero. Dla e otrzymujemy wektor zerowy. Czy można wtedy obliczyć cosinus kąta między obrazami e i f? Czy zero wyznacznika oznacza pole ujemne? Wyjaśnij ograniczenie bez próby definiowania kąta z wektorem zerowym. Na końcu rozważ C3 o znanym tylko module det równym 1, bez macierzy. Czy dane wystarczają do potwierdzenia K? Pokaż dwie różne reguły zgodne z tym pojedynczym polem, z których jedna spełnia K, druga nie.

### D. Złożenie i odwrócenie właściwości (20 minut)
Reguła D1(x,y)=(2x,y/2), D2(x,y)=(x/2,2y), D3(x,y)=(3x,3y), D4(x,y)=(x/3,y/3). Wypisz P i K dla każdej oddzielnie. Następnie algebraicznie zapisz D2 po D1, D4 po D3. Wykaż, że w tych dwóch przypadkach złożenie daje identyczność. Czy brak K w D1 oraz D2 dowodzi, że ich złożenie również nie ma K? Dlaczego nie? Czy D3 i D4 zachowują pole oddzielnie, a złożenie tak? Rozdziel własności każdej reguły i ich zestawienia.

Teraz wybierz złożenie D1 po D3 i sprawdź jego macierz, determinantę, kolumny oraz P i K. Nie należy przenosić wyniku z poprzednich dwóch złożeń tylko dlatego, że występuje w nim jedna z tych samych funkcji. Zapisz uzasadnienie, dlaczego jego własność nie daje automatycznie informacji o innych zestawieniach. Nie modelujemy żadnego retuszowania obrazu, odtwarzania danych czy rzeczywistej korekcji, tylko składanie abstrakcyjnych funkcji algebraicznych.

### E. Uzasadnienie i granica wnioskowania (25 minut)
Niech kolumny M to p i q. W instrukcji papierowej napisano, że M ma K. Wykaż, że p·q=0, ponieważ e i f są prostopadłe. Następnie sprawdź (p+q)·(p−q) i uzasadnij, dlaczego ten iloczyn jest różnicą kwadratów norm p i q. Ponieważ e+f oraz e−f też są prostopadłe, K wymaga równości norm kolumn. O ile obie normy są dodatnie, uzasadnij kierunek odwrotny: zapisz M=sQ, gdzie s to wspólna długość kolumn, a kolumny Q są jednostkowe i prostopadłe. W efekcie Q zachowuje iloczyn skalarny, zaś M mnoży go przez s²; normy obu wektorów mnożą się przez s. Porównaj cosinus przed i po.

Jeśli M ma jednocześnie P i K, jaki musi być s? Zapisz |det(M)|=s² i wniosek o dodatnim s=1. Czy zachowanie zwykłych kątów i pól dowodzi zachowania orientacji? Podaj prosty kontrprzykład z odbiciem. Nie utożsamiaj też obu własności z koniecznością identycznych współrzędnych; zaproponuj obrót spełniający P i K, ale zmieniający położenie jednostkowego wektora.

Zakończ własnym krótkim podsumowaniem: w tym modelu znajomość globalnych własności P/K nie jest tożsama ze znajomością konkretnej macierzy, a wynik dla papierowych figur niczego nie dowodzi o rzeczywistych mapach, obrazach, jakości badania lub stanie zdrowia.

## 4. 📚 Lektury i media
- [University of Strasbourg, Linear Algebra II — orthogonal matrix](https://irma.math.unistra.fr/~dotsenko/teaching/files/MA1112-1819/1112L20handout.pdf), własności zachowania iloczynu skalarnego i kątów.
- [Boston University, Linear Algebra chapter 4](https://math.bu.edu/people/if/LinearAlgebraPDF/LAchapter4.pdf#page=67), przekształcenia ortogonalne, obroty i odbicia.
- [University of Twente, Living Textbook, projections by distortion property](https://ltb.itc.utwente.nl/491/concept/79823), ogólny kontekst rozróżnienia pola i kąta. Nie odtwarzamy rzeczywistych odwzorowań kartograficznych, a nasza umowa płaszczyzn jest autorska.

Media (wyszukiwanie i metadane 27.12.2026, bez odtwarzania i bez kopiowania):
- 🇪🇸 [El determinante, Esencia del álgebra lineal](https://www.youtube.com/watch?v=yt3eoYvGel0), 3Blue1Brown Español, ok. 2017, ES, dokładna data i licencja niepotwierdzone. Kontekst współczynnika pola.
- 🇺🇸 [Lecture 18: Properties of determinants](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/resources/lecture-18-properties-of-determinants/), Gilbert Strang, MIT OpenCourseWare, nagranie jesień 1999, EN, licencji konkretnego nagrania nie potwierdzono; odsyłacz do wykładu.
- 🇮🇳 [Determinant of a Matrix](https://nptel.ac.in/courses/111107106/lesson/79846), NPTEL, Numerical Linear Algebra, 37:18, EN, data dzienna, autor i licencja niepotwierdzone. Odsyłacz do własności determinanty, nie instrukcji aplikacyjnej.

[H5P: cztery kombinacje pola i kąta](../h5p/3_6_praktyka_pole_i_katy.h5p) — cztery hotspoty, cztery fazy suwaka, własny opcjonalny jednokrotny GIF, tekst i trzy pytania z feedback. Nie potrzeba animacji do rozwiązania. Sprawdzono statycznie strukturę i zależności lokalnego wzorca, bez potwierdzenia renderu/importu w Moodle.

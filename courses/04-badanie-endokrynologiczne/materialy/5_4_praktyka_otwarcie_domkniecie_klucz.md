# 5.4. Klucz samodzielny — kolejność dwóch operacji zbiorowych

Materiał wyłącznie matematyczny, formujący, bez oceniania i bez progu. Żadna z odpowiedzi nie dotyczy rzeczywistych obrazów, procedur, urządzeń, ustawień ani danych medycznych. Wszystkie listy mają podstawę w jawnych zbiorach liczb całkowitych i niezmiennym symetrycznym B={−1,0,1}. Dopuszczamy równoważne zapisy przedziałów całkowitoliczbowych, rysunki pasków lub pełne listy.

W poniższych tabelach [a..b] oznacza wszystkie liczby całkowite od a do b włącznie, a nie odcinek ciągły liczb rzeczywistych. ∅ to zbiór pusty. Nie należy pomijać ujemnych pozycji w listach pośrednich tylko dlatego, że pierwotna lista ich nie zawierała.

## A. Złożenia

| Karta | E | O | D | C |
|---|---|---|---|---|
| A1 | {1} | [0..2] | [−1..3] ∪ [5..7] | [0..2] ∪ {6} |
| A2 | ∅ | ∅ | [−1..5] | [0..4] |
| A3 | {1,6} | [0..2] ∪ [5..7] | [−1..8] | [0..7] |
| A4 | {1,7} | [0..2] ∪ [6..8] | [−1..3] ∪ [5..9] | [0..2] ∪ [6..8] |

A1: 6 jest izolowana wewnątrz A1 i nie jest środkiem trójki całkowicie w A1. Dlatego nie trafia do E. Nie powstaje też w O, ponieważ jedyna zachowana trójka daje 0,1,2. W C pojawia się z powrotem, gdyż po D trójka 5,6,7 w całości występuje w D(A1), a więc E(D(A1)) obejmuje 6. Nie należy tego interpretować jako odzyskania utraconego elementu przez odwrócenie działania O; C jest osobnym złożeniem stosowanym od wejścia.

A2 nie zawiera żadnej pełnej trójki, E jest puste; D zbioru pustego również puste. D(A2) wypełnia przedział od −1 do 5, więc E pozostawia środek przedziału 0..4. C dołącza pozycje 1 i 3. W A3 dwie luki 3 i 4 zapełniają się na etapie D: przedziały [−1..3] i [4..8] są sąsiednie w zbiorze całkowitym, więc ich suma jest przedziałem bez przerwy. Zwróć uwagę, że po E tej sumy obie pozycje pozostają. W A4 po D pozycja 4 nadal jest brakująca. Aby 3 oraz 5 należały do E(D(A4)), potrzebowalibyśmy także 4. Dlatego po E znów pozostają dwie pierwotne trójki. W tym modelu O i C są dla A4 równe wejściu. Liczność wejścia A3 i A4 jest taka sama, lecz ich C różne.

## B. Identyczność wyjścia nie oznacza identyczności wejścia

| Karta | O | C |
|---|---|---|
| B1 | [0..2] | [0..2] ∪ {7} |
| B2 | [0..2] | [0..2] ∪ {9} |
| B3 | ∅ | [0..4] |
| B4 | [0..2] | [0..4] |

B1 i B2 są różnymi wejściami. Jedyną pełną zachowaną trójką w obu jest 0,1,2, dlatego O identyczne. C w pierwszym przypadku zachowuje 7, w drugim 9. Przykład innego wejścia B5: {0,1,2,11}. Nie tworzy nowej pełnej trójki wokół 11 ani połączenia z wcześniejszą trójką, więc O=[0..2]. Wniosek: z samej listy O nie można w ogólności odtworzyć pełnej listy wejściowej. Nie jest to dowód, że każde O ma więcej niż jedno wejście w dowolnie zadanej klasie zbiorów.

B3 i B4 mają różne pełne trójki wejściowe. W B3 żadnej nie ma, w B4 występuje 0,1,2. Natomiast po D w obu przypadkach otrzymujemy cały przedział od −1 do 5. Dlatego C identyczne. Dodatkowa informacja O rozróżnia tę konkretną parę, ale nie przesądza odwracalności dla wszystkich możliwych wejść. Na przykład w tym zadaniu oceniamy wyłącznie wskazane pary, a nie dowolne odtworzenie dowolnej dwójki wyników. W dokumentacji matematycznej trzeba zachować wejście i umowę dziedziny; sam składający się z kilku działań rezultat nie zastępuje źródłowej listy. Nie używamy tej zasady jako instrukcji obróbki rzeczywistego obrazu.

## C. Idempotencja, przemienność i pojedyncze etapy
O(C1)=∅, O(O(C1))=O(∅)=∅. C(C1)=[0..4], D([0..4])=[−1..5], E daje [0..4]. Zatem C(C(C1))=[0..4]. Dla tych wyników obie własności idempotencji są sprawdzone niezależnie.

O(C(C1))=O([0..4])=[0..4], ponieważ E pozostawia [1..3] i D przywraca [0..4]. Z drugiej strony C(O(C1))=C(∅)=∅. To jawny kontrprzykład do przemienności O i C. Idempotencja polega na powtórzeniu tego samego działania, a nie na zamianie działań w złożeniu.

Dla A={0,1,2}, E(A)={1}, E(E(A))=∅, bo jedyny element 1 nie ma zaznaczonych sąsiadów w zbiorze {1}. D(A)=[−1..3], D(D(A))=[−2..4]. Oba pojedyncze działania zmieniają wynik po powtórzeniu. Dopuszczalny zbiór własny, dla którego oba złożenia zachowują wejście: [10..14]. E=[11..13], następnie D=[10..14]; D wejścia=[9..15], następnie E=[10..14]. Można również wziąć dowolną pojedynczą pełną trójkę i przeprowadzić analogiczne rachunki.

## D. Relacja zawierania
E(A)=∅, O(A)=∅, D(A)=[0..3], C(A)=[1..2]. Dla B0 E={1}, O=[0..2], D=[−1..5], C=[0..4]. Rzeczywiście ∅ zawiera się w [0..2] i [1..2] zawiera się w [0..4]. Pierwsza relacja wynika z własności zbioru pustego, druga z jawnych pozycji. Nie wystarczy argument „na pewno, bo jeden wynik jest dłuższy”; porównujemy ich elementy.

Jeśli A⊆B0 i x należy do E(A), wszystkie trzy pozycje wokół x są w A, a zatem też w B0. Więc x należy do E(B0). Jeśli x należy do D(A), przynajmniej jedna pozycja sąsiedzka występuje w A i musi również być w B0. Więc x należy do D(B0). Zastosuj tę własność kolejno do pierwszej oraz drugiej operacji w O albo C, uzyskując monotoniczność złożenia. Zawieranie nie wynika z porównania liczności: {0,1} nie jest podzbiorem {7,8,9}. Dla {0,1,2} oba złożenia zachowują wejście, dla {0,2,4} O puste, C=[0..4]. Równa liczność nie wyznacza wyniku.

## E. Pełny zbiór i niepełny zapis
D({0,1,2})={−1,0,1,2,3}, E całego wyniku={0,1,2}. Jest to poprawne C(A) w przyjętej dziedzinie. Jeżeli po D przepiszemy tylko pozycje widoczne na wydruku 0..3, otrzymamy {0,1,2,3}, a E tej listy daje {1,2}. Wynik ten opisuje inną operację na skróconym zbiorze, nie pierwotne C(A). Nie zachował także pozycji 0, która należała do wejścia. To konkretny kontrprzykład do twierdzenia, że można dowolnie skrócić zapis pośredni i nadal rozpatrywać dokładnie tę samą definicję. Brak widoczności −1 na papierowym fragmencie nie jest dowodem nieobecności −1 w matematycznej liście.

Dowód O: każda pełna trójka zawarta w A wchodzi jako całość do O(A); z definicji nie ma w O(A) nic poza sumą takich trójek. Ponowna operacja O zachowuje każdą z wcześniej zawartych pełnych trójek, czyli O(A)⊆O(O(A)). Z drugiej strony każda pełna trójka użyta do otwarcia zbioru O(A) zawiera się w tym zbiorze, więc O(O(A))⊆O(A). Stąd równość. Dla C można skorzystać z dualności względem dopełnienia w całej dziedzinie Z: przy symetrycznym B, C(A) to dopełnienie O(dopełnienie A). O jest idempotentne, a dwukrotne dopełnienie przywraca zbiór, dlatego C(C(A))=C(A). Jest to argument dla przyjętej matematycznej umowy, nie dla każdej arbitralnie skróconej kartoteki.

## Rubryka samooceny (12 punktów informacyjnych, bez zaliczenia)
- **2 pkt:** poprawna tabela A wraz z oboma działaniami pośrednimi i rozróżnieniem luk A3/A4.
- **2 pkt:** oba porównania B i ostrożny wniosek o braku odwracalności.
- **2 pkt:** sprawdzenie idempotencji, kontrprzykład przemienności i pojedynczych E/D.
- **2 pkt:** relacja zawierania w D i uzasadnienie monotoniczności, niezależne od liczebności.
- **2 pkt:** poprawna pełna i skrócona lista E, odróżnienie dziedziny od fragmentu widocznego.
- **2 pkt:** oba kierunki dowodu idempotencji O, odrębne zapisanie ograniczeń interpretacji.

Przy każdej pozycji można przyznać sobie jeden punkt, jeśli część rozwiązania lub uzasadnienia jest poprawna. Wynik nie służy zaliczeniu. W przypadku pomyłki wróć do jawnej definicji trójki, wypisz pełny zbiór pośredni i dopiero potem wykonaj drugi etap. W razie błędu na granicy zapisz pełną dziedzinę i fragment wydruku jako dwa osobne pola. Nie przekładaj tych działań na rzeczywistą analizę obrazów lub urządzeń.

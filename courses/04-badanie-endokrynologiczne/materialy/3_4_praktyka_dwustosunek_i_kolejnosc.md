# 3.4 • 📐 Dwustosunek czterech punktów: relacja niezależna od wybranej zmiany współrzędnych

Samodzielna praktyka formująca związana z [tematem 3.4](../3_4_badanie_glowy_i_szyi.md) wyłącznie w zakresie ogólnego rozumowania o relacjach przestrzennych oraz granicach opisu. Materiał jest nieoceniany. Pracujemy na fikcyjnych papierowych liniach z umownymi punktami A, B, C, D. Nie są to rysunki głowy, szyi, ciała, anatomii, rzeczywiste obrazy, dane, zdjęcia czy pomiary. Nie używamy kamer, urządzeń ani narzędzi medycznych. Nie wykonujemy badań lub procedur, nie wyznaczamy żadnych parametrów klinicznych. Wszystkie liczby są bezjednostkowe i służą wyłącznie dowodom w abstrakcyjnym modelu matematycznym. 

## Cele

Po przejściu czterech stacji potrafisz odróżnić zwykłą odległość dwóch umownych punktów od ilorazu odległości i dwustosunku czterech punktów. Wskażesz, dlaczego po pewnej jawnej zmianie współrzędnych odległości i zwykłe stosunki mogą być inne, podczas gdy określony dwustosunek pozostaje niezmienny. Ustalisz, kiedy wyrażenie istnieje i kiedy nie ma wystarczających danych. Nauczysz się zachowywać tożsamość liter w kolejnych zapisach niezależnie od zmiany ich położenia na osi. Porównasz możliwe hipotezy o przekształceniach bez przypisywania im statusu zaobserwowanego faktu.

Materiał nie wymaga żadnego działania innego niż czytanie, szkic i obliczenia na kartce. Wyniki porównasz z [osobnym kluczem](3_4_praktyka_dwustosunek_i_kolejnosc_klucz.md). W każdym zadaniu pisz, jakiej konwencji używasz, i zachowuj symbole A, B, C, D niezależnie od ich kolejności na rysunku. Zamiast rysunku można zawsze podać tabelę. Nie oceniaj jakości rzeczywistych obserwacji lub możliwości osoby na podstawie tych wyliczeń.

## 1. Teoria: trzy rodzaje relacji

Przyjmijmy współrzędne punktów p_A, p_B, p_C, p_D na umownej papierowej osi. Różnicę współrzędnych zapisujemy jako p_B−p_A; może być dodatnia, ujemna lub zerowa. Różnica nie jest tym samym co odległość bez znaku. Przy wspólnej zmianie początku, np. p↦p+4, różnice pozostają niezmienione. Przy zmianie p↦2p+4 różnice mnożą się przez dwa, ale iloraz dwóch niezerowych różnic pozostaje ten sam. Są to przykłady zmian afinicznych, które mają postać p↦mp+n, m≠0. Zachowujemy litery odpowiadające tym samym punktom. Jeżeli m jest ujemne, kolejność na osi może się odwrócić, lecz tożsamość punktów się nie zmienia.

W tym materiale badamy szerszą klasę zapisów, opisaną funkcją ułamkowo-liniową

f(p) = (a·p+b)/(c·p+d).

Współczynniki a,b,c,d są jawnie podawanymi liczbami w łamigłówce. Warunkiem niedegeneracji jest ad−bc≠0; dodatkowo w rozpatrywanym przez nas zadaniu skończonych współrzędnych trzeba sprawdzić, czy dla każdego używanego punktu cp+d≠0. Gdy mianownik jest zerowy, nie obliczamy wartości w zbiorze liczb rzeczywistych. Istnieje rozszerzona geometria prosta, która uwzględnia punkt w nieskończoności, lecz nie należy do naszego ćwiczenia. Nie zastępujemy nieokreślonej wartości zerem ani wielką liczbą, ponieważ byłoby to wprowadzenie nowego modelu.

Przykład f(p)=p/(p+1) nie jest zwykłą zmianą skali między punktami, mimo że dla p≥0 zachowuje ich kolejność. Odstępy między kolejnymi współrzędnymi mogą się zmieniać w różnych proporcjach. W takich sytuacjach przydaje się dwustosunek, który zdefiniujemy dla uporządkowanej czwórki różnych punktów jako:

R(A,B;C,D) = [(p_C−p_A)·(p_D−p_B)] / [(p_C−p_B)·(p_D−p_A)].

Istnieją równoważne konwencje dwustosunku, które używają innych par lub kolejności liter. W tym zestawie zawsze stosujemy dokładnie powyższą definicję. Dwustosunek nie jest długością; nie pozwala sam odtworzyć bezwzględnych współrzędnych. Jest wyrażeniem złożonym ze stosunku dwóch ilorazów różnic. Wymaga ustalenia korespondencji czterech punktów, nie tylko odczytania ich od lewej do prawej. Zmiana kolejności argumentów może zmienić jego wartość, chociaż współrzędne jako nieuporządkowany zbiór pozostają takie same.

### Dlaczego ta konkretna relacja pozostaje niezmieniona?

Dla funkcji f i dwóch punktów x,y, dla których mianowniki są niezerowe,

f(x)−f(y) = [(ad−bc)·(x−y)] / [(cx+d)·(cy+d)].

Można to uzyskać przez sprowadzenie dwóch ułamków do wspólnego mianownika. W liczniku po skróceniu jednakowych składników pozostaje dokładnie wyrażenie (ad−bc)(x−y). Gdy podstawimy tę postać do dwustosunku, w jego liczniku i mianowniku występuje kwadrat tego samego niezerowego wyrażenia ad−bc, a także każdy z czterech czynników cp_A+d, cp_B+d, cp_C+d i cp_D+d dokładnie raz. Wszystkie można skrócić. Pozostaje R(A,B;C,D). Jest to dowód pod warunkiem, że punkty są różne, wszystkie cztery współrzędne są skończone w obu zapisach, funkcja jest wspólna dla każdego punktu i nie jest zdegenerowana.

Niezmienniczość w tym modelu nie stanowi dowodu, że dowolny widoczny obraz powstał w wyniku zadanej transformacji. Jeżeli ktoś poda tylko dwustosunek dwóch czwórek, poznajemy jedną relację. W szczególności nie możemy wywnioskować, że dokładnie wybrana funkcja rzeczywiście była użyta do utworzenia kolejnego zapisu. Jeżeli konkretna funkcja została zadeklarowana, można osobno sprawdzić zgodność każdej współrzędnej z jej przewidywaniem. Niezgodność dwustosunków wyklucza wspólną funkcję z tej klasy przy ustalonej korespondencji i przyjętych założeniach. Nie identyfikuje jednak przyczyny niezgodności: możliwa jest inna reguła, zamiana nazw lub błędny zapis.

## 2. Rozwiązany przykład W

Korzystamy z punktów A=0, B=1, C=2, D=3 i funkcji f(p)=p/(p+1). Wszystkie mianowniki są dodatnie. Współczynniki a=1,b=0,c=1,d=1 dają ad−bc=1. Korespondencja nazw jest znana i niezmieniona.

| Punkt | współrzędna p | f(p) |
|---|---:|---:|
| A | 0 | 0 |
| B | 1 | 1/2 |
| C | 2 | 2/3 |
| D | 3 | 3/4 |

W pierwszej wersji różnice B−A i C−B wynoszą 1 i 1. Ich iloraz jest równy 1. W drugiej są to 1/2 i 1/6, więc iloraz wynosi 3. Nie jest to wspólne mnożenie wszystkich różnic przez jeden współczynnik. Natomiast dwustosunek w pierwszej wersji wynosi [2·2]/[1·3]=4/3. Po zmianie współrzędnych licznik to (2/3−0)·(3/4−1/2)=1/6, mianownik to (2/3−1/2)·(3/4−0)=1/8; dwustosunek wynosi (1/6)/(1/8)=4/3. Widoczne cztery wartości są inne, zwykłe stosunki są inne, ale jedna ściśle określona relacja pozostaje taka sama.

Przeniesienie punktu A z 0 do 10 przez dodanie 10 wszystkim współrzędnym również zachowa R, lecz jest innym przekształceniem. Sam wynik 4/3 nie dowodzi, czy w zadaniu wykonano taki przesuw, funkcję f, czy jeszcze inne przekształcenie spełniające podaną właściwość. 

![Papierowe linie W: A0 B1 C2 D3; druga A0 B1/2 C2/3 D3/4; zwykły stosunek 1 i 3, dwustosunek 4/3 w obu.](3_4_praktyka_dwustosunek_i_kolejnosc.svg)

```mermaid
flowchart TD
    A["Ustal nazwy i cztery różne punkty"] --> B["Sprawdź dziedzinę i funkcję"]
    B --> C["Oblicz cztery różnice ze znakami"]
    C --> D["Oblicz dwustosunek w obu zapisach"]
    D --> E["Różny: niezgodność z założeniami"]
    D --> F["Równy: relacja zachowana, nie pełna identyfikacja"]
```
Alternatywa: najpierw ustalamy tożsamość punktów i sprawdzamy, czy funkcja ma dla wszystkich sens. Następnie obliczamy różnice w jawnej kolejności argumentów. Porównujemy dwustosunki; różnica wymaga zachowania informacji o niezgodności, natomiast zgodność nie dowodzi znanej funkcji ani pełnej geometrii.

## 3. Stacja A — zwykły stosunek a dwustosunek

Katalog A1: współrzędne punktów A=0, B=2, C=4, D=6. Katalog A2 powstaje zgodnie z deklaracją f(p)=p/(p+1). Katalog A3 powstaje według g(p)=2p+1. Wszystkie są abstrakcyjnymi zapisami tej samej nazwanej czwórki.

1. Oblicz i zapisz wszystkie współrzędne w A2 i A3, zachowując odpowiednio ułamki lub liczby całkowite. Dla A2 podaj, czy dla każdego punktu mianownik jest niezerowy. Dla A3 wskaż, dlaczego jest on funkcją ułamkowo-liniową szczególnego rodzaju.
2. Dla A1 i A2 oblicz iloraz (B−A)/(C−B). Porównaj liczby i wyjaśnij dlaczego sam iloraz nie jest niezmiennikiem dla wszystkich funkcji ułamkowo-liniowych. Nie przypisuj zmiany relacji innej od tej, którą rzeczywiście obliczono.
3. Dla A3 oblicz ten sam iloraz. Porównaj z A1. Czy zgodność dwóch ilorazów dowodzi, że współrzędnych nie przekształcono? Podaj konkretną różnicę w wartościach współrzędnych jako kontrprzykład.
4. Oblicz R(A,B;C,D) dla wszystkich trzech katalogów. Zapisz osobno licznik i mianownik w A2, a następnie skróć. Nie zaokrąglaj ułamków w sposób uniemożliwiający dokładne porównanie.
5. Przygotuj tabelę trzech relacji: B−A, (B−A)/(C−B), R(A,B;C,D). Wskaż dla każdej, która zmiana ją zachowuje. W tym przykładzie nie każde niezmienione wyrażenie jest niezmiennikiem dla każdej funkcji, ale trzeci wiersz ma dowód ogólny z teorii.
6. Wyjaśnij koleżance w dwóch zdaniach, dlaczego cztery spłaszczone współrzędne A2 nie oznaczają fizycznej zmiany obiektu, a równy R nie oznacza równości geometrii bezwzględnej. Odwołaj się do konkretnej definicji zadania, nie do przypuszczeń o prawdziwych obrazach.

## 4. Stacja B — zachowanie nazw i znaku

Katalog B1: A=0, B=2, C=3, D=4. Funkcja h(p)=1/(p−1). Katalog B2 powstaje z B1 przez wspólną h. Katalog B3 zawiera te same cztery liczby co B2, ale redaktor błędnie przypisał nazwy A,B,C,D kolejno od najmniejszej do największej liczby, zamiast zachować korespondencję.

1. Sprawdź każdy mianownik oraz ad−bc funkcji h. Oblicz B2. Wypisz współrzędne w kolejności nazw, a następnie osobno uporządkuj je rosnąco razem z nazwami. Nie zmieniaj nazw punktów.
2. Oblicz R w B1. Pokaż cztery różnice ze znakami. Następnie oblicz R dla B2 według tych samych nazw. Jeżeli różnice ujemne występują w liczniku i mianowniku, zachowaj ich znaki do końca.
3. W B3 przypisano nowe nazwy rosnącym wartościom. Oblicz R dla takiej nowej czwórki. Wyjaśnij, dlaczego różnica nie przeczy twierdzeniu o niezmienniczości: nie jest to R tej samej korespondencji.
4. W katalogu W zamień miejscami nazwy A i B, pozostawiając współrzędne punktów. Oblicz R(B,A;C,D) i porównaj z R(A,B;C,D). Wyjaśnij przy pomocy wzoru, dlaczego stosunek się odwrócił. Czy zamiana dwóch współrzędnych bez zamiany nazw jest tym samym co samo przemianowanie?
5. W katalogu W zamień nazwy A z B i równocześnie C z D. Oblicz R(B,A;D,C). Porównaj z jedną zamianą. Zapisz, dlaczego nie wolno wnioskować, że brak różnicy oznacza zawsze zachowanie wszystkich nazw.
6. Przygotuj prostą tabelę korespondencji B1 i B2, która pozwala odtworzyć prawidłowy R nawet po sortowaniu wierszy. Uzasadnij, dlaczego numer wiersza lub pozycja w uporządkowanej tabeli nie zastępuje symbolu punktu.

## 5. Stacja C — warunek dziedziny i degeneracja

Katalog C1 jest równy W. Rozważ trzy jawne funkcje: f(p)=p/(p+1), h(p)=1/(p−1) oraz j(p)=(2p+2)/(p+1). Nie rozszerzamy dziedziny do punktów nieskończonych; każdą czwórkę opisujemy przez cztery skończone różne liczby.

1. Dla f podaj współczynniki a,b,c,d i ad−bc. Sprawdź, czy wszystkie cztery wartości są określone. Wylicz ich obraz oraz zachowany dwustosunek. Odróżnij sprawdzenie niedegeneracji od sprawdzenia dziedziny dla konkretnych punktów.
2. Dla h podaj wartość ad−bc i wskaż punkt C1, którego obrazu nie można zapisać jako skończonej liczby. Czy funkcja h jest przez to zdegenerowana? Wyjaśnij różnicę między jedną niedozwoloną współrzędną a warunkiem ad−bc=0.
3. Dla j wyznacz ad−bc, oblicz wartości wszystkich punktów C1 i wyjaśnij, dlaczego po zmianie nie tworzą czterech różnych punktów. Sprawdź mianownik wzoru R po zmianie. Nie przypisuj wyrażeniu 0/0 wartości 0 lub 1.
4. Rozważ katalog C2: A=−1, B=0, C=1, D=2 pod funkcją f. Wskaż, czy funkcja jest niedegenerowana, oraz dla którego wejścia mianownik funkcji jest zerowy. Czy wystarczy usunąć A i obliczyć dwustosunek z trzech pozostałych liczb?
5. W C3 redaktor używa f dla A,B,C, ale dla D zapisuje 4/5 zamiast 3/4. Oblicz nowy R. Ustal, czy jest zgodny z W, a następnie wskaż konkretny wniosek dotyczący deklaracji "wspólna funkcja f dla całej czwórki". Nie zgaduj, jak powstał dodatkowy zapis.
6. Wypisz trzy różne raporty: nieokreślony mianownik funkcji dla jednego punktu, zdegenerowana funkcja oraz niezgodny wynik przy danej korespondencji. Dla każdej sytuacji wskaż dowód i granicę wniosku. Brak wyniku nie jest równoważny wyniku niezgodnemu.

## 6. Stacja D — odzyskanie brakującej czwartej współrzędnej w grze

W fikcyjnym katalogu podano A=0, B=1, C=2. Współrzędna D jest nieznana. W jednym wariancie znany jest dokładny R=4/3, a w innym redaktor zanotował wyłącznie zgrubny opis "R bliskie jedności". To nie jest zadanie rekonstrukcji obrazu lub pomiaru, lecz równanie dotyczące czterech abstrakcyjnych liczb.

1. Dla podanych A,B,C zapisz wzór na R w zależności od D. Sprawdź zakazane wartości D wynikające z wymogu czterech różnych punktów i niezerowego mianownika. Następnie przy R=4/3 rozwiąż równanie i sprawdź wynik przez podstawienie.
2. Przy tej samej trójce rozważ R=2. Czy istnieje skończone D rozwiązujące równanie? Wykaż to algebraicznie. Nie próbuj zastępować braku skończonego rozwiązania arbitralnie wielką liczbą.
3. Przy R=1 rozwiąż równanie i sprawdź, czy wynik spełnia założenie o czterech różnych punktach. Odróżnij algebraiczne rozwiązanie wzoru od poprawnego rozwiązania problemu z dodatkowym warunkiem.
4. Gdy podano tylko R bliskie jedności, bez zakresu i dokładnej konwencji, wyjaśnij, dlaczego D nie jest wyznaczone jednoznacznie. Podaj dwa różne dopuszczalne D, dla których R leży w jawnie przez Ciebie określonym przedziale, np. od 0,9 do 1,1, i sprawdź obie liczby.
5. Rozważ dwa katalogi o równym R=4/3: W oraz A3 z pierwszej stacji. Wyjaśnij, dlaczego sam R nie wyznacza czterech współrzędnych, lecz po podaniu trzech konkretnych i zachowaniu przyjętej definicji mogliśmy rozwiązać równanie dla D. Ustal, co jest dodatkową informacją.
6. Napisz zwięzłe porównanie trzech przypadków: "wszystkie współrzędne znane", "trzy znane i dokładny dwustosunek", "trzy znane i nieprecyzyjny opis relacji". Podaj dla każdego przykładowy wynik i wskaż, kiedy nie ma podstawy do jednoznacznego rozstrzygnięcia.

## 7. Materiały i samoocena

Po samodzielnych obliczeniach porównaj [osobny klucz](3_4_praktyka_dwustosunek_i_kolejnosc_klucz.md) i [12 pytań samosprawdzenia](3_4_praktyka_dwustosunek_i_kolejnosc_samosprawdzenie.gift). Nie przyznajemy punktów zaliczeniowych. [Własny H5P](../h5p/3_4_praktyka_dwustosunek_i_kolejnosc.h5p) zawiera mapę czterech hotspotów, cztery fazy odsłaniania diagramu, oryginalną animację GIF oraz trzy pytania z feedbackiem. Dostępny opis tekstowy i tabele podają te same relacje. Statyczne sprawdzenie formatu lokalnego wzorca nie jest potwierdzeniem renderu lub importu do Moodle.

Źródła formalne: [Harvard University, N. Elkies, Projective groups, spaces, geometry](https://people.math.harvard.edu/~elkies/M122.23/proj.html), własności funkcji ułamkowo-liniowych; [University of Glasgow, The projective cross-ratio theorem](https://www.maths.gla.ac.uk/wws/cabripages/klein/crossratioproof.html), niezmienniczość; [University of Maryland, Classical projective geometry](https://math.umd.edu/~wmg/gstom.pdf), definicja i zmiana kolejności argumentów. Własne liczby, definicja i dowód dostosowane do dokładnie określonej konwencji.

Publiczne multimedia (tylko linki):
- [Thomaths 12b: Perspective II, Projective Geometry (introduction)](https://www.youtube.com/watch?v=ghtuS4EWVmA), Thomaths, 14.05.2021, angielski według metadanych, dwustosunek w części 4:21.
- [Introduction to Projective Geometry via Tic-Tac-Toe Grids](https://www.youtube.com/watch?v=mTw3o8-xMIo), Sum and Product, 9.08.2022, angielski, od 06:55 pojęcie cross-ratio.
- [Пенской А.В. – Проективные преобразования. Двойное отношение](https://rutube.ru/video/9abbfe73f5607ebd78791a0a93f92cfe/), A. W. Pienskij, Teach-in MGU, 8.07.2026, rosyjski; wykład o relacji czterech punktów.
Sprawdzono publiczne metadane, nie odtwarzano materiałów ani nie potwierdzono licencji pozwalającej na kopiowanie. Nie reprodukujemy ich animacji i nie wykorzystujemy zastosowań do rzeczywistych obrazów. Wszystkie grafiki w pakiecie są własne.

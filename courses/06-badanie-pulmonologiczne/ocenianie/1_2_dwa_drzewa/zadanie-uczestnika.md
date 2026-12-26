# 1.2 — Zaliczana pracownia: dwa drzewa, jedna mapa przestrzenna

**Powiązanie z lekcją:** [Anatomia funkcjonalna układu oddechowego, 1.2](../../1_2_anatomia_funkcjonalna_ukladu_oddechowego.md), zwłaszcza część 2 o drzewie oskrzelowym, 2.1 o płatach i segmentach oraz część 6 o krążeniu płucnym i oskrzelowym. Materiał nie zmienia lekcji. Pracownia dotyczy modeli papierowych, prostych grafów i czytania legend atlasu. Wszystkie oznaczenia literowe, długości, liczby krawędzi i układy przestrzenne są wymyślone; nie są pomiarami ani rekonstrukcjami rzeczywistych płuc. Nie wykonujemy żadnych manewrów, nie oglądamy danych obrazowych osób, nie oceniamy drożności ani nie rozpoznajemy chorób.

## 🎯 Efekty i przygotowanie

Uczestnik odróżnia sieć przewodzącą powietrze od sieci naczyniowej, nie utożsamia nazwy tętnicy lub żyły z kierunkiem wymiany powierzchniowej, rozumie różnicę między położeniem dwóch elementów a istnieniem połączenia. Potrafi wyodrębnić węzeł, krawędź, ścieżkę i zbiór końcowych obiektów na schemacie. Rozróżnia rodzica i sąsiedztwo, jedną etykietę oraz dwa odrębne przedmioty o podobnej nazwie, rozgałęzienie i wspólny obszar. Wskazuje, czego mapa nie przedstawia, a nie dopisuje brakujących połączeń według własnego wyobrażenia. Wybiera odpowiednią jednostkę zliczania i przedstawia granice wnioskowania o całej strukturze na podstawie modelu.

Przygotuj trzy kartki A4, sześć małych znaczników z literami A–F, ołówek i gumkę. Do zaznaczania różnic użyj zarówno liter, jak i rodzaju linii: ciągła, kreskowana, podwójna. Kolor można dodać, ale musi pozostać opcjonalny. Możesz całe zadanie wykonać jako zbiór tabel tekstowych. Materiały nie wymagają konta, programu, sprzętu medycznego ani kontaktu z rzeczywistą osobą. W rozwiązaniu podawaj nazwę modelu i wersję legendy. Pokaż pierwszy zapis, a pod nim poprawkę, zamiast usuwać pierwotny tok pracy. Nie oceniamy estetyki rysunku ani szybkości.

## 📘 Podstawy modelowania anatomii

Drzewo rozgałęzień przedstawia sposób powiązania elementów z nadrzędnym odcinkiem. W anatomicznym obrazie dróg oddechowych kolejne rozgałęzienia prowadzą od większych przewodów do mniejszych jednostek. Układ tętnic płucnych i żył płucnych jest odrębnym układem transportu krwi. To trzy różne struktury, choć w rzeczywistej przestrzeni ich fragmenty przebiegają blisko siebie. W opisie typowego segmentu oskrzelowo-płucnego oskrzele i gałąź tętnicza wiążą się z wnętrzem segmentu, wiele żył przebiega natomiast w okolicy granic. Nie jest to uniwersalna mapa położenia dla każdego człowieka. Rzeczywista anatomia obejmuje warianty, złożone powiązania, geometrię przestrzenną i struktury pomijane przez prosty graf.

Krawędź grafu oznacza relację, którą zdefiniowano w legendzie. Jeżeli legenda stwierdza „połączenie wewnątrz tego samego modelu”, linia oznacza połączenie. Jeżeli stwierdza „granica obszaru”, ta sama linia nie może być automatycznie rozumiana jako odcinek przewodzący. Ścieżka w grafie to ciąg istniejących krawędzi. Kierunek strzałki w zadaniu określa orientację zapisu, nie rzeczywisty kierunek przepływu powietrza czy krwi. Nie interpretujemy przekrojów płuc ani naczyń prawdziwych osób.

Model drzewa ma jeden korzeń i uproszczone rozgałęzienia bez dodatkowych połączeń. Jeżeli dwie końcowe gałęzie mają wspólnego rodzica, są siostrzane w tym modelu. Jeżeli dwa węzły umieszczono obok siebie, nie oznacza to automatycznie wspólnego rodzica. Jeżeli koniec gałęzi na rysunku nie ma żadnej dalszej kreski, informacja dotyczy granicy rysunku, nie koniecznie granicy rzeczywistej struktury. Strefa oddechowa w rzeczywistej anatomii obejmuje struktury związane z wymianą gazową; uproszczony punkt końcowy grafu nie pozwala sam w sobie ustalić jej cech mikroskopowych.

![Cztery pola: ścieżki odrębnych sieci, obszar wspólny i nieustalone granice](../../materialy/1_2_ocena_dwa_drzewa.svg)

~~~mermaid
flowchart LR
 subgraph P["Sieć P – wyłącznie model dróg"]
 P0["P0"] --> P1["P1"]
 P0 --> P2["P2"]
 P1 --> P3["P3"]
 end
 subgraph N["Sieć N – odrębny model naczyniowy"]
 N0["N0"] --> N1["N1"]
 N0 --> N2["N2"]
 N1 --> N3["N3"]
 end
 R["Obszar A: P3 i N3 obecne"] 
 P3 -. "należność przestrzenna" .-> R
 N3 -. "należność przestrzenna" .-> R
~~~

Alternatywa tekstowa: P0 ma dwie gałęzie, P1 i P2; z P1 wychodzi P3. N0 ma dwie odrębne gałęzie, N1 i N2; z N1 wychodzi N3. P3 i N3 należą w fikcyjnym modelu do obszaru A. Linie kropkowane oznaczają przynależność do obszaru, nie dodatkową ciągłą drogę pomiędzy sieciami.

## 🧩 Stacja 1. Czytanie pojedynczego drzewa

Odczytaj listę krawędzi modelu D. Litery nie odpowiadają nazwom segmentów rzeczywistych płuc.
| Rodzic | Potomkowie |
|---|---|
| D0 | D1, D2 |
| D1 | D3, D4 |
| D2 | D5 |
| D4 | D6, D7 |

### Zadanie 1

Narysuj drzewo albo przedstaw je listą ścieżek prowadzących od D0 do wszystkich końców. Policz korzenie, węzły, krawędzie oraz końce widoczne na modelu. Wskaż pary węzłów o wspólnym bezpośrednim rodzicu. Czy D3 i D6 mają tego samego bezpośredniego rodzica, czy tylko wspólnego przodka? Zapisz ciąg krawędzi od D0 do D7. Następnie rozważ sytuację, w której obok D7 narysowano dodatkową literę D8 bez kreski. Czy sam zapis pozwala zaliczyć ją do drzewa? Uzasadnij odpowiedź. Wskaż dwa ograniczenia takiego grafu: jakie cechy anatomiczne nie zostały na nim zakodowane?

## 🗺️ Stacja 2. Wspólny obszar nie jest wspólnym połączeniem

Model P przedstawia trzy umowne gałęzie końcowe sieci dróg, model N trzy końce odrębnej sieci naczyniowej. Obie sieci mają różne korzenie. Zapis przestrzenny przydziela ich fragmenty do trzech obszarów. Nie podano żadnego połączenia między sieciami.

| Obszar | Element P | Element N | Znaczniki granic |
|---|---|---|---|
| A | P1 | N3 | G1 |
| B | P2 | N1 | G1, G2 |
| C | P3 | N2 | G2 |

### Zadanie 2

Przypisz do każdego obszaru oba elementy, a do znacznika G1 i G2 obszary, przy których występuje. Uzasadnij, dlaczego P1 i N3 mogą znajdować się w tym samym obszarze mimo braku wspólnej krawędzi. Zastanów się, jak można przedstawić G1 w tabeli, aby nie pomylić granicy z czwartą gałęzią sieci. Czy dwukrotne wystąpienie G1 w tabeli dowodzi istnienia dwóch granic? Co jeszcze należałoby wiedzieć o tożsamości oznaczenia? W tej wersji modelu identyfikator granicy jest unikalny dla całego schematu. Zapisz zdanie wyjaśniające różnicę między „leży przy tym samym obszarze” a „jest gałęzią tego samego rodzica”.

## 📐 Stacja 3. Jednostki i części geometryczne

Wyobraź sobie wyłącznie tekturowe koła, rysowane od linijki na kartce, bez odwzorowania rzeczywistych dróg oddechowych. Linijka ma umowne jednostki u. Dla koła o promieniu r pole wynosi pi razy r do kwadratu. Dla zbioru osobnych, niepokrywających się kół można dodać ich pola. W tabeli wszystkie koła danego poziomu mają jednakowy promień.

| Model | Poziom | Liczba kół | Promień jednego |
|---|---|---:|---:|
| X | 0 | 1 | 4 u |
| X | 1 | 2 | 3 u |
| X | 2 | 4 | 2 u |
| Y | 0 | 1 | 4 u |
| Y | 1 | 3 | 2 u |
| Y | 2 | 6 | 1 u |

### Zadanie 3

Zapisz dla każdego poziomu pole jednego koła, sumę pól i jednostkę. Zostaw wynik z symbolem pi, bez zaokrąglania. Porównaj zmianę pola pojedynczego elementu i sumy pól w modelu X między poziomem 0 i 1. Porównaj sumy pól poziomu 2 w X i Y. Uzasadnij, dlaczego większa liczba kół nie gwarantuje większej łącznej powierzchni przekrojów. Wyjaśnij, dlaczego nie wolno utożsamiać sumy pól przekrojów dowolnych poziomów z polem powierzchni wymiany gazowej ani z objętością płuc. Dodatkowo podaj przykład dwóch różnych zestawów kół o tej samej sumie pól. Nie obliczaj przepływu, oporu ani wartości medycznych.

## 🧭 Stacja 4. Nawigacja zależy od legendy

Modeler przygotował dwa rysunki tego samego fikcyjnego układu trzech obszarów. Pierwszy podpisano „widok od przodu”, drugi „widok od tyłu”. Na pierwszym lewa strona kartki zawiera obszar A, środek B, prawa strona C. Na drugim lewa strona kartki zawiera C, środek B, prawa strona A. Etykiety obszarów zachowują tożsamość w obu rysunkach; zmienia się wyłącznie widok.

| Rysunek | Lewa strona kartki | Środek | Prawa strona kartki |
|---|---|---|---|
| W1 | A | B | C |
| W2 | C | B | A |
| W3 | X | Y | Z |

Rysunek W3 ma brak podpisu widoku i nie ma tabeli uzgodnienia z A–C.

### Zadanie 4

Zaznacz, gdzie w W1 i W2 leży A oraz C. Wytłumacz, dlaczego zmiana strony kartki nie jest zmianą tożsamości obiektu. W przypadku W3 wskaż, jakiego dowodu brakuje do uzgodnienia liter. Nie nakładaj automatycznie X na A tylko dlatego, że oba widnieją po lewej. Zapisz pytanie do autora modelu o orientację i tożsamość znacznika. Podaj jeden przykład mylącej legendy i jej bardziej precyzyjnego odpowiednika.

## 🧮 Stacja 5. Dane o modelu i brak danych

Wersja M1 atlasu szkoleniowego zawiera cztery obszary rozmieszczone na kartce. Wersja M2 pokazuje tylko trzy, ponieważ autor celowo przyciął obraz. Czwarty obszar jest poza zakresem obrazu; informacja nie mówi, że go usunięto z modelu.

| Obszar | M1 | M2 |
|---|---|---|
| A | pokazany | pokazany |
| B | pokazany | pokazany |
| C | pokazany | pokazany |
| D | pokazany | poza zakresem |

### Zadanie 5

Podaj proporcję obszarów widocznych w M2 przy mianowniku wszystkich czterech znanych obszarów. Następnie podaj proporcję obszarów widocznych w M2 względem trzech obszarów objętych jego zakresem. Porównaj oba wskaźniki i nazwij ich mianowniki. Czy brak D w widoku M2 świadczy o jego nieistnieniu? Co odróżnia obiekt niemieszczący się w kadrze od obiektu przedstawionego w kadrze jako pusty obszar? Zapisz ograniczenie porównania w jednym pełnym zdaniu.

## 📋 Stacja 6. Wspólny raport

Uczestnik otrzymał model dwóch odrębnych sieci, którego autor podał wyłącznie następujące dane: P0→P1, P0→P2, P1→P3; N0→N1, N0→N2, N2→N3. Obszar A zawiera P3 i N2; obszar B P2 i N3. Wersja drugiego obrazu obejmuje tylko obszar A. Znacznik granicy G znajduje się przy A i B i ma unikalną tożsamość.

### Zadanie 6

Utwórz raport w czterech polach: co pokazano, jakie istnieją krawędzie, jaką część mapy pokazuje drugi widok, czego nie wykazano. Oddzielnie wypisz ścieżki od P0 do P3 i od N0 do N3. Policz węzły, krawędzie i końce obu sieci, zachowując rozróżnienie sieci P i N. Oceń zakres widoku drugiego względem zdefiniowanych dwóch obszarów. Czy P3 i N2 mają wspólną krawędź? Czy granica G jest dwoma obiektami? Zapisz odpowiedź z uzasadnieniem na podstawie legendy, bez odwołań do rzeczywistych rozpoznań. Dodaj jedno zdanie o tym, czego nie wynika z modelu.

## 📦 Oddanie i utrwalenie

Oddaj sześć tabel lub równoważny opis tekstowy, z zachowaniem nazw modeli i jednostek. Po ukończeniu pracy przejdź do [banku GIFT](../../question-bank/1_2.gift) z dwunastoma pytaniami. Możesz skorzystać z [pakietu H5P](../../h5p/1_2_ocena_dwa_drzewa.h5p), jeśli dostępne są wymagane biblioteki. Cztery graficzne punkty i etapy mają równoważną alternatywę w diagramie i tekście tej pracowni. Nie potrzebujesz odtwarzać animacji ani korzystać z koloru, aby rozwiązać zadanie.

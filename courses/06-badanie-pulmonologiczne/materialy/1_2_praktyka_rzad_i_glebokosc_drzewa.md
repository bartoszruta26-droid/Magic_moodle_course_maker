# 1.2 • Praktyka formująca: rząd rozgałęzienia i głębokość papierowego drzewa

## Cel i bezpieczeństwo 🌳

Samodzielny materiał uzupełniający [temat 1.2](../1_2_anatomia_funkcjonalna_ukladu_oddechowego.md) przedstawia dwa różne sposoby nadawania rzędów abstrakcyjnym rozgałęzieniom. To ćwiczenie matematyczne, nie schemat budowy narządu ani instrukcja badania, oceny obrazów, klasyfikacji anatomicznej lub rozpoznawania zaburzeń. Wszystkie modele są wymyślonymi drzewami na kartce, bez rzeczywistych osób, jednostek fizycznych, medycznych danych, wartości odniesienia czy procedur. Nie należy przykładać tej numeracji do rzeczywistych danych medycznych. Zadania nie są oceniane i nie prowadzą do oceny kwalifikacji. Źródła naukowe służą wyłącznie do potwierdzenia pochodzenia metod porządkujących.

Po wykonaniu stacji odróżnisz rząd Strahlera od rzędu Horsfielda i od głębokości od korzenia. Nauczysz się liczyć oba rzędy na kompletnej liście węzłów i wyjaśniać, dlaczego równość jednego podsumowania nie oznacza identycznego drzewa. Rozpoznasz, jak obcięcie widoku zmienia obliczenia oraz jak różne definicje jednostki zliczania zmieniają histogram rzędów. Będziesz potrafił zapisać ograniczenie: „rząd ustalono dla tego modelu oraz tej konwencji”, zamiast nadawać numerowi znaczenie, którego dane nie zawierają.

## 1. Konwencja papierowej pracowni

Drzewo jest tutaj skończonym modelem z jednym korzeniem, bez cykli. Każdy węzeł wewnętrzny ma dokładnie dwoje dzieci, a końcowy nie ma dzieci. Węzły nie są elementami rzeczywistej anatomii. Każdy reprezentuje umowny odcinek szkicu, łącznie z korzeniem, który reprezentuje stojący nad rozgałęzieniem pień. W notacji nawiasowej para (a,b) oznacza jeden węzeł nadrzędny dwóch dzieci a i b. Zapis ((a,b),c) oznacza górny węzeł, którego jednym dzieckiem jest rozgałęziony fragment (a,b), a drugim samotna końcówka c. Nawiasy nie opisują długości, rozmiaru ani przestrzennego kierunku; dotyczą jedynie połączeń w tym modelu.

Rząd S według Strahlera wyznaczamy od końcówek. Każdy końcowy węzeł ma rząd jeden. W węźle wewnętrznym, jeżeli oba rzędy dzieci są jednakowe, dodajemy do tej wartości jeden. Jeżeli są różne, zachowujemy większą wartość. Przykładowo dzieci o rzędach 2 i 1 dają rodzica rzędu 2, zaś dzieci o rzędach 2 i 2 dają rodzica rzędu 3. Zgodność ta dotyczy konkretnego binarnego modelu. Nie przedstawiamy wariantów wzoru dla innych rodzajów rozgałęzień.

Rząd H w konwencji Horsfielda również nadajemy od końców. Końcowy węzeł ma jeden. W każdym rozgałęzieniu bierzemy większy rząd dzieci i dodajemy jeden, nawet jeżeli ich rzędy są różne. Dzieci 2 i 1 dają zatem rodzica 3. Dwa algorytmy odpowiadają na różne pytania: S zwiększa się dopiero po połączeniu równorzędnych struktur, H rośnie przy każdym powrocie o jeden poziom względem najdłuższej drogi do końcówki. H minus jeden odpowiada największej liczbie krawędzi od rozpatrywanego węzła do jego potomnej końcówki.

Trzecia liczba, głębokość G, jest wyznaczana od korzenia. G korzenia to zero, każde dziecko ma G większe o jeden od rodzica. Końcówki jednego drzewa mogą mieć różne G, chociaż wszystkie mają S=H=1. G oraz H nie są wymienne: G określa odległość od wspólnego początku, a H odnosi się do pozostałej największej głębokości poddrzewa. W tabeli zawsze zapisuj nazwę konwencji przy liczbie.

| Para rzędów dzieci w danej konwencji | Wynik Strahlera S | Wynik Horsfielda H |
|---|---:|---:|
| 1 oraz 1 | 2 | 2 |
| 2 oraz 1 | 2 | 3 |
| 2 oraz 2 | 3 | 3 |
| 3 oraz 2 | 3 | 4 |

Ta tabela przedstawia regułę przy podanych rzędach dzieci. Nie należy traktować dwóch kolumn jako osobnych wyników tego samego fragmentu, jeżeli podane rzędy dzieci były policzone tylko w jednej konwencji. Najpierw policz wszystkie S, następnie niezależnie wszystkie H. To zapobiega mieszaniu dwóch znaczeń liczby.

### 2. Co numer zachowuje i co pomija?

W drzewie symetrycznie rozgałęzionym o jednakowej głębokości wszystkich końcówek S i H są zgodne na kolejnych poziomach. W drzewie asymetrycznym mogą się różnić. Dwa kompletne drzewa o identycznej liczbie końcówek mogą mieć inny rząd korzenia, a dwa o jednakowych obu rzędach korzenia mogą mieć odmienną liczbę końcówek. Sam numer nie przywraca wszystkich połączeń. Nie niesie również informacji o długości narysowanej kreski, kształcie krzywej, powierzchni papieru, ani o czymkolwiek poza tym modelem.

Dla binarnego kompletnego drzewa o S korzenia równym k potrzeba przynajmniej 2 do potęgi k−1 końcówek. Uzasadnienie: aby pojawił się nowy rząd S, trzeba połączyć dwa fragmenty o poprzednim rzędzie; każdy z nich musi mieć wystarczającą liczbę odrębnych końców. To dolna granica liczby końcówek w takim modelu, a nie wzór pozwalający ustalić ich dokładną liczbę. Można dodawać końcowe gałązki do fragmentu wyższego rzędu bez zwiększania S w miejscu nierównego połączenia. H zaś wzrośnie przy przedłużaniu najdłuższej drogi. Granica jest twierdzeniem wyłącznie o formalnym drzewie.

![Schemat dwóch reguł i różnicy między pełnym drzewem a obciętym widokiem, z podpisami S, H oraz znakiem zapytania.](1_2_praktyka_rzad_i_glebokosc_drzewa.svg)

```mermaid
flowchart TD
 A["🍃 Końce: S 1, H 1"] --> B["Nawias: dwoje dzieci"]
 B --> C{"Czy rzędy S dzieci jednakowe?"}
 C -->|Tak| D["S: większy plus 1"]
 C -->|Nie| E["S: większy bez zmiany"]
 B --> F["H: zawsze większy plus 1"]
 D --> G["📝 Zapisz oba rzędy i zakres"]
 E --> G
 F --> G
```
Alternatywa: najpierw ustal kompletność zakończeń. W węźle wewnętrznym dla S dodaj jeden tylko przy równych rzędach dzieci, dla H dodaj jeden zawsze. Przy brakującym fragmencie nie zamykaj automatycznie listy końcówek. Zapisz konwencję, wersję modelu i wynik.

## Rozwiązany przykład W 🔍

Model W = ((a,b),c). Nazwijmy K rodzica a i b, a R korzeń. Kolejno:

| Węzeł | Dzieci | G | S | H |
|---|---|---:|---:|---:|
| R | K,c | 0 | 2 | 3 |
| K | a,b | 1 | 2 | 2 |
| a | brak | 2 | 1 | 1 |
| b | brak | 2 | 1 | 1 |
| c | brak | 1 | 1 | 1 |

Najpierw wpisujemy po jedności w obu kolumnach końcówek. K ma S=2 i H=2, bo oboje dzieci miało jeden. R ma dziecko c z S=H=1 i dziecko K z S=H=2. W S różne rzędy zachowują większe 2. W H dodajemy jeden do większego 2, otrzymując 3. Najdłuższa droga R–K–a lub R–K–b ma dwie krawędzie. G c to 1, a G a i b to 2, mimo że wszystkie końcówki mają rząd jeden.

Zapiszmy osobno liczbę końców: trzy. Rząd S korzenia dwa nie oznacza dwóch końców. Rząd H korzenia trzy w tym konkretnym przypadku jest równy ich liczbie, lecz jest to przypadkowa zbieżność. W drzewie ((a,b),(c,d)) końców będą cztery, a oba rzędy korzenia wyniosą 3. Wniosek: nazwa liczby jest niezbędna nawet wtedy, kiedy wartości liczbowe w przykładzie są takie same.

## Ćwiczenia w czterech stacjach ✏️

Wszystkie zadania wykonaj na kartce. Możesz używać nawiasów albo listy dzieci; nie potrzeba żadnych danych zewnętrznych. Nad każdym drzewem zapisz nazwę, wersję i informację o kompletności. Zacznij od najgłębszych końców, a wynik dla korzenia dopisz po wypełnieniu tabeli. Po samodzielnym wykonaniu zajrzyj do [klucza](1_2_praktyka_rzad_i_glebokosc_drzewa_klucz.md).

### A. Różne połączenia lokalne

A = (((a,b),c),(d,e)). Nazwij U=(a,b), V=(U,c), W=(d,e), R=(V,W).

A1. Rozpisz każdy węzeł wewnętrzny wraz z listą dzieci i wartościami S, H. Zacznij od a–e. Zaznacz, przy którym nawiasie S zachowa większy rząd, a H wzrośnie mimo nierównych rzędów dzieci.

A2. Zapisz G dla R,V,W,U i wszystkich końcówek. Podaj najmniejszą i największą głębokość końców, a następnie oblicz H korzenia jeszcze raz z najdłuższej drogi.

A3. Porównaj rzędy R i V. Dlaczego korzeń może mieć S większe od V mimo tego, że w V wcześniej nastąpiło nierówne połączenie? Podaj rzędy obu dzieci R w każdej konwencji.

A4. Zastąp końcówkę e kompletnym fragmentem (f,g). Ręcznie przelicz tylko węzły, których poddrzewa zmieniły się, i zanotuj S/H korzenia. Czy musisz przeliczać U oraz V?

A5. Wróć do A. Jeżeli w opisie zmieni się rysunkowa kolejność dzieci W z (d,e) na (e,d), czy wartości G, S i H rozpatrywanych węzłów się zmienią? Rozróżnij orientację na kartce od listy krawędzi.

A6. Napisz podpis do A i wariantu A4 z informacją o liczbie końców oraz obu rzędach korzenia. Wskaż wartość, która pozostała niezmienna mimo przyrostu liczby końców, oraz wartość, której również nie wolno utożsamiać z liczbą nowych końców.

### B. Różne drzewa, te same podsumowania

B1 = (((((a,b),c),d),e),f). B2 = (((a,b),c),((d,e),f)). B3 = (((a,b),c),(d,e)).

B1. Policz końcówki w każdym modelu, a następnie S i H korzenia. Zapisz, jak kształt każdego drzewa wpływa na różnicę H−S. Nie odczytuj rzędu z samej liczby nawiasów bez ustalenia ich zagnieżdżenia.

B2. Wskaż dwa modele o tej samej liczbie końcówek i różnych rzędach. Wyjaśnij, czy dla pary jednakowa jest największa głębokość końcówek.

B3. Wskaż dwa modele o jednakowych S i H korzenia, ale różnych liczbach końcówek. Ustal, czy para może być tym samym formalnym drzewem po przemianowaniu końców. Podaj uzasadnienie niezależne od nazw liter.

B4. Zbuduj własne drzewo o rzędzie S równym trzy i najmniejszej możliwej liczbie końców. Zapisz je nawiasami i wyjaśnij, dlaczego żadne pełne drzewo binarne o trzech końcach nie spełnia warunku.

B5. Do drzewa B4 dodaj jeden dodatkowy koniec tak, aby S korzenia pozostał równy trzy, a H wzrósł. Zaznacz faktyczny nowy nawias. Wyjaśnij, dlaczego taki przyrost końcówek nie wymusił nowego rzędu Strahlera.

B6. Zaproponuj dwa podpisy pod zestawem B: jeden poprawny i jeden zbyt szeroki, oparty na mylnym wniosku z identycznego numeru. Wyjaśnij, które informacje zostały pominięte przez podsumowanie rzędu korzenia.

### C. Widoczny koniec i brakujący fragment

Cpełne = (((a,b),(c,d)),(e,f)). Niech J=(a,b), K=(c,d), L=(J,K), M=(e,f), R=(L,M). Na częściowym rysunku Cwidok = ((J?,K),(e,f)), fragment J? to widoczny niekompletny węzeł, jego dzieci nie mieszczą się na kartce.

C1. Oblicz S i H wszystkich wewnętrznych węzłów w kompletnym Cpełne. Zapisz liczbę końców, maksymalną głębokość oraz oba rzędy R.

C2. Narysuj częściowy widok zgodnie z opisem. Wypisz wszystkie jednoznacznie widoczne końcówki i osobno J?. Dlaczego J? nie może być automatycznie traktowany jako końcówka pełnego drzewa?

C3. Dla umownej zamkniętej wersji Czam wyraźnie zdefiniuj J? jako końcówkę j. Oblicz rzędy S/H R tego nowego drzewa. Porównaj z pełnym C. Nie twierdź, że to ustalone wartości zasłoniętego pierwowzoru.

C4. Inny możliwy fragment J? jest równy (((u,v),w),z). Oblicz jego rzędy, a następnie rzędy L i R po jego włączeniu. Czy widok bez odsłonięcia dzieci wystarcza do wyznaczenia H korzenia?

C5. Kolejna propozycja J? to ((u,v),(w,z)). Oblicz S/H dla J?, L oraz R. Porównaj propozycje C4 i C5: mają tyle samo końców, czy prowadzą do takich samych podsumowań całego C?

C6. Zapisz metrykę wersji: widok częściowy, umownie zamknięty model, dwie alternatywy uzupełnienia. Wymień, dla których można wyliczyć rzędy całego drzewa, a dla których podano tylko rzędy widocznych kompletnych poddrzew. Nie zastępuj nieznanego węzła zerem.

### D. Jednostka zliczania

D = ((((a,b),c),d),((e,f),(g,h))). Nazwij P=(a,b), Q=(P,c), V=(Q,d), K=(e,f), L=(g,h), M=(K,L), R=(V,M).

D1. Oblicz S i H każdego węzła wewnętrznego, zapisz tabelę osobno od końców. Sprawdź najdłuższą drogę od R i H korzenia.

D2. Zlicz liczbę węzłów o każdym rzędzie S, uwzględniając wszystkie końce i korzeń. Suma liczb powinna odpowiadać liczbie wszystkich węzłów. Zapisz wyraźnie przyjętą jednostkę.

D3. W innej konwencji zliczania każdy łańcuch sąsiadujących pionowo węzłów o tym samym S traktuje się jako jedną ciągłą grupę odcinków. W modelu D wskaż wszystkie takie połączenia o jednakowym S. Policz grupy, a następnie histogram grup S. Nie zmieniaj oryginalnego drzewa ani rzędów.

D4. Dla D policz histogram węzłów H. Czy daje taki sam rozkład jak S? Czy wolno dodawać histogram H do histogramu S tak, jakby dotyczyły dwóch oddzielnych zestawów przedmiotów?

D5. Przepisz D na kartę o długości kreski dwukrotnie większej dla V niż na pierwotnym rysunku, zachowując połączenia. Odpowiedz, co zmienia się w geometrii rysunku i co pozostaje w formalnej numeracji.

D6. Napisz krótką metrykę porównania dla D2 i D3. Wyjaśnij różnicę między zliczaniem węzłów i grup, a także między oznaczeniem topologii i fizycznymi właściwościami szkicu.

## Interaktywna powtórka i źródła

[Pakiet H5P](../h5p/1_2_praktyka_rzad_i_glebokosc_drzewa.h5p) zawiera cztery hotspoty, cztery stopniowo odsłaniane plansze, autorski czteroklatkowy GIF bez pętli, alternatywę tekstową i trzy pytania z feedback. Wszystkie obrazy są oryginalne. Nie przeprowadzono importu lub testu renderowania Moodle, wykonano statyczne sprawdzenie struktury, manifestu, ZIP/CRC oraz klatek. Tekst i klucz są pełną alternatywą bez animacji i bez zależności od koloru. [Zestaw 12 pytań samosprawdzenia](1_2_praktyka_rzad_i_glebokosc_drzewa_samosprawdzenie.gift) stanowi odrębny materiał nieoceniany w formacie GIFT.

Źródła: [Horsfield K., Cumming G., 1968, Morphology of the bronchial tree in man](https://pubmed.ncbi.nlm.nih.gov/5640724/) — angielski, publiczna metryka bibliograficzna badania źródłowego; [ATS/ERS, Standards for Quantitative Assessment of Lung Structure, 2010](https://pmc.ncbi.nlm.nih.gov/articles/PMC5455840/) — angielski, oficjalne stanowisko naukowe zawierające objaśnienie numeracji; [New South Wales, An introduction to Strahler stream order](https://www.water.nsw.gov.au/introduction-strahler-stream-order) — angielski, Australia, publiczna charakterystyka konwencji w innej dziedzinie. Nie przenosimy konkretnych danych ani zastosowań medycznych lub hydrologicznych. Metody liczenia węzłów i grup w ćwiczeniu zostały jednoznacznie określone na papierowych modelach.

Materiały multimedialne wyłącznie o abstrakcyjnym porządku rozgałęzień na przykładach hydrologicznych: [Horton Strahler ordering scheme, materiał tablicowy opublikowany ok. 2020](https://www.youtube.com/watch?v=XRwVcXnv61g), angielski, autor niepotwierdzony w metadanych wyszukiwania; [AULA 04 Gerar rede de drenagem e classificar sua ordem Strahler, HS Geotec, ok. 2021](https://www.youtube.com/watch?v=71j-IDQ6HPM), portugalski, zajęcia UFRN, Brazylia; [Red de órdenes con ArcGIS, materiał instruktażowy ok. 2015](https://www.youtube.com/watch?v=CGfhpyVkNQY), hiszpański, autor niepotwierdzony w metadanych. Publiczne adresy i opisy sprawdzono 27.12.2026, nie odtwarzano materiałów. Nie potwierdzono licencji do powielania i modyfikacji, dlatego wyłącznie linki. Nie instalujemy ani nie używamy oprogramowania wymienionego w tytułach. Nie wykorzystano cudzej grafiki, muzyki lub nagrań.

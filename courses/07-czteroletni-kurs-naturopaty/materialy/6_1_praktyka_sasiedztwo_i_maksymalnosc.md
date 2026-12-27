# 6.1. Sąsiedztwo znaków: układ maksymalny i największy 🧩

**Samodzielny materiał formujący, nieoceniany. Kurs czteroletni, semestr I**, powiązanie z [6.1 Histologia i embriologia](../6_1_histologia_i_embriologia.md) dotyczy wyłącznie czytania zależności lokalnych, struktur i różnicy między regułą sąsiedztwa a globalnym wynikiem. To abstrakcyjna pracownia matematyczna na wymyślonych kartkach. Znaki nie reprezentują komórek, organizmów, osób, tkanek, badania, procesów rozwoju ani danych. Nie jest to model kliniczny ani opis sposobu wpływania na procesy biologiczne.

## 1. Cel i organizacja

Po warsztacie potrafisz rozpoznać, czy zestaw wyróżnionych znaków nie zawiera sąsiadujących par; czy do takiego zestawu nie można dołożyć kolejnego znaku bez usunięcia któregoś obecnego; oraz czy liczebność tego zestawu jest rzeczywiście największa na danej planszy. Nauczysz się przedstawiać dwa odrębne świadectwa: dla maksymalności względem dołączania i dla globalnej największej liczebności. Wyjaśnisz, dlaczego zatrzymanie się lokalnej reguły nie jest automatycznie dowodem rozwiązania optymalnego, i jak różne porządki rozpatrywania fikcyjnych znaków mogą dać różne układy końcowe.

Potrzebujesz kartki, ołówka oraz podanych list węzłów i połączeń. Nie potrzebujesz żadnych rzeczywistych materiałów ani oprogramowania. Wszystkie plansze są małe i całkowicie określone z góry; w ostatniej stacji celowo podano tylko część informacji. Przy każdym zadaniu oznacz wybrane znaki literą W, znaki nieprzyjęte z powodu sąsiedztwa literą N oraz znaki jeszcze nieprzejrzane literą O. Gdy budujesz zestaw końcowy, osobno zapisuj dowód braku konfliktu, dowód braku możliwości dołączenia i, jeśli jest wymagany, dowód górnego ograniczenia liczebności. Każdy z dowodów odpowiada na inne pytanie. Nie zastępuj ich stwierdzeniem, że plansza wygląda regularnie.

## 2. Teoria w czterech krokach

### 2.1. Jawne połączenie, a nie fizyczne sąsiedztwo

Plansza składa się ze skończonego zbioru oznaczonych pól V i listy krawędzi E. Każda krawędź łączy dokładnie dwa różne pola, a relacja jest symetryczna. Umieszczona między A i B kreska oznacza wyłącznie określony w grze zakaz jednoczesnego wyróżnienia A i B. Jeżeli autor nie wpisał krawędzi A–C, to w kompletnej planszy nie ma tego zakazu dla tej pary. Nie wnioskujemy o krawędziach na podstawie odległości liter na rysunku. Dwie kartki mogą przedstawiać tę samą listę połączeń w dwóch zupełnie różnych układach graficznych.

Zbiór I nazywamy niezależnym, jeżeli żadna krawędź nie ma obu końców należących do I. To pojęcie matematyczne, niezwiązane z niezależnością zdarzeń losowych. Dla dowodu wystarczy sprawdzić każdą krawędź z jawnej kompletnej listy. Gdy lista nie jest kompletna, nie mamy podstaw do przeniesienia dowodu na nieznane połączenia. Pusty zbiór jest niezależny, lecz przy niepustej planszy można do niego dołożyć co najmniej jedno pole.

### 2.2. Maksymalny przez dołączanie

Układ niezależny jest maksymalny względem dołączania, jeżeli żadnego jeszcze niewybranego pola nie można dołączyć, zachowując wszystkie dotychczasowe wybory i regułę braku sąsiadujących wyróżnień. Dla każdego niewybranego pola możemy wskazać co najmniej jednego wybranego sąsiada. Jest to równoważne warunkowi maksymalności: gdyby pole takiego sąsiada nie miało, moglibyśmy je dołączyć bez konfliktu. I odwrotnie, jeśli każde niewybrane pole ma wybranego sąsiada, żadne nie nadaje się do prostego dołączenia.

Ten dowód nie wymaga wiedzy o tym, ile innych niezależnych układów można zbudować od nowa. Maksymalność jest własnością względem operacji dołączenia przy zachowaniu tego, co już wybrano. Nie zakazuje ona zastąpienia jednego wybranego pola kilkoma innymi. Dwie odmienne końcowe konfiguracje mogą więc obie być maksymalne, a mimo to jedna może zawierać więcej znaków.

### 2.3. Największy przez liczebność

Układ największy jest niezależny i ma taką liczebność, że nie istnieje żaden niezależny układ o większej liczebności na tej samej planszy. Nazywa się go maksimum, a jego liczebność oznaczamy symbolem α. Nie oznacza to, że tylko jeden układ ma tę liczebność; może istnieć kilka różnych rozwiązań osiągających α. Każdy największy układ jest maksymalny, bo możliwość dołożenia pola przeczyłaby największej liczebności. Odwrotna implikacja nie obowiązuje.

| Właściwość | Co trzeba wykazać |
|---|---|
| Niezależność | Brak krawędzi między wybranymi polami |
| Maksymalność | Niezależność oraz wybrany sąsiad każdego niewybranego pola |
| Największa liczebność | Niezależność oraz dowód, że nie da się wybrać więcej pól na całej planszy |

W małych zadaniach przydatne jest dzielenie planszy na rozłączne bloki, w których każda para pól jest połączona krawędzią. Z każdego takiego bloku niezależny układ może wybrać co najwyżej jedno pole. Gdy wszystkie pola należą do dokładnie jednego z b bloków, otrzymujemy górne ograniczenie α≤b. Jeżeli dodatkowo występuje układ niezależny zawierający dokładnie b pól, to ograniczenie i konstrukcja wspólnie dowodzą α=b. Samo pokazanie rozwiązania o b polach daje jedynie dolne ograniczenie, a samo podzielenie planszy na b bloków jedynie górne. Mogą się one nie spotkać; wtedy nie wolno ogłaszać największego układu jako dowiedzionego.

### 2.4. Kolejność rozpatrywania i zakres analogii

Wprowadźmy prostą papierową regułę: przejrzyj pola w podanej kolejności, przyjmij pole, jeśli nie jest połączone z żadnym dotąd przyjętym, w przeciwnym razie pozostaw je niewybrane. Nie usuwaj wcześniejszych wyborów. Po przejrzeniu kompletnej listy otrzymamy niezależny zestaw, ponieważ żadne przyjęcie nie wprowadza krawędzi do środka. Każdy niewybrany znak miał w chwili odrzucenia przyjętego sąsiada; ten sąsiad pozostał aż do końca. Zatem wynik jest maksymalny względem dołączania. Nie wynika z tego, że liczebność zawsze jest największa. Przedstawione w stacjach kolejności są wyłącznie drukowanymi łamigłówkami.

Jeżeli ktoś rozpatruje kilka pól jednocześnie, oddzielne sprawdzenie każdego z nich względem starego zestawu może nie wystarczyć: nowe pola same mogą być sąsiadami. Nie zmieniaj reguły po fakcie, aby uznać wynik za zgodny. Najpierw ustal, czy zadano odczyt kolejny, czy jednoczesny, a następnie sprawdź konflikty w pełnym otrzymanym zestawie. W matematycznej analogii lokalnej informacji często istotne jest to, co może zostać ustalone na podstawie sąsiedztwa, a co wymaga danych o całej planszy. Historyczne modele tworzenia wzorców w innych dziedzinach są znacznie bogatsze niż ta gra: zawierają inne założenia, dynamikę i właściwości, których tu nie reprezentujemy. Z tej łamigłówki nie wnioskujemy o fizjologii, rozwoju organizmów ani rzeczywistym zastosowaniu.

![Trzy pola w linii i dwa różne niezależne układy maksymalne: środkowe samo oraz oba skrajne; tylko drugi ma największą liczebność](6_1_praktyka_sasiedztwo_i_maksymalnosc.svg)

```mermaid
flowchart TD
 A["📄 jawna lista krawędzi"] --> I{"Czy istnieje krawędź między wybranymi?"}
 I -->|tak| X["Niezależność niespełniona"]
 I -->|nie| M{"Czy każdy niewybrany ma wybranego sąsiada?"}
 M -->|nie| D["Możliwe dołączenie"]
 M -->|tak| L["Układ maksymalny"]
 L --> G{"Czy mamy górną granicę liczebności równą konstrukcji?"}
 G -->|tak| B["Układ największy"]
 G -->|nie| U["Największa liczebność nieudowodniona"]
```

Alternatywa: najpierw sprawdzamy brak konfliktu w ścisłym sensie listy krawędzi. Następnie badamy każde niewybrane pole. Dopiero dopasowanie udowodnionego górnego ograniczenia liczebności do rzeczywistej konstrukcji pozwala stwierdzić, że zbudowano układ największy.

## 3. Rozwiązany przykład W: trzy litery

Plansza ma pola A,B,C oraz dokładnie dwie krawędzie A–B i B–C. Krawędzi A–C nie ma. Zestaw I1 zawierający tylko B jest niezależny; oba pola A i C są połączone z B, więc nie można bez jego usunięcia dodać żadnego z nich. Liczebność I1=1. Zestaw I2 zawierający A i C jest niezależny i maksymalny, bo niewybrane B sąsiaduje z obydwoma.

I2 jest również największy. Aby to wykazać, dzielę wszystkie pola na rozłączne bloki (A,B) oraz (C). W pierwszym bloku można wybrać najwyżej jedno pole, w drugim również najwyżej jedno. Zatem α≤2. Ponieważ I2 rzeczywiście ma dwa pola i jest niezależny, α≥2. Ostatecznie α=2. Nie użyłem samej maksymalności jako dowodu globalnego maksimum.

Przy kolejności B,A,C reguła papierowa najpierw wybiera B, a potem odrzuca jego dwóch sąsiadów: otrzymujemy I1. Przy kolejności A,C,B otrzymujemy I2. Ten sam graf pozwala na dwa różne końcowe wyniki. Nie zmieniły się definicje pól, krawędzie ani funkcja liczebności; zmieniła się kolejność. Gdyby na innej planszy brakowało informacji o krawędzi A–C, nie wolno by potwierdzić niezależności I2 w pełnej nieznanej planszy. Właśnie jawna lista połączeń umożliwiła dowód.

## 4. Stacje praktyczne 📝

### A. Pięć pól: dwa dowody o różnym zakresie

Na planszy A pola 1,2,3,4,5 są połączone dokładnie krawędziami 1–2, 2–3, 3–4, 4–5. Rozpatruj osobno proponowane układy U=(2,4), V=(1,3,5), W=(1) oraz R=(2,3). Nawiasy są zapisem zbioru pól, nie oznaczają kolejności.

1. Dla każdego układu sprawdź wszystkie cztery krawędzie. Wypisz ewentualny konflikt i zaznacz, gdzie niezależność jest spełniona. Nie przechodź do oceny maksymalności układu R, zanim nie rozpoznasz jego własności podstawowej.
2. Dla U i V zbuduj świadectwo maksymalności: wypisz po jednym przyjętym sąsiedzie każdego niewybranego pola. Wyjaśnij, dlaczego chodzi o każdego niewybranego, a nie tylko o jednego przykładowego.
3. Dla W wskaż wszystkie pojedyncze pola, które można dołożyć bez usuwania 1. Czy W jest niezależny i dlaczego nie jest maksymalny? Nie wprowadzaj od razu dwóch nowych pól bez sprawdzenia ich własnego połączenia.
4. Ułóż rozłączny podział planszy na bloki (1,2), (3,4), (5). Uzasadnij górne ograniczenie α i podaj konstrukcję osiągającą tę granicę. Dlaczego U nie wystarcza do dowodu tej samej największej liczebności, mimo że nie da się go powiększyć przez proste dołączenie?
5. Przejrzyj pola w kolejności 2,4,1,3,5, a następnie od nowa w kolejności 1,3,5,2,4. Po każdym kroku zapisz przyjęte pola oraz przyczynę odrzucenia, jeśli wystąpiło. Porównaj oba końcowe zestawy.
6. Zapisz krótki wniosek: co o tablicy mówi układ maksymalny, a co mówi dowód największej liczebności? Podaj konkretną parę kontrprzykładów U i V, nie przepisuj tylko definicji.

### B. Gwiazda i rozłączne bloki

Plansza B składa się z centralnej litery H i czterech skrajnych liter A,B,C,D. Jedynymi krawędziami są H–A, H–B, H–C, H–D. Nie ma połączeń pomiędzy literami skrajnymi. W alternatywnej planszy B' dopisano dodatkowe połączenie A–B. Pozostałe trzy krawędzie i H–A zachowano, czyli wszystkie cztery krawędzie do H nadal istnieją.

1. Dla układu (H) podaj świadectwo niezależności i maksymalności. Czy pojedynczy wybrany znak może blokować wszystkie pozostałe względem dołączania? Uzasadnij na podstawie listy krawędzi.
2. Zbuduj w B układ o największej liczebności. Wykaż górne ograniczenie przez rozłączne bloki obejmujące wszystkie pola, a nie tylko przez fakt, że wybrałeś wszystkie cztery skrajne litery.
3. Dla B' sprawdź, czy dotychczasowy największy zestaw pozostaje niezależny. Podaj dokładnie, którego warunku nie spełnia. Znajdź w nowej wersji dwa różne układy największe o tej samej liczebności.
4. Udowodnij górne ograniczenie α dla B' przez bloki (H,A,B), (C), (D). Sprawdź najpierw, czy wszystkie pary w bloku trójelementowym są połączone. Wyjaśnij, dlaczego rozłączne bloki nie muszą mieć tej samej liczebności.
5. Przyjmij kolejność H,A,B,C,D dla obu plansz. Następnie w B' użyj kolejności A,B,C,D,H. Oblicz wyniki i porównaj je z największą liczebnością każdej planszy.
6. Wyjaśnij różnicę między zmianą układu poprzez inne rozpatrzenie tej samej planszy a zmianą możliwej największej liczebności po dopisaniu krawędzi. Napisz dwa zdania, które rozróżniają te dwa przypadki.

### C. Jednoczesność i rozłączność

Plansza C ma pola 1,2,3,4,5,6 oraz krawędzie 1–2, 2–3, 3–4, 4–5, 5–6. Początkowo wybrano tylko 1. Ktoś sprawdza jednocześnie kandydatów 3 i 4 względem starego zestawu i uważa, że obu można przyjąć. Inna osoba przyjmuje ich kolejno. Wersja C' ma dodatkowo usuniętą krawędź 3–4, lecz poza tym tę samą listę.

1. Sprawdź oddzielnie zestaw (1,3) i (1,4), następnie (1,3,4). Zapisz, dlaczego wyniki pierwszych dwóch sprawdzeń nie rozstrzygają trzeciego.
2. Dla C przejrzyj po początkowej 1 kolejność 3,4,2,5,6. Oblicz zestaw końcowy. Narysuj świadectwo, podając dla każdego odrzuconego pola wybranego sąsiada.
3. W C zmień tylko kolejność na 4,3,2,5,6 po początkowej 1. Oblicz wynik. Czy otrzymasz ten sam zbiór znaków i tę samą liczebność?
4. Dla C wyznacz górne ograniczenie, korzystając z par (1,2), (3,4), (5,6), i podaj rzeczywistą konstrukcję o tej wielkości. Rozstrzygnij, czy oba końcowe układy są największe.
5. Dla C' ponownie sprawdź (1,3,4). Czy można dołożyć 6? Wyznacz największą liczebność przez podział na bloki (1,2), (3), (4,5), (6), lecz najpierw wskaż krawędzie w blokach. Podaj niezależną konstrukcję osiągającą ograniczenie, jeśli istnieje.
6. Napisz trzyzdaniową notę: oddzielne sprawdzenie kandydatów względem starego układu, zgodność nowego kompletnego układu oraz wynik po zmianie listy krawędzi. Nie utożsamiaj usunięcia krawędzi ze zmianą kolejności.

### D. Nieznana krawędź i granica dowodu

Plansza D zawiera A,B,C,D, jawnie podane krawędzie A–B i C–D. Wszystkie inne połączenia są jawnie wykluczone oprócz pary B–D, której status nie został odczytany. Autor podaje dwie możliwe pełne wersje: D0 bez B–D i D1 z B–D. Dwa wybrane zestawy to X=(B,D), Y=(A,C). Dla porównania rozważ także jednoelementowy Z=(B).

1. Wypisz pełne listy krawędzi D0 i D1. Sprawdź dla X i Y niezależność w obydwu wersjach. Który zbiór można potwierdzić jako niezależny we wszystkich podanych kompletacjach?
2. Dla Y znajdź świadectwo maksymalności w obu wersjach: wskazuj połączenia każdego niewybranego pola z którymś wybranym. Czy nieznana wcześniej krawędź jest w tym rozumowaniu potrzebna?
3. Dla D0 i D1 dowiedź największej liczebności przy pomocy rozłącznych bloków (A,B), (C,D) i konstrukcji. Wyjaśnij, czy zmiana krawędzi musi zawsze zmniejszyć największą liczebność.
4. Dla Z wskaż w każdej wersji wszystkie pola możliwe do pojedynczego dołączenia. Czy listy są takie same? Podaj przykład pola, które można dołożyć w D0 i nie można w D1.
5. Zapisz dwa różne zdania: „największa liczebność nie zależy od nieznanej krawędzi w dwóch określonych wersjach” i „każdy układ największy jest niezmienny”. Oceń prawdziwość obydwu na przykładzie X i Y. Nie myl stabilności wartości liczbowej ze stabilnością zbioru rozwiązań.
6. Przygotuj krótką tabelę statusu dla X,Y,Z (niezależność, maksymalność, największa liczebność, zależność od brakującej informacji). Opisz, czego można dowieść mimo niepełnej listy, a czego nie. Dotyczy to wyłącznie jawnie dwóch podanych kompletacji, nie dowolnych innych nieznanych połączeń.

## 5. Źródła i materiały uzupełniające

- [Max Planck Institute for Informatics, Theory of Distributed Systems, Lecture 5](https://www.mpi-inf.mpg.de/fileadmin/inf/d1/teaching/winter16/tods/ToDS.pdf), 2016, EN — definicje układu niezależnego, maksymalnego i największego; wykorzystano tylko pojęcia matematyczne.
- Darij Grinberg, [Lecture 23](https://www.cip.ifi.lmu.de/~grinberg/t/22s/lec23.pdf), 2023, LMU, EN — teoria grafów i niezależność.
- Collier i in. (1996), [Pattern formation by lateral inhibition with feedback](https://ora.ox.ac.uk/objects/uuid%3Ae2350662-be56-4e10-8b57-7b3f207d9fab), EN, Oxford repository, artykuł pierwotny. Wyłącznie kontekst historyczny: złożone modele tworzenia wzorców nie są tożsame z naszą papierową regułą. Nie odwzorowujemy ich, nie wykorzystujemy parametrów, wyników, procedur ani zastosowań biologicznych.
- [Nancy Ann Lynch, MIT OpenCourseWare, Lecture 19: Synchronous Distributed Algorithms: Symmetry-Breaking](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/resources/lecture-19-synchronous-distributed-algorithms-symmetry-breaking/), 2015, EN, nagranie akademickie; kontekst matematyczny rozróżnienia konfiguracji.
- [Lecture 8: Independent Sets, Covers and Maximum Bipartite Matching](https://www.youtube.com/watch?v=wA6yz9EMIZM), Advanced Graph Theory IITK/NPTEL, ok. 2018, EN, Indie; pojęcia niezależnych zbiorów.
- [Linear Programming 13: Maximum Independent Set](https://www.youtube.com/watch?v=R79vlRyL2VY), Colorado State University, ok. 2020, EN, USA, wykład matematyczny. Nie używamy oprogramowania ani metod obliczeniowych z nagrania.
- [Adriana Hansberg, Algoritmos y el problema de la independencia en gráficas](https://www.matmor.unam.mx/ventanadiscreta/), UNAM, 2015, ES, publiczna karta warsztatu o maksymalnej liczebności.

Źródła i metadane odnośników sprawdzono 27.12.2026, nagrań nie odtwarzano. Licencji ponownego użycia nie potwierdzono — tylko linki. Tabele, grafika i animacja są autorskimi abstrakcyjnymi schematami.

## 6. H5P i samosprawdzenie

[Pakiet H5P](../h5p/6_1_praktyka_sasiedztwo_i_maksymalnosc.h5p): cztery hotspoty, cztery ręcznie przełączane plansze, oryginalny GIF czteroklatkowy (1,8 s na klatkę, bez zapętlenia), trzy pytania z feedback. Dostępny odpowiednik tekstowy pod animacją i w tabelach. Pakiet sprawdzono statycznie, bez importowania i potwierdzania renderu w Moodle. Rozwiązanie zadań nie wymaga obrazu ani animacji.

[Osobny klucz z rubryką samooceny](6_1_praktyka_sasiedztwo_i_maksymalnosc_klucz.md), [12 pytań samosprawdzenia](6_1_praktyka_sasiedztwo_i_maksymalnosc_samosprawdzenie.gift), nie jest to bank oceniania.

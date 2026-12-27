# 61.1 – Ćwiczenie formujące: klad, grupa niepełna i grupa z różnych gałęzi

**Czteroletni kurs naturopaty · semestr V · moduł 61: botanika medyczna i farmakognozja. Samodzielna praktyka papierowa, nieoceniana.** 🌿 Przedmiotem jest terminologia systematyki i czytanie jawnie zadanego, ukorzenionego drzewa fikcyjnych znaków. Nie używamy rzeczywistych organizmów, roślin, próbek, produktów, sekwencji ani danych biologicznych. Nie określamy przynależności faktycznych gatunków, nie rekonstruujemy ich pochodzenia i nie uczymy procedur badawczych, hodowli, pozyskiwania surowców, diagnozowania ani stosowania preparatów. Ćwiczenie nie dotyczy kursu dwuletniego. Żadne z użytych symboli nie reprezentują osób.

## 1. Słownik

Drzewo ukorzenione jest modelem zależności, w którym wskazano początek oraz rozgałęzienia. Węzły umieszczone wewnątrz drzewa oznaczają w naszym modelu jawnie podane węzły przodków; końce nazywamy liśćmi. Kierunek krawędzi prowadzi od korzenia ku potomkom. Krawędzie nie mają skali czasu, długości, liczby zmian ani odległości biologicznej. W zadaniach przyjmuje się strukturę za podaną, nie wyznacza jej z właściwości znaków.

Wspólny przodek dwóch węzłów jest takim węzłem, od którego wzdłuż zaznaczonych krawędzi można dotrzeć do obu. Najbliższy wspólny przodek, oznaczany MR, to ten wspólny przodek, który leży najdalej od korzenia w kierunku rozpatrywanych końców. W ukorzenionym drzewie pozbawionym połączeń dodatkowych taki węzeł jest jednoznaczny dla określonej pary. Nie należy go wybierać według odległości napisów na kartce, kąta gałęzi, wielkości symbolu albo kolejności czytania. Wszyscy końcowi członkowie kladu są potomkami wspólnego węzła, ale sam fakt wspólnego przodka nie wystarcza do uznania dowolnego zbioru za cały klad.

Grupa **monofiletyczna** obejmuje danego przodka i wszystkie jego potomne linie. W zadanym skończonym drzewie sprawdzamy, czy zawiera cały podzbiór węzłów i liści danego przodka. Grupa **parafiletyczna** obejmuje przodka i część jego potomków, pozostawiając poza grupą co najmniej jedną potomną linię. Grupa **polifiletyczna** zbiera elementy różnych linii, nie obejmując najbliższego wspólnego przodka całej grupy, często według właściwości wspólnej na poziomie wyglądu lub funkcji, ale nie odzwierciedlającej pełnej relacji pochodzenia. W naszej grze członkostwo przodka i każdego węzła jest jawne. To ważne: jeżeli podano tylko listę końców, nie zawsze można rozstrzygnąć, czy ktoś miał na myśli grupę parafiletyczną, czy polifiletyczną, gdy nie określił włączenia przodka. Możemy natomiast sprawdzić, czy lista jest dokładnie pełnym zbiorem liści jakiejś gałęzi.

| Pojęcie | Przodek w grupie | Potomkowie | Pułapka |
|---|---|---|---|
| Mono | tak | wszyscy | nie wystarczy dowolny wspólny przodek |
| Para | tak | tylko część | pominięta linia nadal ma tego przodka |
| Poli | nie, w odniesieniu do MR wszystkich członków | grupowane różne linie | podobieństwo nie dowodzi pełnej wspólnej gałęzi |
| Nieustalone | brak informacji | niepełny opis | lista końców nie rozstrzyga członkostwa przodka |

To ćwiczenie nie dotyczy poprawności nadawania nazw gatunkowych. Katalog służy wyłącznie czytaniu struktury, której prawdziwość jest założona przez treść zadania. Nie rozstrzygamy, czy hipotetyczne znaki mają cechy dziedziczone, analogiczne lub zbieżne: znaki są umowne. Nie konstruujemy drzewa z tabeli cech. W rzeczywistej systematyce nazwy i hipotezy o relacjach mogą wymagać wielu odrębnych źródeł dowodu. Tutaj wartością jest precyzyjne odróżnienie relacji w już zadanym modelu od wniosku, którego model nie zawiera.

## 2. Rozwiązany przykład

W drzewie T0 korzeń Q ma dzieci R i S. Węzeł R ma dzieci A i B, węzeł S ma dzieci C i T, węzeł T ma dzieci D i E. A, B, C, D, E są końcami fikcyjnych linii. Nie ma dodatkowych gałęzi. Członkostwo w przykładowych grupach podajemy bez domyślnych elementów.

```mermaid
flowchart TD
 Q["Q – korzeń"] --> R["R"]
 Q --> S["S"]
 R --> A["A"]
 R --> B["B"]
 S --> C["C"]
 S --> T["T"]
 T --> D["D"]
 T --> E["E"]
```

Alternatywa tekstowa: Q→R,S; R→A,B; S→C,T; T→D,E. Cały klad R to R,A,B; cały klad S to S,C,T,D,E; klad T to T,D,E. MR(D,E) jest T, MR(C,D) jest S, MR(A,D) jest Q. Grupa X={S,C,T,D,E} jest monofiletyczna, ponieważ obejmuje S i wszystkich potomków. Grupa Y={S,C} jest parafiletyczna w tym modelu: obejmuje S i część jego potomków, ale pomija linię T z D i E. Grupa Z={A,D} jest polifiletyczną grupą różnych linii, ponieważ najbliższy wspólny przodek Q należy do drzewa, lecz nie należy do Z. Gdyby zamiast Z podano jedynie listę końców i ukryto definicję członkostwa przodka, nie moglibyśmy rozstrzygnąć rodzaju niepełnej grupy; moglibyśmy jedynie stwierdzić, że A,D nie stanowią pełnego zbioru liści żadnej gałęzi.

Obrót gałęzi R tak, by B narysować przed A, nie zmienia tych zależności. Podobnie zamiana położenia C i T przy S nie zmienia MR(D,E). Nie oceniamy zaawansowania znaków na podstawie liczby widocznych narożników. Znaki C i D mogą sąsiadować na kartce i nadal nie być jedyną kompletną parą potomków wspólnego węzła: ich MR jest S, którego potomkiem jest również E. Wspólne pochodzenie w zadanym modelu wymaga uwzględnienia całej gałęzi, a nie sąsiedztwa na rysunku.

[Autorska infografika SVG](61_1_praktyka_klad_i_grupa.svg) jest skrótem pojęć. [Pakiet H5P](../h5p/61_1_praktyka_klad_i_grupa.h5p) zawiera cztery pola odkrywane pojedynczo, cztery statyczne slajdy, jednorazową czterosekundową animację i dwa pytania z feedbackiem. Pełny odpowiednik tekstowy przedstawiono w tabeli i opisie powyżej. Nie ma dźwięku, migotania ani konieczności oglądania animacji. Nie jest to narzędzie oceny ani biologiczny model symulacyjny.

## 3. Sześć stacji papierowych

W każdej stacji pracuj z widoczną listą krawędzi oraz jawnie opisanymi zbiorami. Wymień węzeł MR, wszystkie należne potomne elementy i wskaż, które wpisy grupy są obecne lub pominięte. Nie odtwarzaj rzeczywistych danych. Wszystkie użyte liczby oznaczają tylko identyfikatory węzłów lub liczbę znaków. Klucz służy samodzielnej korekcie.

### A. Dokładna zawartość gałęzi

Drzewo T1: U→V,W; V→A,X; X→B,C; W→D,E. Wszystkie końce A,B,C,D,E podano, nie ma innych krawędzi. Grupa G1={V,A,X,B,C}; G2={V,A}; G3={A,D}; G4={X,B,C}; G5={U,V,A,X,B,C,W,D,E}. Dla każdej grupy wskaż najbliższy wspólny węzeł przodka i sprawdź, czy został do niej włączony. Jeśli w grupie jest przodek, wypisz jego potomków. Jeżeli nie ma przodka, wskaż, który węzeł jest poza członkostwem. Rozstrzygnij rodzaj grupy według definicji, nie wielkości zbioru. Redaktor zamierza podpisać G1 i G2 jako „klad V” tylko dlatego, że obie zawierają V. Popraw podpis G2 i podaj kontrprzykład: konkretną pominiętą linię wraz z jej potomkami. Wskaż też, dlaczego G4 może być mniejszym pełnym kladem wewnątrz G1, bez sprzeczności z tą klasyfikacją.

### B. Lista samych końców i nieujawniony przodek

Drzewo T2: K→L,M; L→A,B; M→C,N; N→D,E. W rejestrze 1 podano tylko końce C,D,E; wiadomo, że lista zawiera wszystkie końce wybranej gałęzi, ale nie wpisano jej węzłów wewnętrznych. W rejestrze 2 podano C,D, a w definicji członkostwa pominięto informację o M i N. W rejestrze 3 podano dosłownie {M,C,N,D}, co jawnie wyłącza E. W rejestrze 4 podano {C,D}, a dopisek stwierdza, że M nie należy do grupy.

Dla każdego rejestru wyznacz pełny zbiór końców najbliższego wspólnego przodka. Wskaż, która lista dokładnie odpowiada zbiorowi liści danej gałęzi. Dla rejestru 2 przedstaw dwa możliwe jawne zbiory zgodne z listą końców, jeden zawierający M, drugi bez M. Porównaj rejestry 3 i 4. W jakim przypadku wiemy o włączeniu wspólnego przodka, a w jakim wiemy o jego wyłączeniu? Nie uzupełniaj domyślnie członkostwa z samego brzmienia nazwy grupy. Jeśli opis nie wystarcza do ścisłej klasyfikacji, zaznacz ograniczenie odpowiedzi.

### C. Zmieniony układ rysunku

Rysunek 1: korzeń H rozgałęzia się na I i J. I prowadzi do A i B, J do C i K, K do D i E. Rysunek 2: H→J,I; J→K,C; K→E,D; I→B,A. Oba przedstawiono na papierze poprzez listy krawędzi, a inna kolejność dzieci odpowiada obrotowi gałęzi. W rysunku 3 H→J,I; J→D,K; K→C,E; I→B,A. 

Porównaj pary A,B, C,D i D,E w trzech rysunkach; podaj ich najbliższych wspólnych przodków. Wskaż, który z rysunków przedstawia to samo ukorzenione drzewo co rysunek 1 i uzasadnij za pomocą zbioru krawędzi. W rysunku 3 znajdź inny pełny klad o dwóch końcach ograniczony do potomków K. Czy grupa {K,D,E} jest pełnym kladem w rysunku 1 oraz w rysunku 3? W drugim przypadku rozważ, czy zawiera element spoza potomków K. Odróżnij realną zmianę połączenia w zadanym modelu od zmiany kolejności gałęzi na papierze. Nie twierdź, że zmiana rysunku rekonstruuje rzeczywistą historię.

### D. Wspólny kolor nie jest pełną gałęzią

Drzewo T3: Z→P,Q; P→A,B; Q→C,R; R→D,E. Znak graficzny gwiazda umieszczono przy A i D, a kwadrat przy B i E. C ma kółko. Opis mówi wprost, że są to etykiety drukarskie bez informacji o ich pochodzeniu. Grupa „Gwiazda” ma skład {A,D}; grupa „Kwadrat” ma skład {B,E}. Jako osobny zbiór podano {P,A,B}. 

Ustal MR dla Gwiazdy i Kwadratu, a następnie wymień wszystkie końcowe potomki tego węzła. Czy zbiory gwiazd albo kwadratów są pełnymi kladami? Czy ich elementy są różnymi wyglądami tego samego symbolu, czy jedynie mają taki sam nadruk? Wskaż pełny klad P i wyjaśnij, dlaczego jego dwa końce mają różne znaczniki drukarskie, a mimo to struktura nadal zawiera pełną gałąź. Odróżnij definicję wyróżnionego zbioru na podstawie znaczników od definicji kladu. Nie wnioskuj, czy znaczniki są dziedziczone lub powstają niezależnie, bo treść zadania nie dostarcza historii tych właściwości.

### E. Ujawnienie nowej gałęzi zmienia zakres twierdzenia

Pierwszy szkic T4a podaje: X→Y,Z; Y→A,B; Z→C,D. W podpisie stwierdzono, że U={Y,A,B} zawiera pełną gałąź Y w tym szkicu. Drugi szkic T4b zawiera tę samą listę i dodatkowo Y→E. Tutaj autor jawnie dodaje nowy końcowy element E do wymienionego drzewa. Skład U pozostaje bez zmian. W trzecim szkicu T4c dodatkowy E zostaje umieszczony jako dziecko Z zamiast Y, wszystkie pozostałe krawędzie jak w T4a. 

W każdym szkicu podaj zbiór wszystkich potomków Y. Zdecyduj, czy grupa U jest pełnym kladem, czy częścią zawierającą przodka wraz z niepełnym zestawem potomków. Oddziel prawidłowy opis T4a od prawdziwości tego samego podpisu w T4b. Czy samo ujawnienie nowego końca zawsze zmienia ocenę grupy U? Pokaż kontrprzykład T4c. Napisz adnotację uwzględniającą wersję modelu i miejsce dodanej krawędzi. Nie interpretuj wariantów jako rzeczywistego odkrycia lub zmiany w przyrodzie.

### F. Recenzja podpisu

Autor katalogu napisał: „Jeżeli dwa końce mają wspólnego przodka, zawsze są pełnym kladem. Jeżeli zamieniamy miejscami gałęzie, zmieniamy pochodzenie. Gdy dwa końce mają identyczną etykietę, muszą tworzyć klad. Lista dwóch końców wystarcza, aby rozstrzygnąć, czy każda niepełna grupa jest para- albo polifiletyczna”. Dla każdego zdania wskaż dokładny kontrprzykład z A–E. Napisz cztery poprawione zdania: kryterium pełnej gałęzi; niezmienniki obrotu; rozróżnienie znacznika i relacji; jawność członkostwa MR. Zaznacz, że poznane drzewo nie zostało wywnioskowane z danych biologicznych. Na końcu dodaj osobne zdanie o braku skali na krawędziach: sama długość kreski nie jest informacją o czasie lub liczbie zmian.

## 4. Materiały źródłowe i media

- [Richard P. Meisel, Teaching Tree-Thinking to Undergraduate Biology Students, 2010, Evolution: Education and Outreach](https://pmc.ncbi.nlm.nih.gov/articles/PMC3092386/), źródło edukacyjne o czytaniu drzew i częstych nieporozumieniach; EN. Nie kopiujemy diagramów i przykładów.
- [University of California Berkeley, Biology 1B Evolution Lecture 2, 2010](https://ib.berkeley.edu/courses/bio1b/evolutionspring12/pdfs/MoritzLecs1-10Notes.pdf), wykład o zdefiniowanych typach grup, EN.
- [Digital Atlas of Ancient Life, Phylogenetic Trees and Classification](https://www.digitalatlasofancientlife.org/learn/systematics/phylogenetics/trees-classification/), edukacyjny materiał instytucjonalny, EN.
- [Monophyly Paraphyly Polyphyly | Classification](https://www.youtube.com/watch?v=5Hp2v_2Qy1g), sci-ology, 15.01.2023, opis EN.
- [Monophyletic, Polyphyletic and Paraphyletic](https://www.youtube.com/watch?v=Chownqb7n6I), Professor Pudim, 19.03.2020, opis EN, język odtwarzania niepotwierdzony.
- [Monophyletic, paraphyletic, and polyphyletic](https://www.youtube.com/watch?v=2s1tKzJ-Jeg), Professor Laura, rok 2020 według indeksu, opis EN.

Sprawdzono publiczne metadane. Odtwarzania, napisów, języka audio i licencji na ponowne wykorzystanie nie potwierdzono; odsyłamy wyłącznie do źródeł, nie kopiujemy filmów, muzyki ani grafik. Nie dodano przypadkowych linków PL/CS/SK/RU/ZH/JA. Praktyka wykorzystuje wyłącznie własne abstrakcyjne znaki, a źródła służą do wyjaśnienia pojęć. 

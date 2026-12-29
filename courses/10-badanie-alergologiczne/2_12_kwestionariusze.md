# 2.12. Kwestionariusze — model relacji wskaźnik–pojęcie: odbicie a indeks złożony

> Opracowanie dydaktyczne do niezależnej recenzji specjalisty. Wyłącznie własne, fikcyjne karty opisujące papierowe albumy i ich symbole. Tekst **nie** jest instrukcją tworzenia, stosowania, wypełniania, punktowania lub interpretacji kwestionariusza alergologicznego ani żadnej innej ankiety dotyczącej człowieka. Nie zawiera danych, pytań o zdrowie, klinicznych skal, progów, badań, diagnostyki, zaleceń czy procedur. Nie przeprowadzamy rzeczywistych badań ani oceny uczestników. Przed wykorzystaniem w rzeczywistym nauczaniu wymagana recenzja specjalisty.

## 1. 🎯 Cel dydaktyczny

Temat kwestionariuszy obejmuje również rozumienie roli poszczególnych pozycji w modelu pojęcia. Identyczny wygląd tabeli nie przesądza, czy jej kolumny są wskaźnikami postulowanego wspólnego stanu, czy składnikami zdefiniowanego indeksu. W tym rozdziale ograniczamy się do abstrakcyjnej analizy **kierunku relacji** na papierowych planszach. Nie ustalamy właściwości prawdziwych narzędzi, osób ani procesów. Pracujemy na deklaracjach modelu podanych wprost w legendzie, nie odkrywamy ich na podstawie danych.

Po ćwiczeniu uczestnik potrafi:

- rozpoznać model wskaźników skutkowych (nazywanych refleksyjnymi), w którym strzałka biegnie od postulowanego pojęcia do jego przejawów;
- odróżnić składniki umownego indeksu złożonego, którego definicja nadaje im znaczenie części tworzących wynik;
- porównać konsekwencję usunięcia zaobserwowanego pola z konsekwencją zmiany definicji indeksu;
- odróżnić tę ostatnią konstrukcję od twierdzenia, że składniki stanowią rzeczywiste przyczyny zjawiska;
- właściwie pozostawić nieznaną relację jako nierozstrzygniętą, nawet jeżeli dwie tabele mają wszystkie liczby jednakowe.

Używamy czterech skrótów **O/S/D/G**: odbicie, skład, definicja, granica.

## 2. 📚 Teoria: co oznaczają strzałki?

Precyzyjne rozróżnienie jest ważne, ponieważ samo określenie „formatywny” bywa używane w różnych znaczeniach. Bollen i Bauldry (2011) wyróżniają między innymi wskaźniki skutkowe, wskaźniki przyczynowe i wskaźniki kompozytowe, a także zmienne pełniące odmienną rolę współzmiennych. W szczególności nie utożsamiają wag przyjętych w indeksie z oszacowanym wpływem przyczynowym. W naszej pracowni użyjemy tylko dwóch **jawnie zdefiniowanych schematów** i symbolicznie pokażemy trzeci jako różną możliwość, której karty nie potwierdzają. Nie zajmujemy się dopasowaniem modeli, analizą skal ani testami statystycznymi.

**Model O — postulowany stan i jego odbicia.** Wyobraź sobie fikcyjną, narysowaną na papierze matrycę U. Wydrukowana legenda mówi, że matryca posiada stan 0 lub 1, a trzy osobne okienka A, B, C pokazują ślady tego samego stanu. Jest to założenie o umownym świecie zadania, nie wynik obserwacji. Można stracić możliwość odczytania jednego okienka, a definicja stanu matrycy zostaje taka sama. Tracimy jeden ślad, nie zmieniamy treści pojęcia U. Nie twierdzimy, że usunięcie wskaźnika skutkowego zawsze w rzeczywistym modelu jest obojętne: może zmienić dostęp do informacji lub zakres reprezentacji. W papierowej legendzie rozdzielamy pojęcie od sposobu uzyskania śladu.

**Model S — składniki umownego indeksu.** Inna karta mówi, że indeks J albumu jest zdefiniowany jako suma trzech umownych pól X, Y, Z, oznaczających części papierowego zestawu. Każde ma wartość 0 albo 1 zgodnie z danymi zadania. Jeśli zmienimy regułę definicji przez wyrzucenie Z, otrzymamy odmienny indeks J2, choć nazwa „album” może nadal występować. Jeżeli tylko brakuje zapisu Z w karcie, definicja J pozostaje niezmieniona, a wartości J nie znamy. W szczególności liczby nie są oceną jakości albumu ani prawdziwego twórcy; model został wymyślony dla ćwiczenia arytmetycznego i nie służy punktacji osoby.

**Model trzeciej relacji — hipoteza przyczynowa.** Zdanie, że zmiana X powoduje zmianę niezależnie pojmowanego U, nie jest tym samym co zapis definicyjny J = X + Y + Z. Równość jest tu umową o składzie indeksu, nie wynikiem ustalenia mechanizmu. Właściwe rozpoznanie tych różnych interpretacji wymaga odczytania założenia, które podano w zadaniu. Brak takiego założenia nie pozwala obliczyć kierunku strzałki z samej tabeli. Nie testujemy związków przyczynowych w praktyce i nie stosujemy takiego podejścia do zdrowia.

| Pole | Model O: wskaźnik skutkowy | Model S: część indeksu |
|---|---|---|
| Kierunek | postulat U → ślad A | pole X → zdefiniowany indeks J |
| Źródło relacji | legenda hipotetycznego modelu | jawna reguła definicyjna |
| Brak jednego zapisu | mniej śladów U; U jako pojęcie pozostaje | nie można ustalić pełnej wartości J bez brakującego składnika |
| Usunięcie pola z reguły | w tym modelu nie redefiniuje U | zdefiniowano inny indeks |
| Identyczne wartości kolumn | nie rozstrzygają mechanizmu | nie rozstrzygają rodzaju relacji |

```mermaid
flowchart TB
 subgraph O["🟦 O: założone odbicie jednego stanu"]
 U["Postulowany stan U"] --> A["Ślad A"]
 U --> B["Ślad B"]
 U --> C["Ślad C"]
 end
 subgraph S["🟨 S: definicja indeksu J"]
 X["Składnik X"] --> J["J = X + Y + Z"]
 Y["Składnik Y"] --> J
 Z["Składnik Z"] --> J
 end
 D["🟪 D: brak odczytu różni się od zmiany definicji"]
 G["⬜ G: tabela bez legendy nie ustala strzałek"]
 O --- D
 S --- D
 D --- G
```

**Alt tekstowy:** pierwsza część diagramu pokazuje U kierujące trzy strzałki do śladów A, B, C; druga trzy strzałki od X, Y, Z do zdefiniowanego indeksu J. Pod diagramem wspólna notatka: brak odczytu różni się od zmiany definicji, a tabela bez legendy nie ujawnia kierunku relacji. Nie ma połączenia pomiędzy modelem O i modelem S; to dwie niezależne konstrukcje. Strzałki są częścią umownej legendy.

## 3. 🧩 Przykład rozwiązany

Na papierowej karcie oznaczonej K1 narysowano tabelę: A=1, B=1, C=1. Legenda: A/B/C to trzy możliwe odbicia jednego postulowanego stanu U (model O), zapisanego w osobnej definicji. U nie jest sumą tych znaków. W drugiej karcie K2 te same trzy jedynki są trzema składnikami J, a legenda wyraźnie zapisuje J=A+B+C (model S). Zgodność powierzchniowa tabel nie pozwala utożsamić pojęć.

Jeżeli z K1 zniknie odczyt C, pozostają A=1, B=1 i nieznany C. To zmienia materiał, który możemy przeczytać, ale nie opis założonego stanu U. Nie przyznajemy temu stanowi wyniku, nie ustalamy jego wartości na podstawie dwóch śladów i nie oceniamy wiarygodności jakiegokolwiek narzędzia. W K2, jeśli zniknie zapis trzeciej wartości, J nadal oznacza sumę trzech pozycji, a jego pełnej wartości nie można odczytać z karty. Nie wolno samodzielnie w miejsce brakującej wartości wstawić zera. Jeśli zaś autor **jawnie** wprowadzi nową regułę J2=A+B, wtedy J2=2, niezależnie od tego, co zapisano o K2; jest to inna definicja. Dla kompletnego pierwotnego K2 przy trzech jedynkach J=3. Nie jest to dowód, że jedna reguła jest lepsza.

Rozróżnienie O/S/D/G pozwala wypowiedzieć cztery niezależne zdania: (O) tu A jest umownie śladem; (S) tam A jest składnikiem; (D) zniknięcie odczytu to nie skreślenie składnika definicji; (G) identyczny wydruk nie ujawnia mechanizmu. Ćwiczenie nie zawiera próby obliczenia wskaźnika człowieka ani tworzenia nowego kwestionariusza.

## 4. 📝 Pracownia papierowa — sześć stacji

Potrzebujesz tylko poniższego tekstu i kartki; żadnych danych z prawdziwej praktyki, sprzętu, aplikacji, osób do obserwacji czy ankietowania. W każdej stacji przygotuj trzy kolumny: **model z legendy**, **co dokładnie zmieniono**, **czego nie można wnioskować**. Odwołuj się do oznaczeń O, S, D, G, a nie do intuicji o prawdziwych procesach. Zrób całą stację samodzielnie, a następnie porównaj odpowiedzi z kluczem. Niejednoznaczność jest prawidłowym wynikiem, kiedy legenda nie określa relacji. Wartości 0 i 1 są abstrakcyjnymi symbolami kompletności arkusza, nie pomiarami człowieka, progami ani skalami klinicznymi.

### Stacja A. Kierunek w legendzie

Narysuj strzałki zgodne z opisem. Rozdziel to, co jest definicją, od postulowanego śladu; nie dodawaj nowej strzałki, jeżeli legenda nie podaje relacji.

1. Karta Apis: U oznacza ukryty wzór narysowany w fikcyjnym albumie. Legenda mówi, że trzy pola A, B i C są jego odbiciami.
2. Karta Brama: L oznacza indeks zdefiniowany przez sumę symboli X, Y, Z. W legendzie nie opisano innej wielkości L.
3. Karta Cedr: A, B, C mają postać trzech kratek z jedynkami. Nie ma informacji, skąd pochodzą ani co oznacza U.
4. Karta Dąb: autor mówi, że P jest przypuszczalnym czynnikiem zmieniającym postulowany stan U, ale nie zdefiniował U jako sumy.
5. Karta Echo: indeks J jest zdefiniowany przez X, Y, Z, ale oddzielne pole W wyświetla przy nim nazwę wersji.

### Stacja B. Brak zapisu i skreślenie definicji

Dla trzech pozycji zapisz dwie niezależne informacje: czy zmieniono pojęcie/regułę i czy dostępne są pełne dane. W przypadku brakującego pola nie wstawiaj dowolnej wartości.

1. Model O: pola A, B, C są śladami U. W kopii widzimy A i B, natomiast C jest zamalowane pustym prostokątem.
2. Model S: J=X+Y+Z. Karta ma X=1, Y=0, pole Z nieczytelne. Reguła bez zmian.
3. Model S: pełna karta X=1, Y=0, Z=1; zmieniono regułę na J2=X+Y.
4. Model O: U zdefiniowano niezależnie jako umowny wzór. W nowej wersji legendy pole C przestało służyć za jego ślad.
5. Model S: w wydruku Z=0, a nie puste. Reguła J=X+Y+Z; X=1 i Y=1.

### Stacja C. Dwie identyczne tabele

Zestaw ze sobą karty. Zapisz, czy dany wniosek jest prawdziwy według opisanej legendy, czy jedynie wygląda na prawdopodobny. Nie rekonstruuj niczego z niepodanych obserwacji.

1. Tabela T1: A B C to wartości 1,1,1. Legenda O. Tabela T2: 1,1,1. Legenda J=A+B+C. Wniosek: T1 i T2 mają identyczne modele.
2. Karty K: 0,1,0 oraz L: 0,1,0, obie bez legendy. Wniosek: każda ma indeks równy jeden.
3. Na karcie M zapisano A=0, B=0. Legenda O mówi, że są to niedoskonałe ślady U. Wniosek: U nie istnieje.
4. Karta N1: J=X+Y, wartości 1,0. N2: J2=X+Y+Z; wartości 1,0,0. Wniosek: J i J2 są tym samym indeksem, bo oba mają wartość 1.
5. Karta O1: postulowany U ma trzy ślady; O2: ten sam U określony w legendzie, dwa ślady. Wniosek: w O2 na pewno brakuje pojęcia.

### Stacja D. Równość a założenie o mechanizmie

Oznacz każde zdanie jako D (jawna definicja indeksu), O (postulowany przejaw), H (inna zadana hipoteza) albo G (brak rozstrzygnięcia). Wyjaśnij różnicę między zapisem równania a postulatem wpływu.

1. Album ma umowny indeks J=2X+Y; liczba dwa jest zdefiniowaną wagą, niezależnie od innych obserwacji.
2. Postulowany stan U może wyjaśniać, dlaczego na kartce pojawia się znak A; legenda mówi wprost U → A.
3. Fikcyjny autor przypuszcza, że osobny czynnik X wpływa na niezależny stan U, lecz nie definiuje U przez X.
4. Dwa pola na wszystkich pokazanych kartach mają tę samą wartość. Nie dołączono opisu ich pochodzenia.
5. W instrukcji albumu wyraźnie zapisano J3=X+2Y+Z oraz inną regułę J4=X+Y+Z. Nie przedstawiono skutków praktycznych.

### Stacja E. Zgodność powierzchniowa i inna rola pola

W każdym wierszu przejrzyj przeznaczenie pola i wskaż, czy można potraktować je jako część definicji. Podaj kontrprzykład, gdy odczytanie pola w tabeli nie wystarcza.

1. Katalog X: strona z datą jest umownym śladem aktualnej wersji U. Katalog Y: data jest tylko informacją do identyfikacji egzemplarza.
2. Karta A: pole obrazka jest jednym z trzech składników umownego J. Karta B: obrazek ilustracyjny leży obok, nie wymieniono go w formule.
3. W zbiorze O U ma ślad A i B; A=1 i B=0. W zbiorze S zdefiniowano sumę A+B. Autor obu kart chce nazwać całość wynikiem 1.
4. Na karcie S jest legenda J=X+Y. Pole Z powtarza bez zmian X; ktoś proponuje dopisać Z do formuły, bo informuje o tym samym.
5. Karta O: U → A oraz U → B. Karta S: A i B → J. Ktoś drukuje wyłącznie A i B, usuwając wszystkie legendy.

### Stacja F. Uzupełnienie adnotacji bez nadinterpretacji

Przepisz krótkie adnotacje tak, by oddzielały to, co widoczne, od definicji i od założenia. Nie rozszerzaj ich o mechanizmy, skuteczność ani wartości pojęć.

1. Adnotacja: „Widzimy trzy jedynki, więc model musi być skutkowy”. Brak legendy.
2. Adnotacja: „Brak pola Z, więc J teraz oznacza X+Y”. Legenda nadal J=X+Y+Z.
3. Adnotacja: „Podniesienie wagi X z 1 na 2 dowodzi jego większego wpływu”. J2 zdefiniowano z nową wagą.
4. Adnotacja: „Usunięto jeden przejaw U, zatem U zniknęło”. Legenda O nadal definiuje U.
5. Adnotacja: „Obie karty dają tę samą liczbę, więc wynik można zamienić bez sprawdzania definicji”. Podano różne reguły J/J2.

## 5. ✅ Klucz do pracowni

Porównuj własne odpowiedzi z uzasadnieniem, nie tylko ze skrótem O/S/D/G. Odpowiedzi można formułować własnymi słowami. Istotny jest kierunek relacji i niezależność definicji od danych; zadania dotyczą tylko fikcyjnych zapisów, nie osób.

### Stacja A. Kierunek w legendzie

1. O. U → A, U → B oraz U → C. Definicję U podano niezależnie od trzech zapisów. Nie wiemy, czy pola są bezbłędne ani czy dokładnie reprezentują U; nie wynika to z samych strzałek. Nie odwracamy relacji w równanie sumy.

2. S. X, Y, Z kierują strzałki do L, a równanie oznacza regułę definicyjną. Nie powstaje dodatkowe twierdzenie o nieznanym stanie albumu ani o mechanizmie. Z odczytanej sumy nie można ustalić wszystkich pojedynczych składników.

3. G. Nie da się rozstrzygnąć typu modelu. Równe pola mogłyby wystąpić w obu papierowych legendach. Można narysować dwa oddzielne przykłady, lecz nie wolno wybrać jednego jako potwierdzonego.

4. Relacja przyczynowa jest trzecią hipotezą zadaną przez autora, nie S ani O. Możemy zanotować P → U i oznaczyć status jako założenie, nie dowód. Nie ma równania U=P ani automatycznego uprawnienia do wnioskowania o przyczynach.

5. S dotyczy X/Y/Z. W jest dodatkową informacją o wersji, nie składnikiem, ponieważ legenda nie wprowadza go do reguły. Nie każdy element tabeli ma identyczną rolę. W pozostaje odczytem metadanych w tym przykładzie.

### Stacja B. Brak zapisu i skreślenie definicji

1. U pozostaje postulowanym stanem z tej samej definicji. Utraciliśmy dostęp do jednego ze śladów. Nie wiemy, co pokazuje zamalowane pole, i nie potwierdzamy wartości U. Dwa pozostałe ślady nie gwarantują kompletnej informacji.

2. Brak wartości J. J nie jest równy jednej liczbie ustalonej przez dwa znane pola, bo Z jest nieznane. Jeśli Z mogłoby przyjąć 0 lub 1, zgodne z wydrukiem są oba warianty; nie rozstrzygamy wyboru.

3. Stary J=2 z pełnej starej reguły; nowy J2=1. Z nadal istnieje jako zapis papierowy, ale przestało być składnikiem nowego indeksu. Zmiana jest redakcyjna i definicyjna; nie świadczy o degradacji albumu.

4. W modelu zadanym w ćwiczeniu nie zmieniła się definicja U, ale zmieniono opis jego dostępnych przejawów. Nie wiadomo, czy pozostałe pola zapewniają tę samą informację. Tego nie należy mylić ze zmianą składnika indeksu J.

5. J=2. Zero to zapisana wartość jednego składnika i nie usuwa składnika z definicji. Gdyby Z stało się nieznane, wynik również byłby nieznany. Jeżeli autor skreśliłby Z z formuły, J2 mógłby tu przypadkowo mieć taką samą wartość.

### Stacja C. Dwie identyczne tabele

1. Fałsz. Obie tabele mają identyczne wartości i nazwy kolumn, lecz różne definicje. W T1 A/B/C są śladami postulowanego U; w T2 są częściami J. Zapis nie rozstrzyga też, czy ślady są dobrymi wskaźnikami.

2. Brak podstaw. Moglibyśmy obliczyć sumę jako samodzielną arytmetykę, ale nie mamy informacji, że autor zdefiniował indeks jako sumę. Nie utożsamiamy wyniku dowolnego rachunku z udokumentowanym pojęciem.

3. Nieuzasadnione. Oznaczenia w obserwowalnych śladach nie są równoznaczne z istnieniem czy nieistnieniem postulowanego stanu. W zadaniu nie otrzymaliśmy definicji reguły pozwalającej odwrócić przejaw w pewny stan.

4. Nie. Wyniki liczbowe są równe w szczególnym przykładzie, ale zakres składników jest inny. J2 może przyjąć inną wartość dla Z=1, przy tych samych X i Y. Definicji nie identyfikuje się przez pojedyncze trafienie liczby.

5. Fałsz. Liczba śladów jest mniejsza, ale pojęcie U pozostaje jawnie to samo. Nie wynika z tego, że obydwa zestawy śladów są informacyjnie równoważne. To relacja między źródłem a przejawami, a nie między elementem i jego sumą.

### Stacja D. Równość a założenie o mechanizmie

1. D. Waga dwa jest częścią arytmetycznej definicji J. W zapisie nie ma oszacowania rzeczywistego wpływu X na ukryty stan. W razie zmiany wagi powstałaby inna definicja, niezależnie od jakiejkolwiek obserwacji.

2. O. Zapis formalizuje założoną relację od stanu do przejawu. Z samej obecności strzałki nie wynika, że została potwierdzona empirycznie. Nie uznajemy znaku A za składnik sumy U.

3. H. Jest to zadana hipoteza o relacji X → U; różni się od definicji indeksu. W szczególności nie wystarcza do wyznaczenia U z X. Brak dowodu jest częścią legendy, nie zaproszeniem do badania ludzi.

4. G. Równość w tabeli nie pozwala rozstrzygnąć, czy pola są wskaźnikami jednego stanu, składnikami indeksu, kopiami czy inną relacją. Nie ma uzasadnienia dla dopisania konkretnego kierunku strzałki.

5. D. Są to dwa różne wzory. Równanie podaje sposób definiowania indeksu, nie efekty działania, a większa waga sama nie oznacza większego wpływu rzeczywistego. Porównujemy zapis, nie dobieramy wag do ludzi.

### Stacja E. Zgodność powierzchniowa i inna rola pola

1. W X zgodnie z legendą mamy ślad U; w Y informacja identyfikuje egzemplarz, lecz nie ma deklaracji, że jest wskaźnikiem lub składnikiem. Ten sam typ informacji może pełnić różne role, zależnie od modelu.

2. W A należy do definicji J; w B nie jest składnikiem tylko dlatego, że leży obok. Odczytujemy równanie i legendę, nie położenie wizualne. Brak obrazka w B nie oznacza automatycznie braku danych koniecznych do J.

3. W zbiorze S arytmetyczny wynik jest zdefiniowany jako 1. W O nie ma takiej reguły i nie wolno uznać sumy za U. Możemy obliczyć dowolną pomocniczą liczbę, lecz nie podmienia ona modelu pojęcia.

4. To byłaby nowa definicja, nawet jeśli Z jest kopią. Dla X=1,Y=0 stary J=1, a nowy J2=X+Y+Z=2. Nie każda powtórzona informacja jest dodatkowym niezależnym składnikiem. Nie wynika z tego żadna porada o rzeczywistych skalach.

5. Z samych dwóch pól nie odzyskamy rodzaju relacji. Obie pełne legendy są możliwe mimo identycznego wydruku. W rozwiązaniu należy oznaczyć G i powstrzymać się od przypisania strzałki — nawet jeśli trzeba pozostawić kartę niepełną.

### Stacja F. Uzupełnienie adnotacji bez nadinterpretacji

1. „Widzimy trzy jedynki; nie podano modelu ich relacji.” Zastąpiono twierdzenie o konieczności opisem faktycznej dostępności informacji. Nie przyjęto też przeciwnego modelu S. G jest tutaj wynikiem, a nie usterką.

2. „Brak odczytu Z; definicja J nie zmieniła się, pełna wartość nie jest znana.” Nie dopisujemy daty zmiany, nie imputujemy Z i nie nadajemy brakowi statusu usunięcia. To odrębne przypadki, które wymagają odrębnych informacji.

3. „W nowej formule składnik X ma umowną wagę 2; z samej zmiany nie wynika większy wpływ rzeczywisty.” Wypowiedź pozostaje w zakresie danej reguły i nie przedstawia hipotetycznego mechanizmu jako dowodu.

4. „Jeden przejaw przestał być dostępny; definicja U pozostaje w karcie. Nie wiemy, jaką informację dają pozostałe przejawy.” Wskazujemy, co się stało z zapisem i czego nie ustaliliśmy o postulowanym stanie.

5. „Dwie odrębne reguły mają dziś tę samą wartość dla podanych symboli; to nie potwierdza równoważności definicji.” Zachowujemy osobno wersje i wynik; nie wyprowadzamy żadnego twierdzenia o jakości, użyteczności ani porównywalności rzeczywistych kwestionariuszy.

## 6. Rubryka samosprawdzenia

Rubryka informacyjna dotyczy tylko rozpoznania fikcyjnych modeli i uzasadnienia zapisu, nie stanowi oceny ucznia, kompetencji zawodowych, normy ani kryterium klinicznego. W każdym polu można zaznaczyć od 0 do 3 opisanych stopni ukończenia zadania, łącznie maksymalnie 12 w tej pracowni. Nie ma progu zaliczenia.

| Pole | 0: brak zapisu | 1: częściowo | 2: w większości | 3: z uzasadnieniem |
|---|---|---|---|---|
| O, odczyt strzałek | nie wskazano relacji | wskazano symbole bez kierunku | prawidłowy kierunek w modelu O | odróżniono ślad od przyjętej hipotezy o wpływie |
| S, skład | nie wskazano składnika | rozpoznano część wzoru | odczytano regułę definicji i jej składniki | wyjaśniono też różnicę wagi umownej i wpływu |
| D, definicja | brak rozróżnienia | zauważono brak pola | odróżniono brak odczytu i zmianę definicji | podano kontrprzykład różnych definicji dających tę samą liczbę |
| G, granica | dopisano niepodaną relację | wskazano niejasność | nie wybrano modelu bez legendy | sformułowano precyzyjnie, dlaczego wydruk nie identyfikuje modelu |

Wróć do tego zestawu, w którym brakowało uzasadnienia. Własny kontrprzykład może składać się z dwóch fikcyjnych kartek o tych samych trzech oznaczeniach i osobnych legendach. Nie sprawdzamy zdolności uczestników ani działania kwestionariuszy; nie zbieramy dodatkowych danych.

### Słownik

- **Postulowane pojęcie**: stan lub konstrukt określony poza samym zapisem przejawów.
- **Wskaźnik skutkowy (reflective)**: w przyjętym modelu zapis zależny od postulowanego pojęcia.
- **Składnik kompozytu (composite)**: pozycja uwzględniona w jawnej definicji.
- **Hipoteza o wpływie**: przypuszczenie o mechanizmie; odrębne od definicji i od potwierdzenia empirycznego.
- **Waga definicyjna**: umowny współczynnik wzoru, nienadający sam przez się interpretacji przyczynowej.
- **Brak odczytu**: nieznany zapis, a nie stwierdzenie wartości zero lub usunięcia pola.
- **Nieustalony kierunek**: stan informacji, w którym legenda nie pozwala wybrać rodzaju modelu.

## 7. 🔎 Źródła i materiały uzupełniające

Materiał teoretyczny oparto na sformułowaniach literatury pomiaru, nie na przykładach zdrowotnych z artykułów. Wszystkie przykłady, karty i diagram powstały od podstaw. Linki sprawdzono 29.12.2026 w publicznych metadanych i indeksach. Materiały nie są instrukcjami do zastosowania w klinice, tworzenia ankiet, punktowania, dopasowywania modeli ani analizy realnych danych.

**Źródła naukowe nadrzędne:**

- Kenneth A. Bollen, Shawn Bauldry (2011), *Three Cs in Measurement Models: Causal Indicators, Composite Indicators, and Covariates*, Psychological Methods 16(3), 265–284, DOI [10.1037/a0024448](https://doi.org/10.1037/a0024448), EN. [Oryginalny artykuł w PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3889475/), publiczny dostęp do tekstu; nie kopiowano treści ani figur. Wykorzystano pojęciowy podział na wskaźniki skutkowe, przyczynowe i kompozytowe, nie stosowano metod estymacji.
- Kenneth A. Bollen, Richard Lennox (1991), *Conventional Wisdom on Measurement: A Structural Equation Perspective*, Psychological Bulletin 110(2), DOI [10.1037/0033-2909.110.2.305](https://doi.org/10.1037/0033-2909.110.2.305), EN. Metadane publikacji i abstrakt dostępne publicznie, prawa do reprodukcji niepotwierdzone. Uzupełnia historyczne rozróżnienie relacji, nie jest poradnikiem konstrukcji skali.
- Orkestra – Instituto Vasco de Competitividad, Universidad de Deusto, [Los indicadores en la investigación académica](https://www.orkestra.deusto.es/es/investigacion/publicaciones/articulos-cientificos/orkestra-working-papers/2655-230055-indicadores-investigacion-academica), ES, ok. 2023 według indeksu. Materiał instytucjonalny omawiający znaczenie konstruktu, wskaźnika i indeksu; prawa konkretnego materiału niepotwierdzone, tylko link.

**Dalsze materiały medialne i społecznościowe:** używaj tylko do odnalezienia terminów, nie do wykonywania analiz z filmów.

| Materiał, autor/organizacja | Język i data | Zakres użycia i status |
|---|---|---|
| [PLS Vid17 – Formative and Reflective Measures Theory](https://www.youtube.com/watch?v=t4R2Bw2_u0c), indeks oznaczony Derek Ong | EN tytuł/metadane, audio niepotwierdzone; ok. 2017–2018 | Publiczne metadane YouTube, rozróżnienie nazw modeli. Nie potwierdzono odtwarzania ani licencji; tylko link, bez oprogramowania i analiz. |
| Nicholas P. Danks, [Formative Measurement Model Assessment](https://nicholasdanks.com/learn/formative/) | EN, 2026 według opisu serii SEMinR (2026, 9 sierpnia), publiczna strona autora kursu z wideo | Odnalezienie pojęciowej różnicy między modelem refleksyjnym a kompozytowym; pozostałe fragmenty statystyczne/oprogramowanie nie wchodzą w zakres. Metadane strony potwierdzone; odtwarzanie i licencja nieustalone. |
| SmartResearchThai, [Reflective–Formative: สถิตินี้ดีมีประโยชน์ EP.5](https://www.blockdit.com/posts/5f987aa24fb4800c8270626e) | TH (tekst), ok. 2020 według indeksu, post społecznościowy | Rozpoznanie anglojęzycznych terminów w materiale azjatyckim; nie sprawdzano jakości całego wyjaśnienia, tłumaczenia ani odtwarzania. Tylko publiczny odsyłacz, nie podstawowe źródło. |

Nie pobierano mediów, muzyki, nagrań, cudzych obrazów ani kodu. Publiczny dostęp do tytułu nie oznacza zgody na dalsze rozpowszechnianie. Jeśli link nie działa lub materiał jest nieczytelny, podstawą pozostaje tekst naukowy i oryginalny diagram. Nie należy samodzielnie przenosić omawianych modeli na zdrowie ani interpretację rzeczywistych narzędzi.

## 8. Podsumowanie

Dwa pytania porządkują całość: czy podany zapis jest przejawem postulowanego stanu, czy częścią zdefiniowanego indeksu? Czy zmieniła się umowa określająca pojęcie, czy jedynie dostęp do pola? Odpowiedzi wynikają tylko z jawnej legendy fikcyjnego świata. W szczególności identyczne liczby lub podobny format nie ustanawiają kierunku związku ani nie dowodzą wartości rzeczywistego narzędzia.

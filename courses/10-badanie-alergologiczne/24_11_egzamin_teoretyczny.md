# 24.11. Egzamin teoretyczny — wspólny materiał i zależność odpowiedzi

> Projekt dydaktyczny do recenzji specjalisty przed nauczaniem. Wszystkie karty, znaki, nazwy katalogów oraz reguły poniżej są wymyślone. Nie są to pytania rzeczywistego egzaminu medycznego, zadania do banku oceniania ani opis postępowania z człowiekiem. Nie ma tu danych osób, badań, procedur czy ocen kompetencji zawodowych.

## 🎯 Cel pojęciowy

Czy dwa pytania dotyczące jednej tabeli muszą być zależne? Nie jest to pytanie o zdrowie. Jest to pytanie o budowę materiału dydaktycznego i zakres wniosku, który wolno wyprowadzić z samej treści papierowych zadań. Uczestnik odróżnia grupę zadań ze wspólnym materiałem, jawne odwołanie do odpowiedzi poprzedniej oraz statystyczne pojęcie zależności lokalnej. Nie wyprowadza ostatniego z samego układu strony.

Po pracowni uczestnik potrafi:
- zidentyfikować źródło informacji, z którego wynika odpowiedź;
- rozdzielić współdzielenie źródła od korzystania z wyniku wcześniejszej odpowiedzi;
- wskazać kontrprzykład dla twierdzenia, że wspólny materiał zawsze wymusza tę samą odpowiedź;
- rozpoznać sytuację, kiedy niezależnie dostępny materiał pozwala na rozwiązanie drugiego zadania, nawet jeżeli pierwsze pominięto;
- odróżnić tę obserwację strukturalną od zależności lokalnej w modelu pomiarowym;
- sformułować krótką notatkę o ograniczeniach interpretacji.

## Słownik

W pracach Howarda Wainera i Gerarda L. Kiely'ego z 1987 roku testlet jest wiązką powiązanych pozycji zadaniowych budowanych jako jednostka. Późniejsze piśmiennictwo opisuje często grupy pytań odnoszących się do jednego materiału: fragmentu tekstu, tabeli, ilustracji. Taka grupa może być wygodnym sposobem organizacji materiału. Sama wspólna strona nie określa jednak wszystkich relacji między odpowiedziami.

W modelach psychometrycznych niezależność lokalna oznacza warunkową niezależność odpowiedzi przy ustalonych zmiennych uwzględnionych przez model. W uproszczonym przypadku dwóch pozycji i modelu z jedną zmienną latentną oznacza to, że prawdopodobieństwo wspólnej odpowiedzi przy tej zmiennej jest iloczynem odpowiednich prawdopodobieństw warunkowych. Zależność lokalna jest naruszeniem tego założenia w określonym modelu. Jest to pojęcie statystyczne, nie nazwa dowolnej strzałki między wydrukowanymi zadaniami. Zależy także od tego, jakie zmienne model obejmuje. Nie testujemy tego założenia, nie obliczamy parametrów modelu ani nie stosujemy go do egzaminowanych.

W tym rozdziale stosujemy własne trzy znaczniki opisowe. Nie są klasyfikacją urzędową ani wskaźnikami psychometrycznymi.

| Znacznik | Co oznacza w papierowym modelu | Czego nie oznacza |
|---|---|---|
| W | dwa polecenia odsyłają do tego samego jawnego materiału | dowodu statystycznej zależności lokalnej |
| O | polecenie jawnie przyjmuje wynik poprzedniej odpowiedzi jako argument własnej reguły | automatycznego dowodu słabej jakości materiału |
| N | w podanej treści można wyprowadzić odpowiedź bez wyniku poprzedniej pozycji | dowodu niezależności lokalnej odpowiedzi prawdziwych osób |

W i O nie są pojęciami przeciwstawnymi. Mogą wystąpić równocześnie. N dotyczy określonej pary i kierunku: czy odpowiedź na B da się ustalić bez odpowiedzi na A, przy zachowaniu pozostałych danych. Nie jest globalną właściwością całego arkusza. Wymaga pokazania konkretnej drogi wyprowadzenia. Jeżeli treść zmienia się między wersjami, znacznik przypisany jednej wersji nie przechodzi automatycznie do następnej.

```mermaid
flowchart TD
    S["📄 Karta wspólna: A czerwone, B okrągłe"] --> P["Pytanie P: kolor A"]
    S --> Q["Pytanie Q: kształt B"]
    P -->|tylko w wariancie zależnym| R["Pytanie R: numer odpowiadający wynikowi P"]
    S --> T["Wspólne źródło nie rozstrzyga zależności lokalnej"]
    Q --> U["N: samodzielna droga do odpowiedzi"]
    R --> V["O: wskazana zależność wyniku"]
```

Alternatywa tekstowa: jedna fikcyjna karta prowadzi oddzielnie do pytania o kolor A i kształt B. Wariant R wykorzystuje rezultat P jako argument reguły. Możliwość odpowiedzi na Q bez znajomości P nie dowodzi niezależności statystycznej; odwołanie w R jest natomiast widoczne w tekście. Strzałki pokazują dostępność treści, nie zachowania ludzi ani wyniki pomiaru.

## Dlaczego rozdzielamy poziomy

Pytania mogą wymagać odczytania wspólnej legendy. Nie znaczy to, że drugie wymaga odpowiedzi na pierwsze. Przykładowo tabela może zawierać dwa odrębne wpisy o dwóch obiektach, a polecenia odsyłać do różnych wierszy. Istnieje wtedy wspólne źródło, ale jawna droga do każdej odpowiedzi jest dostępna osobno. Jeżeli natomiast drugie polecenie brzmi „użyj wybranego wcześniej symbolu”, zmienia się argument reguły. W takim przypadku nawet identyczna tabela może prowadzić do zadania o innej budowie.

Wspólne źródło może posiadać osobliwość: jeden niejednoznaczny znak, nietypową legendę, wspólne dodatkowe założenie. To może motywować pytanie badawcze o zależność odpowiedzi. Nie pozwala jednak rozstrzygnąć go bez adekwatnego modelu i danych. Od tego rozróżnienia zależy także zachowanie sensu podczas czytania publikacji. Kiedy autor nazywa wiązkę testletem, opisuje organizację bądź jednostkę zadań. Kiedy pisze o zależności lokalnej, odnosi się do założenia określonego modelu. Przeniesienie pierwszego słowa na poziom drugiego bez uzasadnienia usuwa istotny fragment argumentacji.

Nie obliczamy żadnych prawdopodobieństw empirycznych ani nie porównujemy realnych arkuszy. Zamiast tego pracujemy wyłącznie na regułach zapisanych z góry. Każda odpowiedź poniżej jest symbolem wynikającym z umownego świata „Galerii Figiel”. Nie są to obserwacje osób. Znak X używany w kolejnych stacjach ma znaczenie tylko w danej legendzie.

## ✅ Przykład rozwiązany: tablica wejściowa galerii

Na karcie K znajdują się dwa eksponaty.

| Eksponat | Kolor | Kształt |
|---|---|---|
| A | turkusowy | kwadrat |
| B | pomarańczowy | koło |

Polecenie P: wypisz kolor A. Polecenie Q: wypisz kształt B. Polecenie R: jeżeli wynik wpisany jako P jest turkusowy, podaj znak △, w każdym innym wypadku znak □. W umowie tej stacji słowa „wynik wpisany” oznaczają dowolny napis umieszczony na fikcyjnej karcie odpowiedzi P, a niekoniecznie prawidłowy odczyt z K.

Rozwiązanie: prawidłowy odczyt P to turkusowy, Q to koło. Dla pary P–Q mamy W i N. Usunięcie kartki z odpowiedzią P nie usuwa wiersza B z K. Q nadal można odczytać z tabeli. Dla pary P–R występuje O. Jeśli na fikcyjnej kartce wpisano turkusowy, R daje △; gdy na tej samej kartce zamiast tego widnieje pomarańczowy, R daje □. Nie trzeba uważać tego drugiego wpisu za prawidłowy, aby zobaczyć zmianę wyniku formalnej reguły.

Teraz wariant R2: „Jeżeli kolor A na karcie K jest turkusowy, podaj △; w innym wypadku □”. R i R2 dla poprawnego P dają ten sam znak, ale R2 działa bez kartki P. R2 posiada samodzielną drogę od K. To jest podstawowy kontrprzykład: identyczny prawidłowy rezultat nie gwarantuje identycznej struktury zadania. Nie wynika stąd żaden wniosek o faktycznej korelacji wyników, poziomie trudności lub rzetelności realnego egzaminu.

## 🔎 Pracownia papierowa

W każdej stacji zachowuj jej wydrukowany świat. Zapisuj decyzję, podstawę w materiale i ograniczenie wniosku. Jeżeli w treści nie ma dostatecznej informacji, zapisz „nie rozstrzyga”, zamiast dopowiadać brakujące fakty. W żadnym zadaniu nie potrzeba rzeczywistego uczestnika, próby badawczej ani materiału klinicznego.

### Stacja 1. Dwie ścieżki z jednej tabeli

Karta L składa się z trzech pól.

| Symbol | Liczba kreskowana | Litera |
|---|---|---|
| M | 2 | U |
| N | 5 | A |
| O | 3 | E |

P odsyła do liczby przy M. Q odsyła do litery przy N. R odsyła do liczby przy O. S mówi: „Przepisz poprzedni wpis Q do pola S, dodając literę K”. T odsyła bezpośrednio do litery przy N i dodaje K.

1. Zapisz wyniki P, Q, R, S i T przy założeniu poprawnego odczytu tabeli. Zapisz przy każdym źródło: L bądź odpowiedź na konkretną pozycję.
2. Usuń z wyobrażonego arkusza kartkę Q, ale pozostaw całą tabelę. Który z wyników S lub T można nadal wyznaczyć bez odtworzenia Q? Czy zależy to od prawdziwości liter, czy od sformułowania polecenia?
3. Na fikcyjnej kopii Q zamiast A widnieje E. Porównaj S i T. Nie poprawiaj wpisu Q. Wyjaśnij różnicę między wynikiem reguły i wynikiem poprawnego odczytu.
4. Przypisz W, O i N parom P–R, Q–S, Q–T. Pamiętaj, że W można wpisać wyłącznie przy dwóch odwołaniach do tej samej karty; nie przy każdym pośrednim przepływie informacji.
5. Napisz dwa zdania: co wykazano o strukturze, czego nie wykazano o zależności lokalnej.

**Klucz:** P = 2 z L, Q = A z L, R = 3 z L, S = AK z wpisu Q, T = AK z L. Przy braku Q T nadal wynika z L, a S wymaga wpisu. Przy Q = E otrzymujemy S = EK, T = AK. P–R: W i N; Q–S: O; Q–T: W i N. Nie wpisujemy W dla Q–S w ścisłym lokalnym znaczeniu bezpośredniego odwołania obu poleceń do L. Można dodatkowo zaznaczyć pośrednią ścieżkę L–Q–S, ale nie mylić jej z W. Zmiana odpowiedzi S z AK na EK przy zmianie argumentu to skutek definicji, nie obserwacja zależności odpowiedzi. Wybór przykładu pokazuje różne rodzaje ścieżek, chociaż wszystkie należą do jednego arkusza galerii.

### Stacja 2. Ta sama odpowiedź, inny argument

Dwie karty H i J są jawnie dostępne. W H wpisano K = żółty. W J napisano regułę F: żółty → U, inny kolor → V. Pytanie A odsyła do K na H. W jednej wersji pytania B czytamy: „Zastosuj F do odpowiedzi podanej przy A”. W wersji C: „Zastosuj F do koloru K odczytanego z H”. Wersja D brzmi: „Czy symbol U znajduje się w legendzie F?”.

1. Rozpisz cztery ścieżki od źródeł do A, B, C i D; oddziel wykorzystanie legendy J od argumentu reguły.
2. Dla A = żółty porównaj B, C i D. Następnie dla wpisanego A = zielony, niezmienionej H i J, porównaj wyniki ponownie.
3. Znajdź parę dwóch wyników identycznych w pierwszej wersji, lecz różnych w drugiej. Dlaczego identyczność rezultatu nie jest wystarczającym dowodem identyczności polecenia?
4. Rozważ brak H przy zachowanej kartce A = żółty i zachowanej J. Które polecenie dotyczące U/V jest określone, a które nie? Podaj uzasadnienie.
5. Sformułuj opis relacji B i C bez twierdzenia, że jedno pytanie jest łatwiejsze od drugiego.

**Klucz:** A korzysta z H, B z odpowiedzi A i J, C z H i J, D wyłącznie z J. D daje „tak”, bo U występuje w legendzie. Przy A = żółty B i C dają U. Przy A = zielony B daje V, a C nadal U. Brak H przy zachowanej kartce A pozwala B wyznaczyć U; C nie ma argumentu. Przykład rozdziela dostępność argumentu od zgodności wyników. O dotyczy A–B, natomiast C posiada własną ścieżkę od H i J. Nie orzekamy o trudności, jak długo trwa odczyt ani o tym, jak ktoś rzeczywiście odpowie. To są własności odrębnego poziomu. Obecność U w J także nie pozwala zastąpić argumentu: wiadomo, że znak jest dopuszczony, ale sama lista znaków nie mówi, którego należy użyć w C.

### Stacja 3. Wspólny motyw bez wspólnego materiału

W gablocie „Koło” karta G mówi: „Obiekt L ma kształt koła”. Karta T mówi: „Obiekt R ma kształt kwadratu”. Karta pomocnicza P mówi: „W tym katalogu koło oznaczamy K, kwadrat S”. Obie karty obiektów leżą w oddzielnych kopertach. Arkusz zawiera pytania A: „Jaki kształt ma L według G?”; B: „Jaki kształt ma R według T?”; C: „Zamień odpowiedź A na znak według P”; D: „Zamień kształt R z T na znak według P”; E: „Wymień oba znaki z P bez odczytywania obiektów”.

1. Ustal odpowiedzi A–E i zaznacz, gdzie wykorzystano tę samą legendę, a gdzie wspólną nazwę gabloty. Czy tytuł kolorowej okładki jest materiałem potrzebnym do którejkolwiek odpowiedzi?
2. Porównaj A–B i C–D. Która para dzieli jawny materiał pomocniczy, mimo że odnosi się do innych obiektów? Która para nie korzysta ze wspólnej legendy?
3. Podaj przykład zamiany karty obiektu, która zmieni wynik D bez zmiany C. Nie twórz nowej reguły P.
4. Wyobraź sobie usunięcie legendy P. Wypisz zadania nadal określone i zadania, dla których pozostaje nieznane przypisanie znaku.
5. Opisz różnicę między grupowaniem zadań według wspólnego tematu i grupowaniem według jawnie współdzielonego materiału.

**Klucz:** A = koło, B = kwadrat, C = K, D = S, E = K i S. Wspólną legendę dzielą C, D i E. A oraz B używają odrębnych kart, mimo wspólnego motywu. Tytuł gabloty nie jest argumentem żadnej podanej reguły. Jeżeli karta T otrzyma wpis „Obiekt R ma kształt koła”, D zmieni się na K, natomiast C pozostanie K. Nie wynika z tego, że przy pierwotnej treści wyniki są statystycznie niezależne. Po usunięciu P nadal można odczytać A i B, lecz nie C, D ani E. Wspólna nazwa może służyć porządkowaniu tematycznemu i nie musi być informacją potrzebną do rozwiązania. Współdzielony materiał jest mocniejszym stwierdzeniem o konstrukcji, ale nadal nie dowodem lokalnej zależności.

### Stacja 4. Trzy koperty i jawny łańcuch

Koperta X: „Bilet ma znak ◇”. Koperta Y: „◇ zamienia się w C, △ zamienia się w D”. Koperta Z: „C daje zielony kwadrat, D daje biały kwadrat”. Pytanie A: „Odczytaj znak biletu w X”. Pytanie B: „Na podstawie wpisu A i Y wypisz literę”. Pytanie C: „Na podstawie wpisu B i Z wypisz barwę kwadratu”. Na osobnej kartce D: „Na podstawie X, Y i Z wypisz barwę kwadratu; nie korzystaj z wpisów A i B”.

1. Rozwiąż A–D według podanych kart, a potem narysuj strzałki od źródeł i wcześniejszych odpowiedzi. Nie rysuj strzałki od D do C tylko dlatego, że oba dają ten sam wynik.
2. Ustal, czy w jawnej definicji C występuje bezpośrednio argument A. Czy mimo braku bezpośredniej strzałki od A do C istnieje pośrednia ścieżka?
3. Podaj wynik C przy fikcyjnym wpisie B = D, kiedy wszystkie koperty są niezmienione, a A = ◇. Porównaj go z wynikiem kartki D.
4. Na nowej kopii arkusza polecenie C zmienia się na „odczytaj z X, Y i Z barwę kwadratu”. Porównaj stary łańcuch i nową definicję. Co zostało usunięte z konstrukcji, a co pozostało wspólne?
5. Napisz notatkę, która odróżnia pośrednie przekazywanie argumentu od pojęcia lokalnej niezależności odpowiedzi.

**Klucz:** A = ◇, B = C, C = zielony, D = zielony. Strzałki X–A, A–B, Y–B, B–C, Z–C, X–D, Y–D, Z–D. O występuje między A a B oraz między B a C. A nie pojawia się bezpośrednio w C; ścieżka pośrednia prowadzi przez B. Przy B = D (litera z legendy, nie karta D) C = biały, kartka D nadal = zielony. Dlatego niejednoznaczność nazw w objaśnieniu wymaga dopowiedzenia, czy D oznacza literę, czy numer kartki. Nowa definicja C usuwa jawne wykorzystanie wpisu B, zachowuje dostęp do materiałów. Możliwa jest niezależna ścieżka od kopert; nie określa to niezależności lokalnej odpowiedzi w modelu statystycznym. Również w łańcuchu nie wolno utożsamiać wszystkich graficznych strzałek z zależnością statystyczną.

### Stacja 5. Materiał niepełny a odpowiedź jawnie niedostępna

Karta J: „Kształt obiektu P jest trójkątny. Kolor obiektu R: [miejsce puste]”. Karta reguły L: „dla trójkątnego wybierz X, dla koła wybierz Y”. A pyta o kształt P. B pyta o kolor R. C przyjmuje kształt wpisany w A i odsyła do L. D pyta bezpośrednio o znak odpowiadający kształtowi P z J. E pyta: „Czy na karcie J zapisano kolor R?”.

1. Wskaż wszystkie określone odpowiedzi i wyjaśnij, dlaczego B pozostaje nierozstrzygnięte. Czy E jest także nierozstrzygnięte?
2. Zastąp A fikcyjnym pustym wpisem. Porównaj C z D, nie zmieniając treści J. Czy brak wpisu jest tym samym co brak informacji w karcie źródłowej?
3. W tabeli J uzupełnij wyłącznie kolor R jako fioletowy. Które zadania zyskują inną odpowiedź? Czy pojawiło się nowe jawne odwołanie do wcześniejszego wyniku?
4. Dla pierwotnej wersji zapisz W, O lub N wraz z uzasadnieniem dla A–B, A–C oraz A–D. Jeżeli B nie posiada wystarczającej informacji, nie oznacz go N jako rozstrzygniętego; odróżnij brak zależności od A od niemożności rozwiązania z innego powodu.
5. Sformułuj właściwą uwagę o kompletności materiału. Nie przedstawiaj braku koloru jako dowodu czegokolwiek na temat osoby.

**Klucz:** A trójkątny; B nieustalone; C i D X przy poprawnym A; E „nie”. E odnosi się do obecności zapisu, więc da się rozwiązać mimo braku odpowiedzi B. Pusty wpis A sprawia, że C nie ma argumentu objętego regułą, a D nadal wynosi X. Po uzupełnieniu koloru R zmieniają się B i E, natomiast relacje między poleceniami pozostają takie same. A–B współdzieli J, lecz B jest nierozstrzygnięte ze względu na pusty atrybut; A–C ma O; A–D ma W i N. Brak koloru nie może być zastąpiony Y, bo Y jest znakiem z innej legendy. Ta stacja pokazuje różnicę między brakiem danych, brakiem wcześniejszego wpisu i strukturą źródła. Nie wolno na tej podstawie wyjaśniać realnych braków odpowiedzi.

### Stacja 6. Czytanie hipotetycznych zdań z publikacji

Poniższe zdania nie są cytatami z żadnej pracy. Są autorskimi kartami do ćwiczenia rozumienia pojęć. Zostały celowo zestawione w różnym stopniu poprawności.

Karta I: „Pięć pozycji odnosi się do jednego tekstu”.
Karta II: „Polecenie drugie jawnie używa symbolu z odpowiedzi pierwszej”.
Karta III: „Wspólny tekst dowodzi naruszenia niezależności lokalnej”.
Karta IV: „Przy ustalonej zmiennej latentnej przyjęty model zakłada iloczyn prawdopodobieństw warunkowych odpowiedzi”.
Karta V: „Odpowiedź drugą można wyprowadzić z osobno dostępnego wiersza tekstu”.
Karta VI: „Dwa prawidłowe wyniki były identyczne, zatem zadania były równoważne co do konstrukcji”.

1. Podziel karty na opis budowy, opis założenia modelu i nieuprawniony wniosek. Uzasadnij wybory jednym zdaniem przy każdej karcie.
2. Dopasuj do odpowiednich kart znaczniki W, O i N, o ile treść pozwala. Nie wymagaj, aby każde zdanie otrzymało taki symbol.
3. Popraw III i VI bez dopisywania danych empirycznych ani nowych wyników. Zastosuj zwrot „nie rozstrzyga” tam, gdzie jest potrzebny.
4. Narysuj tabelę dwóch hipotetycznych egzemplarzy z tymi samymi poprawnymi wynikami A = U, B = V. W jednym egzemplarzu B odsyła do odrębnej tabeli, w drugim odsyła do wpisu A i reguły. Wymień dodatkową informację niezbędną, aby odróżnić oba egzemplarze.
5. Przygotuj krótkie podsumowanie liczące trzy zdania. Pierwsze ma opisywać organizację materiału, drugie odwołania tekstowe, trzecie granicę wniosku statystycznego.

**Klucz:** I, II i V opisują budowę; IV założenie modelu; III i VI są nieuprawnionymi wnioskami. I opisuje W, II O, V N przy określonej drodze od źródła i zachowanej treści. III można poprawić następująco: wspólny tekst identyfikuje grupę pozycji, a sam układ nie rozstrzyga, czy zachodzi lokalna zależność w ustalonym modelu. VI: zgodność prawidłowych wyników nie rozstrzyga konstrukcji, potrzebny jest odczyt poleceń. W punkcie 4 należy jawnie zapisać, skąd pochodzi argument B, np. z umownej tabeli T: „obiekt B ma znak V”, albo z fikcyjnego wpisu A i reguły „U → V”. Nie zakłada się żadnej liczebności, rozkładu ani zachowania respondentów. Poprawne podsumowanie wymienia trzy różne poziomy, zamiast uznawać podobne słownictwo za tożsame znaczenie.

## Rubryka samosprawdzenia

To narzędzie do przeglądu własnego papierowego rozwiązania, nie egzamin rzeczywisty.

| Element | 0 | 1 | 2 |
|---|---|---|---|
| Wspólne źródło | brak identyfikacji | częściowa identyfikacja | wyraźnie wskazane źródło i obie pozycje |
| Jawna zależność | utożsamiona z tematem | poprawnie wskazana bez argumentu | podany argument i kontrprzykład zmiany wpisu |
| Samodzielna droga | brak drogi | wynik bez pełnego uzasadnienia | jawna droga źródłowa mimo usunięcia poprzedniego wpisu |
| Kompletność | brak interpretacji | dostrzeżony brak bez rozróżnienia | odróżnia pusty wpis od braku informacji w źródle |
| Poziomy opisu | mieszanie konstrukcji i modelu | częściowe rozróżnienie | wyraźne oddzielenie obu poziomów |
| Granice | bezpodstawne wnioski | ogólne zastrzeżenie | konkretne „czego nie wykazano” przy przykładzie |

Warto wrócić do dwóch kolumn ścieżek, jeżeli znak O przypisano jedynie dlatego, że pytania stoją obok siebie. Nie sumujemy punktów jako wyniku osoby ani nie wykorzystujemy rubryki do decyzji o dopuszczeniu do zawodu. W pracowni chodzi o kompletność argumentu zapisanego na papierze.

## Źródła i materiały do uzupełniającej lektury

Źródła zweryfikowane pod względem publicznej metadanej 29.12.2026. Przywołane publikacje dotyczą pomiaru edukacyjnego; niniejsze ćwiczenia są autonomiczną autorską ilustracją, nie ich streszczeniem wykonawczym. Nie odtwarzają oryginalnych zadań ani analiz.

- Howard Wainer, Gerard L. Kiely, *Item Clusters and Computerized Adaptive Testing: A Case for Testlets*, 1987, EN, artykuł badawczy, [metadane ERIC](https://eric.ed.gov/?id=EJ360151), [DOI wydawcy](https://doi.org/10.1111/j.1745-3984.1987.tb00274.x). Źródło historycznego pojęcia jednostki zadań. Wyłącznie odsyłacz, brak rozstrzygnięcia praw do reprodukcji pełnego tekstu.
- Wainer, Bradlow, Wang, *What's a testlet and why do we need them?*, publikacja internetowa 2010, EN, [Cambridge University Press](https://www.cambridge.org/core/books/abs/testlet-response-theory-and-its-applications/whats-a-testlet-and-why-do-we-need-them/B6661683B70B5499BC7F9443B93223B1). W kontekście historyczno-pojęciowym: identyfikacja wspólnego materiału. Publiczny opis, pełny tekst może mieć ograniczenia dostępu.
- Yanmei Li, Shuhong Li, Lin Wang, *Application of a General Polytomous Testlet Model to the Reading Section of a Large-Scale English Language Assessment*, raport badawczy ETS, 2010, EN, [strona instytucjonalna](https://www.ets.org/research/policy_research_reports/publications/report/2010/ihsh.html). Rozróżnienie organizacji materiału od wnioskowania w modelu. Nie stosować przedstawionych tam analiz do naszych kart; link informacyjny.
- Hong Jiao, Manqian Liao, National Council on Measurement in Education, *Module 25: Testlet Models*, EN, data niepotwierdzona, [moduł edukacyjny](https://ncme.org/resources/professional-learning/items/testlet-models/). Materiał multimedialny/metodyczny wyłącznie dla odczytania różnicy między testletem a modelem, nie do wykonywania analiz. Nie potwierdzono odtwarzania wszystkich części ani licencji reprodukcyjnej.
- Naoya Todo, *A comparison of item response models for a test consisting of testlets*, 2012, japońsko-angielskie metadane, [J-STAGE](https://www.jstage.jst.go.jp/article/jart/8/1/8_85/_article/-char/en). Kontekst międzynarodowy: różne modele wobec zależności lokalnej. Wyłącznie link, J-STAGE oznacza publiczny dostęp do czasopisma, nie ustalono praw do reprodukcji.
- Hong Jiao, Manqian Liao / NCME, *Testlet Models DM25*, EN, data niepotwierdzona; [część 1 (Vimeo)](https://player.vimeo.com/video/1131060980), [część 2 (Vimeo)](https://player.vimeo.com/video/1131060963), [część 3 (Vimeo)](https://player.vimeo.com/video/1131060947). Oficjalna strona modułu wskazuje te trzy nagrania; tytuły i odsyłacze zweryfikowane, pełnego odtwarzania i praw do reprodukcji nie potwierdzono. Korzystać wyłącznie w celu rozpoznania słownictwa; nie wykonywać analiz ani ćwiczeń na realnych odpowiedziach. Nie pobierać nagrań.

## Podsumowanie

Testlet opisuje sposób uporządkowania grupy zadań. Jawne odwołanie do odpowiedzi jest własnością tekstu i można je pokazać papierowym kontrprzykładem. Niezależność lokalna jest pojęciem warunkowym określanym w modelu. Te trzy rozróżnienia utrzymują granicę między informacją dostępną na wydruku i wnioskiem, którego nie da się ustalić na podstawie samego wydruku.

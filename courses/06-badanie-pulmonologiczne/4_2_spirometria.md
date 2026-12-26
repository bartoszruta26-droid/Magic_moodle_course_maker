# 4.2. Spirometria

**Status:** szkic do niezależnego przeglądu klinicznego i pilotażu w Moodle. Lekcja uczy odczytu raportu u dorosłych. Nie zastępuje instrukcji kwalifikacji ani wykonania badania w pracowni. Nie jest podstawą do rozpoznania z pojedynczego wyniku ani do zlecania prób poza zakresem kompetencji.

## 1. Cele i język raportu

Po lekcji uczestnik potrafi:
1. Odróżnić FEV₁, FVC i FEV₁/FVC oraz wskazać ich jednostki.
2. Odczytać, czy raport dotyczy prób przed podaniem leku rozkurczowego, czy po nim, i nie mieszać obu zestawów.
3. Rozdzielić ocenę jakości wyniku od opisu wzorca czynnościowego.
4. Przygotować pytanie do pracowni, kiedy dostępne dane nie pozwalają na interpretację.

| Pole | Co opisuje | Typowa pułapka |
|---|---|---|
| FEV₁ (litr) | Objętość wydmuchaną w pierwszej sekundzie wymuszonego wydechu | To nie jest chwilowy przepływ wydechowy |
| FVC (litr) | Objętość uzyskaną w wymuszonym wydechu | Nie jest pomiarem całkowitej pojemności płuc (TLC) |
| FEV₁/FVC (bez jednostki) | Udział FVC wydmuchany w pierwszej sekundzie; raport może prezentować ułamek lub procent | 0,74 odpowiada 74%, lecz nie jest „74% wartości należnej” |
| LLN | Dolną granicę odniesienia dla danego parametru | Nie odczytuje się jej w oderwaniu od parametru i użytej populacji odniesienia |

## 2. Najpierw ustal, z jakich manewrów powstała liczba

Odczytaj datę, rodzaj zestawu i opis jakości. Sprawdź, czy pracownia oceniła FEV₁ i FVC osobno oraz czy wiadomo, które manewry były akceptowalne albo tylko użyteczne. Powtarzalność liczb nie zastępuje sprawdzenia techniki. Szersze omówienie wpływu kaszlu na poszczególne parametry znajduje się w [lekcji 4.1](4_1_podstawy_badan_czynnosciowych.md#41a-ten-sam-manewr-różna-ocena-fev₁-i-fvc).

Według standardu ATS/ERS [1] raport podaje największe akceptowalne FEV₁ i FVC w danym zestawie. Gdy nie ma akceptowalnej wartości dla parametru, standard dopuszcza największą wartość użyteczną z odpowiednią oceną jakości. Najwyższe FEV₁ i FVC mogą pochodzić z różnych manewrów **tego samego zestawu**. Iloraz oblicza się z raportowanych wartości. Nie łączy się liczb z prób przed podaniem leku i po nim. Nie zastępuj oceny pracowni własnym wyborem wartości wyłącznie dlatego, że jest najwyższa.

### Przykład obliczeniowy

W fikcyjnym zestawie przed podaniem leku pracownia uznała oba parametry w obu manewrach za akceptowalne. W A uzyskano FEV₁ 2,40 l i FVC 3,10 l; w B FEV₁ 2,35 l i FVC 3,25 l. Wybór 2,40 l z A i 3,25 l z B daje iloraz 2,40 / 3,25 ≈ 0,74. Jest to **obliczenie do ćwiczenia, nie rozpoznanie**. Sama informacja o dwóch manewrach nic nie mówi o pełnej ocenie sesji.

## 3. Od jakości do wzorca, nie od liczby do choroby

W ogólnym standardzie interpretacji ERS/ATS [2] obniżone FEV₁/FVC względem odpowiedniej LLN wskazuje na wzorzec obturacyjny. To opis czynności, nie nazwa choroby. Wymogi konkretnej ścieżki diagnostycznej, w tym ocena po podaniu leku, są odrębnym pytaniem. Nie przenoś jednego progu między ogólną interpretacją czynnościową a rozpoznaniem konkretnej choroby. Niska FVC przy zachowanym ilorazie nie potwierdza restrykcji: do jej potwierdzenia potrzeba obniżonej TLC w odpowiednim pomiarze [2]. Jeżeli jakość jest ograniczona, zawęź wniosek zamiast nadawać etykietę na siłę.

```mermaid
flowchart TD
    A["Ustal, który zestaw prób czytasz"] --> B["Sprawdź jakość FEV₁ i FVC"]
    B --> C{"Czy jakość i odniesienie są opisane?"}
    C -->|Nie| D["Nazwij brak i zapytaj pracownię"]
    C -->|Tak| E["Opisz relację ilorazu i FVC do odniesienia"]
    E --> F["Oddziel wzorzec od rozpoznania choroby"]
```

**Wariant tekstowy diagramu:** najpierw ustal zestaw prób i jakość obu parametrów. Jeśli raport nie podaje jakości lub odniesienia, odnotuj brak zamiast rozpoznawać wzorzec na podstawie samych liczb. Kiedy można je odczytać, opisz wynik względem odniesienia, bez nazywania przyczyny na podstawie samej spirometrii.

### 4.2.A. Dlaczego raport pokazuje dwie krzywe

Na krzywej **przepływ–objętość** odczytujesz przepływ (oś pionowa, l/s) względem objętości (oś pozioma, l). Wczesny kształt i narastanie do szczytowego przepływu pomagają ocenić początek wymuszonego wydechu [1]. Na krzywej **objętość–czas** obserwujesz narastanie wydmuchanej objętości (l) względem czasu (s). Widzisz, czy objętość nadal przyrastała pod koniec widocznego zapisu. Brak płaskiego końca nie przesądza samodzielnie o nieakceptowalności FVC: w tabeli 7 standard podaje również inne wskaźniki końca wydechu [1]. Te kryteria nie są instrukcją, by przedłużać próbę pomimo zagrożenia.

![Dwa fikcyjne przebiegi: wykres przepływ–objętość pomaga ocenić początek, a objętość–czas pokazuje, czy objętość nadal rośnie przy końcu zapisu.](materialy/4_2_dwie_krzywe.svg)

**Wariant tekstowy.** Na pierwszym schemacie linia szybko wznosi się do szczytu, a następnie opada. Na drugim linia A zbliża się do poziomu, natomiast linia B kończy się, gdy objętość nadal narasta. To schematy cech wykresu, nie dwa sparowane zapisy tego samego manewru, nie krzywe pacjenta i nie przykładowe granice normy.

| Co opisano | Co warto sprawdzić w raporcie |
|---|---|
| Początek wygląda na opóźniony | Sprawdź uwagę pracowni o rozpoczęciu; jedna linia nie wystarcza do ustalenia przyczyny. |
| Zapis objętość–czas urywa się podczas przyrostu | Poproś o opis końca manewru i osobną ocenę FVC oraz FEV₁. Brak wyraźnego plateau nie wystarcza do oceny wszystkich kryteriów. |
| Dwie krzywe pokrywają się, ale pracownia opisała ten sam problem techniczny | Odróżnij zgodność między próbami od ich akceptowalności. |
| Wydruk pokazuje tylko liczby | Zaznacz, że nie widzisz krzywych i nie możesz samodzielnie sprawdzić przebiegu manewru. |

W [karcie krzywych](materialy/4_2_karta_krzywych.csv) zapisz obserwację, ograniczenie oraz jedno pytanie do osoby wykonującej badanie. Nie dopisuj wzorca choroby na podstawie kształtu szkicowego wykresu.

### 4.2.B. Ocena jakości serii: osobno FEV₁, osobno FVC

Ocena jakości nie jest oceną zdrowia płuc. W standardzie technicznym ATS/ERS [1, tabela 10] literę przypisuje się całej serii prób, nie pojedynczej krzywej. Oblicza się ją osobno dla FEV₁ i FVC, a jeśli wykonano spirometrię przed i po leku, także osobno dla tych dwóch zestawów. Powtarzalność ocenia różnicę między dwiema największymi akceptowalnymi wartościami danego parametru. Nie zastępuje kryteriów akceptowalności pojedynczej próby.

| Sytuacja w fikcyjnym raporcie dla osoby dorosłej | Co oznacza litera? | Czego z niej nie wynioskujemy? |
|---|---|---|
| FEV₁: 3 akceptowalne wartości; dwie największe to 2,93 i 2,82 l. FVC: 2 akceptowalne wartości, 3,82 i 3,72 l. | FEV₁ ma stopień A (różnica 0,11 l), a FVC stopień B (0,10 l; tylko dwie akceptowalne wartości). | Jedna wspólna litera nie opisuje poprawnie obu parametrów. Żadna litera nie przesądza, czy wynik jest prawidłowy. |
| Dla FVC brak prób akceptowalnych, a co najmniej jedna jest użyteczna według kryteriów standardu. | FVC ma stopień U. W raporcie trzeba odróżnić wynik ograniczonej jakości od wartości spełniającej kryteria akceptowalności. | Litera U nie jest ani wynikiem prawidłowym, ani rozpoznaniem choroby. |
| Dla FVC nie ma próby ani akceptowalnej, ani użytecznej. | FVC ma stopień F; brak podstaw do wpisania wartości jako wiarygodnego wyniku. | Nie zastępuj braku wyniku liczbą 0 i nie wyliczaj z takiego zera ilorazu. |

**Ćwiczenie:** w [karcie jakości serii](materialy/4_2_karta_jakosci_serii.csv) wskaż, dla którego parametru i zestawu nadano literę. Przepisz jedno błędne zdanie z raportu, dodając ograniczenie, np. „Dla FVC w serii po leku nie uzyskano użytecznej wartości”. Przykłady nie odtwarzają pełnej tabeli ATS/ERS ani nie zastępują odrębnych kryteriów dla małych dzieci. O dalszej interpretacji rzeczywistego raportu decyduje uprawniony zespół zgodnie z lokalną procedurą.

### 4.2.C. Początek wydechu: BEV nie jest objętością pierwszej sekundy

**Cel:** odczytać z gotowego raportu, czy oceniono początek konkretnego manewru, a nie rozpoznawać chorobę z samej krzywej. W standardzie ATS/ERS [1] początek używany do pomiaru czasu wyznacza się na krzywej objętość–czas przez ekstrapolację. BEV to objętość wydechowa od maksymalnego napełnienia płuc do tak wyznaczonego punktu zerowego. Jest ona już uwzględniona w raportowanych objętościach, nie jest dodatkową wartością do odejmowania od FEV₁. Zbyt duża BEV wskazuje na niespełnienie kryterium początku; nie jest nazwą choroby.

W tabeli 7 [1] BEV nie może przekraczać **większej** z dwóch wartości: 5% FVC danego manewru albo 0,100 l. W ćwiczeniu sprawdzamy tylko ten jeden warunek. Jego spełnienie nie oznacza, że spełniono pozostałe wymagania dla FEV₁ lub FVC. Jeśli raport nie podaje danych dla konkretnego manewru, nie przenoś wartości z innej krzywej, najlepszego wyniku zbiorczego ani z serii po leku.

| Karta | Fikcyjny zapis | Wniosek dotyczący kryterium początku |
| --- | --- | --- |
| BE1 | FVC manewru 3,00 l, BEV 0,12 l. | Granica to 0,15 l. Wartość nie przekracza granicy; nie przesądza o jakości całego manewru. |
| BE2 | FVC manewru 1,60 l, BEV 0,10 l. | Większa wartość to 0,100 l, a nie 0,080 l. Przy dokładnych liczbach ćwiczeniowych zachodzi równość, a nie przekroczenie. Zaokrąglony realny wydruk może nie pozwalać rozstrzygnąć granicy. |
| BE3 | FVC manewru 2,00 l, BEV 0,14 l. | Przekroczono 0,100 l. Kryterium dotyczy obu parametrów dla tego manewru; nie przesądza o innych próbach z serii. |
| BE4 | Widnieje FVC zbiorcza z serii przed lekiem i BEV innej krzywej po leku. | Nie twórz pary z obu liczb. Wskaż brak powiązania BEV i FVC dla jednej próby. |

**Ćwiczenie:** [karta początku spirometrii (CSV)](materialy/4_2_karta_poczatku_spirometrii.csv). Zapisz identyfikowalną parę danych, granicę jednego kryterium i jedno zdanie o tym, czego wniosek nie obejmuje. Korzystaj z podanych danych, bez wykonywania prób na uczestnikach. Źródło [1], tabela 7 i rycina 1: [pełny tekst standardu ATS/ERS](https://pmc.ncbi.nlm.nih.gov/articles/PMC6794117/), odczyt 7 XII 2026.

### 4.2.D. Zakończenie wydechu a ocena FVC i FEV₁

**Cel:** rozdzielić ocenę końca wydechu od oceny pierwszej sekundy. [Standard techniczny ATS/ERS, tabela 7 i rycina 2](https://academic.oup.com/ajrccm/article/200/8/e70/8497012) rozróżnia kryteria akceptowalności FVC i FEV₁. Dla FVC koniec wymaga udokumentowania co najmniej jednego z przewidzianych wskaźników: plateau objętości, osiągnięcia czasu 15 sekund albo odpowiedniej zgodności FVC z dotychczasowym wynikiem z tej samej serii w warunkach opisanych przez standard. **Piętnaście sekund nie jest wymaganym minimum dla wszystkich manewrów.** To zasada odczytu gotowego raportu, nie instrukcja przedłużania próby.

Jeżeli pracownia opisuje przedwczesne zakończenie po pierwszej sekundzie, FVC z tego manewru może nie spełniać wymogu zakończenia, podczas gdy FEV₁ trzeba ocenić osobno według jego kryteriów. Jeżeli przerwanie wystąpiło w pierwszej sekundzie, nie ma podstawy do uznania FEV₁ z tej próby za akceptowalną ani użyteczną. Zapisuj powód oceny, oddzielnie dla poszczególnych manewrów i dla obu parametrów. Nie myl braku danych na wydruku z dowodem błędu technicznego.

| Karta | Czas wydechu (s) | Co zawiera fikcyjny raport | Wniosek |
| --- | ---: | --- | --- |
| KW1 | 4,2 | Potwierdzono plateau, pozostałych kryteriów w karcie nie opisano. | Odnotuj spełnienie jednego warunku końca dla FVC. Krótki czas sam nie unieważnia próby i nie oznacza, że cała próba jest akceptowalna. |
| KW2 | 2,4 | Zapisano przedwczesne zakończenie, bez żadnego potwierdzonego wskaźnika końca. Pierwszą sekundę opisano osobno. | Nie przyjmuj FVC jako akceptowalnej z tej próby. FEV₁ oceń osobno według kryteriów i śladu z pierwszej sekundy. |
| KW3 | 0,8 | Udokumentowano przedwczesne przerwanie przed zakończeniem pierwszej sekundy. | Wpływa na oba parametry w tej próbie: nie uznawaj jej FEV₁ za akceptowalną lub użyteczną. Nie przenoś oceny na inne manewry. |
| KW4 | Brak | W raporcie widnieje FVC. Nie ma krzywej, opisu zakończenia ani oceny jakości. | Nie wiadomo, czy potwierdzono wymagany koniec. Nie wpisuj ani że jest prawidłowy, ani że go nie osiągnięto. |

**Ćwiczenie:** [karta zakończenia wydechu (CSV)](materialy/4_2_karta_zakonczenia_wydechu.csv). Dla KW2 zapisz osobno, co można powiedzieć o FVC i czego potrzeba do oceny FEV₁. Dla KW4 wskaż, jakiej informacji brakuje, bez samodzielnego klasyfikowania manewru. Nie przeprowadzaj prób na uczestnikach ani nie formułuj rozpoznania z samej oceny technicznej. Źródło [1], odczyt 7 XII 2026.

<a id="zakres-fef-a-fvc"></a>

### 4.2.E. FEF₂₅–₇₅: to samo oznaczenie, nie zawsze ten sam zakres objętości

**Cel ćwiczenia:** rozpoznaj, czego dotyczy średni przepływ w środkowej połowie wymuszonego wydechu i dlaczego nie zastępuje FEV₁/FVC. Liczby 25 i 75 wyznaczają punkty jako ułamki **FVC danego manewru**, a nie procent wartości należnej. ATS/ERS [1] zwraca uwagę na zależność wyniku od jakości FVC i wysiłku. Według standardu interpretacyjnego [2] przepływ ten jest zmienny i nieswoisty; niska wartość sama nie rozpoznaje choroby małych dróg oddechowych.

Pracuj na [karcie ćwiczeń CSV](materialy/4_2_karta_zakresu_fef.csv). Przed porównaniem odnotuj rodzaj zestawu prób, FVC manewrów, ocenę jakości i źródło etykiety odniesienia. Obliczone niżej punkty opisują **objętość wydmuchaną od początku danego wydechu**; nie dowodzą, że porównano ten sam zakres bezwzględnych objętości płuc.

| Karta | Dane fikcyjne | Wniosek do omówienia |
|---|---|---|
| ZFE1 | W manewrze A FVC wynosi 2,40 l, w B 3,20 l. | Zakres 25–75% to odpowiednio 0,60–1,80 l oraz 0,80–2,40 l. Sama nazwa wskaźnika nie oznacza identycznych granic. |
| ZFE2 | Po podaniu leku FEF₂₅–₇₅ wzrósł, zmieniła się też FVC. | Zapisz osobno zmianę obu wartości i warunki pomiaru. Nie uznawaj wzrostu samego FEF₂₅–₇₅ za dowód dodatniej odpowiedzi; jest to inne pytanie niż interpretacja standardowych parametrów próby. |
| ZFE3 | FEF₂₅–₇₅ poniżej zakresu odniesienia, FEV₁/FVC nie poniżej LLN. | Opisz parametry oddzielnie. Niski FEF₂₅–₇₅ sam nie pozwala ustalić wzorca obturacyjnego ani rozpoznać choroby małych dróg oddechowych. Prawidłowy iloraz nie wyklucza wszystkich chorób układu oddechowego. |
| ZFE4 | Raport wyświetla FEF₂₅–₇₅, ale operator opisał nieakceptowalną FVC bez możliwości oceny jej wiarygodności. | Zaznacz ograniczenie jakości; wyświetlenie liczby nie jest potwierdzeniem ważności pomiaru. |

Ćwiczenie korzysta z międzynarodowych standardów ATS/ERS [1–2]. Nie służy kwalifikowaniu do badania ani samodzielnemu rozpoznawaniu chorób.

<a id="czas-narastania-przeplywu"></a>

### 4.2.F. Czas narastania do PEF nie jest czasem do szczytu

**Cel ćwiczenia:** rozpoznaj, co mierzy odstęp między osiągnięciem 10% i 90% PEF oraz których wniosków nie daje ten pomiar. PEF to szczytowy przepływ wydechowy, a czas narastania w tym ujęciu oblicza się jako **t₉₀ − t₁₀** na rosnącym odcinku przebiegu. Oba punkty muszą pochodzić z tej samej próby i odnosić się do tego samego PEF. Nie jest to czas od początku zapisu do osiągnięcia PEF ani objętość wstecznej ekstrapolacji (BEV).

W [standardzie technicznym ATS/ERS 2019, „Start of Forced Expiration”](https://pmc.ncbi.nlm.nih.gov/articles/PMC6794117/) [1] oczekuje się szybkiego wzrostu przepływu; odstęp między 10% a 90% PEF powinien wynosić co najwyżej 150 ms. Autorzy odnotowują, że może być większy przy obturacji górnych dróg oddechowych. Dłuższy odstęp nie dowodzi jednak jej obecności. Samo spełnienie orientacyjnego warunku początku nie potwierdza akceptowalności FEV₁ ani FVC; te parametry ocenia się według pełnych kryteriów i udokumentowanych okoliczności próby. Bez osi czasu lub bez tabeli punktów z tej próby samego obrazu przepływ–objętość nie należy traktować jako pomiaru czasu w milisekundach.

| Karta | t₁₀ (ms) | t₉₀ (ms) | Różnica (ms) | Wniosek |
|---|---:|---:|---:|---|
| TNP1 | 18 | 138 | 120 | Poniżej 150 ms; to nie jest potwierdzenie pełnej jakości manewru. |
| TNP2 | 25 | 175 | 150 | Wartość równa granicy w danych ćwiczeniowych. |
| TNP3 | 24 | 204 | 180 | Powyżej granicy. Poproś o opis początku i kontekst; nie przypisuj przyczyny. |
| TNP4 | 18 | — | — | Brak czasu przy 90% PEF. Nie obliczaj i nie wpisuj zera. |

**Ćwiczenie:** na [karcie czasu narastania (CSV)](materialy/4_2_karta_narastania_pef.csv) policz różnice bez zaokrąglania danych wejściowych. Dla TNP3 zapisz pytanie o przebieg początku i ocenę jakości przez pracownię; dla TNP4 wskaż, którego punktu brakuje. W banku [GIFT](question-bank/4_2.gift) znajdziesz dwa pytania TNP. Wszystkie dane są fikcyjne. Międzynarodowy standard opisuje jakość techniczną, a nie lokalny zakres kompetencji lub indywidualne rozpoznanie.

<a id="fivc-kontrola-jakosci"></a>

### 4.2.G. Wdech po wydechu: FIVC i kontrola początku manewru

**Cel ćwiczenia:** na podstawie dwóch objętości z tego samego manewru sprawdź jedno kryterium akceptowalności. FVC to natężona pojemność życiowa wydechowa, a FIVC w tym ćwiczeniu oznacza natężoną pojemność życiową wdechową zmierzoną w maksymalnym wdechu na końcu tego samego manewru. Jeśli końcowy wdech daje wyraźnie większą objętość niż wydech, rozbieżność wskazuje na potrzebę oceny, czy wydech rozpoczęto po pełnym wdechu. Nie łącz FIVC z jednego manewru z FVC z innego.

Według tabeli 7 [standardu ATS/ERS 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6794117/) [1], gdy FIVC jest większa od FVC, sprawdza się, czy **FIVC − FVC ≤ większa z wartości: 0,100 l albo 5% FVC**. To kryterium **akceptowalności** FEV₁ i FVC, ale nie odrębny wymóg ich **użyteczności** w tabeli 7. Przekroczenie nie wystarcza do orzeczenia, że obie wartości są nieużyteczne; o tym decydują pozostałe kryteria. Spełnienie tej jednej granicy nie potwierdza pełnej jakości manewru. Bez końcowego zapisu wdechu nie obliczaj różnicy ani nie wstawiaj zera; sposób dokumentacji zależy od protokołu, możliwości urządzenia i oceny pracowni.

| Karta | FVC (l) | FIVC (l) | Różnica (l) | Granica (l) | Odczyt tego kryterium |
|---|---:|---:|---:|---:|---|
| KFW1 | 1,600 | 1,700 | 0,100 | 0,100 | Równa granicy w podanych dokładnych danych. |
| KFW2 | 4,000 | 4,195 | 0,195 | 0,200 | Nie przekracza granicy; nie oznacza akceptacji całej próby. |
| KFW3 | 2,400 | 2,540 | 0,140 | 0,120 | Przekracza granicę akceptowalności; zapisz ograniczenie, nie rozpoznanie. |
| KFW4 | 3,100 | — | — | 0,155 | Brak FIVC; różnicy nie można sprawdzić. |

**Ćwiczenie:** [karta FIVC i FVC (CSV)](materialy/4_2_karta_fivc_i_fvc.csv) oraz dwa nowe pytania KFW w [banku GIFT](question-bank/4_2.gift). W KFW3 wyjaśnij różnicę między odrzuceniem akceptowalności a oceną użyteczności. W KFW4 wskaż, której wielkości brakuje, i nie zastępuj FVC przez FIVC w ilorazie FEV₁/FVC. Dane są fikcyjne. Międzynarodowy standard dotyczy jakości technicznej, nie stanowi rozpoznania ani nie rozszerza kompetencji.

<a id="weryfikacja-kalibracji-spirometru"></a>

### 4.2.H. Weryfikacja kalibracji spirometru: oceniaj każdy przepływ osobno

**Cel ćwiczenia:** na podstawie zapisów kontroli rozpoznaj, co potwierdzono dla toru pomiarowego, a czego nie można powiedzieć o wyniku pacjenta. Kalibracja ustala zależność między sygnałem a wartością mierzoną; weryfikacja sprawdza, czy odczyt pozostaje w dopuszczalnych granicach. Sam komunikat „skalibrowano” nie zastępuje udokumentowanej weryfikacji.

[ATS/ERS 2019, „Equipment Quality Assurance”, tabela 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6794117/) [1] opisuje weryfikację co najmniej codziennie strzykawką 3 l, z co najmniej trzema cyklami obejmującymi różne przepływy. Objętość w każdym przepływie ma mieścić się w granicach ±3% dla wdechu i wydechu, a dla spirometrów objętościowych sprawdza się tylko wydech. Jeśli w pomiarze stosuje się filtr w torze oddechowym, techniczny standard wymaga jego uwzględnienia również przy weryfikacji i ponownej kalibracji. Kontrola urządzenia nie zastępuje oceny akceptowalności i powtarzalności manewru konkretnej osoby.

| Karta | Fikcyjna dokumentacja | Odczyt |
|---|---|---|
| KWS1 | Spirometr objętościowy: 2,910; 3,000; 3,090 l w trzech przepływach wydechowych. Konfiguracja kontroli odpowiada konfiguracji badania. | Każdy odczyt mieści się w granicy 2,910–3,090 l w podanych dokładnych danych. To nie potwierdza jakości dowolnego manewru pacjenta. |
| KWS2 | Weryfikacja trzech przepływów wydechowych dała 2,880; 3,030; 3,090 l. Ich średnia to 3,000 l. | Pierwszy odczyt jest poza granicą. Średnia nie zastępuje oceny każdego przepływu. |
| KWS3 | Do badań używa się filtra w torze, ale dokumentacja weryfikacji potwierdza próbę bez filtra. Liczby są w granicach. | Nie uznawaj kontroli konfiguracji stosowanej w badaniu za potwierdzoną. |
| KWS4 | Technik zapisał „ponownie skalibrowano”, bez wyników weryfikacji po korekcie. | W dokumentacji jest działanie korygujące, lecz nie zapis końcowej weryfikacji. Właściwa pracownia sprawdza ją według procedury. |

**Ćwiczenie:** [karta kontroli CSV](materialy/4_2_karta_weryfikacji_spirometru.csv) oraz dwa pytania KWS w [banku GIFT](question-bank/4_2.gift). Oblicz odchylenia procentowe dla KWS1 i KWS2 względem 3,000 l. Przy KWS3 i KWS4 wpisz brakujący dowód, nie domyślny wynik. To ćwiczenie z dokumentacji, nie instrukcja pracy z konkretnym urządzeniem ani dopuszczenie go do badań.

<a id="zerowanie-przeplywu-a-jakosc-manewru"></a>

### 4.2.I. Poziom zerowy przepływu: dwa różne pytania o jakość

**Cel:** rozdziel ustawienie poziomu odpowiadającego brakowi przepływu od sprawdzenia, czy tor poprawnie mierzy objętość w ruchu. Według [ATS/ERS 2019, „Equipment Quality Assurance”, tabela 7 i rycina E13](https://academic.oup.com/ajrccm/article/200/8/e70/8497012) [1] urządzenie ustala poziom zerowy przy zablokowanym przepływie przed kalibracją, jej weryfikacją i badaniem. Zmienny przepływ wykryty podczas ustawiania zera albo istotna zmiana tego poziomu wymaga powtórzenia tej czynności. To inna kontrola niż próby strzykawką 3 l opisane w §4.2.H. Chodzi o działanie według instrukcji urządzenia i procedury pracowni, a nie samodzielne poprawianie krzywej.

**Wniosek dla raportu:** jeśli wykazano błędne ustawienie poziomu zerowego dla danego manewru, według tabeli 7 zarówno FEV₁, jak i FVC nie spełniają kryteriów **akceptowalności ani użyteczności**. Powtarzalne liczby lub komunikat programu nie znoszą rozpoznanego błędu technicznego. Jeżeli w przekazanym raporcie po prostu nie ma wpisu o zerowaniu, zapisz, że nie możesz potwierdzić tej kontroli z dostępnej dokumentacji. Nie jest to dowód, że zerowanie nie nastąpiło lub było błędne.

| Karta | Fikcyjny zapis | Wniosek |
| --- | --- | --- |
| ZPS1 | Podczas ustawiania zera urządzenie zgłosiło zmienny przepływ. Nie ma ponownego potwierdzenia. | Kontrola punktu zerowego wymaga powtórzenia; nie nazywaj jej zaliczoną. |
| ZPS2 | Dziennik dokumentuje błędne zero dla wskazanej próby. Program nadał jej automatyczną ocenę pozytywną. | Dla tej próby FEV₁ i FVC nie są akceptowalne ani użyteczne według tabeli 7. |
| ZPS3 | Rano kontrola 3 l była dodatnia. W przekazanym raporcie brak informacji, jak ustalono zero przed badaniem. | Weryfikacji objętości nie używaj jako dowodu prawidłowego zera przed manewrem. Stan kontroli nieustalony. |
| ZPS4 | Po wykryciu przesunięcia zera ustawiono je ponownie i uzyskano nową próbę. | Oceń nową próbę osobno; korekta nie naprawia wcześniejszego pomiaru ani nie zastępuje pozostałych kryteriów jakości. |

**Ćwiczenie:** [uzupełnij kartę ZPS (CSV)](materialy/4_2_karta_zerowania_przeplywu.csv). Dla ZPS2 nazwij błąd i dwa parametry, których dotyczy. Dla ZPS3 wskaż zapis, o który trzeba poprosić pracownię. Przykłady służą ocenie dokumentacji, nie rozpoznawaniu chorób ani obsłudze konkretnego urządzenia.

<a id="zmiana-rownan-a-porownanie-spirometrii"></a>

### 4.2.J. Ta sama objętość, inny procent: co zmieniło się w raporcie?

**Cel:** w dwóch raportach zaznacz osobno wartość zmierzoną, np. FEV₁ w litrach, i wynik względem odniesienia, np. procent wartości należnej albo z-score. [Standard ERS/ATS interpretacji badań czynnościowych, część „Reference equations”](https://doi.org/10.1183/13993003.01499-2021) [2] zaleca dokumentowanie i komunikowanie zmiany równań referencyjnych, bo zmiana samego odniesienia może zmienić wynik przedstawiony względem normy. W ćwiczeniu procent obliczamy dzieląc wynik zmierzony przez wartość należną i mnożąc przez 100; **procent wartości należnej nie jest z-score ani samodzielnym kryterium rozpoznania**.

Przy porównaniu wyciągnij najpierw liczby w litrach. Sprawdź jakość manewrów, etap przed lub po leku, dane wejściowe przyjęte w obu raportach i wersję zestawu równań. Jeśli chcesz odróżnić wpływ zmiany odniesienia od różnicy pomiarów, poproś o odczyt na spójnej podstawie lub o ocenę pracowni. Nie przeliczaj z-score na podstawie samego procentu ani nie dopisuj nazwy modelu z pamięci. Przykłady niżej są rachunkami fikcyjnymi, nie progami istotnej zmiany klinicznej.

| Karta | Fikcyjne dane | Odczyt |
| --- | --- | --- |
| RSP1 | Ten sam pomiar FEV₁ 2,40 l przeliczono w dwóch modelach. Wartości należne to 3,00 i 3,20 l. | 80% i 75% wartości należnej. Zmieniło się odniesienie, nie zapis pomiaru. |
| RSP2 | W dwóch raportach FEV₁ wynosi 2,40 i 2,25 l, a wartość należna w obu wynosi 3,00 l. | Różnica pomiarów to −0,15 l. Sama ta liczba nie rozstrzyga przyczyny ani istotności klinicznej. |
| RSP3 | Starszy opis wymienia tylko 80% wartości należnej; brak liczby w litrach i danych o odniesieniu. | Nie można odtworzyć bezwzględnej zmiany z samych procentów. Najpierw odszukaj pełny raport. |
| RSP4 | Dwa raporty różnią się z-score, ale tylko jeden podaje konkretną wersję równań. | Nie przypisuj różnicy wyłącznie badanej osobie ani wyłącznie modelowi. Najpierw ustal podstawę obu wyników. |

**Ćwiczenie:** uzupełnij [kartę RSP (CSV)](materialy/4_2_karta_rownan_i_porownania.csv) i rozwiąż dwa nowe pytania w [banku GIFT](question-bank/4_2.gift). Dla RSP1 wpisz różnicę w punktach procentowych oraz różnicę w litrach. Dla RSP3 wskaż brakujące dane. Nie zastępuj oceny longitudinalnej decyzją na podstawie dwóch liczb.

<a id="stosunek-a-dolna-granica-odniesienia"></a>

### 4.2.K. FEV₁/FVC: dolna granica odniesienia nie jest stałą wartością 0,70

**Cel:** naucz się oddzielać zmierzony iloraz od progu właściwego dla zastosowanego odniesienia. [Standard ERS/ATS interpretacji badań czynnościowych, tabela 1](https://publications.ersnet.org/content/erj/60/1/2101499) [2] przy klasyfikacji wyniku względem populacji odniesienia opisuje dolną granicę normy (LLN), zwykle odpowiadającą 5. percentylowi, a nie stały próg FEV₁/FVC równy 0,70. Dolna granica wyznaczona z odpowiedniego modelu może znaleźć się po obu stronach 0,70. Fikcyjne granice w tabeli służą wyłącznie do odczytu raportu; nie są liczbami do użycia w rzeczywistym badaniu.

Przy granicznej wartości sprawdź nazwę równania, zgodność serii przed lub po leku, dane wejściowe i jakość manewrów. Rozdziel wartość pokazaną po zaokrągleniu od klasyfikacji obliczonej dokładniej. Wynik poniżej granicy nie rozpoznaje samodzielnie choroby, a brak takiej flagi nie wyklucza jej bez kontekstu klinicznego. Ćwiczenie dotyczy klasyfikacji względem populacji referencyjnej według standardu technicznego, nie kryteriów diagnostycznych konkretnej choroby.

| Karta | Fikcyjna dokumentacja | Odczyt |
| --- | --- | --- |
| RDL1 | FEV₁/FVC 0,72; dolna granica odniesienia 0,75, ta sama seria. | Wynik poniżej granicy w tym raporcie, choć przekracza 0,70. To odczyt względem odniesienia, nie rozpoznanie choroby. |
| RDL2 | FEV₁/FVC 0,68; dolna granica odniesienia 0,65, ta sama seria. | Wynik nie jest poniżej podanej granicy. Porównanie ze stałym 0,70 odpowiadałoby innemu kryterium. |
| RDL3 | FEV₁/FVC 0,71 w raporcie; nie podano granicy ani modelu referencyjnego. | Nie odtwarzaj granicy ze stałego progu ani z samej punktacji. Zdobądź parametry z tej serii. |
| RDL4 | Wydruk pokazuje 0,70 dla wyniku i granicy; pracownia oznaczyła wynik poniżej granicy. | Dwie zaokrąglone liczby mogą ukryć różnicę. Sprawdź niezaokrąglone wartości, podstawę klasyfikacji i jakość próby. |

**Ćwiczenie:** uzupełnij [kartę RDL (CSV)](materialy/4_2_karta_stosunku_i_lln.csv). W RDL1 i RDL2 wskaż, dlaczego zastąpienie granicy raportu stałą liczbą zmienia wynik porównania. W RDL4 napisz jedno pytanie do pracowni zamiast samodzielnie korygować flagę.

<a id="niska-fvc-i-wzorzec-mieszany"></a>

### 4.2.L. Niska FVC przy obturacji nie potwierdza wzorca mieszanego

**Cel:** ustal, który wynik rozstrzyga o drugim składniku wzorca mieszanego. [Standard ERS/ATS z 2022 r., część „Mixed ventilatory impairments”](https://publications.ersnet.org/content/erj/60/1/2101499/) [2] opisuje wzorzec mieszany jako współwystępowanie FEV₁/FVC i całkowitej pojemności płuc (TLC) poniżej ich dolnych granic odniesienia. Jeżeli iloraz jest niski i FVC również jest niska, spirometria nie pozwala sama rozstrzygnąć, czy TLC jest zmniejszona. W tym zestawieniu **FVC nie zastępuje TLC**. Odróżnij funkcjonalną klasyfikację badania od rozpoznania choroby.

| Karta | Dane fikcyjne | Jak sformułować odczyt |
| --- | --- | --- |
| WMT1 | FEV₁/FVC oraz FVC poniżej LLN. Brak wyniku TLC. | Spirometria wskazuje obturację; niska FVC sama nie dowodzi współistniejącej restrykcji. |
| WMT2 | FEV₁/FVC poniżej LLN, FVC poniżej LLN; zmierzona TLC w zakresie odniesienia. | Niska FVC nie potwierdza restrykcji. Nie opisuj tego zestawienia jako potwierdzonego wzorca mieszanego. |
| WMT3 | FEV₁/FVC i TLC poniżej swoich LLN; oba wiarygodne wyniki z porównywalnego badania. | Wyniki spełniają czynnościową definicję wzorca mieszanego, nie wskazują samodzielnie jego przyczyny. |
| WMT4 | W wydruku FEV₁/FVC i FVC są niskie. W innym raporcie TLC ma flagę niską, ale nie wiadomo, czy to ta sama seria ani czy pomiar był wiarygodny. | Odnotuj brak danych o porównywalności i jakości. Nie łącz liczb automatycznie w jeden wniosek. |

**Ćwiczenie:** uzupełnij [kartę WMT (CSV)](materialy/4_2_karta_fvc_i_tlc.csv). W WMT1 i WMT2 porównaj te same dane spirometryczne przy różnej dostępności wyniku TLC; w WMT4 zapisz, o co trzeba dopytać pracownię. To ćwiczenie z czytania raportów, nie kwalifikowanie do badań ani rozpoznawanie choroby.

<a id="fvc-i-powolna-pojemnosc-zyciowa"></a>

### 4.2.M. Ta sama FEV₁, dwa różne mianowniki: FVC i SVC

**Cel:** przeczytaj nazwę i pochodzenie mianownika przed oceną ilorazu. FVC to natężona pojemność życiowa wyznaczona w manewrze wymuszonego wydechu. SVC to pojemność życiowa zmierzona przy powolnym manewrze. [ERS/ATS 2022, część „Obstructive ventilatory impairments”](https://publications.ersnet.org/lookup/doi/10.1183/13993003.01499-2021) [2] omawia różnicę między tymi pomiarami oraz wcześniejszy sposób zapisu FEV₁/VC z największą dostępną pojemnością życiową. Jeżeli w archiwalnym raporcie widzisz „VC”, sprawdź definicję pracowni. Nie zakładaj, że oznacza FVC lub SVC bez opisu metody. FIVC z § 4.2.G, czyli pojemność życiowa z natężonego wdechu na końcu manewru, nie jest zapisem powolnego manewru.

**Klucz:** ten sam licznik i większy dodatni mianownik dają mniejszy iloraz. To zmiana rachunkowa, nie dowód pogorszenia funkcji. Progu odniesienia opisanego jako FEV₁/FVC nie przenosi się automatycznie na iloraz z innym mianownikiem. Nie zmieniaj nazw pól w raporcie i nie używaj SVC do uzupełnienia brakującej FVC.

| Karta | Dane fikcyjne | Jak sformułować odczyt |
| --- | --- | --- |
| MPS1 | W tej samej sesji FEV₁ 2,80 l, FVC 3,50 l, SVC 4,00 l. | FEV₁/FVC = 0,80, a iloraz FEV₁/SVC = 0,70. Różne mianowniki dają różne liczby, bez rozstrzygania diagnozy. |
| MPS2 | Dwa wydruki podają iloraz 0,76. Jeden opisuje FEV₁/FVC, drugi FEV₁/VC bez definicji VC. | Nie opisuj wyników jako równoważnych. Najpierw ustal rodzaj manewru i podstawę odniesienia drugiego ilorazu. |
| MPS3 | Powolny manewr dał SVC 3,80 l. FVC oznaczono jako niewiarygodną z powodu przerwania wydechu. | Zachowaj SVC jako osobny wynik. Nie wpisuj 3,80 l w pole FVC i nie raportuj z tego FEV₁/FVC. |
| MPS4 | Raport zawiera FIVC 3,60 l po natężonym wydechu. W spisie pomiarów nie ma powolnego manewru. | Nie przepisuj FIVC do pola SVC. Wskaż brak pomiaru SVC. |

**Ćwiczenie:** [karta MPS (CSV)](materialy/4_2_karta_fvc_i_svc.csv). W MPS1 policz oba ilorazy i podpisz ich mianowniki. W MPS2 zapisz jedno pytanie do pracowni, a w MPS3 oznacz niedostępny iloraz bez podstawiania innego pomiaru. To ćwiczenie odczytu raportu; nie wykonuj ani nie interpretuj badania konkretnej osoby.

<a id="zmiana-w-czasie-a-roczna-szybkosc"></a>

### 4.2.N. Porównanie w czasie: różnica dwóch pomiarów nie jest udokumentowanym trendem

**Cel:** odróżnić zmianę zaobserwowaną między dwiema sesjami od oszacowania szybkości zmiany w dłuższym czasie. Standard ERS/ATS [2] wskazuje, że interpretacja kolejnych pomiarów uwzględnia m.in. jakość techniczną, odstęp czasu, wynik początkowy i okoliczności kliniczne. W pracowniach medycyny pracy dodatkową rolę odgrywają wszystkie dostępne pomiary oraz warunki ich wykonania [3]. Żadna z tych zasad nie pozwala zastąpić oceny zmienności jednym przelicznikiem. Nie przenosimy progów opisanych dla populacji pracowników na wszystkich pacjentów.

W zadaniu najpierw licz różnicę w litrach: wynik późniejszy minus wcześniejszy. Następnie zapisz rzeczywisty odstęp. Dzieląc różnicę przez liczbę lat (lub przeliczony ułamek roku), otrzymujesz iloraz opisujący tę parę liczb, a nie potwierdzenie stałego tempa pogarszania. Nie zakładaj liniowości ani nie przewiduj przyszłego wyniku na tej podstawie. Wszystkie karty mają syntetyczne dane dla dorosłych, bez pacjentów i bez rzeczywistego wykonywania spirometrii.

| Karta | Fikcyjne pomiary FEV₁ | Rachunek i granica wnioskowania |
|---|---|---|
| ZC1 | 3,00 l → 2,90 l po 2 latach | −0,10 l; −50 ml/rok dla tych dwóch punktów. Nie znamy przebiegu pomiędzy nimi. |
| ZC2 | 3,00 l → 2,90 l po 3 miesiącach | −0,10 l; arytmetyczny iloraz −400 ml/rok przy umownych 0,25 roku. Nie wolno prognozować takiego spadku w ciągu roku. |
| ZC3 | 3,00 l, 2,80 l, 2,98 l w odstępach rocznych | Pierwsza różnica −200 ml, druga +180 ml; od początku −20 ml. Dwa wybrane punkty mogą zniekształcić obraz całej serii. |
| ZC4 | 2,40 l przed lekiem i 2,55 l po leku, tego samego dnia | +150 ml w dwóch różnych warunkach; nie jest to obserwacja rocznego trendu i nie stosuje się dzielenia przez zerowy czas. |
| ZC5 | 2,60 l i 2,40 l po roku; drugi raport oznaczony jako ograniczony technicznie | Różnica arytmetyczna −200 ml, ale porównanie wymaga oceny jakości; rachunek nie usuwa tego ograniczenia. |
| ZC6 | 2,80 l i 2,70 l w dokumentach bez dat | Różnica −100 ml przy założeniu poprawnej kolejności; nie można obliczyć tempa bez odstępu czasu. |

**Ćwiczenie w parach:** w ZC1 i ZC2 sprawdź, dlaczego identyczna bezwzględna różnica daje inny iloraz. W ZC3 narysuj wykres punktowy z trzema znanymi momentami, nie interpoluj brakujących pomiarów. Osoba odczytująca zapis sprawdza oznaczenia osi i wyraźnie odróżnia pomiar od obliczenia. W ZC5 sformułuj pytanie o warunki pomiaru, nie o potwierdzenie założonej choroby. Zadanie nie służy wyznaczaniu progów istotności, diagnozy ani kwalifikacji do leczenia.

**Materiał źródłowy:** [standard ATS spirometrii w medycynie pracy, dostępny w archiwum CDC Stacks](https://stacks.cdc.gov/view/cdc/200547) [3], EN. Przeczytaj opis wpływu jakości pomiarów i czasu obserwacji na szacowanie zmiany. CDC Stacks oznacza rekord jako Public Domain; nie kopiujemy tabel ani grafik. Publikacja z 2014 r. służy wyłącznie omawianej analizie szeregu, nie wyborowi współczesnych równań referencyjnych. W kursie stosujemy własne fikcyjne dane.

## 4. Warsztat: przeczytaj liczby i napisz jedno zdanie

Pracuj na [karcie odczytu spirometrii](materialy/4_2_karta_odczytu_spirometrii.csv). W każdej fikcyjnej sytuacji zapisz po jednym elemencie z trzech pól: **zestaw i parametr**, **jakość lub jej brak**, **granica interpretacji**. W SP2 nie wybieraj wspólnego mianownika spośród dwóch różnych zestawów. W SP4 napisz jedno konkretne pytanie do pracowni. Nie wykonuj rzeczywistej próby na osobie podczas tego ćwiczenia.

[Bank GIFT dla prowadzącego](question-bank/4_2.gift).

## Bibliografia

1. Graham BL, Steenbruggen I, Miller MR, et al. Standardization of Spirometry 2019 Update. Am J Respir Crit Care Med. 2019;200(8):e70–e88. [doi:10.1164/rccm.201908-1590ST](https://doi.org/10.1164/rccm.201908-1590ST).
2. Stanojevic S, Kaminsky DA, Miller MR, et al. ERS/ATS technical standard on interpretive strategies for routine lung function tests. Eur Respir J. 2022;60(1):2101499. [doi:10.1183/13993003.01499-2021](https://doi.org/10.1183/13993003.01499-2021).

3. Redlich CA, Tarlo SM, Hankinson JL, et al. Official American Thoracic Society technical standards: spirometry in the occupational setting. Am J Respir Crit Care Med. 2014;189(8):983–993. [CDC Stacks, tekst źródłowy](https://stacks.cdc.gov/view/cdc/200547/cdc_200547_DS1.pdf#page=5), odczyt 26 XII 2026; kontekst nadzoru zawodowego.

**Do uzupełnienia:** odczyt komentarza pracowni i ograniczeń poszczególnych serii, następnie niezależna recenzja. Wymienione standardy międzynarodowe nie określają uprawnień klinicznych w Polsce.

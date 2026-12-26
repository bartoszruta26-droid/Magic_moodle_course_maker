# 12.8. Sztuczna inteligencja i analiza danych w diagnostyce neurologicznej

## Wprowadzenie

Sztuczna inteligencja (SI; ang. artificial intelligence, AI) i metody analizy danych coraz częściej wspierają przetwarzanie obrazów mózgowia, zapisów elektroencefalograficznych, sygnałów neurofizjologicznych, mowy, chodu, drżenia oraz danych klinicznych. Ich zasadniczą wartością jest możliwość szybkiego przeszukiwania dużych zbiorów informacji, wykrywania wzorców trudnych do zauważenia w pojedynczym pomiarze, ilościowego opisu zmian i porządkowania informacji na potrzeby dalszej oceny klinicznej.

Algorytm nie jest jednak autonomicznym lekarzem. Wynik modelu zależy od jakości danych, populacji, w której go opracowano, definicji rozpoznania referencyjnego, warunków pomiaru, wersji oprogramowania oraz sposobu włączenia narzędzia do pracy zespołu. Wysoka skuteczność w zbiorze badawczym nie oznacza automatycznie korzyści dla pacjenta w codziennej praktyce. System może działać gorzej u osób starszych, dzieci, pacjentów z wielochorobowością, nietypowym przebiegiem choroby, niepełnosprawnością, innym językiem ojczystym lub na sprzęcie innym niż użyty podczas opracowania modelu.

W neurologii szczególne znaczenie ma połączenie danych o różnych skalach czasowych i przestrzennych: od milisekundowej aktywności elektrycznej neuronów, przez rytm chodu i mowę, po wieloletni przebieg choroby. Model może wspierać wykrywanie, segmentację, klasyfikację, prognozowanie lub porządkowanie danych, lecz nie powinien zastępować badania neurologicznego, rozumowania lokalizacyjnego, oceny etiologicznej ani rozmowy z pacjentem.

**Zasada nadrzędna:** sztuczna inteligencja ma poprawiać jakość procesu diagnostycznego, a nie tworzyć pozór pewności. Każdy wynik należy interpretować w granicach przeznaczenia systemu, jego udokumentowanej skuteczności i konkretnej sytuacji klinicznej.

Rozdział rozwija zakres wskazany w spisie treści kursu. Stacjonarne technologie pomiaru ruchu i funkcji opisano w rozdziale 12.6, a telemedycynę i długotrwałe zdalne monitorowanie – w rozdziale 12.7. Niniejszy materiał koncentruje się na algorytmicznym przetwarzaniu danych, ocenie modeli, ich ograniczeniach, bezpieczeństwie i odpowiedzialnym zastosowaniu.

---

## 1. Cele kształcenia i efekty uczenia się

### 1.1. Cel ogólny

Celem rozdziału jest przygotowanie uczestnika do krytycznej oceny i bezpiecznego wykorzystywania narzędzi sztucznej inteligencji oraz metod analizy danych w neurologii, ze szczególnym uwzględnieniem rozróżnienia między wynikiem algorytmu, informacją diagnostyczną i rozpoznaniem klinicznym.

### 1.2. Szczegółowe efekty uczenia się

Po zakończeniu nauki uczestnik powinien umieć:

1. wyjaśnić podstawowe pojęcia: sztuczna inteligencja, uczenie maszynowe, uczenie głębokie, model, zbiór treningowy, testowy, walidacja zewnętrzna, dryf danych i nadzór człowieka;
2. rozróżnić klasyfikację, regresję, segmentację, detekcję, grupowanie, prognozowanie i generowanie treści;
3. wskazać neurologiczne obszary, w których AI może wspierać analizę obrazów, EEG, EMG, mowy, chodu, drżenia i danych klinicznych;
4. ocenić, czy dane wejściowe są kompletne, wiarygodne, reprezentatywne i zgodne z przeznaczeniem systemu;
5. interpretować czułość, swoistość, wartości predykcyjne, ilorazy wiarygodności, ROC-AUC, PR-AUC, F1, Dice, kalibrację i przedziały ufności;
6. rozpoznać ryzyko przecieku danych, nadmiernego dopasowania, błędu selekcji, stronniczości i pogorszenia działania modelu po wdrożeniu;
7. odróżnić wyjaśnienie modelu od dowodu przyczynowości i prawdziwości jego wyniku;
8. ustalić, kiedy wynik algorytmu wymaga weryfikacji przez specjalistę, ponownego badania albo pilnej eskalacji;
9. opisać minimalny zakres dokumentacji użycia systemu, jego wersji i wyniku;
10. wskazać podstawowe ramy prawne dotyczące oprogramowania medycznego, danych zdrowotnych i systemów AI w Unii Europejskiej;
11. przedstawić pacjentowi rolę narzędzia w sposób zrozumiały, bez obietnic nieuzasadnionych dowodami;
12. rozpoznać sytuacje, w których należy zrezygnować z użycia algorytmu lub potraktować jego wynik jako niewiarygodny.

### 1.3. Granice kompetencji

Samo zapoznanie się z niniejszym rozdziałem nie nadaje uprawnień do samodzielnego diagnozowania, interpretowania specjalistycznych badań neurofizjologicznych, modyfikowania oprogramowania wyrobu medycznego ani podejmowania decyzji terapeutycznych poza zakresem kwalifikacji zawodowych. Użytkownik powinien znać przeznaczenie narzędzia, instrukcję producenta, przeciwwskazania, ograniczenia, procedurę postępowania przy błędzie i zasady eskalacji.

Wynik AI nie może opóźniać postępowania w stanie nagłym. Podejrzenie udaru, krwotoku śródczaszkowego, stanu padaczkowego, ostrego zespołu rdzeniowego, zapalenia opon mózgowo-rdzeniowych lub gwałtownego pogorszenia świadomości wymaga uruchomienia właściwej ścieżki klinicznej, niezależnie od tego, czy system zwrócił wynik dodatni, ujemny czy niejednoznaczny.

---

## 2. Definicje i podstawowe pojęcia

### 2.1. Sztuczna inteligencja

Sztuczna inteligencja to szeroka kategoria metod obliczeniowych, które wykonują zadania wymagające w określonym sensie zachowań kojarzonych z inteligentnym przetwarzaniem informacji, na przykład rozpoznawania wzorców, przewidywania, klasyfikacji, planowania lub generowania treści. Nie oznacza to, że system posiada świadomość, rozumienie kliniczne, intencje albo odpowiedzialność moralną.

### 2.2. Uczenie maszynowe

Uczenie maszynowe (machine learning, ML) obejmuje metody, w których model wyznacza zależności na podstawie danych. Zamiast ręcznie zapisywać każdą regułę, twórca określa sposób uczenia, dane wejściowe, cel i procedurę oceny. Model może następnie przypisywać nowym obserwacjom klasę, wartość liczbową, prawdopodobieństwo lub strukturę.

### 2.3. Uczenie głębokie

Uczenie głębokie (deep learning, DL) wykorzystuje wielowarstwowe sieci neuronowe. W zależności od zadania stosuje się między innymi sieci konwolucyjne, rekurencyjne, architektury oparte na mechanizmie uwagi oraz transformatory. Sieci mogą automatycznie uczyć się reprezentacji z obrazów, sygnałów i tekstu, ale ich duża złożoność zwiększa wymagania dotyczące danych, obliczeń, walidacji i nadzoru.

### 2.4. Model

Model jest matematyczną lub obliczeniową reprezentacją zależności wyuczonych na danych. Model nie jest samą bazą danych ani urządzeniem pomiarowym. Jego wynik zależy od wejścia, parametrów, progu decyzyjnego, wersji oprogramowania i warunków użycia.

### 2.5. Typowe zadania algorytmiczne

| Zadanie | Pytanie, na które odpowiada model | Przykład neurologiczny |
|---|---|---|
| Klasyfikacja | Do której klasy należy obserwacja? | Wykrycie prawdopodobnego krwawienia w TK |
| Detekcja | Gdzie znajduje się podejrzany obiekt? | Wskazanie obszaru możliwej okluzji naczynia |
| Segmentacja | Które piksele lub woksele należą do struktury? | Segmentacja zmian w MRI w stwardnieniu rozsianym |
| Regresja | Jaką wartość liczbową przewidzieć? | Szacowanie objętości zmiany lub wyniku skali |
| Prognozowanie | Jakie zdarzenie może nastąpić w określonym czasie? | Ryzyko pogorszenia funkcjonalnego w zdefiniowanej populacji |
| Grupowanie | Które obserwacje są do siebie podobne? | Poszukiwanie podtypów wzorca sygnału EEG |
| Wykrywanie anomalii | Co odbiega od typowego wzorca? | Nietypowy fragment zapisu EEG wymagający przeglądu |
| Generowanie | Jak wytworzyć nową treść lub reprezentację? | Projekt streszczenia opisu badania do weryfikacji przez człowieka |

Jedno narzędzie może wykonywać kilka zadań, ale każde z nich wymaga odrębnego określenia przeznaczenia i oceny jakości.

### 2.6. Zbiór treningowy, walidacyjny i testowy

- **Zbiór treningowy** służy do uczenia parametrów modelu.
- **Zbiór walidacyjny** może służyć do doboru architektury, hiperparametrów i progu decyzji.
- **Zbiór testowy** powinien służyć do końcowej oceny modelu po zakończeniu jego dostrajania.
- **Zbiór zewnętrzny** pochodzi z niezależnego źródła, ośrodka, okresu lub populacji i pozwala ocenić przenoszalność wyników.

Podział musi zapobiegać temu, aby dane jednego pacjenta, tego samego badania lub blisko powiązanych fragmentów sygnału trafiały jednocześnie do zbioru treningowego i testowego, jeśli mogłoby to sztucznie zawyżyć wynik. W neurologii szczególnie niebezpieczne jest losowe dzielenie pojedynczych wycinków EEG lub obrazów pochodzących od tej samej osoby.

### 2.7. Rozpoznanie referencyjne

Rozpoznanie referencyjne (reference standard) jest najlepiej dostępnym, z góry zdefiniowanym punktem odniesienia, z którym porównuje się wynik modelu. Nie zawsze jest absolutną prawdą. Może opierać się na ocenie ekspertów, badaniu potwierdzającym, obserwacji w czasie, kryteriach klinicznych lub ich kombinacji. Niepewność rozpoznania referencyjnego powinna być opisana, a nie ukrywana pod określeniem „nieomylna prawda”.

### 2.8. Walidacja i testowanie

W publikacjach słowo „walidacja” bywa używane w różnych znaczeniach. W praktyce należy jasno określić, czy chodzi o wewnętrzne dostrajanie, test na odłożonej części danych, test zewnętrzny, walidację prospektywną czy ocenę wpływu na proces i wyniki leczenia. Aktualizacja CLAIM 2024 zaleca precyzyjne rozróżnianie wewnętrznego i zewnętrznego testowania zamiast używania niejednoznacznego terminu bez wyjaśnienia.

### 2.9. Model predykcyjny a model przyczynowy

Model predykcyjny szacuje prawdopodobieństwo lub wartość wyniku. Nie musi wyjaśniać, dlaczego zjawisko wystąpiło. Zależność statystyczna między cechą a chorobą nie dowodzi, że cecha jest przyczyną choroby. Wpływ na leczenie wymaga odrębnych dowodów, a nie jedynie wysokiej skuteczności przewidywania.

### 2.10. Próg decyzyjny

Model często zwraca wynik ciągły, na przykład prawdopodobieństwo od 0 do 1. Próg decyzyjny określa, od jakiej wartości wynik jest klasyfikowany jako dodatni. Obniżenie progu zwykle zwiększa czułość kosztem swoistości, a podwyższenie progu może ograniczać fałszywe alarmy kosztem przeoczeń. Próg powinien wynikać z przeznaczenia klinicznego, konsekwencji błędów i lokalnej populacji, a nie z arbitralnego wyboru.

---

## 3. Podstawy neuroanatomiczne i neurofizjologiczne analizy danych

### 3.1. Wielopoziomowa organizacja układu nerwowego

Dane neurologiczne odzwierciedlają działanie układu nerwowego na wielu poziomach:

1. molekularnym – ekspresja białek, metabolity i biomarkery;
2. komórkowym – aktywność neuronów i komórek glejowych;
3. sieciowym – synchronizacja i komunikacja między obszarami mózgu;
4. strukturalnym – anatomia mózgowia, rdzenia, nerwów i mięśni;
5. funkcjonalnym – ruch, czucie, mowa, pamięć, zachowanie i świadomość;
6. środowiskowym – aktywność, sen, stres, leki, obciążenie i warunki życia.

Model analizujący pojedynczą modalność może nie uwzględniać innych poziomów. Na przykład rozpoznawanie wzorca drżenia nie uwzględnia automatycznie wpływu leków, bólu, lęku, zmęczenia ani chorób współistniejących.

### 3.2. Neuroobrazowanie

Obrazy TK, MRI, angiografii, perfuzji, PET i SPECT przedstawiają różne właściwości anatomiczne, naczyniowe, metaboliczne lub czynnościowe. Model musi uwzględniać protokół akwizycji, rozdzielczość, orientację, grubość warstw, pole magnetyczne, kontrast, artefakty ruchowe i różnice między producentami.

### 3.3. Sygnały elektryczne i neurofizjologiczne

EEG i EMG są sygnałami czasowymi. Wymagają prawidłowego próbkowania, filtracji, synchronizacji, oznaczenia artefaktów i interpretacji kontekstu. W EEG ważne są między innymi montaż, impedancja elektrod, stan czuwania i snu, leki, ruch, aktywność mięśni oraz zdarzenia kliniczne. Model nie powinien utożsamiać każdego ostrego wychylenia z wyładowaniem padaczkowym.

### 3.4. Mowa i zachowanie

Mowa zależy od sieci językowych, funkcji wykonawczych, kontroli oddechu, fonacji, artykulacji, słuchu, nastroju i kompetencji językowej. Zmiana cech akustycznych może odzwierciedlać dyzartrię, afazję, dysfonię, zmęczenie, infekcję, aparat mowy, stres lub różnice nagrania. Algorytm nie może przypisywać etiologii wyłącznie na podstawie pojedynczej cechy głosu.

### 3.5. Ruch, chód i drżenie

Dane z czujników inercyjnych, kamer i platform pomiarowych zależą od położenia sensora, kalibracji, obuwia, powierzchni, prędkości, pomocy ortopedycznej i instrukcji. Ten sam wzorzec liczbowy może mieć różne znaczenie w zależności od wieku, wzrostu, bólu, osłabienia, neuropatii, choroby stawów i stanu lekowego.

### 3.6. Zasada zgodności sygnału z pytaniem

Przed użyciem modelu należy określić:
- jaka funkcja układu nerwowego jest oceniana;
- jaki sygnał lub obraz ją reprezentuje;
- jakie czynniki mogą zmieniać sygnał niezależnie od choroby;
- czy model został zbadany w populacji podobnej do pacjenta;
- czy wynik może zmienić decyzję kliniczną;
- jaka jest procedura postępowania w przypadku wyniku niejednoznacznego.

---

## 4. Rodzaje metod sztucznej inteligencji

### 4.1. Uczenie nadzorowane

Model uczy się na przykładach, którym przypisano etykiety. W neurologii etykietą może być rozpoznanie ustalone według określonych kryteriów, obecność krwawienia, wynik EEG oceniony przez ekspertów, lokalizacja zmiany lub wynik funkcjonalny po określonym czasie.

Główne ryzyka:
- niejednoznaczne etykiety;
- różnice między oceniającymi;
- niepełna dokumentacja;
- przewaga łatwych przypadków;
- nadreprezentacja określonego ośrodka;
- pomylenie korelacji z mechanizmem choroby.

### 4.2. Uczenie nienadzorowane

Algorytm poszukuje podobieństw lub struktur bez wcześniej przypisanych etykiet. Może służyć do eksploracji podtypów, wykrywania nietypowych sygnałów lub porządkowania danych. Uzyskane grupy nie są automatycznie nowymi jednostkami chorobowymi. Wymagają interpretacji klinicznej i niezależnego potwierdzenia.

### 4.3. Uczenie samonadzorowane

Model uczy się reprezentacji na dużej ilości danych bez ręcznego opisywania każdego przykładu, na przykład przez przewidywanie ukrytej części sygnału lub obrazu. Może ograniczać zapotrzebowanie na etykiety, ale nie eliminuje ryzyka stronniczości, błędów źródłowych ani konieczności testowania na danych klinicznych.

### 4.4. Uczenie przez wzmacnianie

System optymalizuje sekwencję działań na podstawie sygnału nagrody lub kosztu. W medycynie wymaga szczególnej ostrożności, ponieważ błędne działanie może mieć konsekwencje dla pacjenta. Symulacja lub optymalizacja procesu nie jest równoważna wykazaniu bezpieczeństwa w rzeczywistej opiece.

### 4.5. Sieci konwolucyjne, rekurencyjne i transformatory

- Sieci konwolucyjne są często stosowane do obrazów i lokalnych wzorców sygnału.
- Sieci rekurencyjne i ich odmiany mogą analizować sekwencje czasowe.
- Transformatory wykorzystują mechanizm uwagi do modelowania zależności między elementami sekwencji lub danych multimodalnych.
- Modele grafowe mogą opisywać relacje między regionami mózgu, węzłami sieci lub cechami.
- Modele generatywne mogą tworzyć tekst, obraz lub reprezentacje syntetyczne; wymagają kontroli wiarygodności i pochodzenia treści.

Nazwa architektury nie dowodzi przydatności klinicznej. Wybór modelu powinien wynikać z zadania, danych, kosztu błędu, możliwości wdrożenia i wyników niezależnej oceny.

### 4.6. Modele generatywne i duże modele językowe

Duże modele językowe mogą pomagać w streszczaniu dokumentacji, porządkowaniu informacji, przygotowaniu listy pytań, tłumaczeniu terminologii lub tworzeniu szkicu raportu. Mogą również generować treści nieprawdziwe, pozornie precyzyjne albo niezgodne ze źródłem. Nie należy powierzać im samodzielnego rozpoznawania, ustalania leczenia, interpretacji krytycznego EEG ani podejmowania decyzji o pilnym transporcie.

W pracy z dokumentacją należy:
- korzystać wyłącznie z narzędzi dopuszczonych przez organizację;
- nie wprowadzać danych identyfikujących pacjenta do publicznych usług bez właściwej podstawy i zabezpieczeń;
- weryfikować każdą informację z dokumentacją źródłową;
- zachować możliwość odtworzenia, kto zatwierdził treść;
- oznaczać tekst wygenerowany automatycznie, jeśli wymaga tego procedura;
- nie traktować płynności językowej jako dowodu poprawności medycznej.

---

## 5. Cykl życia projektu AI w neurologii

### 5.1. Etap pierwszy – pytanie kliniczne

Projekt powinien zaczynać się od precyzyjnego pytania, a nie od dostępności atrakcyjnego zbioru danych. Przykład: „Czy narzędzie ma wspomagać priorytetyzację TK głowy z podejrzeniem krwawienia w określonym trybie pracy, czy ma samodzielnie rozpoznawać krwawienie?”. Są to różne przeznaczenia i różne poziomy ryzyka.

Należy określić:
- populację docelową;
- miejsce i warunki użycia;
- użytkownika systemu;
- rodzaj danych wejściowych;
- wynik modelu;
- działanie, które może nastąpić po wyniku;
- niedopuszczalne zastosowania;
- mierzalny punkt końcowy;
- koszt fałszywie dodatniego i fałszywie ujemnego wyniku.

### 5.2. Etap drugi – pozyskanie danych

Dane mogą pochodzić z systemów RIS/PACS, HIS, EHR, laboratoriów, pracowni EEG i EMG, urządzeń monitorujących, rejestrów, badań naukowych lub kontrolowanych eksperymentów. Każde źródło wymaga oceny legalności pozyskania, jakości, kompletności, sposobu kodowania i zgodności z celem.

Należy odnotować:
- pochodzenie danych i okres ich zbierania;
- kryteria włączenia i wyłączenia;
- liczbę pacjentów i liczbę badań;
- liczbę zdarzeń dodatnich i ujemnych;
- wiek i inne istotne cechy populacji;
- urządzenie, protokół i wersję oprogramowania;
- sposób anonimizacji lub pseudonimizacji;
- braki danych i powody ich występowania.

### 5.3. Etap trzeci – przygotowanie i kontrola jakości

Przetwarzanie danych może obejmować normalizację, usuwanie artefaktów, standaryzację, rejestrację obrazów, segmentację, synchronizację i ekstrakcję cech. Każda transformacja może zmienić informację kliniczną. Należy zachować możliwość prześledzenia procesu i sprawdzić, czy nie usunięto sygnału ważnego diagnostycznie.

### 5.4. Etap czwarty – etykietowanie

Etykiety powinny być tworzone według jawnych kryteriów. W miarę możliwości stosuje się niezależną ocenę więcej niż jednego eksperta, procedurę rozstrzygania rozbieżności oraz dokumentację niepewności. W przypadku EEG należy uwzględnić opis zdarzenia, kontekst kliniczny i jakość zapisu. W przypadku MRI należy opisać definicję zmiany i sposób ustalenia maski referencyjnej.

### 5.5. Etap piąty – podział danych

Podział powinien odpowiadać pytaniu badawczemu. W wielu zastosowaniach neurologicznych należy dzielić dane na poziomie pacjenta, a nie pojedynczego obrazu czy fragmentu sygnału. Wskazane jest również testowanie na danych z innego ośrodka, producenta, okresu lub systemu akwizycji.



#### 5.5.1. 🗂️ Niezależność zbioru oceny: kopie, grupy pochodzenia i informacja dostępna dopiero później

**Cel dydaktyczny:** uczestnik potrafi odróżnić zbiór użyty do opracowania reguły od zbioru służącego do jej wyboru i od niezależnego zestawu oceny. Rozpoznaje, kiedy pozornie różne rekordy mają wspólne pochodzenie, a ich rozdzielenie między zestawy nie zapewnia niezależności. Potrafi wskazać sytuację, w której informacja potrzebna do oceny nie była dostępna w deklarowanym momencie, oraz wyjaśnić, dlaczego na podstawie takiego opisu nie wolno oceniać zdolności uogólniania.

**Organizacja i bezpieczeństwo:** 110–120 minut. Potrzebne są wyłącznie papierowe karty fikcyjnego archiwum pocztówek, ołówek i ewentualnie kalkulator. Wartości dotyczą kategorii kolekcjonerskich, nie stanu zdrowia. Nie tworzymy, nie trenujemy i nie uruchamiamy modelu komputerowego, nie korzystamy z rzeczywistych dokumentów lub danych osobowych, nie wykonujemy analizy obrazów neurologicznych, nie obliczamy progów klinicznych i nie ustalamy decyzji zdrowotnych. Pracownia uczy krytycznego odczytu opisu badania i kompletności raportowania.

##### 5.5.1.A. Teoria — o jaką niezależność pytamy?

W lekturze publikacji dotyczących sztucznej inteligencji łatwo pomylić liczbę rekordów z liczbą niezależnych jednostek obserwacji. Przykładowo jeden obiekt źródłowy może zostać przedstawiony w kilku plikach, kopiach, wersjach lub fragmentach. Jeżeli autor analizy oznacza wszystkie te zapisy jako osobne rekordy, nie zmienia to ich pochodzenia. Z tego względu autorzy metod badawczych zwracają uwagę na poziom grupowania oraz sposób podziału danych, a nie tylko proporcje rozdzielenia rekordów.

Wytyczne CLAIM 2024 dotyczą raportowania zastosowań AI w obrazowaniu medycznym. W szczególności punkty 19–20 wskazują potrzebę wyjaśnienia sposobu przypisywania danych do rozłącznych zbiorów oraz poziomu tej rozłączności. TRIPOD+AI (2024) odnosi się do kompletnego raportowania badań nad modelami predykcji. Oba dokumenty wspomagają autorów i czytelników publikacji, ale spełnienie wymagań raportowych nie jest dowodem bezpieczeństwa lub skuteczności narzędzia. W pracowni nie stosujemy ich jako algorytmu wdrażania technologii. Wykorzystujemy wyłącznie ogólną zasadę, że ocena powinna być zrozumiała w świetle pochodzenia danych, sposobu podziału oraz przeznaczenia narzędzia.

Pojęcia zbioru treningowego, walidacyjnego i testowego bywają stosowane różnie w zależności od publikacji. Najważniejsza jest funkcja zbioru, nie jego nazwa. Zbiór używany do dopracowywania reguły lub jej ustawień pełni rolę rozwojową. Zbiór używany do wyboru jednej z kilku propozycji uczestniczy pośrednio w kształtowaniu ostatecznego rozwiązania. Zbiór przeznaczony do sprawdzenia z góry ustalonego rozwiązania pełni rolę oceny. Jeżeli po poznaniu jego wyników wybiera się nowe rozwiązanie i ponownie raportuje wynik na tych samych danych, ich funkcja faktyczna ulega zmianie. Samo zachowanie nazwy „test” w tabeli nie przywraca niezależności.

Przeciek informacyjny (*data leakage*) jest tu rozumiany jako nieuprawnione uwzględnienie informacji w określonym etapie opracowywania lub oceniania reguły z punktu widzenia deklarowanego pytania. Może chodzić o wspólne pochodzenie rekordów, wykorzystanie odpowiedzi, które miały być niewidoczne podczas wyboru reguły, lub użycie informacji dostępnej dopiero po momencie, którego dotyczy deklarowana ocena. To nie jest pojęcie tożsame z incydentem naruszenia poufności. Dane mogą pozostać wewnątrz jednego projektu, a mimo to naruszyć metodologiczną niezależność zbiorów. Z kolei nieuprawnione ujawnienie prywatnej informacji może wystąpić nawet w projekcie, który prawidłowo rozdziela dane do celów metodologicznych. Nie utożsamiamy jakości badania z bezpieczeństwem informacji.

| Pytanie do raportu | Potrzebna informacja | Błędne uproszczenie |
|---|---|---|
| Jaka jednostka jest oceniana? | obiekt, grupa, dokument lub rekord zgodnie z opisem | każdy plik to niezależny przypadek |
| Jak rozdzielono zbiory? | role zestawów, reguła i pochodzenie | różne nazwy gwarantują rozłączność |
| Kiedy wybrano regułę? | etap poznania odpowiedzi i wyboru propozycji | nazwa testu zapewnia niezależność |
| Kiedy powstała informacja? | moment zdarzenia i jego dostępności | późniejszy zapis był zawsze znany wcześniej |
| Co pozwala ustalić wynik? | zakres, ograniczenia i warunki oceny | dowód skuteczności całego systemu |

##### 5.5.1.B. Warsztat 1 — osiem kart i cztery obiekty źródłowe

Fikcyjne archiwum ma osiem kart o czterech pocztówkach. Każda pocztówka ma dwa zapisy: oryginał katalogowy i kopię z późniejszą etykietą. Autor fikcyjnej oceny przydzielił karty do dwóch przegród. Przegroda R zawiera cztery karty służące do opracowania papierowej reguły przyporządkowania, E zawiera cztery karty, na których reguła ma być sprawdzona. Zadanie nie obejmuje tworzenia rzeczywistego algorytmu; wyłącznie porównujemy ich pochodzenie.

| Karta | Pocztówka źródłowa | Wersja | Przegroda |
|---|---|---|---|
| A1 | A | oryginał | R |
| A2 | A | kopia | E |
| B1 | B | oryginał | R |
| B2 | B | kopia | R |
| C1 | C | oryginał | E |
| C2 | C | kopia | E |
| D1 | D | oryginał | E |
| D2 | D | kopia | R |

**Krok 1 — liczba kart.** W R są A1, B1, B2, D2; w E A2, C1, C2, D1. Zbiory mają po cztery karty. Nie mają wspólnych identyfikatorów kart. Gdyby raport podawał wyłącznie liczebności i unikatowość nazw plików, można by sądzić, że problem niezależności rozwiązano.

**Krok 2 — liczba obiektów źródłowych.** W R występują pocztówki A, B i D. W E występują A, C i D. Wspólna jest zatem para obiektów A i D. To, że przyjęto inne oznaczenia kart A1 i A2, nie zmienia ich wspólnego pochodzenia.

**Krok 3 — zakres pytania.** Jeśli pytanie dotyczy odtworzenia klasyfikacji karty pochodzącej od pocztówki już widzianej w zestawie R, taki rodzaj oceny mógłby odpowiadać określonemu, wąskiemu celowi. Nie wolno jednak przedstawiać go jako sprawdzenia na całkiem nowych pocztówkach. Jeżeli celem jest ocena reguły na nieznanych obiektach, przedstawiony podział jest niewystarczający. Znaczenie wynika z deklarowanego pytania i pochodzenia jednostek. Nie wybieramy jednego podziału jako uniwersalnie właściwego dla wszystkich analiz.

**Krok 4 — alternatywny papierowy układ.** Przenieśmy w zagadce całe grupy: A i B do R, C i D do E. Teraz nadal w każdej przegrodzie są cztery karty, ale nie mają wspólnych obiektów źródłowych. Ta konkretna operacja pokazuje różnicę między rozdzielaniem kart a rozdzielaniem grup. Nie gwarantuje sama w sobie, że zestaw E będzie reprezentatywny dla wszystkich możliwych pocztówek ani że wynik pozostanie taki sam w innej kolekcji. Potwierdza jedynie brak wskazanego rodzaju nakładania się w tym zdefiniowanym zbiorze.

~~~mermaid
flowchart TD
    A["Karty A1 i A2"] --> G["Obiekt A"]
    B["Karty B1 i B2"] --> H["Obiekt B"]
    C["Karty C1 i C2"] --> I["Obiekt C"]
    D["Karty D1 i D2"] --> J["Obiekt D"]
    G --> R["Przegroda R"]
    H --> R
    I --> E["Przegroda E"]
    J --> E
~~~

*Rysunek 6. Autorski schemat umownego podziału pocztówek według pochodzenia.* Alternatywa tekstowa: po dwie karty A1/A2, B1/B2, C1/C2 i D1/D2 należą do obiektów A, B, C i D. Całe grupy A oraz B umieszczono w R, całe grupy C oraz D w E. W modelu nie ma obiektu obecnego w obu przegrodach. Nie oznacza to automatycznie reprezentatywności, skuteczności lub bezpieczeństwa jakiegokolwiek systemu.

**Notatka:** „Osiem kart reprezentuje cztery obiekty. W pierwotnym układzie dwie z czterech pocztówek pojawiają się w obu przegrodach, mimo braku wspólnych nazw kart. W układzie alternatywnym cztery karty R i cztery karty E pochodzą z odrębnych grup”. W raporcie należy zachować obie liczebności i wyjaśnienie poziomu rozłączności.

##### 5.5.1.C. Warsztat 2 — kopia potrafi mieć inny identyfikator

Kolejne archiwum zawiera pocztówki pochodzące z dwóch wydawnictw. W tabeli A-101 i A-307 mają zupełnie inne identyfikatory, ale opis pochodzenia mówi, że pierwsza została zeskanowana z tego samego wzoru, z którego drugą utworzono przez zmianę etykiety. Trzeci dokument ma identyfikator B-200 i nie zawiera informacji o wzorze. Czwarty B-201 pochodzi z odrębnego, zidentyfikowanego wzoru.

| Id wpisu | Pochodzenie opisane w karcie | Status |
|---|---|---|
| A-101 | wzór P | oryginalny zapis |
| A-307 | wzór P | inna etykieta |
| B-200 | brak opisu wzoru | pochodzenie nieustalone |
| B-201 | wzór Q | odrębny wzór |

Rozwiązanie: możemy od razu zgrupować A-101 i A-307 jako pochodzące z tego samego wzoru P. B-201 ma wskazane pochodzenie Q, różne od P. B-200 nie daje podstaw do potwierdzenia tożsamości ani odmienności względem pozostałych wzorów. Nie wolno przyjąć, że odmienny identyfikator zastępuje brak informacji o pochodzeniu. Nie usuwamy także B-200 jako duplikatu bez dowodu. Zachowujemy osobno stan „pochodzenie nieustalone”.

Prowadzący prosi o uzupełnienie karty w dwa pola: „identyfikator rekordu” i „identyfikator grupy źródłowej”. Każdy student ma oznaczyć drugi identyfikator jako „nieznany” dla B-200. Następnie należy odpowiedzieć, czy można na podstawie pełnej tabeli potwierdzić, iż wszystkie wpisy z prefiksem B stanowią odrębne grupy. Odpowiedź brzmi: nie. Prefiks może być przydzielony w innym systemie administracyjnym, a opis wzoru dla B-200 nie został podany.

**Wariant z dwoma źródłami:** A-307 dodatkowo zawiera kartę metryczną C-9, dołączoną przez innego redaktora. Nie wiemy, czy karta C-9 pochodzi z tej samej pocztówki, czy opisuje niezależne zdarzenie dotyczące tekstu etykiety. Nie można automatycznie uznać dwóch dokumentów w jednej teczce ani za dwie niezależne jednostki, ani za identyczny materiał. Właściwe pytanie dotyczy zakresu i pochodzenia każdego elementu dokumentacji.

Ten warsztat ćwiczy język odczytu artykułu: raport powinien pozwolić ustalić, czy jednostka pochodzenia ma znaczenie dla deklarowanej oceny. Samo stwierdzenie „rekordy podzielono losowo” nie odpowiada na pytanie o to, czy grupy wspólnego pochodzenia były rozłączne.

##### 5.5.1.D. Warsztat 3 — kiedy odpowiedź stała się dostępna?

W fikcyjnej pracowni celem jest ocena, czy papierowa reguła przyporządkowywania pocztówek działa na podstawie informacji dostępnych przed decyzją redaktora. Nie klasyfikujemy rzeczywistych dokumentów. Autorzy zagadki przedstawiają tabelę z czterema elementami informacji:

| Pole karty | Zdarzenie opisane | Chwila dostępności w fikcyjnym modelu |
|---|---|---|
| Kod wystawy | przypisany przy przyjęciu pocztówki | przed oceną |
| Tytuł pocztówki | odczytany przez redaktora | przed oceną |
| Kategoria końcowa | zatwierdzona po ocenie | po ocenie |
| Adnotacja o poprawności | uzupełniona na podstawie kategorii końcowej | po ocenie |

Załóżmy, że autor przedstawia regułę, która w praktyce odtwarza zatwierdzoną kategorię z ostatniej kolumny. Po zakończeniu redakcji może to poprawnie odczytywać istniejący dokument. Jednak gdy ten sam rezultat jest przedstawiany jako dowód działania reguły przed zatwierdzeniem kategorii, mamy problem zgodności z momentem deklarowanej oceny. Adnotacji nie było jeszcze wtedy. Niemożliwe jest użycie jej jako informacji dostępnej przed zdarzeniem w tak zdefiniowanej zagadce.

**Krok 1:** jawnie określ moment pytania: przed decyzją redaktora. **Krok 2:** zaznacz dostępne elementy: kod i tytuł. **Krok 3:** odrębnie oznacz kategorię końcową i adnotację jako informacje późniejsze, które mogą służyć do późniejszego porównania, ale nie odpowiadają na pytanie o to, co było znane wcześniej. **Krok 4:** zapisz ograniczenie wyniku: „Raport wskazuje na wykorzystanie informacji dostępnej po deklarowanym momencie. Nie potwierdzono zatem działania reguły na informacjach wcześniejszych”.

Gdyby celem była wyłącznie kontrola kompletności archiwum po zakończeniu procesu, dostępność późniejszej adnotacji nie stanowiłaby tego samego problemu. Dlatego nie należy mówić, że określone pole jest niedozwolone w każdym możliwym zadaniu. Problem wynika z rozbieżności między deklarowanym celem i momentem dostępności. To ważne szczególnie podczas lektury artykułów dotyczących technologii: czas zebrania informacji i czas jej faktycznej dostępności dla deklarowanego zastosowania to odrębne kwestie.

**Drugi przykład:** karta źródłowa została sporządzona przed decyzją, ale udostępniono ją redaktorowi dopiero po decyzji. Data sporządzenia nie dowodzi, że informacja była znana w wymaganym momencie. W ćwiczeniu nie próbujemy odtwarzać faktycznej dostępności na podstawie samej daty pliku. Zachowujemy oba znaczniki czasu, a gdy jednego brakuje, oznaczamy status jako nieustalony.

##### 5.5.1.E. Warsztat 4 — ocena reguły a wybór jej na podstawie wyniku

Fikcyjna pracownia porównuje reguły K1, K2 i K3 przyporządkowania pocztówek do kategorii. Na papierze zapisano wyniki na zestawie W:

| Reguła | Liczba zgodnych przyporządkowań na W |
|---|---:|
| K1 | 6 z 10 |
| K2 | 8 z 10 |
| K3 | 7 z 10 |

Autor wybrał K2 na podstawie najwyższej liczby zgodnych przyporządkowań w W. Następnie napisał, że K2 uzyskała 8/10 w niezależnej ocenie, za którą uznał ponownie W. W tym modelu W zostało już użyte jako źródło informacji służących wyborowi reguły. Wynik osiem z dziesięciu jest prawidłowym opisem wyniku na W, ale nie stanowi niezależnego sprawdzenia propozycji po jej wyborze. Problem nie polega na tym, że liczba została źle podzielona. Polega na zmianie roli zbioru.

W kolejnym fikcyjnym dokumencie zapisano wynik K2 na zestawie Z: 5 zgodnych przyporządkowań z 10. Autor twierdzi, że Z nie był wykorzystany do wyboru reguły i że obiekty źródłowe są odrębne od W. Jeśli przyjmiemy te reguły jako jawne założenia zagadki, wynik na Z opisuje odrębne sprawdzenie K2. Nie dowodzi jednak niczego o innych zbiorach, a różnica pomiędzy ośmioma i pięcioma zgodnymi kategoriami nie rozstrzyga swojej przyczyny. Mogły zmienić się cechy zbioru, skład kart, reprezentatywność, sposób zapisu lub inne niewskazane warunki. Zadanie nie zawiera danych, które pozwalałyby przypisać tę różnicę określonemu mechanizmowi.

**Ćwiczenie redakcyjne:** zastąp zdanie „K2 jest niezawodna, bo uzyskała 8/10 w teście” sformułowaniem „K2 uzyskała 8 zgodnych przyporządkowań z 10 w zestawie W użytym do wyboru reguły. W odrębnym zestawie Z odnotowano 5/10 zgodnych przyporządkowań. Zakres wniosku dotyczy tych papierowych danych i deklarowanych reguł oceny”. Nie tworzymy warunku dopuszczenia modelu na podstawie liczby punktów. Wartości dotyczą tylko pocztówek, nie decyzji klinicznych.

##### 5.5.1.F. ✅ Praca samodzielna przed kluczem

1. Karty J1, J2 mają grupę J; K1, K2 grupę K; L1, L2 grupę L. R zawiera J1, K1 i L1, E zawiera J2, K2 i L2. Wskaż liczebności rekordów, wspólne grupy i ograniczenie takiego opisu.
2. Nowe karty A-1 i B-2 mają odmienny kod, ale wspólny wzór źródłowy V. C-3 ma nieustalone pochodzenie. Ułóż notatkę, która odróżnia identyfikatory od grupy źródłowej i nie przypisuje C-3 pochodzenia bez dowodu.
3. Reguła ma być oceniona na podstawie informacji przed decyzją. Pole X powstało dzień przed, ale zostało udostępnione dzień po decyzji. Pole Y było dostępne przed. Pole Z ma nieznaną chwilę udostępnienia. Wskaż status każdego pola w papierowym zadaniu.
4. Reguły M1 i M2 uzyskały na W odpowiednio 7/10 i 9/10. Wybrano M2. Czy 9/10 na W jest oceną niezależną po wyborze? Uzasadnij.
5. Przygotowano dwa zestawy z odrębnymi grupami. W jednym jest po dwa zapisy każdego obiektu, w drugim od jednego do pięciu. Czy rozłączność grup sama świadczy o reprezentatywności? Podaj dwa pytania dotyczące składu i jednostki.
6. Zredaguj krótką notatkę recenzenta fikcyjnego badania pocztówek. Autor podał tylko „podział 50/50”, nie określił jednostki grupowania i nie opisał, czy wynik oceny wykorzystano do wyboru reguły. Wskaż, czego brakuje, bez wymyślania wyniku lub zarzutu świadomego oszustwa.

**Klucz:** 1. R i E po trzy rekordy, lecz wszystkie grupy J, K i L występują w obu. Nie potwierdza to oceny na nowych grupach. 2. A-1 i B-2 to różne rekordy jednego wzoru V; C-3 ma nieustalone pochodzenie, nie można potwierdzić jego rozłączności lub wspólnego źródła. 3. X nie było dostępne w deklarowanym momencie, Y dostępne, Z nieustalone. Nie zastępujemy daty dostępności datą powstania. 4. 9/10 jest wynikiem zbioru użytego do wyboru M2, nie niezależnym sprawdzeniem po wyborze. 5. Rozłączność grup nie potwierdza reprezentatywności, a liczba kart nie odpowiada automatycznie liczbie obiektów. Pytania: „Jakie typy obiektów zawiera każdy zbiór?” i „Czy raportowane liczby dotyczą rekordów, grup czy obiektów?”. 6. „Podano proporcję 50/50. Nie wiadomo, czy podział dotyczył odrębnych obiektów źródłowych, ani czy wynik zestawu wpływał na wybór reguły. Wymaga to doprecyzowania przed interpretacją niezależności oceny”. Nie dowodzimy intencji autora.

| Rubryka, maksymalnie 12 pkt | 2 pkt | 1 pkt | 0 pkt |
|---|---|---|---|
| Grupowanie | poprawne liczebności i wszystkie wspólne grupy | częściowo | rekord = obiekt |
| Pochodzenie | grupy i status nieustalony oddzielone | częściowo | wymyślona tożsamość |
| Dostępność | poprawne trzy statusy | część poprawna | pomylenie dat |
| Wybór | poprawna rola W i uzasadnienie | częściowo | zestaw wyboru = niezależny test |
| Reprezentatywność | rozróżnienie i dwa pytania | jedno pytanie | rozłączność = reprezentatywność |
| Notatka | konkretne luki bez przypisania zamiaru | niepełna | bezpodstawne oskarżenie |

##### 5.5.1.G. 🎮 Specyfikacja H5P — treść do wdrożenia, nie działający pakiet

Nie potwierdzono manifestu ani zgodnych bibliotek H5P w katalogu kursu. Poniżej pełna specyfikacja, nie plik .h5p. Docelowy typ: Question Set z sześcioma Multi Choice, tytuł „Niezależność danych: pocztówki i ich kopie”, język PL, pojedynczy prawidłowy wybór, jeden punkt za pytanie, brak limitu czasu i kar, feedback przy każdej odpowiedzi i możliwość ponowienia. Pytania nie wymagają obrazów, dźwięku ani przeciągania.

| Pytanie | Trzy opcje (poprawna pogrubiona) | Feedback |
|---|---|---|
| Dwie kopie mają inne kody i jeden wzór. | dwa niezależne obiekty; **dwa rekordy jednej grupy**; brak dokumentów | Kod rekordu i pochodzenie to inne pola. |
| Zbiory nie mają wspólnych nazw plików. | zawsze niezależne; zawsze zależne; **sprawdź grupy źródłowe** | Rozłączność nazw nie dowodzi rozłączności grup. |
| Pole powstało przed, udostępniono je po decyzji. | było dostępne wcześniej; **nie było dostępne w deklarowanym momencie**; data bez znaczenia | Rozdziel moment powstania i dostępu. |
| W posłużył do wyboru reguły. | niezależny test po wyborze; **zbiór użyty do wyboru**; nie ma żadnego wyniku | Rola wynika z faktycznego wykorzystania. |
| Grupy są rozłączne. | zawsze reprezentatywne; **reprezentatywność to odrębne pytanie**; nie można opisać składu | Rozłączność nie ustanawia składu. |
| Autor podał tylko 50/50. | znamy poziom grupowania; oszustwo; **brak opisu poziomu podziału** | Nie dopisujemy faktów ani zamiaru. |

Po wyborze wyświetlany jest odpowiedni komentarz; odpowiedź błędna daje możliwość ponownego odczytania zadania, poprawna — potwierdzenie punktu. Wynik dotyczy rozumienia pojęć metodologicznych w zagadce, nie umiejętności klinicznej ani gotowości do wdrożenia programu. Przyszłe sprawdzenie obejmuje nawigację klawiaturą i czytnikiem, poprawność sześciu odpowiedzi oraz ponowienie. Nie przeprowadzono importu lub testu.

##### 5.5.1.H. 🌍 Źródła i multimedia

- [TRIPOD+AI statement](https://www.bmj.com/content/385/bmj-2023-078378), *BMJ*, 2024, EN, międzynarodowe wytyczne raportowania modeli predykcji. Służą ocenie kompletności opisu, nie ustanawiają uprawnień do stosowania modelu.
- [CLAIM: 2024 Update](https://pmc.ncbi.nlm.nih.gov/articles/PMC11304031/), *Radiology: Artificial Intelligence*, 2024, EN; [RSNA CLAIM — Item 20](https://rsna.github.io/claim/item-20.html), EN. Poziom rozłączności zbiorów i jawność podziału.
- Stanford University, [Splitting into train, dev and test sets](https://cs230.stanford.edu/blog/split/), USA, EN. Ogólna teoria funkcji odrębnych zestawów; zajęcia nie wymagają korzystania z zamieszczonych przykładów komputerowych.

| Publiczny materiał | Autor, region, język, data | Zadanie |
|---|---|---|
| [Lecture 8 — Data Splits, Models & Cross-Validation](https://www.youtube.com/watch?v=rjbkWSTjHzM) | Stanford Online, USA, EN, kurs 2018 | Rozpoznaj cel zestawu użytego do wyboru i do odrębnej oceny. |
| [16. Splitting data in train/val/test splits](https://www.youtube.com/watch?v=_kp19PIVuXc) | YouTube, EN, ok. 2022, autor instytucjonalny niepotwierdzony | Porównaj publiczny opis ostrzeżenia o przecieku danych z dokumentem RSNA; nagranie pomocnicze. |
| [CLAIM 2024: Standardizing AI Reporting in Medical Imaging](https://www.youtube.com/watch?v=C2h2HNsMfIE) | YouTube, EN, ok. 2026, autor instytucjonalny niepotwierdzony | Odczytaj opis tematyki raportowania; pierwszeństwo ma publikacja CLAIM. |

Adresy i publiczne opisy sprawdzono 26.12.2026. Pełnych nagrań nie odtwarzano; nie potwierdzono licencji na reprodukcję, tłumaczenie lub osadzanie. Podano jedynie linki. Nie potwierdzono w tej rundzie trafnych materiałów polskich, czeskich, słowackich, rosyjskojęzycznych, chińskich ani japońskich, które odpowiadałyby dokładnie zakresowi ćwiczenia. Nie dodano przypadkowych adresów. Diagram jest autorski, bez cudzej grafiki. Wymagana niezależna recenzja przed użyciem materiału dydaktycznego.

**Podsumowanie:** niezależność oceny zależy od pochodzenia danych i faktycznej funkcji ich użycia. Unikatowe nazwy nie wystarczają do potwierdzenia rozłączności grup, a późniejsza informacja nie może być automatycznie przypisana do wcześniejszego momentu. Rzetelny raport opisuje te warunki, zamiast sprowadzać wynik do jednej liczby lub deklaracji skuteczności.

### 5.6. Etap szósty – trening i dostrajanie

Trening wymaga kontroli nadmiernego dopasowania, wyboru hiperparametrów, równowagi klas i stabilności wyników. Zwiększanie złożoności modelu nie gwarantuje poprawy uogólniania. Należy porównać model z prostym punktem odniesienia, na przykład oceną kliniczną, modelem regresyjnym lub dotychczasowym procesem pracy.

### 5.7. Etap siódmy – testowanie

Końcowy test powinien być wykonany na danych, które nie uczestniczyły w wyborze modelu ani progu. Raport powinien zawierać miary skuteczności, przedziały ufności, charakterystykę populacji, liczbę błędów i analizę podgrup. Sam wynik procentowej dokładności jest niewystarczający.

### 5.8. Etap ósmy – ocena kliniczna i wdrożenie

Wdrożenie powinno obejmować ocenę przepływu pracy, czasu odpowiedzi, sposobu prezentacji wyniku, obciążenia fałszywymi alarmami, kompetencji użytkowników i procedury awaryjnej. W miarę możliwości należy przeprowadzić ocenę prospektywną w warunkach rzeczywistego użycia oraz porównać wyniki przed i po wdrożeniu.

### 5.9. Etap dziewiąty – monitorowanie po wdrożeniu

Po uruchomieniu trzeba monitorować:
- skuteczność w rzeczywistej populacji;
- częstość fałszywych alarmów i przeoczeń;
- brakujące i nieprawidłowe dane wejściowe;
- różnice między grupami pacjentów;
- zmiany protokołów, urządzeń i oprogramowania;
- dryf danych i pogorszenie kalibracji;
- incydenty, skargi i opóźnienia;
- wpływ na czas i jakość decyzji klinicznych.

---

## 6. Wspomaganie analizy obrazów neurologicznych

### 6.1. Tomografia komputerowa w ostrych stanach neurologicznych

Algorytmy mogą wspierać wykrywanie krwawienia śródczaszkowego, podejrzanej okluzji dużego naczynia, zmian niedokrwiennych, przesunięcia struktur pośrodkowych lub innych nieprawidłowości. Mogą również pomagać w priorytetyzacji badań na liście roboczej.

Nie wolno jednak zakładać, że:
- brak alarmu oznacza prawidłowy wynik;
- dodatni alarm jest rozpoznaniem;
- model oceni wszystkie typy krwawień i wszystkie lokalizacje;
- wynik zastępuje opis radiologa;
- system jest odporny na ruch, metaliczne artefakty, nietypową anatomię i zmianę protokołu.

W udarze czas jest krytyczny. Oprogramowanie wspomagające nie może opóźniać oceny klinicznej, obrazowania, konsultacji ani kwalifikacji do leczenia reperfuzyjnego. Wynik należy zestawić z objawami, czasem ich początku, badaniem naczyniowym, perfuzją i lokalnym protokołem udarowym.

### 6.2. MRI i segmentacja zmian

Modele mogą wspierać segmentację zmian demielinizacyjnych, pomiar objętości struktur, wykrywanie zmian ogniskowych, analizę zaniku, porównanie badań seryjnych i kontrolę jakości obrazu. W stwardnieniu rozsianym automatyczna segmentacja może ograniczyć czas ręcznego opracowania, ale wynik zależy od sekwencji, pola magnetycznego, rozdzielczości, ruchu i definicji zmiany.

Ważne jest odróżnienie:
- liczby zmian;
- objętości zmian;
- lokalizacji;
- aktywności zapalnej;
- zmiany w czasie;
- błędu segmentacji.

Zmiana objętości wyznaczona przez algorytm nie musi oznaczać rzeczywistej progresji choroby. Przed porównaniem badań należy sprawdzić zgodność protokołu i wersji oprogramowania.

### 6.3. Neuroonkologia

AI może wspierać segmentację guza, pomiar objętości, ocenę obszarów martwicy, obrzęku i wzmocnienia kontrastowego, a także analizę radiomiczną. Modele mogą być używane w badaniach nad rokowaniem lub odpowiedzią na leczenie. Nie należy jednak utożsamiać wzorca radiomicznego z rozpoznaniem histopatologicznym ani traktować predykcji jako podstawy samodzielnej zmiany terapii.

### 6.4. Neurodegeneracja i obrazowanie molekularne

Analiza ilościowa MRI, PET i innych badań może wspierać ocenę wzorców zaniku, metabolizmu lub rozmieszczenia znaczników. Wyniki wymagają odniesienia do wieku, płci, wielkości głowy, protokołu, norm populacyjnych i chorób współistniejących. Wartości referencyjne nie powinny być przenoszone między urządzeniami bez oceny porównywalności.

### 6.5. Radiomika

Radiomika polega na wydobywaniu licznych cech ilościowych z obrazów, na przykład tekstury, kształtu i intensywności. Wysoka liczba cech zwiększa ryzyko nadmiernego dopasowania i przypadkowych zależności. Konieczne są kontrola jakości segmentacji, ograniczenie liczby cech, niezależne testowanie i ocena stabilności cech wobec zmian sprzętu oraz protokołu.

### 6.6. Ocena wyniku obrazowego

Przed wykorzystaniem wyniku należy sprawdzić:
1. czy badanie należy do zakresu przeznaczenia modelu;
2. czy protokół jest obsługiwany;
3. czy jakość obrazu jest wystarczająca;
4. czy model wskazał konkretną lokalizację i poziom pewności;
5. czy wynik odpowiada obrazowi źródłowemu;
6. czy występują artefakty lub nietypowa anatomia;
7. czy opis radiologa i obraz kliniczny są zgodne;
8. czy rozbieżność została przekazana do właściwej osoby.

---

## 7. Analiza EEG i innych sygnałów neurofizjologicznych

### 7.1. Wspomaganie analizy EEG

Modele mogą wspierać wykrywanie napadów, wyładowań padaczkopodobnych, okresowych wzorców, zaburzeń tła, zmian związanych ze snem lub sygnałów wymagających pilnego przeglądu. Ich rolą może być priorytetyzacja fragmentów zapisu, a nie automatyczne ustalenie rozpoznania.

### 7.2. Artefakty i pułapki

Model może błędnie rozpoznać:
- artefakt mięśniowy;
- ruch elektrod;
- zakłócenie sieciowe;
- mruganie i ruchy gałek ocznych;
- rytmiczną aktywność niepadaczkową;
- wzorzec fizjologiczny;
- fragment o nieprawidłowej impedancji;
- zmianę wynikającą z montażu lub filtracji.

Ograniczona liczba elektrod, brak wideo, brak informacji klinicznej i niewłaściwa synchronizacja mogą obniżyć wiarygodność. Wynik automatyczny powinien być oceniany w pełnym zapisie, z uwzględnieniem stanu pacjenta i kryteriów neurofizjologicznych.

### 7.3. Ilościowa analiza EEG

Analiza ilościowa może obejmować moc pasm częstotliwości, asymetrię, koherencję, synchronizację, entropię, dynamikę i cechy czasowo-częstotliwościowe. Wartości te zależą od montażu, referencji, filtrów, stanu czuwania, leków, wieku i artefaktów. Nie należy traktować pojedynczej mapy kolorów jako samodzielnego rozpoznania.

### 7.4. EMG i elektroneurografia

Algorytmy mogą wspierać segmentację jednostek ruchowych, analizę rekrutacji, rozpoznawanie wzorców sygnału i kontrolę jakości. Nie zastępują doboru mięśni, techniki badania, interpretacji anatomicznej ani oceny klinicznej. Błędne oznaczenie aktywności może prowadzić do mylnego wniosku o radikulopatii, neuropatii lub chorobie neuronu ruchowego.

### 7.5. Potencjały wywołane

Automatyczne wykrywanie i uśrednianie odpowiedzi może poprawić powtarzalność analizy, ale wymaga kontroli jakości bodźca, liczby powtórzeń, artefaktów, temperatury kończyny, ustawień aparatu i kryteriów interpretacji.

### 7.6. Wniosek praktyczny

System AI może wskazać fragment wymagający szybszego odczytu. Nie powinien jednak samodzielnie zamykać diagnostyki, zwłaszcza gdy obraz kliniczny sugeruje stan padaczkowy, encefalopatię, uszkodzenie pnia mózgu lub inną chorobę wymagającą pilnej interwencji.

---

## 8. Analiza mowy, języka i głosu

### 8.1. Parametry akustyczne

Analiza może obejmować częstotliwość podstawową, zmienność częstotliwości i amplitudy, natężenie, czas fonacji, tempo, pauzy, artykulację, prozodię i cechy widma. Wybór parametrów musi wynikać z konkretnego pytania klinicznego.

### 8.2. Zastosowania w chorobie Parkinsona

W chorobie Parkinsona mogą występować hipofonia, monotonia, zaburzenia artykulacji, zmienność tempa i inne cechy mowy. Modele uczone na nagraniach mogą wykrywać wzorce zgodne z określonym profilem, a także monitorować zmianę w czasie. Wynik nie jest jednak swoisty dla choroby Parkinsona. Wpływ mają wiek, język, dialekt, akcent, aparat słuchowy, infekcje, stan krtani, zmęczenie, leki i jakość mikrofonu.

### 8.3. Afazja i zaburzenia językowe

Narzędzia przetwarzania języka naturalnego mogą analizować płynność, długość wypowiedzi, dobór słów, błędy semantyczne, powtarzanie i rozumienie poleceń. Wymagają jednak dostosowania do języka i kultury. Model trenowany na języku angielskim nie może być automatycznie uznany za wiarygodny w polszczyźnie, a wynik automatycznej transkrypcji może zniekształcać mowę pacjenta z dyzartrią lub afazją.

### 8.4. Ograniczenia nagrań

Przed porównaniem nagrań należy standaryzować:
- mikrofon i odległość;
- poziom głośności;
- pomieszczenie i hałas;
- zadanie językowe;
- czas nagrania;
- język i wariant językowy;
- porę dnia i stan zmęczenia;
- informację o lekach i stanie klinicznym.

### 8.5. Bezpieczeństwo i prywatność głosu

Głos może stanowić daną biometryczną, a treść nagrania może ujawniać dane o zdrowiu. Należy określić cel nagrania, podstawę prawną, czas przechowywania, dostęp i możliwość usunięcia zgodnie z obowiązującymi zasadami. Nagrania nie powinny być przesyłane do niezatwierdzonych usług zewnętrznych.

---

## 9. Analiza chodu, drżenia i ruchów

### 9.1. Analiza wideo

Systemy wizyjne mogą szacować położenie punktów anatomicznych, kąty stawowe, czas faz chodu, symetrię, prędkość i wzorce ruchu. Wynik zależy od kąta kamery, oświetlenia, ubrania, zasłonięcia kończyn, perspektywy, częstotliwości klatek i jakości kalibracji.

### 9.2. Czujniki inercyjne

Algorytmy mogą analizować przyspieszenie i prędkość kątową, wykrywać kroki, szacować kadencję, zmienność, asymetrię i epizody zamrożenia chodu. Różnice między urządzeniami, umiejscowieniem czujnika i filtracją mogą powodować nieporównywalność wyników. Szczegółowe protokoły pomiarowe znajdują się w rozdziałach 12.6 i 12.7.

### 9.3. Drżenie

Analiza częstotliwości, amplitudy, regularności i współaktywacji może wspierać ilościowy opis drżenia. Algorytm nie rozpoznaje automatycznie etiologii. Drżenie może wynikać z choroby Parkinsona, drżenia samoistnego, leków, zaburzeń metabolicznych, lęku, zmęczenia lub innych przyczyn.

### 9.4. Bradykinezja i zamrożenie chodu

System może analizować zmniejszanie amplitudy ruchów, wydłużenie czasu reakcji, zmienność kroków lub epizody zatrzymania. Należy zweryfikować, czy algorytm był oceniany u pacjentów z podobnym stopniem zaawansowania choroby, używających podobnych pomocy i przy podobnym stanie lekowym.

### 9.5. Upadki i zdarzenia nagłe

Detekcja upadku może wspierać alarmowanie, ale może nie wykryć powolnego zsunięcia się z krzesła, upadku bez gwałtownego przyspieszenia lub zdarzenia przy nieprawidłowo noszonym czujniku. Fałszywy alarm może obciążać opiekunów, a brak alarmu nie może być traktowany jako dowód bezpieczeństwa.

---

## 10. Analiza funkcji poznawczych, snu i zachowania

### 10.1. Testy poznawcze wspomagane komputerowo

Komputerowe testy mogą standaryzować czas reakcji, pamięć roboczą, uwagę, fluencję, rozpoznawanie i funkcje wykonawcze. Wyniki wymagają norm odpowiednich do wieku, wykształcenia, języka, wzroku, słuchu, sprawności ruchowej i kompetencji cyfrowych.

### 10.2. Analiza pisma i aktywności

Zmiany w szybkości pisania, wielkości liter, rytmie klawiatury lub wzorcach aktywności mogą być badane jako potencjalne wskaźniki funkcjonalne. Są one nieswoiste i podatne na wpływ urządzenia, zawodu, bólu, nastroju i środowiska.

### 10.3. Sen

Algorytmy mogą wspierać klasyfikację faz snu i analizę aktywności, ale urządzenia konsumenckie nie są równoważne pełnej polisomnografii. W diagnostyce zaburzeń snu należy uwzględnić wskazania do badania referencyjnego, objawy kliniczne i ograniczenia czujników.

### 10.4. Zachowanie i zdrowie psychiczne

Analiza tekstu, głosu lub aktywności może wykrywać sygnały wymagające rozmowy lub dalszej oceny. Nie powinna prowadzić do automatycznego etykietowania osoby ani podejmowania decyzji bez kontaktu klinicznego. Szczególnie ostrożnie należy traktować przewidywanie samobójstwa, przemocy, zdolności do pracy lub innych wrażliwych cech na podstawie niezwalidowanych modeli.

---

## 11. Modele predykcyjne i stratyfikacja ryzyka

### 11.1. Przeznaczenie modelu

Model predykcyjny powinien jasno określać:
- populację;
- punkt początkowy obserwacji;
- przewidywany wynik;
- horyzont czasowy;
- dostępne zmienne;
- sposób postępowania z brakami danych;
- sposób wykorzystania wyniku;
- konsekwencje błędnej klasyfikacji.

Przykładem może być model przewidujący ryzyko pogorszenia funkcjonalnego po udarze w określonym horyzoncie. Nie należy używać go do innych populacji lub innego punktu końcowego bez dodatkowej oceny.

### 11.2. Zastosowania neurologiczne

Potencjalne obszary badań obejmują:
- rokowanie funkcjonalne po udarze;
- ryzyko nawrotu zdarzeń naczyniowych;
- przewidywanie napadów w określonych warunkach;
- ryzyko upadków;
- tempo pogarszania funkcji poznawczych;
- progresję chorób neurodegeneracyjnych;
- ryzyko powikłań w hospitalizacji;
- przewidywanie wykorzystania zasobów opieki.

Każdy model wymaga osobnej walidacji i nie może być stosowany poza populacją oraz horyzontem, dla których uzyskano wiarygodne dane.

### 11.3. Predykcja a decyzja

Prawdopodobieństwo nie jest decyzją. Nawet dobrze skalibrowany wynik ryzyka nie mówi samodzielnie, jakie leczenie należy zastosować. Decyzja zależy od korzyści i szkód interwencji, preferencji pacjenta, przeciwwskazań, dostępności świadczeń i aktualnych wytycznych.

### 11.4. Ryzyko pozornej precyzji

Wynik 0,73 nie oznacza, że indywidualny pacjent ma dokładnie 73-procentową szansę zdarzenia, jeśli model nie został dobrze skalibrowany w odpowiedniej populacji. Należy prezentować niepewność, zakres zastosowania i ograniczenia. Nie powinno się wyświetlać wielu miejsc po przecinku, jeżeli dokładność modelu tego nie uzasadnia.

---

## 12. Łączenie danych multimodalnych

### 12.1. Definicja

Analiza multimodalna łączy informacje z różnych źródeł, na przykład MRI, EEG, mowy, chodu, badań laboratoryjnych i danych klinicznych. Jej celem jest uzyskanie pełniejszego obrazu niż na podstawie pojedynczej modalności.

### 12.2. Strategie łączenia

1. **Wczesna fuzja** – łączenie danych lub cech przed zasadniczym etapem predykcji.
2. **Fuzja pośrednia** – łączenie reprezentacji wyuczonych przez odrębne moduły.
3. **Późna fuzja** – łączenie wyników niezależnych modeli.
4. **Fuzja decyzyjna** – łączenie rekomendacji na poziomie decyzji.

Każda metoda wymaga synchronizacji, kontroli braków danych i oceny, czy dodatkowa modalność rzeczywiście wnosi nową informację.

### 12.3. Przykład kliniczny

U pacjenta z chorobą Parkinsona można połączyć:
- ocenę ruchową;
- nagranie mowy;
- dane z czujnika chodu;
- informację o czasie przyjęcia leków;
- kwestionariusz funkcjonowania.

Model może wykryć zmianę wzorca w czasie, ale musi uwzględniać, że wynik mógł zmienić się z powodu infekcji, bólu, upadku, nowego leku, zmiany urządzenia lub niestandardowego pomiaru.

### 12.4. Brak jednej modalności

System powinien jawnie informować, czy potrafi pracować przy brakujących danych. Nie wolno automatycznie zastępować brakującego sygnału wartością średnią bez uzasadnienia. Brak danych może być informacją kliniczną, na przykład wynikać z niemożności wykonania testu, ale może też być błędem technicznym.

---

## 13. Metryki jakości i interpretacja wyników

### 13.1. Macierz pomyłek

Dla klasyfikacji binarnej wynik można przedstawić w macierzy:

| | Choroba / zdarzenie obecne | Choroba / zdarzenie nieobecne |
|---|---:|---:|
| Wynik dodatni | Prawdziwie dodatni (TP) | Fałszywie dodatni (FP) |
| Wynik ujemny | Fałszywie ujemny (FN) | Prawdziwie ujemny (TN) |

- TP – model wykrył rzeczywiste zdarzenie.
- FP – model zgłosił zdarzenie, którego nie potwierdzono.
- FN – model nie wykrył zdarzenia, które występowało.
- TN – model prawidłowo nie zgłosił zdarzenia.

W neurologii znaczenie błędu zależy od kontekstu. Fałszywie ujemny wynik w triage udaru może opóźnić pilną diagnostykę, natomiast fałszywie dodatni alarm EEG może prowadzić do niepotrzebnych interwencji i obciążenia zespołu.

### 13.2. Czułość i swoistość

Czułość = TP / (TP + FN)

Swoistość = TN / (TN + FP)

Czułość opisuje odsetek wykrytych przypadków wśród rzeczywiście chorych, a swoistość – odsetek prawidłowo ujemnych wyników wśród osób bez danego stanu. Żadna z tych miar nie opisuje sama w sobie prawdopodobieństwa choroby u konkretnego pacjenta.

### 13.3. Wartości predykcyjne

Dodatnia wartość predykcyjna (PPV) = TP / (TP + FP)

Ujemna wartość predykcyjna (NPV) = TN / (TN + FN)

PPV i NPV zależą od częstości choroby w badanej populacji. Narzędzie o tej samej czułości i swoistości może mieć znacznie niższą PPV w populacji przesiewowej niż w grupie pacjentów z dużym prawdopodobieństwem przedtestowym.

### 13.4. Przykład liczbowy

Załóżmy, że model ocenia 1000 badań w populacji, w której częstość danego stanu wynosi 10%. Przy czułości 90% i swoistości 90%:
- 100 osób ma stan kliniczny;
- model wykryje 90 przypadków;
- przeoczy 10 przypadków;
- spośród 900 osób bez stanu klinicznego około 90 otrzyma wynik fałszywie dodatni;
- PPV wyniesie około 50%.

W tym przykładzie połowa wyników dodatnich jest fałszywie dodatnia, mimo że czułość i swoistość wynoszą po 90%. Dlatego wynik należy interpretować z uwzględnieniem prawdopodobieństwa przedtestowego.

### 13.5. Ilorazy wiarygodności

LR+ = czułość / (1 − swoistość)

LR− = (1 − czułość) / swoistość

Ilorazy wiarygodności pozwalają aktualizować prawdopodobieństwo przedtestowe. Nie eliminują jednak potrzeby oceny jakości badania, populacji i spełnienia warunków zastosowania testu.

### 13.6. ROC-AUC i PR-AUC

ROC-AUC opisuje zdolność modelu do porządkowania przypadków dodatnich wyżej niż ujemnych w szerokim zakresie progów. Nie jest odsetkiem prawidłowych diagnoz i nie mówi, czy wybrany próg jest odpowiedni klinicznie.

PR-AUC opisuje zależność precyzji i czułości. Bywa szczególnie przydatna przy rzadkich zdarzeniach, kiedy liczba przypadków ujemnych zdecydowanie przewyższa dodatnie.

### 13.7. F1, Dice i IoU

- F1 jest średnią harmoniczną precyzji i czułości dla klasyfikacji.
- Dice mierzy nakładanie się dwóch masek segmentacji.
- IoU (Intersection over Union) opisuje stosunek części wspólnej do sumy zbiorów.

Wysoki Dice nie gwarantuje, że segmentacja jest klinicznie poprawna. Mała zmiana w pobliżu ważnej struktury może mieć większe znaczenie niż większy błąd w obszarze mniej istotnym. Warto oceniać również błędy brzegowe, liczbę wykrytych zmian i zgodność z oceną eksperta.

### 13.8. Kalibracja

Kalibracja opisuje zgodność przewidywanych prawdopodobieństw z częstością obserwowanych zdarzeń. Jeżeli wśród pacjentów, którym model przypisuje ryzyko około 20%, zdarzenie występuje znacznie częściej lub rzadziej, model jest źle skalibrowany dla tej populacji.

Można oceniać wykres kalibracji, nachylenie i wyraz wolny kalibracji oraz błąd kalibracji. Dobra dyskryminacja nie oznacza dobrej kalibracji.

### 13.9. Przedziały ufności i wielkość próby

Wynik należy przedstawiać z przedziałem ufności. Mała liczba zdarzeń może powodować szeroki przedział, nawet gdy punktowa estymacja wygląda imponująco. Warto oceniać liczbę pacjentów i liczbę zdarzeń, a nie tylko liczbę obrazów lub wycinków sygnału.

### 13.10. Miary czasu i użyteczności klinicznej

W praktyce ważne mogą być:
- czas od wykonania badania do rozpoznania;
- czas do konsultacji;
- liczba badań wymagających ponownego odczytu;
- liczba alarmów na pacjenta lub godzinę monitorowania;
- liczba przeoczonych zdarzeń;
- czas pracy personelu;
- zmiana decyzji klinicznych;
- wyniki istotne dla pacjenta;
- bezpieczeństwo i obciążenie zespołu.

---

## 14. Walidacja kliniczna i dowody skuteczności

### 14.1. Poziomy oceny

Należy rozróżniać:
1. poprawność techniczną przetwarzania;
2. skuteczność na danych wewnętrznych;
3. skuteczność na danych zewnętrznych;
4. ocenę prospektywną w rzeczywistym przepływie pracy;
5. wpływ na decyzje kliniczne;
6. wpływ na wyniki pacjentów, bezpieczeństwo i koszty.

Model może dobrze segmentować obraz, ale nie poprawiać decyzji terapeutycznych. Może skracać czas odczytu, lecz zwiększać liczbę fałszywych alarmów. Wdrożenie należy oceniać jako interwencję w całym systemie opieki, a nie wyłącznie jako test matematyczny.

### 14.2. Test zewnętrzny

Test zewnętrzny powinien odzwierciedlać różnice między ośrodkami, urządzeniami, populacjami i praktyką. Jeśli model testowano wyłącznie na danych z jednego szpitala, nie należy zakładać, że będzie równie skuteczny w innym ośrodku.

### 14.3. Walidacja prospektywna

W badaniu prospektywnym należy z góry określić populację, punkt końcowy, próg, sposób obsługi wyniku i procedurę postępowania z błędami. W miarę możliwości należy porównać proces z użyciem modelu i bez niego, uwzględniając czas, bezpieczeństwo i wyniki kliniczne.

### 14.4. Ocena człowiek–AI

Ważne jest, czy zespół pracujący z modelem osiąga lepszy wynik niż sam człowiek i niż sam model. Należy badać:
- nadmierne zaufanie do rekomendacji;
- automatyzacyjne pomijanie ostrzeżeń;
- utratę czujności;
- zmianę czasu pracy;
- rozumienie ograniczeń;
- zdolność do wykrycia błędnego wyniku.

### 14.5. Wytyczne raportowania badań

Do oceny publikacji i projektów należy dobierać wytyczne odpowiednie do rodzaju badania:
- CLAIM 2024 – badania AI w obrazowaniu medycznym;
- TRIPOD+AI – modele predykcyjne wykorzystujące regresję lub uczenie maszynowe;
- STARD-AI – badania dokładności diagnostycznej wykorzystujące AI;
- SPIRIT-AI – protokoły badań klinicznych interwencji z elementem AI;
- CONSORT-AI – raportowanie wyników badań klinicznych interwencji z elementem AI.

Wytyczne raportowania nie zastępują oceny ryzyka błędu systematycznego ani niezależnej oceny jakości metodologicznej.

---

## 15. Stronniczość, reprezentatywność i sprawiedliwość

### 15.1. Źródła stronniczości

Stronniczość może wynikać z:
- nierównej reprezentacji wieku, płci i grup społecznych;
- różnic etnicznych i językowych;
- odmiennego dostępu do diagnostyki;
- selekcji pacjentów do badania;
- różnic w kodowaniu rozpoznań;
- odmiennych protokołów i urządzeń;
- braków danych;
- błędów etykietowania;
- historycznych nierówności w dostępie do leczenia;
- wykorzystania danych z populacji o innej częstości choroby.

### 15.2. Stronniczość w neurologii

Przykładowo:
- model mowy może działać gorzej u osób posługujących się dialektem lub językiem innym niż dominujący w zbiorze treningowym;
- model chodu może gorzej oceniać pacjentów korzystających z balkonika;
- model MRI może być wrażliwy na producenta aparatu i protokół;
- model ryzyka może zaniżać ryzyko w grupie rzadko reprezentowanej w danych;
- algorytm EEG może częściej zgłaszać alarmy przy artefaktach charakterystycznych dla określonego środowiska.

### 15.3. Ocena podgrup

Należy oceniać skuteczność w podgrupach, które są klinicznie istotne i odpowiednio liczebne. Analiza powinna obejmować nie tylko średnią skuteczność, ale także przedziały ufności, kalibrację, częstość błędów i konsekwencje kliniczne.

### 15.4. Sprawiedliwość i równość dostępu

System nie powinien pogłębiać nierówności. Należy uwzględnić osoby starsze, osoby z niepełnosprawnością, pacjentów z barierą językową, osoby o ograniczonym dostępie do technologii oraz pacjentów z chorobami współistniejącymi. Brak danych nie może być automatycznie interpretowany jako brak choroby lub brak potrzeby opieki.

### 15.5. Kiedy nie używać modelu

Należy odstąpić od użycia lub wyraźnie ograniczyć interpretację, jeżeli:
- pacjent nie należy do populacji docelowej;
- dane wejściowe są niekompletne lub niezgodne z wymaganym protokołem;
- urządzenie lub wersja oprogramowania nie są obsługiwane;
- model zgłasza błąd lub wynik poza zakresem;
- brak jest możliwości zweryfikowania wyniku;
- system nie ma udokumentowanego przeznaczenia;
- wynik mógłby prowadzić do niebezpiecznej decyzji bez niezależnej oceny.

---

## 16. Wyjaśnialność i interpretowalność

### 16.1. Definicje

Interpretowalność oznacza możliwość zrozumienia działania modelu lub zależności, które wykorzystuje. Wyjaśnialność obejmuje metody przedstawiania, dlaczego system wygenerował określony wynik. Nie każda metoda wyjaśniania jest wiarygodna, a atrakcyjna wizualizacja nie stanowi dowodu poprawności.

### 16.2. Przykładowe metody

- mapy aktywacji i mapy uwagi;
- Grad-CAM i podobne metody lokalizacji obszarów istotnych dla sieci;
- wartości SHAP;
- lokalne przybliżenia modelu;
- analiza wrażliwości;
- kontrfaktyczne przykłady;
- wykresy zależności cech;
- proste modele zastępcze.

### 16.3. Ograniczenia wyjaśnień

Mapa cieplna może wskazywać obszar, na który model reaguje, ale nie dowodzi, że obszar ten jest przyczyną rozpoznania. Wyjaśnienie może być niestabilne, zależne od metody i niewrażliwe na istotną zmianę danych. Model może wykorzystywać artefakt, etykietę techniczną, tekst na obrazie lub cechę ośrodka zamiast informacji klinicznej.

### 16.4. Minimalny standard wyjaśnienia użytkownikowi

Użytkownik powinien wiedzieć:
- jakie dane weszły do modelu;
- jakie zadanie wykonuje system;
- jaki wynik zwrócił;
- jaki jest zakres niepewności;
- jakie są znane ograniczenia;
- kiedy system może się mylić;
- jak zweryfikować wynik;
- co zrobić w razie rozbieżności.

---

## 17. Nadzór człowieka i czynniki ludzkie

### 17.1. Zespół człowiek–AI

Bezpieczne zastosowanie wymaga jasnego podziału ról. System może wskazać obszar, nadać priorytet, obliczyć miarę lub przedstawić sugestię. Osoba uprawniona ocenia kontekst, weryfikuje wynik i podejmuje decyzję zgodnie z kompetencjami oraz procedurą.

### 17.2. Nadmierne zaufanie do automatyzacji

Automatyzacyjne uprzedzenie polega na przyjmowaniu wyniku systemu bez wystarczającej kontroli. Może prowadzić do pominięcia zmiany widocznej na obrazie, zignorowania objawów pacjenta lub zaakceptowania nieprawidłowej klasyfikacji EEG.

### 17.3. Jak ograniczać ryzyko

- szkolić użytkowników na przykładach błędów;
- pokazywać ograniczenia i zakres przeznaczenia;
- nie ukrywać niepewności;
- zapewnić dostęp do danych źródłowych;
- umożliwić zgłoszenie błędu;
- prowadzić okresowe audyty;
- stosować zasadę niezależnej oceny w sytuacjach wysokiego ryzyka;
- unikać interfejsów, które sugerują pewność większą niż uzasadniają dane.

### 17.4. Odpowiedzialność

Odpowiedzialność nie może być rozmywana przez stwierdzenie, że „tak zdecydował algorytm”. Należy określić odpowiedzialność producenta, dostawcy, administratora systemu, podmiotu leczniczego i użytkownika zgodnie z prawem, umową, przeznaczeniem wyrobu i zakresem kompetencji.

---

## 18. Dryf danych, aktualizacje i nadzór po wdrożeniu

### 18.1. Dryf danych

Dryf danych występuje, gdy rozkład danych wejściowych zmienia się względem danych użytych podczas opracowania modelu. Przykładem jest zmiana producenta aparatu MRI, protokołu EEG, mikrofonu, populacji lub sposobu dokumentowania.

### 18.2. Dryf zależności

Dryf zależności występuje, gdy zmienia się relacja między danymi wejściowymi a wynikiem, na przykład z powodu zmian praktyki klinicznej, leczenia, kryteriów rozpoznania lub charakterystyki populacji.

### 18.3. Monitorowanie

Należy obserwować:
- rozkład danych wejściowych;
- odsetek wyników poza zakresem;
- częstość alarmów;
- kalibrację;
- skuteczność w podgrupach;
- częstość błędów;
- zmiany w czasie;
- liczbę przypadków wymagających ręcznej korekty.

### 18.4. Aktualizacja modelu

Aktualizacja może zmienić skuteczność, kalibrację i profil ryzyka. Powinna być kontrolowana, wersjonowana, testowana i dokumentowana. Nie należy zakładać, że aktualizacja jest zawsze poprawą. Jeśli system zmienia parametry uczenia po wdrożeniu, trzeba określić, czy i na jakich zasadach jest to dozwolone.

### 18.5. Plan wycofania

Organizacja powinna mieć możliwość czasowego wyłączenia modelu i powrotu do bezpiecznej procedury standardowej. Plan powinien określać kryteria zatrzymania, osobę odpowiedzialną, sposób powiadomienia użytkowników, postępowanie z danymi i sposób dokumentowania zdarzenia.

---

## 19. Bezpieczeństwo danych, prywatność i cyberbezpieczeństwo

### 19.1. Dane neurologiczne

Obrazy, EEG, EMG, głos, dane genetyczne, informacje o napadach, zachowaniu, śnie i funkcjonowaniu mogą ujawniać szczególnie wrażliwe informacje. Pseudonimizacja nie oznacza pełnej anonimowości. Dane obrazowe mogą zawierać metadane, a sygnały i głos mogą umożliwiać ponowną identyfikację.

### 19.2. Minimalizacja danych

Należy zbierać wyłącznie dane potrzebne do określonego celu. Dostęp powinien być ograniczony do osób, które go potrzebują. Okres przechowywania i sposób usuwania powinny wynikać z prawa, celu przetwarzania i polityki organizacji.

### 19.3. Bezpieczeństwo techniczne

Wymagane środki zależą od ryzyka, ale mogą obejmować:
- kontrolę dostępu i uwierzytelnianie;
- szyfrowanie transmisji i przechowywania;
- rejestrowanie operacji;
- segmentację sieci;
- aktualizacje i zarządzanie podatnościami;
- kopie zapasowe;
- testy bezpieczeństwa;
- zarządzanie dostawcami;
- procedurę reagowania na incydent.

### 19.4. Używanie danych do treningu

Dane zebrane w celu świadczenia opieki nie mogą być automatycznie wykorzystywane do dowolnego trenowania modeli. Należy ustalić podstawę prawną, cel, zakres, odpowiedzialność administratora, warunki dostępu, umowy z podmiotami przetwarzającymi oraz wymogi etyczne i badawcze.

### 19.5. Generatywna AI i usługi zewnętrzne

Przed użyciem usługi zewnętrznej trzeba sprawdzić, czy organizacja ją dopuściła, gdzie dane są przetwarzane, czy są wykorzystywane do trenowania, kto ma do nich dostęp i jak długo są przechowywane. Nie należy wklejać identyfikowalnych opisów pacjentów, wyników badań ani zdjęć do publicznych narzędzi bez odpowiedniej podstawy i zabezpieczeń.

---

## 20. Czerwone flagi i bezpieczeństwo pacjenta

### 20.1. Czerwone flagi kliniczne

Natychmiastowej oceny wymagają między innymi:
- nagły niedowład, zaburzenie mowy, widzenia lub asymetria twarzy;
- nagły, bardzo silny ból głowy;
- nowy napad drgawek lub podejrzenie stanu padaczkowego;
- narastające zaburzenia świadomości;
- gorączka z bólem głowy, sztywnością karku lub zaburzeniem świadomości;
- nagły zespół rdzeniowy, zaburzenia zwieraczy lub znieczulenie siodłowe;
- szybko narastające osłabienie mięśni, zaburzenia połykania lub oddychania;
- gwałtowne pogorszenie widzenia lub podwójne widzenie z objawami pniowymi.

W tych sytuacjach wynik modelu nie może opóźniać wezwania pomocy, badania bezpośredniego ani diagnostyki zgodnej z protokołem.

### 20.2. Czerwone flagi algorytmiczne

Należy wstrzymać użycie wyniku lub uruchomić procedurę eskalacji, gdy:
- model nie przyjmuje danych lub sygnalizuje błąd;
- dane są poza zakresem wejściowym;
- wynik jest sprzeczny z obrazem klinicznym;
- występuje nagła zmiana częstości alarmów;
- system nie ma potwierdzonej wersji;
- doszło do zmiany protokołu lub urządzenia;
- pojawia się nieoczekiwane pogorszenie skuteczności;
- nie można odtworzyć danych i wersji modelu;
- wynik ma uruchomić działanie o dużym ryzyku bez niezależnej weryfikacji.

### 20.3. Procedura przy rozbieżności

1. Nie przyjmować automatycznie wyniku modelu.
2. Sprawdzić dane źródłowe i ich jakość.
3. Sprawdzić przeznaczenie i wersję systemu.
4. Powtórzyć lub uzupełnić badanie, jeśli jest to klinicznie uzasadnione.
5. Skonsultować wynik z właściwym specjalistą.
6. Udokumentować rozbieżność i podjęte działania.
7. Zgłosić incydent zgodnie z procedurą organizacji, jeśli istnieje podejrzenie wady systemu.

### 20.4. Niebezpieczne zastosowania

Nie należy:
- odraczać pilnego badania z powodu wyniku ujemnego;
- rozpoczynać lub odstawiać leczenia wyłącznie na podstawie niezweryfikowanej rekomendacji;
- przypisywać pacjentowi rozpoznania na podstawie wyniku modelu bez oceny klinicznej;
- stosować modelu poza jego przeznaczeniem;
- ukrywać przed pacjentem istotnego wykorzystania algorytmu, jeśli wymaga tego prawo lub procedura;
- traktować braku alarmu jako gwarancji braku zagrożenia.

---

## 21. Ramy prawne i regulacyjne

### 21.1. Rozporządzenie w sprawie wyrobów medycznych (MDR)

Rozporządzenie Parlamentu Europejskiego i Rady (UE) 2017/745 obejmuje również oprogramowanie, jeśli jego przeznaczenie odpowiada definicji wyrobu medycznego. Kluczowe jest przeznaczenie nadane przez producenta, a nie sama nazwa produktu ani fakt, że używa on sztucznej inteligencji.

Reguła 11 załącznika VIII MDR dotyczy oprogramowania dostarczającego informacji wykorzystywanych do podejmowania decyzji diagnostycznych lub terapeutycznych. Klasyfikacja zależy od możliwych konsekwencji decyzji. W uproszczeniu może to prowadzić do klasy IIa, IIb lub III; oprogramowanie do monitorowania procesów fizjologicznych może należeć do klasy IIa, a w przypadku monitorowania parametrów życiowych, których zmiany mogą stworzyć bezpośrednie zagrożenie – do klasy IIb. Pozostałe oprogramowanie może należeć do klasy I. Szczegółową kwalifikację należy przeprowadzać na podstawie aktualnego MDR i wytycznych MDCG.

### 21.2. AI Act – rozporządzenie (UE) 2024/1689

AI Act wprowadza podejście oparte na ryzyku, obowiązki dla określonych kategorii systemów oraz wymagania dotyczące przejrzystości, kompetencji i nadzoru. Nie należy automatycznie zakładać, że każdy algorytm używany w neurologii jest systemem wysokiego ryzyka w rozumieniu AI Act. Kwalifikacja zależy od przeznaczenia, sposobu włączenia do produktu regulowanego, oceny zgodności i odpowiednich przepisów rozporządzenia.

**Stan prawny na 29 listopada 2026 r.:** zgodnie ze skonsolidowanym tekstem AI Act po zmianie rozporządzeniem (UE) 2026/1744, ogólna data stosowania rozporządzenia przypada na 2 sierpnia 2026 r.; przepisy rozdziału III sekcje 1–3 dotyczące systemów wysokiego ryzyka mają jednak odroczone daty stosowania: 2 grudnia 2027 r. dla systemów klasyfikowanych na podstawie art. 6 ust. 2 i załącznika III oraz 2 sierpnia 2028 r. dla systemów klasyfikowanych na podstawie art. 6 ust. 1 i załącznika I. Inne przepisy mają własne terminy. Terminy te należy sprawdzać w aktualnym tekście prawnym, ponieważ regulacje mogą ulegać zmianom.

### 21.3. RODO

Dane dotyczące zdrowia należą do szczególnych kategorii danych osobowych. Ich przetwarzanie wymaga podstawy z art. 6 oraz spełnienia jednej z przesłanek art. 9 RODO, a także odpowiednich zabezpieczeń. Zgoda nie jest jedyną możliwą podstawą przetwarzania i nie powinna być automatycznie stosowana bez analizy celu i relacji z pacjentem.

### 21.4. Oprogramowanie wspierające decyzje kliniczne

Narzędzie, które jedynie porządkuje informacje, może mieć inny status niż system analizujący obraz medyczny lub generujący rekomendację dotyczącą rozpoznania czy leczenia. Kwalifikacja zależy od funkcji i przeznaczenia. Wątpliwości należy rozstrzygać z udziałem osoby odpowiedzialnej za zgodność regulacyjną, bezpieczeństwo wyrobów i ochronę danych.

### 21.5. Dokumenty i wytyczne do sprawdzenia

- MDR 2017/745 – aktualny tekst i załącznik VIII;
- MDCG 2019-11 rev.1 – kwalifikacja i klasyfikacja oprogramowania, aktualizacja z czerwca 2025 r.;
- AI Act 2024/1689 wraz ze zmianą 2026/1744;
- RODO 2016/679;
- zasady zarządzania ryzykiem, cyklem życia oprogramowania i cyberbezpieczeństwem;
- wytyczne FDA, IMDRF i WHO jako źródła dobrych praktyk, z uwzględnieniem różnic między systemami prawnymi.

### 21.6. Odpowiedzialność kliniczna i organizacyjna

Organizacja wdrażająca narzędzie powinna określić:
- kto zatwierdza jego użycie;
- kto odpowiada za kwalifikację pacjenta;
- kto weryfikuje wynik;
- kto reaguje na alarm;
- kto nadzoruje wersje i aktualizacje;
- kto zgłasza incydenty;
- kto prowadzi audyt;
- kto informuje pacjenta;
- jak wygląda procedura awaryjna.

---

## 22. Dokumentacja użycia AI

### 22.1. Minimalny zakres wpisu

W dokumentacji należy uwzględnić, jeśli ma to znaczenie dla procesu klinicznego:
- nazwę i producenta systemu;
- wersję oprogramowania i modelu;
- cel i przeznaczenie użycia;
- rodzaj oraz datę danych wejściowych;
- wynik i jego jednostkę lub skalę;
- próg i kategorię wyniku, jeśli są istotne;
- ograniczenia jakości danych;
- informację, kto zweryfikował wynik;
- zgodność lub rozbieżność z oceną kliniczną;
- podjęte działania i uzasadnienie;
- ewentualny błąd, alarm lub incydent.

### 22.2. Przykładowy wpis

**Narzędzie:** system wspomagający segmentację zmian w MRI, wersja i identyfikator zgodne z rejestrem urządzeń placówki.

**Dane wejściowe:** MRI mózgowia, sekwencje zgodne z instrukcją producenta, data badania: … .

**Wynik automatyczny:** model wskazał obszary wymagające weryfikacji i wygenerował maskę segmentacji.

**Weryfikacja:** lekarz ocenił maskę na obrazach źródłowych, skorygował obszary niezgodne z anatomią i zatwierdził wynik do dalszej analizy.

**Ograniczenia:** jakość obrazu / artefakty / nietypowa lokalizacja / niezgodność z protokołem: … .

**Wniosek kliniczny:** wynik algorytmu nie był traktowany jako samodzielne rozpoznanie; interpretację połączono z obrazem, wywiadem i badaniem pacjenta.

### 22.3. Rejestr incydentu

Należy zapisać datę, system, wersję, rodzaj błędu, dane wejściowe w zakresie dopuszczonym procedurą, wpływ na pacjenta, działania naprawcze, zgłoszenie do producenta i decyzję o dalszym używaniu systemu.

### 22.4. Ślad audytowy

Dokumentacja powinna umożliwiać odtworzenie, jaki model wygenerował wynik, na jakich danych, kiedy, w jakiej wersji i kto go zatwierdził. Nie należy przechowywać nadmiarowych danych tylko po to, aby „na wszelki wypadek” zachować pełny zapis; zakres musi wynikać z celu, prawa i polityki organizacji.

---

## 23. Procedury praktyczne

### 23.1. Procedura A – ocena narzędzia przed wdrożeniem

1. Zdefiniować problem kliniczny i docelową populację.
2. Ustalić przeznaczenie systemu i użytkownika.
3. Sprawdzić status regulacyjny oraz dokumentację producenta.
4. Ocenić dane, protokoły, ograniczenia i warunki wejściowe.
5. Zażądać informacji o badaniach wewnętrznych i zewnętrznych.
6. Ocenić czułość, swoistość, kalibrację, przedziały ufności i podgrupy.
7. Przeanalizować błędy i ich konsekwencje.
8. Przeprowadzić ocenę bezpieczeństwa, prywatności i cyberbezpieczeństwa.
9. Zaplanować szkolenie i procedurę awaryjną.
10. Przeprowadzić ograniczony pilotaż z nadzorem.
11. Ocenić wpływ na przepływ pracy i pacjentów.
12. Podjąć udokumentowaną decyzję o wdrożeniu, ograniczeniu lub rezygnacji.

### 23.2. Procedura B – wykorzystanie wyniku AI w pojedynczym przypadku

1. Potwierdzić tożsamość pacjenta i właściwe badanie.
2. Sprawdzić, czy dane wejściowe spełniają wymagania.
3. Upewnić się, że narzędzie jest przeznaczone do danego zadania.
4. Odczytać wynik wraz z informacją o niepewności.
5. Zweryfikować go na danych źródłowych.
6. Porównać z wywiadem i badaniem neurologicznym.
7. W razie rozbieżności uruchomić procedurę konsultacji.
8. Podjąć decyzję w ramach kompetencji i lokalnego protokołu.
9. Udokumentować wynik, weryfikację i działanie.
10. Zgłosić podejrzenie błędu lub incydentu.

### 23.3. Procedura C – ocena modelu predykcyjnego

1. Sprawdzić populację, punkt początkowy i horyzont czasowy.
2. Ustalić, czy pacjent mieści się w zakresie modelu.
3. Zweryfikować kompletność i aktualność zmiennych.
4. Odczytać prawdopodobieństwo oraz kalibrację.
5. Uwzględnić prawdopodobieństwo przedtestowe.
6. Porównać wynik z innymi danymi klinicznymi.
7. Nie interpretować predykcji jako związku przyczynowego.
8. Przedstawić pacjentowi niepewność i alternatywy.
9. Podjąć decyzję zgodnie z wytycznymi i preferencjami pacjenta.
10. Zaplanować ponowną ocenę, jeżeli model jest używany seryjnie.

### 23.4. Procedura D – zgłoszenie nieprawidłowego działania

1. Zabezpieczyć pacjenta i niezwłocznie wdrożyć właściwe postępowanie kliniczne.
2. Nie polegać na błędnym wyniku.
3. Zabezpieczyć informacje o wersji i rodzaju błędu zgodnie z procedurą.
4. Powiadomić osobę odpowiedzialną za system.
5. Zarejestrować zdarzenie i jego wpływ.
6. Ocenić, czy należy czasowo wyłączyć narzędzie.
7. Skontaktować się z producentem lub właściwym kanałem zgłoszeniowym.
8. Wznowić używanie dopiero po ocenie bezpieczeństwa i zgodzie osoby odpowiedzialnej.

---

## 24. Diagnostyka różnicowa i rozumowanie kliniczne

### 24.1. Wynik algorytmu a rozpoznanie

Wynik dodatni może wynikać z choroby, artefaktu, błędu etykiety, nietypowej anatomii, innej patologii lub zmiany technicznej. Wynik ujemny może wynikać z wczesnego stadium choroby, niepełnych danych, nietypowego fenotypu, małej reprezentacji danej grupy albo progu niedostosowanego do celu.

### 24.2. Niezgodność wyniku z obrazem klinicznym

Jeśli model wskazuje wysokie ryzyko, a badanie kliniczne nie potwierdza podejrzenia, należy sprawdzić dane, populację i ograniczenia. Jeśli model wskazuje niskie ryzyko, a pacjent ma objawy alarmowe, należy postępować według obrazu klinicznego i protokołu pilnego, a nie według wyniku algorytmu.

### 24.3. Różnicowanie błędu modelu

| Możliwa przyczyna | Pytanie kontrolne |
|---|---|
| Artefakt | Czy sygnał lub obraz ma zakłócenia? |
| Zmiana protokołu | Czy badanie wykonano zgodnie z wymaganiami modelu? |
| Błąd etykiety | Czy rozpoznanie referencyjne było wiarygodne? |
| Dryf danych | Czy populacja lub urządzenie różnią się od danych treningowych? |
| Brak reprezentacji | Czy pacjent należy do słabo reprezentowanej grupy? |
| Zły próg | Czy próg odpowiada aktualnemu celowi klinicznemu? |
| Błąd integracji | Czy dane zostały prawidłowo przekazane i przypisane pacjentowi? |
| Błąd użytkownika | Czy wynik odczytano zgodnie z instrukcją? |

### 24.4. Zasada trzech niezależnych ocen

Ważną decyzję należy oprzeć na:
1. obrazie klinicznym i badaniu pacjenta;
2. danych źródłowych i badaniach referencyjnych;
3. wyniku modelu, jeżeli narzędzie jest właściwe i zwalidowane.

Zgodność tych źródeł zwiększa wiarygodność, ale nie usuwa niepewności. Rozbieżność powinna prowadzić do ponownej oceny, a nie do mechanicznego wyboru najbardziej przekonującego wyniku.

---

## 25. Praktyczne przykłady kliniczne

### 25.1. Przypadek 1 – automatyczna analiza TK w podejrzeniu udaru

Pacjent zgłasza nagły niedowład połowiczy i zaburzenie mowy. System wspomagający analizę TK nie zgłasza krwawienia.

**Prawidłowe postępowanie:** wynik nie wyklucza udaru niedokrwiennego ani innych przyczyn deficytu. Należy kontynuować pilną ścieżkę diagnostyczną zgodnie z protokołem, ocenić obraz źródłowy, naczynia i wskazania do dalszego obrazowania. Nie wolno opóźniać konsultacji ani leczenia z powodu automatycznego wyniku ujemnego.

**Punkt dydaktyczny:** brak alarmu nie jest równoznaczny z brakiem choroby.

### 25.2. Przypadek 2 – segmentacja zmian w MRI u pacjenta ze stwardnieniem rozsianym

System automatycznie segmentuje zmiany w sekwencji FLAIR. W kolejnym badaniu objętość zmian jest większa.

**Prawidłowe postępowanie:** sprawdzić protokół, jakość, ruch, pole magnetyczne, rejestrację obrazów i wersję modelu. Ocenić maskę na obrazach źródłowych i porównać z wcześniejszymi badaniami. Dopiero po weryfikacji można rozważać, czy zmiana odzwierciedla aktywność choroby.

**Punkt dydaktyczny:** różnica liczbowa może wynikać z metody, a nie z progresji.

### 25.3. Przypadek 3 – AI w analizie EEG pacjenta z zaburzeniami świadomości

System oznacza liczne fragmenty jako podejrzane o wyładowania padaczkowe. W zapisie widoczne są także artefakty mięśniowe.

**Prawidłowe postępowanie:** ocenić pełny zapis, montaż, artefakty, wideo i kontekst kliniczny. Wynik automatyczny powinien skierować uwagę na fragmenty wymagające przeglądu, ale nie może samodzielnie stanowić podstawy rozpoznania stanu padaczkowego ani wdrożenia leczenia.

**Punkt dydaktyczny:** priorytetyzacja zapisu nie jest równoznaczna z interpretacją EEG.

### 25.4. Przypadek 4 – analiza głosu u pacjenta z podejrzeniem choroby Parkinsona

Aplikacja wykazuje zmianę parametrów głosu. Pacjent zgłasza równocześnie infekcję górnych dróg oddechowych.

**Prawidłowe postępowanie:** odnotować infekcję, warunki nagrania i stan pacjenta. Nie interpretować pojedynczego pomiaru jako progresji choroby. Powtórzyć ocenę w porównywalnych warunkach, a wniosek połączyć z badaniem neurologicznym i oceną mowy.

**Punkt dydaktyczny:** sygnał akustyczny jest zależny od wielu czynników pozaneurologicznych.

### 25.5. Przypadek 5 – model ryzyka upadku u pacjenta geriatrycznego

Model wskazuje niskie ryzyko, lecz pacjent niedawno upadł, ma hipotonię ortostatyczną i osłabienie kończyn dolnych.

**Prawidłowe postępowanie:** nie uznawać wyniku modelu za rozstrzygający. Przeprowadzić ocenę kliniczną, analizę leków, ciśnienia ortostatycznego, chodu, równowagi i środowiska domowego. Sprawdzić, czy model obejmuje osoby o podobnym profilu.

**Punkt dydaktyczny:** wynik predykcyjny nie zastępuje oceny czynników ryzyka.

### 25.6. Przypadek 6 – model językowy przygotowuje streszczenie dokumentacji

Użytkownik wprowadza do zatwierdzonego środowiska roboczego fragment dokumentacji i otrzymuje streszczenie zawierające lek, którego nie ma w źródle.

**Prawidłowe postępowanie:** porównać streszczenie z dokumentacją źródłową, usunąć nieprawdziwą informację, nie kopiować tekstu bez weryfikacji i zgłosić błąd zgodnie z procedurą. Jeżeli dane trafiły do niezatwierdzonej usługi, ocenić incydent ochrony danych.

**Punkt dydaktyczny:** płynny tekst może zawierać zmyślone informacje.

---

## 26. Stacje OSCE

### Stacja 1. Ocena wyniku AI w analizie obrazu

**Sytuacja:** system oznaczył obszar podejrzany w TK głowy.

**Zadania uczestnika:**
1. sprawdzić zgodność badania z przeznaczeniem narzędzia;
2. ocenić jakość obrazu;
3. wskazać, co oznacza wynik, a czego nie dowodzi;
4. opisać sposób weryfikacji przez specjalistę;
5. wskazać postępowanie w przypadku rozbieżności.

**Kryteria zaliczenia:** uczestnik nie traktuje alarmu jako rozpoznania, nie pomija obrazu źródłowego i zna ścieżkę eskalacji.

### Stacja 2. Krytyczna ocena modelu predykcyjnego

**Sytuacja:** model podaje wysokie prawdopodobieństwo pogorszenia funkcjonalnego po udarze.

**Zadania uczestnika:**
1. określić populację i horyzont predykcji;
2. wyjaśnić znaczenie kalibracji;
3. wskazać ograniczenia wynikające z danych treningowych;
4. odróżnić predykcję od przyczynowości;
5. przedstawić wynik bez nadmiernej pewności.

**Kryteria zaliczenia:** uczestnik uwzględnia niepewność, dane kliniczne i preferencje pacjenta.

### Stacja 3. Analiza błędu systemu EEG

**Sytuacja:** algorytm zgłasza liczne podejrzane zdarzenia w zapisie z wyraźnymi artefaktami.

**Zadania uczestnika:**
1. sprawdzić jakość sygnału;
2. wskazać możliwe artefakty;
3. określić rolę pełnego odczytu EEG;
4. opisać procedurę zgłoszenia błędu;
5. wskazać, dlaczego nie wolno podejmować decyzji terapeutycznej wyłącznie na podstawie alarmu.

**Kryteria zaliczenia:** uczestnik nie utożsamia wyniku algorytmu z rozpoznaniem napadu.

### Stacja 4. Bezpieczne użycie modelu językowego

**Sytuacja:** model przygotował streszczenie dokumentacji pacjenta.

**Zadania uczestnika:**
1. ocenić, czy narzędzie jest zatwierdzone;
2. sprawdzić podstawę przetwarzania danych;
3. porównać streszczenie z dokumentacją źródłową;
4. wskazać błędy i informacje niepotwierdzone;
5. udokumentować weryfikację.

**Kryteria zaliczenia:** uczestnik chroni dane pacjenta i nie przyjmuje wygenerowanego tekstu bez sprawdzenia.

---

## 27. Pytania kontrolne z odpowiedziami

### Pytanie 1. Czy wynik modelu AI jest równoważny rozpoznaniu klinicznemu?

**Odpowiedź:** Nie. Jest wynikiem obliczeniowym, którego znaczenie zależy od przeznaczenia, danych, walidacji i kontekstu. Wymaga interpretacji zgodnej z kompetencjami użytkownika.

### Pytanie 2. Dlaczego podział danych powinien często odbywać się na poziomie pacjenta?

**Odpowiedź:** Aby uniknąć sytuacji, w której fragmenty danych tej samej osoby trafiają do zbioru treningowego i testowego, co może sztucznie zawyżać skuteczność.

### Pytanie 3. Czy wysoka czułość gwarantuje wysoką dodatnią wartość predykcyjną?

**Odpowiedź:** Nie. PPV zależy również od częstości choroby w badanej populacji i swoistości testu.

### Pytanie 4. Co oznacza kalibracja modelu?

**Odpowiedź:** Zgodność przewidywanych prawdopodobieństw z częstością obserwowanych zdarzeń w odpowiedniej populacji.

### Pytanie 5. Czy wysoka ROC-AUC oznacza, że wybrany próg jest klinicznie właściwy?

**Odpowiedź:** Nie. ROC-AUC opisuje dyskryminację w szerokim zakresie progów. Próg należy dobrać do przeznaczenia i konsekwencji błędów.

### Pytanie 6. Czy model segmentujący zmiany w MRI może samodzielnie potwierdzić progresję stwardnienia rozsianego?

**Odpowiedź:** Nie. Segmentację trzeba zweryfikować na obrazach źródłowych i porównać badania pod kątem protokołu, jakości oraz kontekstu klinicznego.

### Pytanie 7. Dlaczego algorytm EEG może generować fałszywe alarmy?

**Odpowiedź:** Może reagować na artefakty, wzorce fizjologiczne, zakłócenia, nietypowe montaże lub dane spoza populacji treningowej.

### Pytanie 8. Czy mapa cieplna wyjaśniająca wynik modelu dowodzi, że wskazany obszar jest przyczyną rozpoznania?

**Odpowiedź:** Nie. Mapa pokazuje sposób reagowania modelu według określonej metody, ale nie dowodzi związku przyczynowego ani poprawności decyzji.

### Pytanie 9. Co to jest dryf danych?

**Odpowiedź:** Zmiana rozkładu danych wejściowych względem danych użytych podczas opracowania modelu, na przykład po zmianie urządzenia lub populacji.

### Pytanie 10. Czy brak alarmu w systemie wykrywającym upadki oznacza, że pacjent nie upadł?

**Odpowiedź:** Nie. System może nie wykryć zdarzenia z powodu ograniczeń czujnika, sposobu noszenia lub charakteru upadku.

### Pytanie 11. Czy model predykcyjny dowodzi, że dana cecha powoduje chorobę?

**Odpowiedź:** Nie. Predykcja i wnioskowanie przyczynowe są różnymi zadaniami.

### Pytanie 12. Co należy zrobić, gdy wynik AI jest sprzeczny z objawami alarmowymi?

**Odpowiedź:** Postępować według obrazu klinicznego i właściwego protokołu pilnego, a wynik algorytmu zweryfikować. Nie wolno opóźniać pomocy.

### Pytanie 13. Czy wszystkie systemy AI stosowane w medycynie są automatycznie wyrobami medycznymi?

**Odpowiedź:** Nie. Kwalifikacja zależy od przeznaczenia i funkcji. Oprogramowanie przeznaczone do określonego celu medycznego może podlegać MDR, ale nie każde narzędzie biurowe lub ogólnego przeznaczenia jest wyrobem medycznym.

### Pytanie 14. Czy dane zdrowotne można automatycznie wykorzystywać do trenowania modelu?

**Odpowiedź:** Nie. Należy określić właściwą podstawę prawną, cel, zakres, zabezpieczenia i obowiązki administratora.

### Pytanie 15. Dlaczego po wdrożeniu trzeba monitorować model?

**Odpowiedź:** Ponieważ zmieniają się populacje, urządzenia, protokoły i praktyka kliniczna. Model może tracić skuteczność lub kalibrację, a błędy mogą ujawnić się dopiero w rzeczywistym użyciu.

---

## 28. Listy kontrolne

### 28.1. Przed użyciem systemu

- [ ] Czy znam przeznaczenie i ograniczenia systemu?
- [ ] Czy pacjent należy do populacji docelowej?
- [ ] Czy dane wejściowe są kompletne i zgodne z protokołem?
- [ ] Czy używana wersja jest zatwierdzona?
- [ ] Czy wynik może wpłynąć na decyzję kliniczną?
- [ ] Czy istnieje procedura weryfikacji?
- [ ] Czy wiadomo, kto odpowiada za alarm i eskalację?
- [ ] Czy dane są przetwarzane w zatwierdzonym środowisku?

### 28.2. Podczas interpretacji

- [ ] Czy sprawdzono dane źródłowe?
- [ ] Czy wynik jest zgodny z objawami?
- [ ] Czy uwzględniono prawdopodobieństwo przedtestowe?
- [ ] Czy znane są ograniczenia modelu?
- [ ] Czy wynik ma odpowiednią kalibrację i zakres zastosowania?
- [ ] Czy oceniono możliwość artefaktu lub dryfu?
- [ ] Czy rozbieżność została wyjaśniona lub przekazana dalej?

### 28.3. Po użyciu

- [ ] Czy zapisano wersję systemu?
- [ ] Czy udokumentowano wynik i jego weryfikację?
- [ ] Czy zapisano decyzję i uzasadnienie?
- [ ] Czy zgłoszono nieprawidłowości?
- [ ] Czy pacjent otrzymał zrozumiałą informację, jeśli była wymagana?
- [ ] Czy zachowano zasady poufności i minimalizacji danych?

### 28.4. Przed wdrożeniem w placówce

- [ ] Zdefiniowano cel kliniczny i populację.
- [ ] Oceniono dokumentację regulacyjną.
- [ ] Sprawdzono testy zewnętrzne.
- [ ] Oceniono podgrupy i kalibrację.
- [ ] Przeprowadzono ocenę ryzyka.
- [ ] Zatwierdzono przepływ pracy.
- [ ] Przeszkolono użytkowników.
- [ ] Przygotowano procedurę awaryjną.
- [ ] Ustalono monitoring i audyt.
- [ ] Ustalono zasady aktualizacji i wycofania.

---

## 29. Najczęstsze błędy i sposoby ich ograniczania

| Błąd | Skutek | Sposób ograniczenia |
|---|---|---|
| Traktowanie wyniku jako diagnozy | Nadmierna pewność | Nadzór kliniczny i weryfikacja |
| Podział danych na poziomie obrazów zamiast pacjentów | Przeciek danych | Podział grupowy |
| Brak testu zewnętrznego | Słaba przenoszalność | Test w niezależnych ośrodkach |
| Ocena wyłącznie accuracy | Ukrycie błędów w klasie rzadkiej | Czułość, swoistość, PPV, NPV, PR-AUC |
| Brak kalibracji | Błędna interpretacja ryzyka | Analiza kalibracji |
| Ignorowanie podgrup | Nierówna jakość opieki | Audyt skuteczności i błędów |
| Używanie modelu poza przeznaczeniem | Nieprzewidywalne ryzyko | Kontrola populacji i wskazań |
| Brak monitorowania po wdrożeniu | Niewykryty dryf | Nadzór ciągły |
| Automatyczne zaufanie do mapy cieplnej | Fałszywe poczucie wyjaśnienia | Ocena stabilności i ograniczeń |
| Wprowadzanie danych pacjenta do publicznego modelu | Naruszenie poufności | Zatwierdzone środowisko i minimalizacja |
| Brak procedury wycofania | Przedłużone używanie wadliwego systemu | Plan awaryjny |
| Brak zapisu wersji | Niemożność odtworzenia wyniku | Rejestr wersji i audyt |

---

## 30. Słownik pojęć i skrótów

| Termin | Znaczenie |
|---|---|
| AI / SI | Sztuczna inteligencja |
| ML | Uczenie maszynowe |
| DL | Uczenie głębokie |
| CNN | Sieć konwolucyjna |
| RNN | Rekurencyjna sieć neuronowa |
| Transformer | Architektura wykorzystująca mechanizm uwagi |
| NLP | Przetwarzanie języka naturalnego |
| LLM | Duży model językowy |
| TP | Prawdziwie dodatni wynik |
| FP | Fałszywie dodatni wynik |
| FN | Fałszywie ujemny wynik |
| TN | Prawdziwie ujemny wynik |
| PPV | Dodatnia wartość predykcyjna |
| NPV | Ujemna wartość predykcyjna |
| ROC-AUC | Pole pod krzywą ROC |
| PR-AUC | Pole pod krzywą precyzja–czułość |
| F1 | Średnia harmoniczna precyzji i czułości |
| Dice | Miara nakładania się masek |
| IoU | Intersection over Union |
| SHAP | Metoda przypisywania wkładu cech do wyniku modelu |
| Grad-CAM | Metoda wizualizacji obszarów istotnych dla sieci konwolucyjnej |
| Drift | Zmiana rozkładu danych lub zależności w czasie |
| Leakage | Przeciek informacji między zbiorami |
| Reference standard | Rozpoznanie lub punkt odniesienia |
| External testing | Testowanie na niezależnym zbiorze |
| Calibration | Zgodność prawdopodobieństwa z częstością zdarzeń |
| Human oversight | Nadzór człowieka |
| MDR | Rozporządzenie UE w sprawie wyrobów medycznych |
| RODO / GDPR | Ogólne rozporządzenie o ochronie danych |
| AI Act | Rozporządzenie UE w sprawie sztucznej inteligencji |

---

## 31. Podsumowanie

Sztuczna inteligencja może wspierać diagnostykę neurologiczną poprzez analizę obrazów, sygnałów, mowy, ruchu i danych klinicznych. Jej użyteczność zależy jednak od właściwie zdefiniowanego celu, jakości i reprezentatywności danych, niezależnego testowania, kalibracji, monitorowania po wdrożeniu oraz prawidłowego włączenia do pracy zespołu.

Najważniejsze zasady praktyczne:

1. Najpierw określ pytanie kliniczne, dopiero potem wybieraj algorytm.
2. Sprawdź przeznaczenie, populację, dane wejściowe i wersję systemu.
3. Oceniaj czułość, swoistość, wartości predykcyjne, kalibrację i konsekwencje błędów.
4. Wymagaj testowania zewnętrznego i analizy podgrup.
5. Nie utożsamiaj predykcji z przyczynowością.
6. Nie utożsamiaj wyjaśnienia modelu z dowodem prawdziwości wyniku.
7. Zachowuj nadzór człowieka i możliwość powrotu do standardowego procesu.
8. Monitoruj dryf, aktualizacje, alarmy i incydenty.
9. Chronić dane zdrowotne i stosować narzędzia zatwierdzone przez organizację.
10. W stanach nagłych pierwszeństwo ma bezpieczeństwo pacjenta i właściwa ścieżka kliniczna.

Wartość technologii mierzy się nie liczbą parametrów modelu ani atrakcyjnością demonstracji, lecz wiarygodną poprawą jakości opieki, bezpieczeństwa, dostępności i wyników ważnych dla pacjenta.

---

## 32. Bibliografia i źródła naukowe oraz regulacyjne

Poniższe źródła dobrano z uwzględnieniem wytycznych metodologicznych, organizacji międzynarodowych, instytucji regulacyjnych i badań dotyczących zastosowań neurologicznych. Przed wykorzystaniem w procedurze placówki należy sprawdzić aktualność dokumentu, wersję prawa i lokalne wymagania.

### 32.1. Wytyczne dotyczące badań AI i oceny modeli

1. Collins GS, Moons KGM, Dhiman P, Riley RD, Beam AL, Van Calster B, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. BMJ. 2024;385:e078378. [https://doi.org/10.1136/bmj-2023-078378](https://doi.org/10.1136/bmj-2023-078378)
2. Sounderajah V, Guni A, Liu X, Collins GS, Karthikesalingam A, Markar SR, et al. The STARD-AI reporting guideline for diagnostic accuracy studies using artificial intelligence. Nat Med. 2025;31:3283–3289. [https://doi.org/10.1038/s41591-025-03953-8](https://doi.org/10.1038/s41591-025-03953-8)
3. Tejani AS, Klontzas ME, Gatti AA, Mongan JT, Moy L, Park SH, Kahn CE Jr, et al. Checklist for Artificial Intelligence in Medical Imaging (CLAIM): 2024 Update. Radiol Artif Intell. 2024;6(4):e240300. [https://doi.org/10.1148/ryai.240300](https://doi.org/10.1148/ryai.240300)
4. Liu X, Rivera SC, Moher D, Calvert MJ, Denniston AK; CONSORT-AI and SPIRIT-AI Working Group. Reporting guidelines for clinical trial reports for interventions involving artificial intelligence: the CONSORT-AI Extension. BMJ. 2020;370:m3164. [https://doi.org/10.1136/bmj.m3164](https://doi.org/10.1136/bmj.m3164)
5. Cruz Rivera S, Liu X, Chan AW, Denniston AK, Calvert MJ; SPIRIT-AI and CONSORT-AI Working Group. Guidelines for clinical trial protocols for interventions involving artificial intelligence: the SPIRIT-AI Extension. BMJ. 2020;370:m3210. [https://doi.org/10.1136/bmj.m3210](https://doi.org/10.1136/bmj.m3210)
6. EQUATOR Network. Reporting guidelines for health research. [https://www.equator-network.org/](https://www.equator-network.org/)

### 32.2. Etyka, nadzór i dobre praktyki

7. World Health Organization. Ethics and governance of artificial intelligence for health: WHO guidance. Geneva: WHO; 2021. [https://www.who.int/publications/i/item/9789240029200](https://www.who.int/publications/i/item/9789240029200)
8. International Medical Device Regulators Forum. Good machine learning practice for medical device development: guiding principles. IMDRF/AIML WG/N88 FINAL:2025. [https://www.imdrf.org/documents/good-machine-learning-practice-medical-device-development-guiding-principles](https://www.imdrf.org/documents/good-machine-learning-practice-medical-device-development-guiding-principles)
9. U.S. Food and Drug Administration, Health Canada, Medicines and Healthcare products Regulatory Agency. Transparency for Machine Learning-Enabled Medical Devices: Guiding Principles. [https://www.fda.gov/medical-devices/artificial-intelligence-enabled-medical-devices/transparency-machine-learning-enabled-medical-devices-guiding-principles](https://www.fda.gov/medical-devices/artificial-intelligence-enabled-medical-devices/transparency-machine-learning-enabled-medical-devices-guiding-principles)
10. U.S. Food and Drug Administration. Artificial Intelligence-Enabled Medical Devices. [https://www.fda.gov/medical-devices/software-medical-device-samd/artificial-intelligence-enabled-medical-devices](https://www.fda.gov/medical-devices/software-medical-device-samd/artificial-intelligence-enabled-medical-devices)
11. U.S. Food and Drug Administration. Clinical Decision Support Software – guidance and Digital Health Policy Navigator. [https://www.fda.gov/medical-devices/digital-health-center-excellence](https://www.fda.gov/medical-devices/digital-health-center-excellence)

### 32.3. Zastosowania w neurologii

12. Jiang B, Pham N, van Staalduinen EK, Liu Y, Nazari-Farsani S, Sanaat A, et al. Deep Learning Applications in Imaging of Acute Ischemic Stroke: A Systematic Review and Narrative Summary. Radiology. 2025;315(1). [https://doi.org/10.1148/radiol.240775](https://doi.org/10.1148/radiol.240775)
13. Gomutbutra P, Krongsut S, Lott J. A Systematic Review and Meta-Analysis Evaluating the Clinical Impact and Accuracy of Artificial Intelligence in EEG for the Early Detection of Nonconvulsive Seizures. Neurodiagn J. 2025;65(3):173–196. [https://doi.org/10.1080/21646821.2025.2520094](https://doi.org/10.1080/21646821.2025.2520094)
14. Bai L, Litscher G, Li X. Epileptic Seizure Detection Using Machine Learning: A Systematic Review and Meta-Analysis. Brain Sci. 2025;15(6):634. [https://doi.org/10.3390/brainsci15060634](https://doi.org/10.3390/brainsci15060634)
15. Tautan AM, Andrei AG, Smeralda CL, Vatti G, Rossi S, Ionescu B. Unsupervised learning from EEG data for epilepsy: A systematic literature review. Artif Intell Med. 2025;162:103095. [https://doi.org/10.1016/j.artmed.2025.103095](https://doi.org/10.1016/j.artmed.2025.103095)
16. Franco A, Russo M, Amboni M, Ponsiglione AM, Di Filippo F, Romano M, et al. The Role of Deep Learning and Gait Analysis in Parkinson’s Disease: A Systematic Review. Sensors. 2024;24(18):5957. [https://doi.org/10.3390/s24185957](https://doi.org/10.3390/s24185957)
17. Hossain MA, Traini E, Amenta F. Machine Learning Applications for Diagnosing Parkinson’s Disease via Speech, Language, and Voice Changes: A Systematic Review. Inventions. 2025;10(4):48. [https://doi.org/10.3390/inventions10040048](https://doi.org/10.3390/inventions10040048)
18. De Rosa AP, Benedetto M, Tagliaferri S, Bardozzo F, D’Ambrosio A, Bisecco A, et al. Consensus of algorithms for lesion segmentation in brain MRI studies of multiple sclerosis. Sci Rep. 2024;14:21348. [https://doi.org/10.1038/s41598-024-72649-9](https://doi.org/10.1038/s41598-024-72649-9)
19. Gait assessment using wearable technologies in neurological disorders: a rapid umbrella review. 2025. [https://doi.org/10.1080/17582024.2025.2560775](https://doi.org/10.1080/17582024.2025.2560775)

### 32.4. Prawo i regulacje Unii Europejskiej

20. Rozporządzenie Parlamentu Europejskiego i Rady (UE) 2017/745 z dnia 5 kwietnia 2017 r. w sprawie wyrobów medycznych (MDR), tekst skonsolidowany dostępny w EUR-Lex. [https://eur-lex.europa.eu/eli/reg/2017/745/oj](https://eur-lex.europa.eu/eli/reg/2017/745/oj)
21. Medical Device Coordination Group. MDCG 2019-11 rev.1: Guidance on Qualification and Classification of Software under Regulations (EU) 2017/745 and 2017/746. June 2025. [https://health.ec.europa.eu/latest-updates/update-mdcg-2019-11-rev1-qualification-and-classification-software-regulation-eu-2017745-and-2025-06-17_en](https://health.ec.europa.eu/latest-updates/update-mdcg-2019-11-rev1-qualification-and-classification-software-regulation-eu-2017745-and-2025-06-17_en)
22. Rozporządzenie Parlamentu Europejskiego i Rady (UE) 2024/1689 z dnia 13 czerwca 2024 r. ustanawiające zharmonizowane przepisy dotyczące sztucznej inteligencji (AI Act), tekst skonsolidowany. [https://eur-lex.europa.eu/eli/reg/2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689)
23. Rozporządzenie Parlamentu Europejskiego i Rady (UE) 2026/1744 z dnia 8 lipca 2026 r. zmieniające przepisy dotyczące wdrażania zharmonizowanych zasad sztucznej inteligencji. [https://eur-lex.europa.eu/eli/reg/2026/1744/oj](https://eur-lex.europa.eu/eli/reg/2026/1744/oj)
24. European Commission. Navigating the AI Act – frequently asked questions. [https://digital-strategy.ec.europa.eu/en/faqs/navigating-ai-act](https://digital-strategy.ec.europa.eu/en/faqs/navigating-ai-act)
25. Rozporządzenie Parlamentu Europejskiego i Rady (UE) 2016/679 (RODO/GDPR). [https://eur-lex.europa.eu/eli/reg/2016/679/oj](https://eur-lex.europa.eu/eli/reg/2016/679/oj)

### 32.5. Materiały edukacyjne i źródła do dalszej nauki

26. Radiological Society of North America. CLAIM – Checklist for Artificial Intelligence in Medical Imaging. [https://pubs.rsna.org/page/ai/claim](https://pubs.rsna.org/page/ai/claim)
27. World Health Organization. Digital health and artificial intelligence resources. [https://www.who.int/health-topics/digital-health](https://www.who.int/health-topics/digital-health)
28. National Library of Medicine. PubMed – wyszukiwanie publikacji dotyczących AI w neurologii. [https://pubmed.ncbi.nlm.nih.gov/?term=artificial+intelligence+neurology](https://pubmed.ncbi.nlm.nih.gov/?term=artificial+intelligence+neurology)
29. European Commission. Medical devices – regulatory framework and guidance. [https://health.ec.europa.eu/medical-devices-sector_en](https://health.ec.europa.eu/medical-devices-sector_en)

---

## 33. Materiały uzupełniające i propozycje ćwiczeń

### 33.1. Ćwiczenie – krytyczna analiza publikacji

Wybierz publikację dotyczącą AI w neurologii i odpowiedz:
1. Jakie pytanie kliniczne postawiono?
2. Jak zdefiniowano populację?
3. Jak powstały etykiety referencyjne?
4. Czy podział danych zapobiegał przeciekowi?
5. Czy wykonano test zewnętrzny?
6. Jakie metryki podano?
7. Czy oceniono kalibrację?
8. Czy przedstawiono wyniki w podgrupach?
9. Czy model porównano z praktyką kliniczną?
10. Czy wykazano poprawę wyników ważnych dla pacjenta?

### 33.2. Ćwiczenie – macierz błędów

Dla wybranego zastosowania wypisz:
- możliwy fałszywie dodatni wynik;
- możliwy fałszywie ujemny wynik;
- konsekwencje dla pacjenta;
- sposób wykrycia błędu;
- procedurę eskalacji;
- osobę odpowiedzialną.

### 33.3. Ćwiczenie – ocena przeznaczenia

Porównaj trzy systemy: narzędzie edukacyjne, narzędzie administracyjne i oprogramowanie analizujące MRI w celu wspomagania rozpoznania. Dla każdego określ funkcję, użytkownika, dane, możliwe konsekwencje błędu i potrzebę oceny regulacyjnej.

### 33.4. Ćwiczenie – audyt sprawiedliwości

Zaprojektuj analizę skuteczności w grupach wiekowych, według płci, języka, ośrodka i rodzaju urządzenia. Określ, które różnice mogą mieć znaczenie kliniczne, jak uniknąć nadinterpretacji małych prób i jakie działania należy podjąć, gdy model działa gorzej w określonej grupie.

### 33.5. Proponowane materiały wizualne

- Schemat przepływu danych: akwizycja → kontrola jakości → model → wynik → weryfikacja człowieka → decyzja kliniczna.
- Macierz pomyłek dla klasyfikacji.
- Wykres ROC i krzywa precyzja–czułość.
- Wykres kalibracji.
- Przykład maski segmentacji MRI z korektą eksperta.
- Przykład sygnału EEG z artefaktem i oznaczeniem fragmentu do weryfikacji.

Materiały demonstracyjne powinny być pozbawione danych identyfikujących pacjenta albo wykorzystywać dane syntetyczne, których ograniczenia są jawnie opisane.

---

## 34. Uwagi końcowe dla prowadzącego zajęcia

Podczas zajęć warto unikać prezentowania sztucznej inteligencji jako technologii nieuchronnie zastępującej personel medyczny. Najbardziej użyteczne dydaktycznie jest pokazanie całego łańcucha: pytanie kliniczne, dane, model, błąd, weryfikacja i decyzja. Uczestnicy powinni ćwiczyć nie tylko odczyt wyniku, ale również rozpoznawanie sytuacji, w których wynik jest niewiarygodny.

Zalecany przebieg warsztatu:
1. krótki wykład o typach zadań i metrykach;
2. analiza przykładowego obrazu lub sygnału;
3. porównanie wyniku algorytmu z oceną eksperta;
4. obliczenie PPV i NPV dla różnych częstości choroby;
5. dyskusja o błędach i stronniczości;
6. ćwiczenie dokumentowania wersji modelu;
7. symulacja sytuacji alarmowej i procedury awaryjnej.

Ocena uczestnika powinna premiować krytyczne myślenie, bezpieczeństwo pacjenta, umiejętność komunikowania niepewności i ochronę danych. Nie należy oceniać kompetencji wyłącznie na podstawie zapamiętania nazw algorytmów lub architektur sieci.

Technologia jest narzędziem służącym człowiekowi. Jej właściwe użycie wymaga rzetelności, pokory wobec niepewności, odpowiedzialności i szacunku dla godności pacjenta.

# 11.2. Automatyzacja laboratoryjna w diagnostyce hormonalnej

*Materiał dydaktyczny do recenzji diagnosty laboratoryjnego i lekarza. Wszystkie dane są syntetyczne. Nie wykonujemy pobrania, oznaczeń ani obsługi rzeczywistych analizatorów.*

## Cele

Po zajęciach uczestnik wyjaśnia przebieg zautomatyzowanego oznaczenia hormonalnego, odróżnia analizator immunochemiczny od LC-MS/MS, identyfikuje źródła błędów i oblicza podstawowe wskaźniki jakości. Potrafi rozpoznawać sytuacje, w których raport wymaga wyjaśnienia przez laboratorium. Nie zatwierdza wyników klinicznych, nie ustala rozpoznania i nie zaleca modyfikacji terapii.

## 1. Proces i znaczenie automatyzacji

Automatyzacja umożliwia powtarzalny przepływ wielu próbek, kontrolę identyfikacji, dokumentowanie kolejnych zdarzeń oraz szybsze przekazywanie danych. Nie usuwa błędów początkowych; może je nawet powielać w dużej serii. WHO wyróżnia etap przedanalityczny, analityczny i poanalityczny, które wymagają odrębnych kontroli [1–2].

| Etap | Przykładowa funkcja systemu | Ryzyko i odpowiedź jakościowa |
|---|---|---|
| Zlecenie | Import z systemu laboratoryjnego LIS | Błędne przypisanie testu; weryfikacja identyfikacji |
| Przyjęcie | Odczyt kodów, rejestracja czasu | Identyfikator nieczytelny; nie zgadywać zgodności |
| Przygotowanie | Sortowanie, dzielenie i transport próbek | Niewłaściwy typ materiału, stabilność, zanieczyszczenie |
| Oznaczenie | Automatyczny pomiar i kontrola odczynników | Zmiana serii, interferencja, awaria |
| Kontrola | Ocena materiałów kontrolnych, flagi aparatu | Odrzucona kontrola; przekazanie do odpowiedzialnego personelu |
| Raport | Przesył danych do LIS i autoryzacja | Jednostka, zakres, niezgodność metadanych |

```mermaid
flowchart TD
 A["Zlecenie i identyfikacja"] --> B["Przygotowanie materiału"]
 B --> C["Oznaczenie"]
 C --> D["Kontrola jakości"]
 D --> E{"Kryteria spełnione?"}
 E -->|Tak| F["Autoryzacja przez uprawniony personel"]
 E -->|Nie| G["Wyjaśnienie niezgodności według SOP"]
 G --> D
```

Opis diagramu: od zlecenia do autoryzacji przechodzi się przez udokumentowane etapy kontroli. Rzeczywiste procedury określa laboratorium; schemat jest ćwiczeniem, nie instrukcją obsługi.

## 2. Immunochemia i LC-MS/MS

Metody immunochemiczne wykorzystują swoiste oddziaływanie antygenu z przeciwciałem. Zależnie od konstrukcji testu sygnał może rosnąć albo maleć wraz ze stężeniem analitu. Nie należy przenosić mechanizmu jednego testu na inny. Do ograniczeń należą reaktywność krzyżowa, wpływ składu próbki, przeciwciała interferujące i w niektórych systemach nadmiar biotyny. FDA opisuje możliwość zarówno zawyżania, jak i zaniżania wyników zależnie od zasady oznaczenia [3].

LC-MS/MS łączy rozdział chromatograficzny z selektywną analizą masową. Jest przydatna w oznaczaniu wybranych steroidów, zwłaszcza gdy znaczenie ma rozróżnienie substancji podobnych strukturalnie. Wymaga jednak właściwej walidacji, odniesienia metrologicznego, kontroli matrycy, sprawdzania stabilności i odpowiedniego przygotowania personelu. Nie każda metoda LC-MS/MS jest dokładniejsza od każdego testu immunochemicznego; zależy to od analitu i sprawności metody. CDC stosuje referencyjne metody HPLC-MS/MS dla całkowitego testosteronu i estradiolu w programie standaryzacji [4–5].

| Cecha | Immunochemia | LC-MS/MS |
|---|---|---|
| Podstawa pomiaru | Rozpoznawanie immunologiczne | Rozdział i analiza masy/jonów |
| Zaleta | Duża przepustowość wielu rutynowych testów | Selektywność dla odpowiednio zwalidowanych analitów |
| Ograniczenia | Zależne od testu zakłócenia immunochemiczne | Efekt matrycy, wymagania walidacji i kalibracji |
| Porównanie wyników | Metoda i populacja referencyjna mają znaczenie | Nie zakładać zamienności bez danych porównawczych |

## 3. Pracownia A: kontrola jakości na danych fikcyjnych (25 minut)

Dane w jednostkach umownych: materiał kontrolny ma średnią docelową 100, odchylenie standardowe 4. Dla potrzeb zadania przyjmujemy fikcyjną regułę zatrzymania serii, jeśli pojedyncza kontrola przekracza ±3 SD. Nie jest to uniwersalna reguła zatwierdzania wyników klinicznych.

| Kontrola | Wynik | Odchylenie od średniej | z | Decyzja w ćwiczeniu |
|---|---:|---:|---:|---|
| A | 96 | −4 | −1 | W granicach badanej reguły |
| B | 108 | +8 | +2 | W granicach badanej reguły; obserwuj trend |
| C | 114 | +14 | +3,5 | Zatrzymać symulowaną serię, udokumentować |
| D | 100 | 0 | 0 | W granicach, nie unieważnia automatycznie C |

Wzór: z = (wynik − średnia docelowa)/SD. Współczynnik zmienności przy średniej 100 i SD 4 wynosi 4%. Oba wskaźniki opisują wybrane właściwości kontroli, a nie trafność diagnozy. Po wyniku C nie wolno wielokrotnie powtarzać kontroli aż do uzyskania dogodnej wartości bez analizy przyczyny. WHO zaleca udokumentowane postępowanie w razie niepowodzenia kontroli [2,6].

## 4. Pracownia B: analiza różnic między metodami (25 minut)

Syntetyczny zestaw porównawczy: wartość odniesienia 80, metoda A 88, metoda B 76. Różnica względna A: (88−80)/80 ×100% = +10%; B: (76−80)/80 ×100% = −5%. Wynik pojedynczej próbki nie wystarczy do udowodnienia przewagi metody. Do oceny potrzebne są odpowiednio dobrane próbki, zakresy stężeń i kryteria dla danego analitu. Nie należy wykorzystywać liczbowych przykładów jako dopuszczalnych progów dla rzeczywistych badań.

Drugi przykład: 240 z 250 raportów zostało przekazanych bez flagi technicznej. Odsetek wynosi 96%; pozostałe 10/250 = 4%. Brak flagi nie dowodzi braku błędu. Karta porównania powinna zawierać identyfikację metody, jednostki, rodzaj matrycy, datę kalibracji, kontrolę jakości, ograniczenia oraz status konsultacji.

## 5. Pracownia C: sześć zdarzeń niezgodnych (30 minut)

| Zdarzenie fikcyjne | Rozpoznanie i właściwy kolejny krok |
|---|---|
| Materiał nie ma zgodnego identyfikatora | Nie zgadywać przypisania; zgłosić do laboratorium zgodnie z SOP. |
| Wyniki tarczycowe są niezgodne z obrazem klinicznym, osoba stosuje biotynę | Zgłosić możliwą interferencję; laboratorium i lekarz ustalają weryfikację; nie odstawiać samodzielnie preparatów. |
| Zmiana odczynnika powoduje przesunięcie kontroli | Nie akceptować bez wyjaśnienia; sprawdzić dokumentację zmiany i kontrolę przez uprawniony personel. |
| LC-MS/MS ma flagę związaną z matrycą | Nie traktować wyniku jako prawidłowego wyłącznie ze względu na nazwę metody. |
| Raport ma zmienione jednostki po transmisji | Porównać źródłowe metadane, przekazać do autoryzowanego wyjaśnienia. |
| W dużej serii powtarza się niezgodność identyfikacyjna | Wstrzymać w symulacji propagację danych, ustalić zasięg i przekazać odpowiedzialnym osobom. |

W rzeczywistej opiece nie należy opóźniać pomocy osobie w nagłym stanie zagrożenia z powodu oczekiwania na powtórne oznaczenie. Decyzje podejmują właściwi profesjonaliści.

### 5.1. 🧩 Identyfikowalność: zlecenie, materiał źródłowy, porcja pochodna i wynik

**Cele warsztatu:** odtworzenie pochodzenia raportu na podstawie fikcyjnych identyfikatorów; rozróżnienie liczby zdarzeń pobrania od liczby materiałów, porcji, odczytów i dokumentów; prześledzenie zakresu niezgodności bez zgadywania tożsamości. Czas 75 minut. Materiał dydaktyczny to papierowe koperty i karty opisujące abstrakcyjne obiekty, bez biologii, urządzeń, programowania, danych pacjentów i wykonywania badań. Poniższe czynności są pracą z dokumentacją modelową, nigdy instrukcją pobierania, dzielenia czy przetwarzania materiałów. Nie inicjujemy autoryzacji lub korekty rzeczywistych wyników.

#### A. Teoria: dlaczego jeden identyfikator nie wystarcza?

Automatyzacja laboratorium może przyspieszać przekazywanie informacji i wykonywanie oznaczeń, jednak nie jest tożsama z możliwością odtworzenia ich historii. Niezawodność informacji wymaga powiązania dokumentów z właściwym zdarzeniem i obiektem źródłowym. W podręczniku WHO dotyczącym zarządzania jakością laboratoryjną podkreślono potrzebę śledzenia materiałów w przebiegu procesu oraz zachowania powiązania porcji pochodnych z pierwotnym materiałem. Nie wynika z tego, że jedno badanie zawsze odpowiada jednemu pojemnikowi, jednemu pomiarowi i jednemu wydrukowi. Te poziomy są odmienne.

Przydatnym źródłem terminologii jest standard wymiany danych HL7 FHIR, w wersji R4B dotyczący zasobu Specimen. W definicjach wyróżniono między innymi identyfikator materiału, identyfikator nadawany w laboratorium, powiązanie ze źródłowym materiałem, zdarzenie pobrania i identyfikację pojemnika. W ramach kursu odwołujemy się do tej różnicy pojęciowej, nie do implementacji interfejsu. Standard nie świadczy automatycznie o tym, że dany ośrodek prawidłowo stosuje wszystkie pola, a poprawność dokumentacji medycznej nie jest wyłącznie kwestią formatu elektronicznego. Osoby pracujące z wynikiem powinny rozumieć jego pochodzenie także wtedy, gdy raport jest papierowy.

Wyobraźmy sobie pięć niezależnych pytań: **czego zażądano, kiedy zaistniało zdarzenie, z czego pochodzi materiał, jaki odczyt faktycznie dokonano, co potem udokumentowano?** Zlecenie odpowiada na pierwsze. Zdarzenie opisuje wykonanie czynności w czasie. Materiał źródłowy oraz ewentualne porcje pochodne to kolejne obiekty wymagające identyfikacji, a odczyt to zdarzenie związane z konkretnym oznaczeniem. Raport jest dokumentem zawierającym treść i status odczytu; może mieć korektę lub kopię. W niektórych procesach jeden dokument zbiera wiele odczytów, w innych kilka dokumentów odnosi się do jednego odczytu. Sama liczba wydruków nie jest więc właściwym licznikiem materiałów ani zdarzeń.

Porcja pochodna (aliquot) jest częścią lub pochodną materiału źródłowego w odpowiednio opisanym procesie. Dwie porcje mogą wskazywać na to samo źródło, mimo różnych identyfikatorów przypisanych każdej z nich. Nie muszą być jednak równoważne dla dowolnego celu, ponieważ właściwości materiału i jego historia, warunki badania, metoda oraz ograniczenia mają znaczenie. Nie wykorzystujemy tutaj tej relacji do planowania żadnego rzeczywistego postępowania laboratoryjnego. Interesuje nas wyłącznie semantyka dokumentacji.

Powtórne oznaczenie tej samej porcji, odczyt innej porcji tego samego źródła i oznaczenie materiału pochodzącego z następnego zdarzenia są różnymi typami obserwacji. Mogą odpowiadać na odmienne pytania dotyczące zmienności. Dwa wyniki powstałe z jednego źródła mogą mieć wspólne ograniczenia wcześniejszego etapu, nawet jeśli zostały uzyskane oddzielnie. Nie należy traktować ich jako dwóch całkowicie niezależnych obserwacji biologicznych. Nie oznacza to również, że oba muszą być identyczne. Właściwy opis mówi, na którym poziomie stwierdzono powtórzenie.

#### B. Papierowy model pochodzenia

Prowadzący przygotowuje trzy rodzaje kart: E oznaczające zdarzenia, S oznaczające obiekty źródłowe i P oznaczające porcje pochodne. Następnie uczniowie otrzymują oddzielne karty R reprezentujące odczyty oraz K reprezentujące dokumenty. Symbole nie przedstawiają realnych materiałów. Zalecamy rozdzielenie typów kart za pomocą tekstu oraz kształtu obramowania, a nie samego koloru, aby zabawa była dostępna również wtedy, gdy uczestnik nie rozróżnia barw.

Na karcie zdarzenia E1 zapisano, że dotyczy obiektu S1. Na kartach porcji P1 i P2 wskazano S1 jako wspólne źródło; z P1 powstał modelowy odczyt R1, z P2 odczyt R2. Raport K1 zawiera R1, a raport K2 zawiera R2. Dokument K1a jest kopią K1. Gdy przesuniemy kartę K1a w inne miejsce, liczba odczytów się nie zmieni. Gdy tworzymy nowe oznaczenie R3 dla P1 w zabawie papierowej, zmienia się liczba umownych odczytów, ale nie liczba źródeł. Zmiana treści karty K1 nie tworzy nowej porcji. Rozdzielenie poziomów jest przydatne do rozliczeń procesu jakościowego, ponieważ pozwala podać prawdziwy mianownik.

**Mermaid – schemat pochodzenia, nie implementacja systemu:**

```mermaid
flowchart LR
A["Zlecenie O1"] --> B["Zdarzenie E1"]
B --> C["Material S1"]
C --> D["Porcja S1a"]
C --> E["Porcja S1b"]
D --> F["Odczyt R1"]
E --> G["Odczyt R2"]
F --> H["Raport V1"]
G --> I["Raport V2"]
H --> J["Kopia V1"]
K["Porcja bez potwierdzonego zrodla"] --> L["Brak przypisania"]
```

**Tekst równoważny:** jedno zlecenie O1 wiąże się z E1 i materiałem S1. Źródło S1 ma dwie porcje S1a i S1b, które w modelu prowadzą do odczytów R1 i R2, a następnie do raportów V1 i V2. Kopia V1 pozostaje tą samą treścią źródłową, nie nowym odczytem. Osobna porcja bez potwierdzonego źródła nie może zostać przypisana na podstawie podobieństwa dat lub wyniku.

#### C. Rozwiązany przykład: ile tak naprawdę istnieje obserwacji?

Poniższa tabela jest zamkniętym modelem. Identyfikatory są wymyślone, wszystkie liczby są umownymi punktami. W kolumnie „źródło” znak zapytania oznacza brak udokumentowanego powiązania, nie dodatkowe źródło.

| Dokument | Zdarzenie | Źródło | Porcja | Odczyt | Umowne punkty i status |
|---|---|---|---|---|---|
| K1 | E1 | S1 | P1 | R1 | 18, pierwotny |
| K1a | E1 | S1 | P1 | R1 | 18, kopia K1 |
| K2 | E1 | S1 | P2 | R2 | 19, pierwotny |
| K3 | E1 | S1 | P1 | R3 | 18, oddzielny odczyt w modelu |
| K4 | E2 | S2 | P3 | R4 | 15, pierwotny |
| K5 | ? | ? | P4 | R5 | 18, pochodzenie nieustalone |
| K4a | E2 | S2 | P3 | R4 | 15, korekta opisu kolumny |

Na początku można policzyć siedem dokumentów. Są to siedem pozycji archiwalnych; dwa z nich, K1a i K4a, nie oznaczają dodatkowego odczytu. Odczytów jest pięć: R1–R5. Cztery mają powiązanie ze znanym źródłem i zdarzeniem, piąty nie. Istnieją dwa potwierdzone źródła oraz cztery identyfikatory porcji, z których trzy mają udokumentowane źródło, a dla P4 brak relacji. Nie można twierdzić, że istnieją trzy źródła, gdyż nie wiemy, czy nieustalona P4 pochodzi z S1, S2 czy innego obiektu. Nie można też przypisać P4 do S1 z tego powodu, że umowna liczba wynosi 18.

Ile dokumentów odnosi się do E1 lub E2? Dokładne przeliczenie wykazuje sześć: K1, K1a, K2, K3, K4 i K4a. To 6/7 dokumentów z udokumentowanym zdarzeniem, ale nie 6/7 odczytów z potwierdzonym zdarzeniem. Druga miara to 4/5. Wśród unikatowych porcji udokumentowane pochodzenie mają 3/4. Wartości tych wskaźników są różne, choć opisują tę samą tabelę. Nie mówią o poprawności analitycznej wszystkich oznaczeń. Odzwierciedlają jedynie kompletność wybranych powiązań w ćwiczeniu. Jeśli prowadzący doda następne dwie kopie K1, zmieni się wskaźnik oparty na dokumentach, ale nie wskaźnik oparty na odczytach czy porcjach.

Teraz w modelu pojawia się adnotacja, że powiązanie S1 wymaga wyjaśnienia. Potencjalnie dotyczy to P1 i P2, trzech odczytów R1–R3 i czterech dokumentów K1, K1a, K2, K3. Nie jest to dowód, że wszystkie ich wartości są błędne; wyznacza jedynie udokumentowany zasięg relacji źródłowej. R5 pozostaje osobną niewyjaśnioną pozycją, nie wolno włączać go do grupy na podstawie wartości 18 ani wykluczać z możliwego związku, którego nie zbadano. W realnej opiece ustalenie zakresu i właściwych działań należy do odpowiedzialnego laboratorium.

#### D. Karta audytu dokumentu i komunikacja

Na formularzu papierowym umieść odrębne pola: nazwa obiektu, jego identyfikator, źródło powiązania, identyfikator nadrzędny, daty dokumentacji i zdarzeń, wersja, status, podstawy niepewności i planowany adresat pytania. Zachowuj zarówno zapis pierwotny, jak i zmiany w dokumentacji. Kolejnego czytelnika nie powinno obciążać odgadywanie, czy wpis jest wynikiem nowego pomiaru, powtórnej analizy, zmiany jednostki, korekty opisu czy zwykłą kopią. W przypadku niepewnej tożsamości obiektu pisz „niepotwierdzone”, a nie „prawdopodobnie takie samo” bez źródła. Nie uzupełniaj pustego pola na podstawie podobieństwa numerów.

Przy analizie automatyzacji warto unikać utożsamiania szybkości procesu z bezpieczeństwem. Duża liczba dokumentów przekazanych w krótkim czasie nie dowodzi kompletnego łańcucha pochodzenia. Status „dostarczony” nie musi oznaczać „zweryfikowany”, a status „zarejestrowano” nie musi oznaczać, że odczyt wykonano. Każda miara powinna mieć jawną definicję mianownika i granice zakresu. W rzeczywistej sytuacji nie wolno samodzielnie zmieniać zatwierdzonych danych ani powiązań po to, aby poprawić wskaźnik. W warsztacie ćwiczymy odczyt dokumentacji i eskalację wątpliwości; nie uruchamiamy aplikacji laboratoryjnych.

#### E. Zadania samodzielne

1. Obiekt Z ma dwa potomne identyfikatory A i B. A prowadzi do dwóch odczytów, B do jednego. Każdy odczyt ma jeden raport, z pierwszego raportu wykonano dwie kopie. Podaj liczby źródeł, porcji, odczytów i dokumentów. Czy pięć dokumentów oznacza pięć zdarzeń?
2. Zbiór zawiera osiem unikatowych porcji, sześć ma udokumentowaną relację źródłową. Trzy nieprzypisane dokumenty dotyczą dwóch pozostałych porcji. Jak obliczyć wskaźnik kompletności porcji? Dlaczego nie odejmujemy trzech od ośmiu?
3. Pojawiła się korekta daty wydruku, lecz identyfikator odczytu jest stały. Jak zachować oba wpisy? Czy nowsza data oznacza nowe badanie?
4. Raport X i Y zawierają 20 punktów. X przypisano do obiektu A, Y nie ma udokumentowanego źródła. Czy równość liczb wystarcza do przypisania Y? Ułóż zdanie dokumentujące ograniczenie.
5. Obiekt S ma trzy porcje. Dwie zawierają potwierdzoną relację do S, trzecia ma opis „możliwa relacja, do wyjaśnienia”. W modelowym audycie pojawia się problem dotyczący S. Jak opisać zakres potwierdzony i możliwy bez łączenia ich w jedną liczbę pewnych przypadków?

**Klucz:** 1. Jedno źródło, dwie porcje, trzy odczyty, pięć dokumentów; liczba zdarzeń źródłowych nie rośnie przez kopiowanie. 2. 6/8 = 75%; trzy dokumenty nie są trzema unikatowymi porcjami. 3. Zachować obie wersje z informacją o korekcie; data wydruku nie potwierdza nowego badania. 4. Nie; „Y zawiera tę samą wartość co X, brak potwierdzenia pochodzenia i podstaw do powiązania”. 5. Dwie porcje z udokumentowaną relacją oraz jedna z relacją niepotwierdzoną; potencjalny zakres szerszy niż potwierdzony, nie dowód błędu wszystkich trzech.

**Rubryka (10 pkt):** po dwa punkty za każde zadanie, jeden za właściwy licznik/status i jeden za uzasadnienie. Za zgadywanie powiązania lub zmianę rzeczywistego wyniku nie przyznajemy punktów za bezpieczeństwo. Uczestnik powinien umieć wyjaśnić oddzielnie kompletność dokumentacji i wiarygodność pomiaru.

#### F. 📚 Źródła i materiał międzynarodowy

- [WHO, Laboratory Quality Management System Handbook, rozdział 5](https://iris.who.int/bitstream/handle/10665/44665/9789241548274_eng.pdf?sequence=1) – podręcznik instytucjonalny, angielski; identyfikowalność porcji do obiektu źródłowego.
- [HL7 FHIR R4B – Specimen](https://www.hl7.org/fhir/R4B/specimen.html) – oficjalna dokumentacja pojęć, angielski; odróżnienie identyfikatorów, źródła i pojemnika. Czytamy opis, nie implementujemy systemu.
- [WHO Handbook – kopia w National Institute for Communicable Diseases, RPA](https://www.nicd.ac.za/wp-content/uploads/2019/10/Laboratory-Quality-Management-System-handbook-WHO.pdf#page=67) – angielski, ten sam podręcznik WHO udostępniony przez instytucję afrykańską, **nie niezależne drugie źródło dowodowe**.
- 🎬 [WHO LQSI series: Implementing a laboratory quality management system](https://www.youtube.com/watch?v=rl9vKY3FJUs) – WHO, 18.09.2017, angielski; publiczny materiał o celu systemu jakości, nie instrukcja techniczna. [Oficjalny katalog WHO](https://www.who.int/activities/strengthening-public-health-laboratory-services/videos) potwierdza datę i tytuł. Sprawdzono indeks i opis materiału; nie odtwarzano wideo ani nie weryfikowano licencji na reprodukcję.

Odsyłacze sprawdzono 25 grudnia 2026 r. Przed wykorzystaniem w praktycznym nauczaniu laboratoryjnym konieczna jest recenzja diagnosty laboratoryjnego i dostosowanie zakresu do kompetencji uczestników.


## 6. Dokumentacja i ocena

Karta zdarzenia: identyfikator syntetyczny, etap procesu, obserwacja, potencjalny wpływ, osoba odpowiedzialna, proponowana weryfikacja, status. Nie zawiera danych pacjenta. Ocena 0–2 pkt za: identyfikację etapów, obliczenia, rozróżnienie metod, rozpoznanie interferencji, prawidłową eskalację i zabezpieczenie danych. Próg 10/12 z zaliczonym bezpieczeństwem. Nie zastępuje szkolenia stanowiskowego ani uprawnień laboratoryjnych.

## Bibliografia

1. WHO. [Laboratory Quality Stepwise Implementation: Quality Management](https://extranet.who.int/lqsi/content/quality-management).
2. WHO. [Manual for organizing a national external quality assessment programme](https://www.who.int/publications/i/item/9789241549677). 2016.
3. FDA. [Testing for Biotin Interference in In Vitro Diagnostic Devices](https://www.fda.gov/media/127915/download). 2020.
4. CDC. [Steroid Hormones Standardization Programs](https://www.cdc.gov/clinical-standardization-programs/php/hormones/index.html). 2024.
5. CDC. [Hormones Reference Laboratory](https://www.cdc.gov/clinical-standardization-programs/php/hormones/hormone-reference-laboratory.html). 2024.
6. WHO. [Formulate and start monitoring internal quality controls](https://extranet.who.int/lqsi/content/formulate-and-start-monitoring-internal-quality-controls).

*Przed publikacją wymagana niezależna recenzja laboratoryjna i kliniczna oraz próba importu Moodle.*

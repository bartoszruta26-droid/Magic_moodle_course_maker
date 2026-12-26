# 11.9. Big Data i integracja danych w endokrynologii

> Materiał dydaktyczny do niezależnej recenzji klinicznej, informatycznej i prawnej. Wszystkie dane w tabelach są wymyślone. Nie należy pobierać dokumentacji rzeczywistych pacjentów ani używać tych ćwiczeń do podejmowania decyzji diagnostycznych, terapeutycznych lub finansowania świadczeń.

## 11.9.1. Cele, wyposażenie i plan zajęć

Po zajęciach uczestnik potrafi zaplanować mały rejestr badawczy z jednoznacznym pytaniem, powiązać wyniki laboratoryjne z raportem obrazowym i dokumentacją genetyczną, zidentyfikować błędne jednostki, duplikaty i różnice czasu pomiaru oraz przedstawić ograniczenia wynikające z braków danych i selekcji populacji.

Przygotować arkusz kalkulacyjny offline z poniższymi sztucznymi danymi, słownik zmiennych, dostęp do publicznej dokumentacji standardów i papierową kartę audytu. Czas: 120 minut. Nie łączyć ćwiczenia z produkcyjnym systemem medycznym. Nie wysyłać dokumentacji zdrowotnej do usług zewnętrznych, w tym do czatów.

## 11.9.2. Od dużego zbioru do odpowiedzi na pytanie kliniczne

Duża liczba rekordów nie jest równoznaczna z wysoką jakością danych. W endokrynologii jeden pacjent może mieć wiele wyników w tym samym dniu (np. test dynamiczny), odmienne metody laboratoryjne i kilka wizyt w różnych miejscach. Należy odróżnić liczbę wyników od liczby ludzi i liczbę wizyt od czasu obserwacji.

RWD (real-world data) obejmują informacje powstające przy zwykłym świadczeniu opieki, np. wyniki z dokumentacji, rejestry chorób, rozliczenia lub urządzenia cyfrowe. RWE (real-world evidence) jest dowodem uzyskanym poprzez metodologicznie właściwą analizę takich danych, a nie dowolnym plikiem wyników [1]. EMA zwraca uwagę na przydatność, jakość, plan badania i dobór populacji rejestru [2]. Dane z urządzeń konsumenckich nie stają się automatycznie pomiarami klinicznymi.

W przykładowym rejestrze kontroli czynności tarczycy pytanie może brzmieć: „Ile spośród kwalifikujących się fikcyjnych pacjentów miało udokumentowany wynik badania kontrolnego w ustalonym okresie?”. Nie jest to pytanie o skuteczność leczenia. Przed analizą ustalić kryteria kwalifikacji, datę indeksową, definicję zdarzenia, mianownik, koniec obserwacji i sposób postępowania z brakami.

## 11.9.3. Pracownia I: projekt słownika danych (25 min)

| Pole dydaktyczne | Definicja i kontrola |
|---|---|
| subject_id | Sztuczny identyfikator osoby; nie jest numerem PESEL |
| observation_id | Identyfikator wyniku wraz z systemem źródłowym |
| code | Kod rodzaju badania, w produkcji mapowany i zweryfikowany z terminologią, np. LOINC |
| specimen | Materiał, np. surowica, osocze, próbka moczu; nie łączyć różnych materiałów bez uzasadnienia |
| collection_time | Czas pobrania lub okres pomiaru ze strefą czasową, nie data wydruku |
| issued_time | Czas udostępnienia wersji wyniku |
| value, unit | Liczba oraz jej jednoznaczna jednostka; zachować oryginał |
| status | Wstępny, ostateczny, poprawiony lub błędnie wprowadzony |
| method, reference_interval | Metoda badania i właściwe dla niej, populacji oraz materiału granice |
| report_reference | Odnośnik do raportu, nie bezkrytyczne kopiowanie opisu |
| version, provenance | Źródło, wersja, czas i pochodzenie zmian |
| absent_reason | Przyczyna braku wartości; brak nie jest zerem |

Uczestnik wybiera pola konieczne dla pytania badawczego oraz uzasadnia odrzucenie zbędnych zmiennych. Przykładowo dla oceny kompletności wizyt kontrolnych numer telefonu nie jest potrzebny. Dla badań rzadkich chorób również małe komórki tabel i unikatowe konfiguracje danych mogą zwiększać ryzyko identyfikacji.

## 11.9.4. Pracownia II: walidacja i deduplikacja danych (35 min)

Wszystkie wartości są syntetyczne; nie są normami klinicznymi. Wartości po przeliczeniu służą wyłącznie ćwiczeniu informatycznemu. Przyjmujemy, że w tym przykładzie system A używa mIU/L dla TSH, a system B µIU/mL dla tego samego rodzaju badania i materiału.

| Wiersz | Osoba | Identyfikator źródłowy | Badanie | Pobranie | Wartość | Jednostka | Status |
|---|---|---|---|---|---|---|---|
| 1 | SYN01 | A-001 | TSH | dzień 1 08:00 | 2,4 | mIU/L | final |
| 2 | SYN01 | A-001 | TSH | dzień 1 08:00 | 2,4 | mIU/L | final |
| 3 | SYN02 | B-002 | TSH | dzień 2 07:40 | 3,2 | µIU/mL | final |
| 4 | SYN03 | A-003 | TSH | dzień 2 08:15 | brak | mIU/L | final |
| 5 | SYN04 | A-004 | TSH | dzień 3 08:20 | 2,0 | mIU/L | preliminary |
| 6 | SYN04 | A-004 | TSH | dzień 3 08:20 | 2,2 | mIU/L | corrected |
| 7 | SYN05 | B-005 | TSH | dzień 3 08:00 | 2,9 | brak | final |
| 8 | SYN06 | A-006 | kortyzol | dzień 3 08:00 | 300 | nmol/L | final |
| 9 | SYN06 | A-007 | kortyzol | dzień 3 08:30 | 450 | nmol/L | final |

Zadanie:

1. Ustalić klucz tożsamości zdarzenia: system i identyfikator źródłowy, z weryfikacją osoby, rodzaju badania i czasu pobrania. Nie deduplikować tylko według osoby i dnia.
2. Usunąć drugi identyczny import A-001 z widoku analitycznego, zachowując ślad importu. Nie usuwać pierwotnych danych.
3. Dla A-004 wybrać potwierdzoną wersję poprawioną, pozostawić historię wersji i nie uśredniać 2,0 z 2,2.
4. Rozpoznać brak wartości A-003 i brak jednostki B-005. Wstrzymać wykorzystanie tych wyników w obliczeniach; sprawdzić źródło.
5. Zachować A-006 i A-007 jako odrębne zdarzenia. Różnica 30 minut może wynikać z próby dynamicznej, ale brak kontekstu nie pozwala jej rozpoznać. Nie interpretować tej pary klinicznie.

### Obliczenia i odpowiedzi

- 9 wierszy wejściowych; po usunięciu jednego powtórnego importu i wybraniu jednej aktualnej wersji A-004 pozostaje 7 odrębnych obserwacji.
- Odsetek nadmiarowych wierszy: 2/9 × 100% = 22,22%. Tylko jeden z tych dwóch wierszy jest identycznym duplikatem; drugi to zastąpiona wersja.
- Liczba obserwacji TSH w aktualnym widoku wynosi 5, z czego 3 posiadają zarazem liczbę i jednostkę. Kompletność wartości i jednostki: 3/5 = 60%. Nie jest to kompletność całego rejestru ani odsetek pacjentów leczonych skutecznie.
- 1 µIU/mL odpowiada liczbowo 1 mIU/L: zarówno licznik, jak i mianownik różnią się tysiąckrotnie. Wynik 3,2 µIU/mL = 3,2 mIU/L. Przeliczenie nie gwarantuje porównywalności metod.
- Średnia arytmetyczna trzech poprawnie opisanych wartości TSH z ćwiczenia: (2,4 + 3,2 + 2,2)/3 = 2,6 mIU/L. Jest to opis sztucznej tabeli, nie średnia reprezentatywnej populacji ani cel leczenia.

## 11.9.5. Pracownia III: interoperacyjność (25 min)

FHIR R4 opisuje zasoby reprezentujące informacje medyczne [3]. W ćwiczeniu wynik laboratoryjny mapowany jest do Observation: kod badania, status, identyfikator, czas istotny klinicznie, wartość i jednostka. Raport obrazowy lub laboratoryjny może być powiązany przez DiagnosticReport. Nie utożsamiać daty udostępnienia raportu z datą badania. Dla obrazów zachować odsyłacz i metadane badania; dla danych genetycznych zachować m.in. wersję genomu referencyjnego, identyfikację wariantu, metodę i źródło interpretacji. Nie wnioskować o patogenności z samego wystąpienia wariantu.

UCUM umożliwia jednoznaczne kodowanie jednostek [4]. Kod rodzaju badania (np. LOINC) i kod jednostki to dwa odrębne elementy. Przed wdrożeniem uzgodnić wersję FHIR, profile krajowe, słownik kodów, jednostki i reguły walidacji. Przykładowe mapowanie poniżej nie jest pełną instancją FHIR ani dowodem interoperacyjności produkcyjnej.

| Pole wejściowe | Pole docelowe |
|---|---|
| Identyfikator zdarzenia | Observation.identifier |
| Kategoria i kod badania | Observation.code |
| Czas pobrania/pomiaru | Observation.effective[x] po potwierdzeniu znaczenia |
| Data wydania | Observation.issued |
| Wynik liczbowy | Observation.valueQuantity.value |
| Jednostka i jej kod | Observation.valueQuantity.unit, system, code |
| Przyczyna braku wyniku | Observation.dataAbsentReason, jeśli właściwa |
| Powiązanie z raportem | DiagnosticReport.result |

```mermaid
flowchart TD
 A[Laboratorium] --> D[Warstwa importu ze śladem pochodzenia]
 B[Raport obrazowy] --> D
 C[Raport genetyczny] --> D
 D --> E[Walidacja tożsamości, czasu, jednostek i wersji]
 E --> F{Czy rekord spełnia kryteria?}
 F -->|Tak| G[Zatwierdzony widok analityczny]
 F -->|Nie| H[Kolejka wyjaśnień, bez zgadywania]
 G --> I[Analiza zbiorcza z kontrolą prywatności]
```

Opis alternatywny: trzy źródła trafiają do warstwy importu, następnie rekordy przechodzą kontrolę. Niepewne dane są odseparowane od widoku zatwierdzonego. Żaden etap nie stawia rozpoznania klinicznego.


### 11.9.5.1. 🔗 Pułapka zwielokrotnienia podczas łączenia tabel: relacja, jednostka analizy i rekord bez pary

**Czas pracowni:** 90 minut. Dotychczasowy warsztat deduplikacji usuwa z widoku analitycznego wielokrotne importy tego samego wyniku. Teraz badamy inną sytuację: każde źródło może zawierać wyłącznie poprawne, unikatowe rekordy, a mimo to ich połączenie wytwarza więcej wierszy niż istniejących zdarzeń. Nie jest to błąd samej arytmetyki. Błąd powstaje w interpretacji tego, co znaczy wiersz po połączeniu. 

Wszystkie dalsze przykłady to papierowe karty fikcyjnego archiwum dydaktycznego. Litery A, B i C oznaczają teczki, nie pacjentów; L oznacza kartę obserwacji w abstrakcyjnym modelu, R raport tekstowy bez treści medycznej. Liczby Q to żetony katalogowe, których nie wolno utożsamiać ze stężeniem hormonu, wynikiem pomiaru ani progiem zdrowotnym. Nie uruchamiamy zapytań w systemie, nie pobieramy danych, nie budujemy oprogramowania i nie ingerujemy w rzeczywiste rejestry.

#### A. Teoria w pigułce: od wspólnej etykiety do rzeczywistej relacji

Ziarno tabeli oznacza jednostkę, którą reprezentuje jej pojedynczy wiersz. Ziarno może być pojedynczą kartą obserwacji, raportem zbiorczym albo relacją pomiędzy kartą a raportem. Przykładowo standard HL7 FHIR R4 przewiduje, że raport może mieć odwołania do wielu obserwacji [6–7]. Jest to realna ilustracja semantyczna: nie wystarczy wiedzieć, że dwie karty opisują wspólny obiekt, aby wiedzieć, czy jedna z nich jest źródłem drugiej. Nie wdrażamy tu standardu. Karty służą wyłącznie poznaniu pojęcia.

W relacyjnej teorii danych złączenie wewnętrzne zachowuje zgodne pary; złączenie z zachowaniem lewej strony dodaje również lewy rekord bez dopasowania, przy czym prawa część pozostaje pusta. Złączenie pełne zachowuje niepasujące rekordy obu stron [8]. Jeżeli powiązanie zdefiniowano za szeroko, złączenie może zwrócić każdą kombinację w ramach wybranego klucza. Nazwa złączenia nie rozstrzyga, czy łączymy sensowne obiekty.

| Termin | Znaczenie w ćwiczeniu | Błąd, którego unikamy |
|---|---|---|
| Jeden do jednego | Karta ma dokładnie jedną udokumentowaną parę | Uznanie podobnych liczb za dowód tożsamości |
| Jeden do wielu | Jedna teczka obejmuje kilka kart | Liczenie kopii atrybutu teczki jako kolejnych teczek |
| Wiele do wielu | Raport może odnosić się do wielu kart, a karta do wielu raportów | Porównanie wszystkich możliwych par bez uzasadnienia |
| Brak dopasowania | Nie znaleziono jawnej relacji w danym zbiorze | Uznawanie, że obiekt w rzeczywistości nie istnieje |
| Relacja jawna | Powiązanie zapisane przez identyfikator odniesienia | Zgadywanie powiązania według nazwy teczki |

![Infografika: trzy karty, dwa raporty, sześć par możliwych i trzy relacje udokumentowane](materialy/11_9_5_1_ziarno_i_relacje.svg)

~~~mermaid
flowchart LR
 A["L1: karta"] --> X["R1: raport"]
 B["L2: karta"] --> X
 C["L3: karta"] --> Y["R2: raport"]
 A -. "możliwe, lecz niepotwierdzone" .-> Y
 B -. "możliwe, lecz niepotwierdzone" .-> Y
 C -. "możliwe, lecz niepotwierdzone" .-> X
~~~

Opis: trzy pełne strzałki to udokumentowane związki. Trzy przerywane to kombinacje możliwe w rachunku, lecz bez potwierdzenia merytorycznego. Cała siatka ma sześć potencjalnych par; liczba par rzeczywiście opisanych wynosi trzy.

#### B. 🧩 Pracownia V: jedno archiwum, dwa różne pytania

Przygotuj trzy kartoniki z obserwacjami L1, L2, L3 i dwa z raportami R1, R2. Wszystkie należą do teczki A. L1 ma 6 żetonów, L2 10, L3 14. R1 jest oznaczony jako „komentarz I”, R2 jako „komentarz II”; oba napisy są fikcyjne i nie zawierają oceny biologicznej. W pierwszej rundzie osoba prowadząca nie ujawnia jawnych powiązań.

| Karta | Teczka | Q |
|---|---|---:|
| L1 | A | 6 |
| L2 | A | 10 |
| L3 | A | 14 |

| Raport | Teczka | Etykieta |
|---|---|---|
| R1 | A | komentarz I |
| R2 | A | komentarz II |

Zadanie: utwórz wszystkie pary na podstawie wspólnej teczki. Zapisz je kolejno: L1–R1, L1–R2, L2–R1, L2–R2, L3–R1, L3–R2. Sprawdź liczbę kart, raportów i par. Odpowiednio trzy, dwa i sześć. Każda para jest odrębnym wierszem, choć liczba źródłowych obserwacji jeszcze się nie zmieniła.

Suma Q przed połączeniem: 6+10+14=30. Suma Q po naiwnym złączeniu: 6+6+10+10+14+14=60. Nie powstało żadnych nowych żetonów w materiale źródłowym; każdą wartość policzono dwukrotnie. Dwie wartości 60 i 30 różnią się wyłącznie wskutek ziarna rachunku. Co ciekawe, średnia przed złączeniem wynosi 30/3=10, a po złączeniu 60/6=10. Równość średnich nie potwierdza poprawności relacji. To bardzo istotne, ponieważ ktoś może sprawdzić tylko średnią i nie zauważyć podwojenia sumy.

W drugim kroku prowadzący odsłania listę jawnych relacji: L1–R1, L2–R1 i L3–R2, zgodnie z infografiką. W tej sytuacji liczba udokumentowanych relacji wynosi trzy, ale liczba raportów nadal wynosi dwa. Zrób tabelę z trzema wierszami relacji i porównaj ją z pierwotną tabelą sześciu par. Zaznacz trzy nadmiarowe kombinacje. Nie usuwaj kart ani raportów; odrzuć wyłącznie niewykazane powiązania w tej konkretnej odpowiedzi.

**Rozwiązany zapis audytu:** „Teczka A ma trzy karty i dwa raporty. Na ich podstawie można rachunkowo zestawić sześć par, lecz trzy są wykazane w liście odwołań. Suma wartości Q w źródłowej tabeli kart wynosi 30. Suma 60 z tabeli wszystkich par podwójnie uwzględnia każdą kartę i nie odpowiada pytaniu o zawartość teczki”.

W trzecim kroku dodaj relację L1–R2 jako autentyczny wpis w fikcyjnej liście relacji. Teraz istnieją cztery udokumentowane pary. Czy suma Q z pełnych, poprawnie powiązanych wierszy jest właściwą sumą kart? Nie: 6+10+14+6=36. Tym razem nie popełniono błędu parowania. Po prostu jedna karta występuje w dwóch różnych raportach. Jeżeli pytanie dotyczy liczby wykorzystań kart w raportach, cztery to prawidłowy wynik. Jeżeli dotyczy sumy źródłowych kart, pozostaje 30. Uczestnik musi określić pytanie przed liczeniem, nie dopiero po zobaczeniu różnicy.

#### C. 📊 Pracownia VI: średnia ważona liczbą raportów

W dwóch kolejnych teczkach znajdują się unikatowe karty i raporty. Teczka B ma dwie obserwacje o Q=4 i Q=8 oraz trzy raporty. Teczka C ma dwie obserwacje o Q=20 i Q=24 oraz jeden raport. Wszystkie rekordy pozostają fikcyjne. Przyjmujemy, że błędny widok tworzy wszystkie pary w obrębie teczki.

| Teczka | Karty | Suma Q kart | Liczba raportów | Możliwe pary | Suma Q w parach |
|---|---|---:|---:|---:|---:|
| B | B1, B2 | 12 | 3 | 6 | 36 |
| C | C1, C2 | 44 | 1 | 2 | 44 |
| Razem | cztery karty | 56 | 4 | 8 | 80 |

Właściwa średnia źródłowa z czterech kart to 56/4=14 żetonów. Średnia z ośmiu wierszy po szerokim złączeniu to 80/8=10. Teczka B dostała trzy razy większą wagę na poziomie karty niż teczka C wyłącznie dlatego, że ma trzy raporty zamiast jednego. Nie jest to argument, iż zawartość B powinna być ważniejsza. Jest to mechaniczna cecha zbudowanego zbioru.

Przećwicz trzy odmienne pytania: 
1. Ile kart istnieje? Cztery.
2. Ile możliwych par powstaje przy łączeniu po teczce? Osiem.
3. Jaka jest przeciętna wartość na pojedynczą źródłową kartę? Czternaście.

Pytanie o średnią w wierszach par ma odpowiedź dziesięć. Nie jest błędem arytmetycznym, jeżeli podpis precyzyjnie mówi o wierszu pary. Jest błędem, gdy ktoś prezentuje ją jako średnią na kartę. W raporcie archiwum nawet odpowiedź policzona poprawnie może być nieprzydatna do zadanego pytania; zadaniem ucznia jest zauważenie tej różnicy.

Następnie pomyśl, co stałoby się po dodaniu drugiego raportu do C. Liczba kart i ich suma 56 nie zmieniłyby się. Widok wszystkich par miałby dziesięć wierszy, a suma Q wyniosłaby 36+88=124. Średnia widoku to 12,4. Ta liczba zmienia się wraz z liczbą raportów, chociaż wszystkie karty źródłowe są identyczne jak wcześniej. Jest to prosty test kontrolny: jeśli wskaźnik deklarowany jako cecha zbioru kart zmienia się tylko dlatego, że dołączono kopię raportu lub kolejny komentarz, należy ponownie ustalić jego ziarno.

W parach przygotujcie karteczkę „przed” i „po” z pięcioma polami: liczba unikatowych kart, liczba raportów, liczba par, suma na ziarnie kart, średnia na ziarnie kart. Wyniki w obu karteczkach powinny umożliwić odtworzenie, co rzeczywiście uległo zmianie. Nie oceniajcie żadnej teczki jako klinicznie lepszej lub gorszej. Liczby opisują wyłącznie książkę z żetonami.

#### D. 🗃️ Pracownia VII: brak pary a brak zdarzenia

Fikcyjna ewidencja zawiera cztery klucze teczek: D, E, F, G. Teczki D i E mają udokumentowane odniesienia do kart. F ma papierową teczkę bez dostępnej relacji. G jest raportem, którego klucz teczki nie występuje w bieżącym spisie. Dwa zbiory mają następujące wiersze:

| Spis teczek | Spis kart i odniesień |
|---|---|
| D | D–K1 |
| E | E–K2, E–K3 |
| F | brak dopasowania do F |
| brak G | G–K4 |

Połącz papierowe karty, zachowując tylko pary z obu stron. W wyniku są trzy wiersze: D–K1, E–K2, E–K3. Widok obejmuje tylko dwie teczki z trzech wejściowych. Gdyby ktoś zapytał, jaki odsetek teczek ma widoczną kartę na podstawie tak przygotowanego widoku, mógłby obliczyć 2/2=100%. Byłaby to odpowiedź o już wyselekcjonowanym zbiorze, nie o całej liście.

Zachowaj teraz wszystkie teczki z lewej strony, także F. Powstaną cztery wiersze: trzy pary oraz F z pustym prawym polem. Liczba teczek pozostaje trzy, z czego dwie mają wykazane powiązanie. Daje to 2/3, a nie 3/4. Trzy pary nie oznaczają trzech odrębnych teczek z pokryciem. Pustego pola przy F nie opisuj jako „zero kart w świecie”. Opisuj je jako „brak odnalezionej relacji w wykorzystanym zbiorze”. 

W pełnym zestawieniu dodatkowo zachowaj G–K4 ze znacznikiem „brak w spisie teczek”. Jest to wiersz prawostronny bez dopasowania, nie czwarta potwierdzona teczka z pierwotnej ewidencji. Karta K4 ma własną tożsamość w swoim źródle; nie dopisujemy jej do F tylko dlatego, że oba rekordy pozostają bez pary.

Przygotujcie notatkę dla redaktora: „Dwie z trzech teczek mają widoczną relację do karty. Jedna teczka nie ma dopasowania w bieżącym zbiorze, a jeden rekord kart nie znajduje odpowiednika w spisie teczek. Liczby opisują pokrycie informacyjne, nie faktyczne wykonanie czynności”. Potem zamień F na E w źródłowym odwołaniu bez zmiany identyfikatora K4. Przed przyjęciem zmiany zaznacz, że dotyczy relacji, a nie tożsamości samej karty. W ćwiczeniu nie wykonuje się modyfikacji żadnego istniejącego systemu.

#### E. 📝 Sześć zadań kontrolnych z kluczem

1. Dwie karty w teczce mają wartości Q=3 i Q=7. Teczka posiada cztery raporty. Oblicz liczbę wszystkich par i poprawną sumę na kartę. **Klucz:** osiem par, suma źródłowa dziesięć; suma w parach czterdzieści. 
2. W dwóch teczkach znajdują się po jednej karcie Q=8 i Q=20. Pierwsza ma trzy raporty, druga jeden. **Klucz:** średnia źródłowa 14, średnia par (3×8+20)/4=11. Oba wyniki mają inne ziarno i nie są zamienne.
3. Trzy karty są związane jawnie z dwoma raportami, przy czym pierwsza karta należy do obu, druga i trzecia po jednej relacji. **Klucz:** cztery relacje, trzy źródłowe karty, dwa raporty. Nie ma podstaw, aby usuwać obie relacje pierwszej karty.
4. Spis zawiera pięć teczek, z czego dwie posiadają trzy jawne pary, a trzy nie mają dopasowania. **Klucz:** pokrycie na teczkę 2/5, nie 3/5. Złączenie zachowujące tylko dopasowania ukryje trzy teczki.
5. Dwa źródła mają tę samą nazwę teczki, ale różne lokalne identyfikatory. **Klucz:** podobna nazwa nie dowodzi tożsamości. W ćwiczeniu relacja pozostaje nieustalona do czasu ujawnienia mapy identyfikatorów.
6. Zestawienie ma trzy karty o Q=6, 10, 14. Drugi raport zawiera odnośnik do L1, już powiązanej z pierwszym raportem. **Klucz:** liczba relacji rośnie, lecz liczba i suma kart się nie zmieniają. Średnia na kartę pozostaje 10.

Rubryka 12 pkt: po dwa punkty za rozpoznanie ziarna, poprawny rachunek sum, rozpoznanie zmiany wag, zachowanie wierszy bez pary, jawne odróżnienie relacji od kart i poprawny komentarz. Jeden punkt za niepełny rachunek z poprawnym opisem jednostki; zero za odpowiedź bez podstaw. Wynik jest oceną kompetencji pracy z papierowymi zbiorami, nie predyktorem kwalifikacji klinicznej.

#### F. 🎞️ Interaktywna infografika — storyboard H5P

Projekt dydaktyczny nieuruchomionego interaktywu. Oryginalny plik SVG powyżej przedstawia karty i relacje. Nie jest plikiem H5P ani dowodem działania animacji. Właściwy przyszły pakiet wymaga kompatybilnego typu zawartości i sprawdzenia dostępności.

| Ekran | Działanie ucznia | Sprzężenie zwrotne |
|---|---|---|
| Start | Odkryj trzy karty i dwa raporty. | Brak relacji nie oznacza braku kart. |
| 2 | Przesuń po siatce sześciu możliwości. | Sześć kombinacji nie jest sześcioma dowodami. |
| 3 | Odkryj trzy jawne krawędzie. | Krawędź oznacza związek, nie nową kartę. |
| 4 | Dodaj czwartą jawną relację i wybierz liczbę kart. | Nadal trzy. Liczba relacji rośnie. |
| 5 | Ujawnij wiersz teczki bez pary. | Mianownik obejmuje również teczkę bez relacji. |
| 6 | Wybierz poprawny podpis sumy i przeczytaj argumentację. | Suma na kartę różni się od sumy na parę. |

Alternatywa statyczna: listy w pracowniach V–VII zawierają wszystkie stany i odpowiedzi. Każdy etap ma być wywoływany świadomie przez użytkownika, nie automatycznym przesuwaniem. Wersja bez ruchu i z nawigacją klawiaturą powinna udostępniać te same stany i informacje zwrotne. Nie deklarujemy potwierdzonego renderowania, importu ani obsługi klawiatury bez próby w docelowym środowisku.

#### G. 🌍 Źródła i materiały multimedialne rozszerzenia

6. HL7, [FHIR R4 DiagnosticReport](https://www.hl7.org/fhir/R4/diagnosticreport.html), v4.0.1. Pole wyniku raportu jako odwołanie do obserwacji.
7. HL7, [FHIR R4 Observation](https://www.hl7.org/fhir/R4/observation.html), v4.0.1. Różne formy powiązań i grupowania elementów.
8. PostgreSQL, [Table Expressions: Joined Tables](https://www.postgresql.org/docs/18/queries-table-expressions.html), wydanie 18. Zasada parowania i zachowania elementów bez dopasowania; wykorzystywana konceptualnie, bez implementacji.

Multimedia, publiczne metadane zweryfikowane 26.12.2026:

- [CS50 SQL – Lecture 1 – Relating](https://www.youtube.com/watch?v=_2t18Hy9Z0Y), CS50/Harvard, USA, angielski, 2023-10-01. Według spisu treści rozdział o złączeniach rozpoczyna się 00:55:47. Opis deklaruje CC BY-NC-SA 4.0; nie kopiujemy materiału, link wystarcza.
- [Banco de Dados – SELECT – Exemplos de Consultas Variadas](https://www.youtube.com/watch?v=zH_OOP-clq0), UNIVESP, Brazylia, portugalski, 2024-02-16. Opis wykładu wskazuje na relacje między tabelami i złączenia.
- [SQL. JOIN implícito y tipos de JOIN](https://www.youtube.com/watch?v=T-IqU3pZ9wk), Universitat Politècnica de València, Hiszpania, metadane tytułu hiszpańskie, opis zawiera oznaczenie EN; rok około 2021/2022, dokładna data i język nagrania niepotwierdzone. Opis dotyczy typów złączeń i relacji źródeł.

Materiały są opcjonalne. Opisy i metadane dostępne w wyszukiwarce nie oznaczają zweryfikowanego odtworzenia, kompletności napisów ani uprawnienia do kopiowania treści, grafiki lub dźwięku. Nie wykorzystujemy nagrań w pliku ani żadnego chronionego materiału muzycznego. Diagram i papierowe dane są oryginalne.

## 11.9.6. Pracownia IV: epidemiologia cyfrowa i jakość dowodów (35 min)

W sztucznym rejestrze 120 osób spełnia kryteria obserwacji: 96 ma zarejestrowaną kontrolę, 24 nie ma informacji. Ośrodek A: 48/60, ośrodek B: 48/60. Wynik 80% oznacza udokumentowanie kontroli, a nie 80% osób z prawidłowym wynikiem. Brak danych może oznaczać badanie poza ośrodkiem, wyjazd, brak dostępu albo brak importu. Nie przypisywać jednej przyczyny bez dowodu.

W innej fikcyjnej obserwacji grupy korzystające z różnych metod leczenia mają różny wiek i nasilenie choroby. Proste porównanie wyników może być obciążone konfuzją ze wskazania, różnym czasem obserwacji lub selekcją pacjentów. Uczestnik wskazuje potrzebę protokołu, ustalonej definicji punktu końcowego, kontroli czynników zakłócających i analiz wrażliwości. Nie zaleca leczenia na podstawie tej demonstracji.

### Sześć sytuacji do omówienia

| Przypadek | Odpowiedź modelowa |
|---|---|
| Dwa laboratoria stosują różne metody TSH | Zachować metody i zakresy; nie scalać automatycznie tylko na podstawie jednostki. |
| Próbki kortyzolu mają ten sam dzień, lecz różną godzinę | Zachować odrębne pomiary i wyjaśnić kontekst. |
| Import starej wersji nadpisuje poprawiony wynik | Wstrzymać aktualizację; sprawdzić wersje i źródło. |
| Brak danych z jednej placówki | Opisać niekompletność; nie wpisywać zera. |
| Użytkownik próbuje eksportować listę pacjentów z identyfikatorami | Wstrzymać eksport; ocenić cel, podstawę prawną, uprawnienia i minimalizację. |
| Rzadki wariant w małej grupie pozwala rozpoznać osobę | Ograniczyć udostępnianie i skonsultować ryzyko identyfikacji; nie publikować tabeli bez oceny. |

## 11.9.7. Prywatność i kontrola odbioru

RODO, w szczególności art. 5, 6, 9, 32 i 35, wymaga oceny celu i podstaw przetwarzania, szczególnej ochrony danych zdrowotnych, właściwych środków bezpieczeństwa i w uzasadnionych przypadkach oceny skutków [5]. Sama pseudonimizacja nie jest anonymizacją. Rozdzielać uprawnienia do importu, korekty, analizy i publikacji. Przechowywać ślad dostępu i zmian zgodnie z ustalonymi zasadami; określić retencję, szyfrowanie, kopie bezpieczeństwa oraz obsługę incydentów. Nie przechowywać danych pacjentów w publicznym repozytorium. Projekt produkcyjny wymaga osobnego audytu i decyzji administratora danych.

Karta odbioru: poprawny słownik (3 pkt), deduplikacja i wersjonowanie (4), obliczenia (4), mapowanie (3), uzasadnienie ograniczeń analizy (3), bezpieczeństwo (3). Razem 20 pkt. Błąd krytyczny: publikacja danych rzeczywistych, automatyczna diagnoza, zmiana terapii, nieuzasadnione łączenie wyników lub traktowanie braku jako zera. W razie błędu powtórzyć ćwiczenie.

## Bibliografia (Vancouver)

1. Food and Drug Administration. Real-World Evidence. https://www.fda.gov/science-research/science-and-research-special-topics/real-world-evidence
2. European Medicines Agency. Guideline on registry-based studies. EMA/426390/2021. https://www.ema.europa.eu/en/scientific-guidelines/guideline-registry-based-studies
3. HL7 International. FHIR R4, Observation. v4.0.1. https://hl7.org/fhir/R4/observation.html
4. UCUM. Unified Code for Units of Measure. Specification. https://ucum.org/ucum
5. Parlament Europejski i Rada. Rozporządzenie (UE) 2016/679. https://eur-lex.europa.eu/eli/reg/2016/679

Źródła sprawdzono 25.12.2026. Materiał nie był walidowany z systemem klinicznym. Recenzja kliniczna, informatyczna, prawna i test importu Moodle pozostają otwarte.

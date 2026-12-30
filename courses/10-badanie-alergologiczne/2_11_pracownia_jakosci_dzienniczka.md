# 2.11. Dzienniczki — pracownia jakości danych

> Uzupełnienie praktyczne [rozdziału 2.11 w repozytorium (wersja odniesienia)](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/blob/32727703831704257f733b68b715bdf921feafd3/courses/10-badanie-alergologiczne/2_11_dzienniczki.md). Nie zastępuje jego treści. Materiał do recenzji alergologicznej; przykłady całkowicie fikcyjne. Nie stosujemy testów, nie prowokujemy ekspozycji i nie ustalamy leczenia.

## 1. Cel ćwiczenia i zakres

Dzienniczek pozwala uporządkować zgłaszane informacje w czasie, jednak forma rejestru nie gwarantuje prawdziwości ani kompletności jego pól. W praktycznym warsztacie kursant rozdziela dzień obserwacji, moment wprowadzenia danych, źródło oraz status wpisu. Nie interpretujemy stopnia nasilenia objawów ani wskazań do badań u rzeczywistej osoby. W razie nagłego zagrożenia życia lub zdrowia należy natychmiast wezwać odpowiednią pomoc (112/999), nie czekać na uzupełnienie dzienniczka ani na odpowiedź aplikacji.

## 2. Stacja A. Dni planowane i dni z odnotowanym wpisem

| Dzień | Status wpisu | Czas zapisania | Wniosek |
|---|---|---|---|
| 1 | Wypełniono | Tego samego dnia | Dane obecne, nie oceniono trafności |
| 2 | Brak zapisu | Nieustalony | Brak danych, nie wynik zerowy |
| 3 | Wypełniono | Następnego dnia | Zapis późniejszy, jawna chronologia |
| 4 | Częściowy | Tego samego dnia | Nie wszystkie pola potwierdzone |
| 5 | Wypełniono | Tego samego dnia | Dane obecne |

Trzy wpisy są kompletne (3/5 = 60%); wraz z częściowym cztery zawierają jakąś informację (4/5 = 80%). Pierwszy wskaźnik mierzy kompletność pełnych wpisów, drugi ich obecność. Żaden nie jest odsetkiem dni bez dolegliwości. Kursant zapisuje brakujące dane jawnie i nie uzupełnia ich przewidywaną wartością.

## 3. Stacja B. Wybór formy rejestru

W badaniu 87 dorosłych z alergicznym nieżytem nosa [1] porównano dzienniczki papierowe i elektroniczny system telefoniczny w układzie naprzemiennym; 72 osoby spełniły kryteria przebiegu zgodnego z protokołem. W analizie 10 080 sparowanych elementów informacji 94,44% było identycznych. Autorzy odnotowali różne udziały braków (papier 0,45%, system telefoniczny 4,12%). Wynik konkretnego rozwiązania z 2004 r. nie oznacza przewagi papieru nad każdą współczesną aplikacją. Użyteczność zależy od sposobu projektu, dostępności, przyjętej miary i warunków rejestrowania.

| Karta | Modelowy materiał | Odpowiedź wzorcowa |
|---|---|---|
| DA1 | 10 080 sparowanych zapisów nazwano 10 080 uczestnikami. | Rozdziel jednostki danych i osoby. |
| DA2 | 94,44% nazwano odsetkiem prawidłowych rozpoznań. | To zgodność informacji w parach. |
| DA3 | Papierowy wpis bez godziny nazwano potwierdzonym wpisem terminowym. | Zachowaj status nieustalony. |
| DA4 | Brak zapisu zastąpiono zerem. | Brak danych nie jest wynikiem. |
| DA5 | Wynik systemu z 2004 r. przypisano każdej nowej aplikacji. | Sprawdź zgodność warunków i technologii. |
| DA6 | Niedostępny formularz uznano za odmowę współpracy. | Rozpoznaj barierę, zaproponuj właściwą alternatywę. |

## 4. Stacja C. Metryka i samoocena

W zbiorze 14 syntetycznych planowanych dni dziesięć zawiera wpis, osiem podaje źródło, a siedem oba elementy. Policz odrębne udziały: 10/14≈71,4%, 8/14≈57,1%, 7/14=50%. Oba pola nie gwarantują poprawności treści. Ustal sposób neutralnego zaznaczenia niewiadomych.

```mermaid
flowchart TD
 A[Planowane dni] --> B[Status wpisu]
 B --> C[Źródło i czas]
 B --> D[Brak danych]
 C --> E[Metryka ograniczeń]
 D --> E
```

Alternatywa tekstowa: liczba dni planowanych, status wpisu, źródło, data i brakujące informacje. Schemat porządkuje dane, nie jest algorytmem klinicznym.

## 5. H5P

[H5P: cztery pola jakości dzienniczka](h5p/02_11_cztery_pola_jakosci_dzienniczka.h5p) — cztery klikalne pola, wybór czterech etapów, autorski GIF 4 klatki/3,2 s bez zapętlenia; trzy pytania decyzyjne z objaśnieniami. Alternatywa tekstowa: tabele i karty DA1–DA6. Po dwa punkty za poprawny mianownik, źródło, status, chronologię i neutralność opisu. Nie jest to test kliniczny. Pakiet content-only wymaga sprawdzenia bibliotek, importu, renderowania oraz dostępności w Moodle.

## 6. Stacja D. Regularność zapisów a skuteczność leczenia

W wieloośrodkowym badaniu obserwacyjnym @IT.2020 uwzględniono 815 osób (467 dorosłych i 348 dzieci) z sezonowym alergicznym nieżytem nosa w siedmiu krajach [2]. Średni planowany okres rejestracji wynosił 106 dni, a średni udział wypełnionych dni 75,2% (SD 21,2 punktu procentowego). Są to miary udziału w rejestracji, nie skuteczności leczenia. Wczesna regularność zapisu była związana z późniejszą regularnością; obserwacja nie dowodzi, że dowolne przypomnienie automatycznie poprawi wynik zdrowotny.

| Karta | Materiał do oceny | Rozwiązanie |
|---|---|---|
| DA7 | 467 dorosłych + 348 dzieci. | 815 uczestników; nie liczba dni. |
| DA8 | 75,2% nazwano odsetkiem osób wyleczonych. | To średnia kompletność dzienniczka, nie wynik leczenia. |
| DA9 | W fikcyjnym planie A: 9/10 wpisów; B: 30/60. | Średnia indywidualna (90% + 50%)/2 = 70%; łączny udział 39/70 ≈ 55,7%. Różne mianowniki. |
| DA10 | W ciągu tygodnia przerwa w rejestracji zbiegła się z awarią telefonu. | Zachowaj informację o barierze; nie przypisuj braku motywacji. |
| DA11 | Związek wczesnej i późniejszej kompletności nazwano dowodem skuteczności przypomnień. | Rozdziel obserwowane współwystępowanie od oceny interwencji. |
| DA12 | Kursant chce uzupełnić brakujące dni automatyczną średnią. | Nie przedstawiaj imputacji jako obserwacji; zachowaj oryginalny status. |

Ćwiczenie w parach: jedna osoba redaguje krótką metrykę jakości, druga sprawdza mianownik, okres obserwacji, udział braków, sposób agregacji i neutralność języka. Zamiast etykietować osobę jako niezdyscyplinowaną, zapisuje barierę techniczną, nieustaloną przyczynę albo jawny wybór rozmówcy. Nie przesyłamy danych identyfikujących do narzędzi demonstracyjnych. Weryfikacja jakości zapisu pozostaje odrębna od decyzji medycznej.

## 7. Stacja E. Dni obserwacji i osoby w rejestrze aplikacji

W badaniu MASK [3] zebrano informacje z aplikacji od 9122 użytkowników z 22 krajów, obejmujące 112 054 dni w latach 2016–2017. Projekt przekrojowy oparty na obserwacji rzeczywistego korzystania z aplikacji pozwalał analizować między innymi wyniki samoopisowe. Liczba dni nie jest liczbą osób. Jedna osoba może dostarczyć wiele zależnych od siebie wpisów, a użytkownicy aplikacji nie muszą odzwierciedlać całej populacji. Samo współwystępowanie zdarzeń w dokumentacji nie potwierdza związku przyczynowego; nie wyznaczamy na tej podstawie sposobu leczenia.

| Karta | Materiał do oceny | Rozwiązanie |
|---|---|---|
| DA13 | 112 054 dni opisano jako unikatowych pacjentów. | Jednostki obserwacji to dni i osoby. |
| DA14 | Każdy użytkownik miał tyle samo zapisów. | Średnia nie określa rozkładu liczby wpisów. |
| DA15 | Dni tej samej osoby uznano za niezależne osoby. | Uwzględnij powtarzane dane. |
| DA16 | Udział użytkowników aplikacji uogólniono na wszystkie osoby z alergią. | Zachowaj ograniczenia doboru. |
| DA17 | Brak wpisu oznacza brak zgłaszanego zdarzenia. | Pozostaw status niewiadomy. |
| DA18 | Współwystępowanie informacji uznano za dowód skuteczności leczenia. | Nie zastępuj badań przyczynowych obserwacją. |

**Ćwiczenie:** trzy fikcyjne osoby zapisały odpowiednio 2, 8 i 20 dni. Razem jest 30 dni obserwacji, średnio 10 na osobę. Jedna osoba dostarcza 20/30 = 66,7% dni, ale stanowi jedną trzecią uczestników. Wyjaśnij różne mianowniki. H5P pozostaje powiązany. Nie analizujemy danych rzeczywistych.

## 8. Stacja F. Dostępność danych a ocena doświadczenia użytkownika

Kvedarienė i wsp. [4] badali wdrożenie aplikacji MASK-air wśród 149 dorosłych osób na Litwie. Dane były dostępne dla 102 uczestników (68,4%), a 42 osoby wyraziły zgodę na podzielenie się opinią o aplikacji. Mediana czasu korzystania wynosiła 54 dni, przy odnotowanym zakresie 1–680 dni. Długość korzystania nie musi oznaczać, że wszystkie dni zawierają pełny wpis. Opinia o aplikacji nie jest automatycznie dowodem skuteczności leczenia. Autorzy opisują konkretne warunki organizacyjne, których nie należy bez sprawdzenia przenosić na inne populacje.

| Karta | Materiał do oceny | Rozwiązanie |
|---|---|---|
| DA19 | 149 osób uznano za osoby z kompletem danych. | Dane dostępne były dla 102. |
| DA20 | 42 opinie przypisano wszystkim użytkownikom. | Zachowaj podgrupę respondentów. |
| DA21 | Medianę 54 dni nazwano średnią arytmetyczną. | Rozróżnij statystyki. |
| DA22 | Okres używania utożsamiono z codziennymi wpisami. | Zachowaj miarę i zakres. |
| DA23 | Brak odpowiedzi nazwano negatywną oceną aplikacji. | Oznacz brak opinii. |
| DA24 | Wrażenia użytkownika uznano za zweryfikowaną poprawę kliniczną. | Rozdziel doświadczenie i stan zdrowia. |

**Ćwiczenie:** 102/149 ≈ 68,5%; 42/102 ≈ 41,2%. Różnice względem zaokrąglonych wartości w publikacji nie uzasadniają zmiany źródłowych liczebności. Wskaż osobno mianownik rekrutacji, dostępności danych i respondentów. Nie gromadzimy informacji rzeczywistych, H5P pozostaje powiązany.

## 9. Stacja G. Rekrutacja, użytkowanie i obserwacja

Polscy badacze Szylling i wsp. [5] zaprosili do badania aplikacji 198 dorosłych osób w wieku 20–44 lat z alergicznym nieżytem nosa. W abstrakcie podano 131 użytkowników, 67 osób, które zrezygnowały z używania aplikacji na etapie przyjęcia propozycji, oraz 163 wizyty kontrolne (liczba osób w obserwacji kontrolnej). Z samych tych liczebności nie można określić, ile użytkowników znalazło się na wizycie kontrolnej. Autorzy nie odnotowali wyróżniających cech użytkowników w analizowanej próbie; nie oznacza to identycznej dostępności aplikacji dla każdej osoby.

![Liczebności rekrutacji, użytkowania i wizyty kontrolnej](media/02_11_osoby_i_dni.svg)

*Wykres autorski, dane z abstraktu [5].* Alternatywa: 198 zaproszonych = 131 użytkowników + 67 odmów; 163 osoby na wizycie kontrolnej, nieustalone w tym zestawieniu nakładanie się z grupą użytkowników.

| Karta | Materiał do oceny | Rozwiązanie |
|---|---|---|
| DA25 | 163 nazwano liczbą użytkowników z pełnym dzienniczkiem. | Wizyta kontrolna nie oznacza kompletności dzienniczka. |
| DA26 | 131 osób nazwano 131 dniami obserwacji. | Rozdziel jednostki. |
| DA27 | 198 i 163 zsumowano jako niezależne osoby. | Wizyta dotyczy obserwacji tej samej rekrutacji. |
| DA28 | Brak wyróżniających cech uznano za dowód uniwersalnej dostępności. | Zachowaj zakres próby i niepewność. |
| DA29 | Opinię o aplikacji przedstawiono jako potwierdzone wyleczenie. | Rozdziel zadowolenie i wyniki kliniczne. |
| DA30 | Osobie bez wpisów automatycznie przypisano brak objawów. | Brak wpisu oznacz jako nieustalony. |

**Ćwiczenie:** 131/198 ≈ 66,2%, 163/198 ≈ 82,3%; to miary odmiennych zdarzeń. Nie odejmuj ich jako odsetka rezygnacji z leczenia. Wybierz neutralny sposób opisu brakujących informacji. H5P pozostaje powiązany.


## 10. Stacja H. Kontekst sezonowy i odrębne źródła danych

Badanie aerobiologiczne w Lublinie [6] opierało się na pomiarach pyłku bylicy z lat 2001–2022, z analizą zależności między parametrami sezonu a warunkami meteorologicznymi. W odrębnym opracowaniu z Wrocławia [7] analizowano sezony bylicy z lat 2002–2011, a moment ich rozpoczęcia zależał od roku oraz przyjętej metody wyznaczenia sezonu. Dane te opisują pomiary środowiskowe w określonych miejscach i okresach. Nie są indywidualnym pomiarem narażenia osoby prowadzącej dzienniczek. Kalendarz pylenia sam nie potwierdza przyczyny objawu ani wskazania do zmiany leczenia.

| Karta | Materiał do oceny | Rozwiązanie |
|---|---|---|
| DA31 | Lokalny pomiar w Lublinie przypisano osobie przebywającej w innej miejscowości. | Zachowaj zakres przestrzenny. |
| DA32 | Średni początek sezonu uznano za datę obowiązującą w każdym roku. | Rozdziel średnią i poszczególne lata. |
| DA33 | Rejestr objawów utożsamiono z pomiarem pyłku. | Są to odrębne źródła. |
| DA34 | Brak odczytu stacji zapisano jako zerową ekspozycję. | Oznacz brak pomiaru, nie wartość zerową. |
| DA35 | Sezon jednego rodzaju pyłku przypisano wszystkim roślinom. | Zachowaj nazwę badanej grupy. |
| DA36 | Zbieżność dat dwóch wpisów nazwano dowodem alergii. | Wniosek przyczynowy wymaga właściwej oceny. |

**Ćwiczenie:** zestaw trzy fikcyjne dni dzienniczka z abstrakcyjnym rejestrem środowiskowym. Oznacz zgodność daty, dostępność informacji i niewiadome. Nie odtwarzaj rzekomych aktualnych poziomów pyłku i nie stosuj progów klinicznych. H5P pozostaje powiązany.


## 11. Stacja I. Zmienność przestrzenna i okres obserwacji

Myszkowska i wsp. [8] analizowali sezony pylenia pięciu grup roślin (olsza, leszczyna, brzoza, trawy, bylica) w ośmiu lokalizacjach w Polsce w latach 2001–2020. Do oceny trendów temperaturowych użyto również dłuższego okresu 1961–2020. Autorzy opisali zmienność sezonów w przestrzeni i czasie oraz ich związki z warunkami meteorologicznymi. Nie jest to prognoza dla dzisiejszego dnia ani pomiar indywidualnej ekspozycji osoby prowadzącej dzienniczek. W analizie dokumentacyjnej ważne jest rozdzielenie okresu i zakresu obu zbiorów.

| Karta | Materiał do oceny | Rozwiązanie |
|---|---|---|
| DA37 | 60-letni zbiór temperatur opisano jako 60-letni zbiór pyłku. | Zachowaj osobne okresy obserwacji. |
| DA38 | Osiem lokalizacji nazwano ośmioma osobami. | Rozdziel miejsce pomiaru i uczestnika. |
| DA39 | Pomiar jednego taksonu przeniesiono na pozostałe. | Zachowaj grupę roślin. |
| DA40 | Związek z temperaturą nazwano pewną przyczyną objawu. | Rozdziel dane środowiskowe, relację i wniosek kliniczny. |
| DA41 | Historyczny trend przedstawiono jako aktualny odczyt stacji. | Nie zastępuj rzeczywistego odczytu danymi historycznymi. |
| DA42 | Brak danych z jednej stacji wypełniono nieoznaczoną średnią. | Oznacz brak oraz ewentualną metodę estymacji, nie twórz faktu. |

**Ćwiczenie:** w abstrakcyjnym modelu 8 lokalizacji × 5 grup × 20 sezonów daje 800 planowanych kombinacji, lecz nie jest to podana liczba kompletnych obserwacji badania. Przygotuj metrykę dwóch fikcyjnych rekordów obejmującą miejsce, datę, nazwę zmiennej i status dostępności. Nie wyznaczamy ekspozycji ani indywidualnych zaleceń. H5P pozostaje powiązany.

## 12. Stacja J. Liczba ziaren pyłku a ilość alergenu

Buters i wsp. [9] analizowali przez trzy kolejne lata dzienne dane z dziesięciu lokalizacji europejskich, zestawiając pomiary ziaren pyłku traw z ilością alergenu grupy 5. W badaniu średnie uwalnianie Phl p 5 wynosiło 2,3 pg na ziarno, a rozkład był zmienny (od mniej niż 1 do 9 pg między piątym a 95. centylem). Liczba ziaren i masa określonego alergenu mają odmienne znaczenie i jednostki. Autorzy wskazali zmienność zależną od miejsca, czasu i warunków środowiskowych; z samego odczytu stacji nie można odtworzyć rzeczywistej indywidualnej ekspozycji czy rozpoznania osoby. W ćwiczeniu nie obliczamy progów narażenia klinicznego.

| Karta | Materiał do oceny | Rozwiązanie |
|---|---|---|
| DA43 | Liczbę ziaren nazwano masą alergenu. | Oddziel wielkości z odmiennymi jednostkami. |
| DA44 | Średnią 2,3 pg przypisano każdemu ziarnu. | To wartość zbiorcza. |
| DA45 | Granice centylowe nazwano minimum i maksimum całej próby. | Nie są to te same miary rozkładu. |
| DA46 | Pomiar jednego alergenu uznano za pomiar wszystkich alergenów. | Zachowaj nazwę oznaczonej substancji. |
| DA47 | Dziesięć lokalizacji utożsamiono z dziesięcioma osobami. | Rozdziel jednostki. |
| DA48 | Wartość środowiskową przypisano indywidualnej dawce. | Nie wnioskuj o indywidualnej ekspozycji z samego pomiaru stacji. |

**Ćwiczenie:** przygotuj opis trzech fikcyjnych rekordów środowiskowych, zachowując nazwę właściwości, jednostkę, miejsce i okres. Ustal, czy wartości są porównywalne; nie obliczaj ekspozycji osoby i nie sugeruj leczenia. H5P pozostaje powiązany.

## 13. Stacja K. Trzy rejestry i regionalny kontekst

W opracowaniu [10] zestawiono dane o ziarnach pyłku, oznaczeniach dwóch alergenów (Bet v 1 i Phl p 5) oraz relacjach o objawach z czterech regionów europejskich w latach 2009–2011. Autorzy opisali regionalnie zróżnicowane związki pomiędzy ilością alergenu i obciążeniem objawami. Układ danych o pyłku i alergenach nie odtwarzał bezpośrednio całego układu zgłaszanych objawów. Wyniki nie pozwalają przypisać konkretnej osobie dawki, wywołać ekspozycji ani określić rozpoznania z dzienniczka. W pracowni zapisujemy wyłącznie powiązania między fikcyjnymi rekordami.

| Karta | Materiał do oceny | Rozwiązanie |
|---|---|---|
| DA49 | Cztery regiony wzięto za cztery osoby. | To jednostki przestrzenne. |
| DA50 | Dwa alergeny nazwano dwoma wszystkimi możliwymi czynnikami. | Zachowaj ograniczony zakres oznaczeń. |
| DA51 | Regionalny związek przedstawiono jako pewną przyczynę objawu jednostki. | Nie przenoś korelacji grupowej na indywidualne rozpoznanie. |
| DA52 | Rekord z innego roku wpisano jako współczesny pomiar. | Zachowaj datę i okres. |
| DA53 | Brak wpisu w dzienniczku nazwano zerowym obciążeniem. | Niewiadoma nie jest zerem. |
| DA54 | Zbieżność rejestrów ma wystarczyć do zmiany leków. | Decyzja kliniczna wymaga właściwej oceny. |

**Ćwiczenie:** w fikcyjnych 24 dniach 18 ma rejestr środowiskowy, 16 relację, 12 oba. Oba: 50%; tylko rejestr: sześć; tylko relacja: cztery; żadne: dwie. Określ, które dane są dostępne, bez szacowania indywidualnej ekspozycji. H5P pozostaje powiązany.

## 14. Stacja L. Okres sezonu a definicja operacyjna

Stanowisko EAACI z 2017 r. [11] zaproponowało definicje okresów ekspozycji na pyłek dla badań klinicznych immunoterapii alergenowej: sezon, okres szczytowy i wyodrębnione dni wysokiego pylenia. Autorzy wskazali, że trafność tych definicji jako standardów wymaga dalszego sprawdzania. W późniejszym opracowaniu [12] porównano różne sposoby określania sezonów, między innymi oparte na procentowym udziale zarejestrowanych wartości i na stężeniach. Pierwsze mogą służyć analizie retrospektywnej, gdy dostępne są dane z całego okresu, drugie mogą być przydatne w projektach prospektywnych. Wybór definicji zależy od celu, nie od dowolnego wypełnienia rubryki. Nie wyznaczamy klinicznych progów ekspozycji ani indywidualnych zaleceń.

| Karta | Materiał do oceny | Rozwiązanie |
|---|---|---|
| DA55 | Skonsultowaną definicję badawczą uznano za w pełni zwalidowaną normę kliniczną. | Rozdziel konsensus i sprawdzanie jego trafności. |
| DA56 | Analizę retrospektywną nazwano rzeczywistą prognozą. | Zachowaj dostępność danych w chwili analizy. |
| DA57 | Dwie definicje sezonu mają różne momenty początku. | Podaj metodę każdej, nie uśredniaj automatycznie. |
| DA58 | Cały sezon i wybrany podokres potraktowano jako tożsame. | Rozróżnij zakresy. |
| DA59 | Zmianę definicji w trakcie analizy pominięto w raporcie. | Zapisz wersję i datę zmiany. |
| DA60 | Indywidualny objaw nazwano wystarczającym dowodem początku sezonu w regionie. | Rozdziel relację osoby, rejestr oraz kryteria badania. |

### Stacja M. Dwa abstrakcyjne okresy porównania

Na potrzeby ćwiczenia przyjmujemy całkowicie fikcyjny rejestr liczby punktów w grze, niezwiązanej z pyleniem, zdrowiem ani ekspozycją. Plan A obejmuje osiem kolejnych dni, plan B cztery dni stanowiące część planu A. W planie A zebrano sześć wpisów, a w planie B wszystkie cztery. Stopień kompletności wynosi 75% i 100%. To nie oznacza, że wszystkie dni mają jednakowe zachowanie albo że w krótszym planie zebrano więcej danych ogółem.

Następnie na dwóch kartach metryki zachowaj cel, definicję okresu, wersję danych, dostępność wpisów i sposób raportowania braków. Porównaj możliwość obliczenia wskaźnika przed zakończeniem okresu oraz po jego zakończeniu. Wskazanie właściwej definicji wymaga znajomości celu badania i nie powinno być po cichu zmieniane po uzyskaniu wyniku.

**Kryteria oceny:** poprawne mianowniki, odrębne oznaczenia planu i faktycznych danych, zachowana chronologia oraz brak nieuprawnionego wniosku klinicznego. H5P pozostaje powiązany.

## Pracownia walidacji definicji sezonu w określonym regionie

Karatzas i wsp. [13] zestawili dane z czterech stanowisk monitorowania pyłków w Berlinie i Brandenburgii w latach 2014–2016 z zapisami dzienniczkowymi dotyczącymi objawów i stosowania leków. Autorzy stwierdzili związek między okresami zdefiniowanymi według kryteriów EAACI a obciążeniem objawami zgłaszanymi dla brzozy i traw. To ocena przydatności definicji sezonu w określonym kontekście, nie dowód przyczyny objawu u konkretnej osoby. Nie należy traktować czterech stanowisk jako czterech niezależnych populacji klinicznych ani wyznaczać indywidualnych zaleceń na podstawie samego kalendarza.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| JD1 | Cztery stanowiska nazwano czterema pacjentami. | Rozdziel jednostki. |
| JD2 | Trzy lata badania utożsamiono z aktualnym sezonem. | Zachowaj okres danych. |
| JD3 | Dziennik i stację uznano za tę samą właściwość. | Oddziel relację i pomiar środowiskowy. |
| JD4 | Korelację nazwano indywidualnym rozpoznaniem alergii. | Ogranicz wniosek do zakresu analizy. |
| JD5 | Dane regionalne przeniesiono na wszystkie miejsca. | Sprawdź reprezentatywność. |
| JD6 | Brak wpisu oznaczono jako brak objawów. | Zachowaj niewiadomą. |

**Ćwiczenie:** w 12 modelowych obserwacjach osiem ma oznaczenie stacji, 10 datę i siedem oba. Oba: 58,3%; tylko stacja: jedna; tylko data: trzy; żadne: jedna. Przygotuj notatkę o kompletności, nie szacując narażenia osoby. H5P pozostaje powiązany.


## Źródła

1. Quality of patient-reported outcome data captured using paper and interactive voice response diaries in an allergic rhinitis study: is electronic data capture really better? [PMID 15049397](https://pubmed.ncbi.nlm.nih.gov/15049397/), EN, odsyłacz do abstraktu, odczyt 30.12.2026.

2. Dramburg S i wsp. Early Detection of Lower Adherence to Long-Term e-Diary Recording. Clin Exp Allergy. 2026. [PMID 41578653](https://pubmed.ncbi.nlm.nih.gov/41578653/), DOI 10.1111/cea.70203, EN, opis publicznie dostępny, odczyt 30.12.2026.

3. Bédard A i wsp. Mobile technology offers novel insights into the control and treatment of allergic rhinitis: The MASK study. J Allergy Clin Immunol. 2019;144(1):135–143.e6. [PMID 30951790](https://pubmed.ncbi.nlm.nih.gov/30951790/), DOI 10.1016/j.jaci.2019.01.053. EN, abstrakt odczytano 30.12.2026.

4. Kvedarienė V i wsp. Mobile health app for monitoring allergic rhinitis and asthma in real life in Lithuanian MASK-air users. Clin Transl Allergy. 2022;12(9):e12192. [PMID 36178186](https://pubmed.ncbi.nlm.nih.gov/36178186/), DOI 10.1002/clt2.12192. EN, abstrakt odczytano 30.12.2026.

5. Szylling A, Samoliński B, Raciborski F i wsp. Factors that influence user adherence of the Mask-air® application. Clin Transl Allergy. 2025;15(4):e70054. [PMID 40229918](https://pubmed.ncbi.nlm.nih.gov/40229918/), DOI 10.1002/clt2.70054. EN, abstrakt odczytano 30.12.2026.

6. Global warming contributes to reduction in the intensity of Artemisia pollen seasons in Lublin, central-eastern Poland. [PMID 38940101](https://pubmed.ncbi.nlm.nih.gov/38940101/), EN, abstrakt odczytano 30.12.2026.
7. Types of Artemisia pollen season depending on the weather conditions in Wrocław (Poland), 2002–2011. [PMID 24503945](https://pubmed.ncbi.nlm.nih.gov/24503945/), EN, abstrakt odczytano 30.12.2026.

8. Myszkowska D, Kubik-Komar A, Piotrowicz K i wsp. Possible implications of the variability of the most allergenic plant pollen seasons in Poland. Sci Rep. 2026;16(1):6182. [PMID 41688478](https://pubmed.ncbi.nlm.nih.gov/41688478/), DOI 10.1038/s41598-026-36159-0. EN, abstrakt odczytano 30.12.2026.

9. Buters J, Prank M, Sofiev M i wsp. Variation of the group 5 grass pollen allergen content of airborne pollen in relation to geographic location and time in season. J Allergy Clin Immunol. 2015;136(1):87–95.e6. [PMID 25956508](https://pubmed.ncbi.nlm.nih.gov/25956508/), DOI 10.1016/j.jaci.2015.01.049. EN, abstrakt odczytano 30.12.2026.

10. First comparison of symptom data with allergen content (Bet v 1 and Phl p 5 measurements) and pollen data from four European regions during 2009–2011. Sci Total Environ. 2016;548–549:229–235. [PMID 26802351](https://pubmed.ncbi.nlm.nih.gov/26802351/), DOI 10.1016/j.scitotenv.2016.01.014. EN, abstrakt odczytano 30.12.2026. Parafraza autorska; ćwiczenia fikcyjne.

11. Pfaar O, Bastl K, Berger U i wsp. Defining pollen exposure times for clinical trials of allergen immunotherapy for pollen-induced rhinoconjunctivitis — an EAACI position paper. Allergy. 2017;72(5):713–722. [PMID 27874202](https://pubmed.ncbi.nlm.nih.gov/27874202/), DOI 10.1111/all.13092. EN, abstrakt odczytano 30.12.2026.
12. Defining Pollen Seasons: Background and Recommendations. [PMID 30374908](https://pubmed.ncbi.nlm.nih.gov/30374908/) · [pełny tekst](https://pmc.ncbi.nlm.nih.gov/articles/PMC6209030/). EN, abstrakt i dyskusja odczytane 30.12.2026. Parafrazy i autorskie ćwiczenie bez progów klinicznych.

13. Karatzas K, Katsifarakis N, Riga M i wsp. New European Academy of Allergy and Clinical Immunology definition on pollen season mirrors symptom load for grass and birch pollen-induced allergic rhinitis. Allergy. 2018;73(9):1851–1859. [PMID 29791010](https://pubmed.ncbi.nlm.nih.gov/29791010/), DOI 10.1111/all.13487. EN, abstrakt odczytano 30.12.2026. Parafraza autorska; scenariusz syntetyczny.

Niezależna recenzja i Moodle otwarte; cel rozbudowy 2500–3500 słów. Rozdział główny pozostaje nienaruszony.

# 3.6. Obciążenie tkanek

[Spis treści](course.md) · [Multimedia](media/03_06_rejestr.md) · [H5P](h5p/03_06_cztery_pola_obciazenia.h5p)

> Projekt do niezależnego przeglądu ortopedycznego, fizjoterapeutycznego i dydaktycznego. Uczymy się rozumienia pojęć na modelach abstrakcyjnych i fikcyjnej dokumentacji, nie wykonujemy prób obciążeniowych, pomiarów na ludziach, rozpoznawania przyczyn ani ustalania treningu czy terapii. Cel 2500–3500 słów.

## 3.6.1. Podstawy teoretyczne i anatomia kliniczna

Siła działająca na obiekt nie jest tożsama z naprężeniem wewnętrznym. W uproszczonym modelu jednorodnej próbki obciążanej osiowo średnie naprężenie jest ilorazem siły i pola przekroju, σ = F/A; odkształcenie względne oznacza zmianę długości podzieloną przez długość początkową, ε = ΔL/L₀ [1]. Naprężenie ma jednostkę Pa, odkształcenie jest bezwymiarowe. W zakresie liniowo sprężystym moduł sprężystości wiąże te wielkości. Tkanki są złożonymi materiałami biologicznymi, często nieliniowymi i zależnymi od kierunku oraz czasu, więc uproszczony model nie wystarcza do wyznaczania ich indywidualnej tolerancji.

W badaniu mechanicznym ścięgien stopy in vitro [2] rozróżniono cechy strukturalne, zależne między innymi od geometrii próbki, oraz materiałowe, które opisują jej odpowiedź po odniesieniu do wymiarów i odkształcenia. Dane z próbek nie stanowią norm dla osoby podczas ruchu. Przy odczytywaniu publikacji należy zapisać rodzaj tkanki, warunki badania i jednostki, a nie używać pojedynczych liczb jako zaleceń klinicznych.

| Wielkość | Typowa jednostka | Co opisuje | Granica |
|---|---|---|---|
| Siła | N | Oddziaływanie mechaniczne | Nie jest naprężeniem |
| Pole przekroju | m² lub mm² | Geometria modelu | Może być zmienne |
| Naprężenie | Pa lub MPa | Odniesienie siły do pola | Model uśredniony |
| Odkształcenie względne | bez jednostki, % | Zmianę względem długości początkowej | Nie jest samodzielnym kryterium klinicznym |

~~~mermaid
flowchart TD
 A[Siła i geometria] --> B[Naprężenie]
 C[Zmiana długości i długość początkowa] --> D[Odkształcenie]
 B --> E[Model materiału]
 D --> E
 E --> F[Zakres i ograniczenia interpretacji]
~~~

Alternatywa tekstowa: siła i geometria wyznaczają uśrednione naprężenie; zmiana długości odniesiona do początkowej wyznacza odkształcenie. Obie wielkości opisują model o ustalonych warunkach i ograniczeniach.

## 3.6.2. Procedura praktyczna, bezpieczeństwo i interpretacja

### Pracownia A. Sześć kart jednostek

| Karta | Modelowy materiał | Odpowiedź wzorcowa |
|---|---|---|
| OT1 | Siłę w niutonach nazwano naprężeniem. | Rozdziel zmienne i jednostki. |
| OT2 | Zmianę długości w milimetrach nazwano odkształceniem względnym. | Potrzebna długość odniesienia. |
| OT3 | Porównano podatność różnych kształtów bez geometrii. | Ustal warunki i przekrój modelu. |
| OT4 | Parametr in vitro nazwano prostym progiem bezpiecznego wysiłku. | Zachowaj granicę metody i nie wyznaczaj progu klinicznego. |
| OT5 | Brak wartości pomiarowej uznano za zerowe obciążenie. | Zachowaj brak. |
| OT6 | Dwa obiekty o różnym materiale uznano za identyczne ze względu na siłę. | Odróżnij siłę, właściwości materiału i geometrię. |

### Pracownia B. Obliczenia na modelu papierowym

Dwa fikcyjne materiały poddano tej samej abstrakcyjnej sile 10 N. Pole przekroju pierwszego modelu wynosi 5 mm², drugiego 10 mm². Średnie naprężenie wynosi odpowiednio 2 i 1 N/mm², czyli 2 i 1 MPa. Długości początkowe obu modeli wynoszą 100 mm, zmiany długości 1 i 3 mm; odkształcenia względne wynoszą 1% oraz 3%. To przykłady arytmetyczne na idealizowanych obiektach, bez wartości referencyjnej dla tkanek człowieka i bez instrukcji obciążania.

## 3.6.3. Przypadek kliniczny, dokumentacja i samoocena

Fikcyjna karta zawiera wyłącznie określenie „obciążenie większe niż wcześniej” bez jednostki ani daty. Uczestnik zapisuje niewiadome, nie wyprowadza diagnozy uszkodzenia. Przy autentycznych objawach odpowiednia ocena profesjonalna ma pierwszeństwo. Ocena karty: jednostki, metryka, rozróżnienie wielkości, ograniczenie modelu, bezpieczeństwo po dwa punkty. H5P obejmuje interaktywną infografikę, animację i trzy pytania; alternatywą jest tabela i karty OT1–OT6. Import i renderowanie wymagają pilotażu.


## 3.6.4. Pracownia C. Wielkości modelowe a parametry rzeczywistej tkanki

W badaniu Maganarisa i Paula [3] pięciu mężczyzn uczestniczyło w badaniu właściwości mechanicznych ścięgna mięśnia piszczelowego przedniego in vivo. Autorzy korzystali z danych o geometrii, momentach siły i przemieszczeniu struktur, aby wyznaczyć zależności między oszacowaną siłą, naprężeniem oraz odkształceniem. Opisali nieliniowe zależności między tymi zmiennymi. Obserwacja ta nie oznacza, że wszystkie tkanki człowieka mają identyczną charakterystykę mechaniczną. Niewielka próba i określona struktura ograniczają możliwość przeniesienia wyników. Odczytujemy metodę naukową na poziomie nazw wielkości, nie odtwarzamy procedury, nie wykorzystujemy opublikowanych obciążeń jako norm dla pacjenta.

Sztywność strukturalna jest opisywana przez zależność zmiany siły od przemieszczenia, np. w N/mm. Moduł sprężystości w modelu opisuje zależność naprężenia od odkształcenia względnego, zwykle w Pa. Dla nieliniowej zależności nachylenie może być inne w różnych zakresach. Zanim porówna się wyniki, trzeba sprawdzić, czy oba opisy odnoszą się do odpowiadających sobie zakresów i definicji, a także czy obciążenie i przemieszczenie są mierzone bezpośrednio czy szacowane.

| Karta | Modelowy materiał | Odpowiedź wzorcowa |
|---|---|---|
| OT7 | N/mm zapisano jako moduł sprężystości. | Rozdziel sztywność i moduł. |
| OT8 | Zależność nieliniową opisano jedną stałą dla wszystkich zakresów. | Zachowaj zakres wyznaczania nachylenia. |
| OT9 | Siłę oszacowaną z innych danych nazwano bezpośrednim pomiarem. | Wskaż metodę i charakter oszacowania. |
| OT10 | Pięciu uczestników uznano za reprezentację wszystkich pacjentów. | Wskaż ograniczenia populacji. |
| OT11 | Parametr ścięgna przypisano chrząstce. | Rozdziel tkanki i warunki odniesienia. |
| OT12 | Wynik publikacji wykorzystano do ustalenia obciążenia rehabilitacyjnego. | Nie wyznaczamy zaleceń klinicznych z ćwiczenia. |

W abstrakcyjnym modelu A zmiana siły o 6 umownych N odpowiada zmianie długości o 3 mm, a w B o 2 mm. Nachylenia odcinków wynoszą odpowiednio 2 i 3 N/mm. Nie są to dane ludzkich tkanek. Rachunek nie wyznacza modułu materiału bez dodatkowych danych geometrycznych. Uczestnik sporządza metrykę jednostek, źródła i ograniczeń, bez prób fizycznych. H5P pozostaje powiązany.


## 3.6.5. Pracownia D. Powtarzalność pomiaru a rzeczywista zmiana

Badanie powtarzalności oszacowań długości jednostki mięśniowo-ścięgnistej podczas chodu (PMID 34619612) obejmowało dziesięciu zdrowych dorosłych [4]. Autorzy porównali zmienność w obrębie sesji oraz między sesjami. W abstrakcie podano, że dla większości wielkości błąd wewnątrz sesji był mniejszy niż 2,2 mm, z wyjątkiem długości pęczków mięśniowych (3,1 mm); największy błąd między sesjami odnotowano dla absolutnych długości jednostki mięśniowo-ścięgnistej (5,6 mm). Są to miary zmienności właściwe tej metodzie, badanej populacji i warunkom. Nie są progami urazu, zmian klinicznie istotnych czy tolerowanego obciążenia. Nie należy też automatycznie utożsamiać miary rozproszenia powtórzeń z granicą wykrywalności zmiany indywidualnej.

| Karta | Modelowy materiał | Odpowiedź wzorcowa |
|---|---|---|
| OT13 | Błąd między sesjami nazwano błędem pojedynczego odczytu. | Ustalić, jakie powtórzenia i obserwacje składają się na miarę. |
| OT14 | Dane dziesięciu zdrowych osób przypisano wszystkim pacjentom. | Zachować charakterystykę próby i ograniczenie uogólniania. |
| OT15 | Raport zamienia długość bezwzględną na zmianę względem początku. | Rozdziel zmienne, nawet jeśli jednostki są takie same. |
| OT16 | Krótkie odchylenie w jednej sesji uznano za trwałą zmianę strukturalną. | Nie utożsamiać zmienności pomiaru z przebudową tkanek. |
| OT17 | Błąd w mm nazwano naprężeniem w MPa. | Wartości nie są porównywalne wymiarowo. |
| OT18 | Z opublikowanego błędu skonstruowano indywidualny próg rehabilitacyjny. | Nie stosować do decyzji klinicznych. |

### Stacja E. Rozróżnienie różnicy i niepewności

Fikcyjny, abstrakcyjny model ma dwa zapisane wyniki długości: 102 mm i 104 mm. Różnica wynosi 2 mm. Jeżeli nie podano warunków powtarzalności tej metody, nie można określić, czy różnica odzwierciedla zmianę modelu czy zmienność pomiarową. Nie wstawiaj do tej karty wartości błędu z obcego badania. Uczestnik sporządza metrykę wyniku: definicja zmiennej, jednostka, źródło, warunki porównania, niewiadome. Oceniający sprawdza poprawność arytmetyczną i zachowanie granic interpretacyjnych. Żadnych pomiarów fizycznych nie wykonujemy.

## 3.6.6. Pracownia F. Właściwości lokalne i reprezentacja przestrzenna

Götschi i wsp. [5] badali możliwość trójwymiarowego mapowania prędkości fali ścinającej (SWV) w ścięgnach. Wykorzystano fantom o znanych cechach oraz oceniono powtarzalność mapowania trzech rodzajów ścięgien u dziesięciu zdrowych ochotników. Autorzy opisali standardowy błąd pomiaru w zakresie 0,300–0,591 m/s w dwóch typach powtórzeń i stwierdzili przestrzenną zmienność prędkości wzdłuż badanych struktur. To badanie wykonalności technicznej, nie walidacja progu urazu u pacjentów. Prędkość fali ścinającej wyrażona w m/s nie jest tym samym co naprężenie w Pa ani sztywność całej struktury wyrażona w N/mm. W tkance niejednorodnej lub anizotropowej związek między mierzonym parametrem a właściwościami mechanicznymi zależy od przyjętego modelu. Nie stosujemy konwersji do wartości klinicznych i nie odtwarzamy protokołu badania.

| Karta | Modelowy materiał | Odpowiedź wzorcowa |
|---|---|---|
| OT19 | Wynik z fantomu przypisano żywej tkance. | Oddziel walidację techniczną od biologicznej. |
| OT20 | Zapis m/s nazwano naprężeniem. | Zachowaj definicję i jednostkę. |
| OT21 | Trzy rodzaje ścięgien utożsamiono z trzema niezależnymi grupami osób. | Sprawdź jednostkę obserwacji i powiązania. |
| OT22 | Jedną lokalną wartość rozciągnięto na całą strukturę. | Zachowaj odniesienie przestrzenne. |
| OT23 | Błąd standardowy pomiaru nazwano progiem bezpiecznego wysiłku. | Są to odrębne pojęcia. |
| OT24 | Wykonalność mapowania nazwano dowodem przewagi terapeutycznej. | Nie wyciągaj wniosków o efektach leczenia. |

W abstrakcyjnym modelu pole A ma trzy wartości 2, 4, 6 umownych jednostek, a pole B trzy wartości 4, 4, 4. Obie średnie to 4, lecz rozstępy wynoszą odpowiednio 4 i 0. Nie są to dane SWE. Wskaż, czego sama średnia nie ujawnia, i przygotuj metrykę przestrzenną fikcyjnej tablicy. Bez obciążania tkanek i pomiarów. H5P pozostaje powiązany.

## 3.6.7. Pracownia G. Powtarzalność zależy od sposobu porównania

Baumer i wsp. [6] ocenili powtarzalność elastografii fali ścinającej z wykorzystaniem fantomów i danych dziesięciu uczestników. Dwóch użytkowników gromadziło powtórzenia obrazów mięśnia i ścięgna nadgrzebieniowego. Pięć osób uczestniczyło również w powtórnej sesji po około dobie. W abstrakcie współczynniki korelacji wewnątrzklasowej (ICC) dla powtórzeń tego samego użytkownika przekraczały 0,87, a przy porównaniu użytkowników 0,73. Wyniki porównań między dniami różniły się zależnie od badanej tkanki i warunków aktywności. Nie należy przenosić liczbowego ICC z jednego rodzaju powtórzeń na inny. ICC zależy między innymi od rozproszenia badanej próby oraz konstrukcji analizy; nie ma jednostki długości ani siły. Wysokie ICC samo w sobie nie wyznacza wielkości błędu bezwzględnego ani skuteczności klinicznej metody.

| Karta | Modelowy materiał | Odpowiedź wzorcowa |
|---|---|---|
| OT25 | Wynik powtórzeń jednej osoby wykonującej pomiar przypisano różnym użytkownikom. | Odróżnij źródła zmienności. |
| OT26 | Pięć powtórnie zbadanych osób dodano do dziesięciu uczestników. | To podzbiór, nie dodatkowe osoby. |
| OT27 | ICC 0,87 opisano jako 87% trafności rozpoznania. | ICC nie jest miarą trafności diagnostycznej. |
| OT28 | Wynik fantomu nazwano skutecznością leczenia. | Fantom służy analizie właściwości pomiaru. |
| OT29 | Dwie wartości bez informacji o warunkach nazwano porównywalnymi. | Oznacz brakujące metadane; nie wnioskuj o zmianie tkanki. |
| OT30 | Z raportu powtarzalności utworzono zalecenie dotyczące obciążenia. | Zachowaj granice projektu badawczego. |

### Stacja H. Metadane serii

W modelowych danych cyfrowych 24 rekordy zawierają 17 oznaczeń sesji, 16 identyfikatorów fikcyjnego operatora i 12 obu pól. Kompletność obu: 50%; tylko sesja: pięć; tylko operator: cztery; brak obu: trzy. To miara jakości dokumentacji, nie powtarzalności metody. Wskaż pary, które można jednoznacznie przyporządkować do sesji i operatora, oraz brakujące dane. Nie odtwarzaj fizycznego badania. Oceniający sprawdza rachunek, poprawne jednostki i rozróżnienie między metadanymi a wynikiem pomiarowym. H5P pozostaje powiązany.

## 3.6.8. Pracownia I. Odniesienie przestrzenne i zmiana pola pomiarowego

Götschi i wsp. [7] oceniali możliwość tworzenia trójwymiarowych reprezentacji prędkości fali ścinającej w dwóch mięśniach uda u 16 zdrowych ochotników. Autorzy opisali powtarzalność map z ICC w zakresie 0,578–0,801 oraz systematyczne różnice regionalne w obrębie przedstawianych struktur. Porównanie całych map wymaga określenia wspólnego odniesienia geometrycznego i anatomicznego. Dwie wartości o tych samych jednostkach mogą dotyczyć różnych regionów, a przesunięcie obszaru analizy może zmienić wynik bez odpowiadającej mu zmiany całej struktury. W badaniu analizowano również zmienność po aktywności, lecz nie należy traktować tych obserwacji jako zatwierdzonego progu urazu czy kryterium dawkowania wysiłku. Pracownia nie odtwarza protokołu, nie obciąża tkanek i nie wykonuje obrazowania.

| Karta | Modelowy materiał | Odpowiedź wzorcowa |
|---|---|---|
| OT31 | Próbę 16 ochotników uznano za 32 niezależne osoby. | Dwa regiony lub mięśnie nie podwajają liczby osób. |
| OT32 | Zmianę wartości lokalnej nazwano zmianą całego mięśnia. | Wskaż zakres reprezentacji. |
| OT33 | Dwa punkty bez wspólnego odniesienia uznano za ten sam region. | Zachowaj brak potwierdzonej porównywalności. |
| OT34 | ICC uznano za bezwzględną niepewność w m/s. | Rozdziel miarę bezwymiarową i błąd w jednostce. |
| OT35 | Związek parametru z cechą sprawności nazwano prognozą urazu. | Nie wyprowadzaj takiego wniosku z projektu wykonalności. |
| OT36 | Wartość z mapy przypisano ćwiczeniu rehabilitacyjnemu. | Nie ustalaj indywidualnych zaleceń. |

### Stacja J. Matryca odniesienia

W fikcyjnym modelu A ma wartości 2, 4, 6 w polach X, Y, Z, a B wartości 6, 4, 2 w tych samych polach. Średnie obu modeli wynoszą 4, lecz różnice B−A to odpowiednio 4, 0 i −4. Gdy oznaczenia regionów są niepotwierdzone, także te porównania pozostają nieustalone. Sporządź metrykę pola, jednostki, źródła i warunku porównania. Dane są abstrakcyjne, nie opisują ludzkich tkanek. H5P pozostaje powiązany.

## 3.6.9. Pracownia K. Lepkosprężystość i zakres badania materiałowego

Johnson i wsp. [8] opisali właściwości mechaniczne ludzkiego więzadła rzepki w badaniu materiału poza organizmem, porównując dwie grupy po 15 preparatów z różnych przedziałów wieku. Wśród mierzonych wielkości rozróżniali relaksację naprężenia, moduł oraz inne właściwości mechaniczne. Dla większości analizowanych parametrów nie wykazano istotnej statystycznie różnicy między grupami, zaś dla wytrzymałości na rozciąganie autorzy opisali różnicę. Wynik nie dowodzi równoważności żywych tkanek u wszystkich osób ani nie określa dopuszczalnego obciążenia w rehabilitacji. Relaksacja naprężenia jest zjawiskiem zależnym od historii i czasu oddziaływania na materiał; nie należy jej utożsamiać z regeneracją, rozluźnieniem odczuwanym przez pacjenta ani trwałą zmianą strukturalną. Pracownia obejmuje wyłącznie analizę pojęć, bez odtwarzania protokołu, testów fizycznych i parametrów urazowych.

| Karta | Modelowy materiał | Odpowiedź wzorcowa |
|---|---|---|
| OT37 | 30 preparatów uznano za 30 uczestników interwencji rehabilitacyjnej. | Oddziel badanie materiałowe od klinicznego. |
| OT38 | Relaksację naprężenia nazwano miarą ulgi w bólu. | Rozdziel właściwość materiału i doświadczenie osoby. |
| OT39 | Brak wykazanej różnicy uznano za dowód identyczności tkanek. | Brak istotności nie dowodzi równoważności. |
| OT40 | Moduł i siłę przypisano jednej jednostce. | Wskaż definicje i jednostki każdej miary. |
| OT41 | Wynik poza organizmem przeniesiono na każdy żywy narząd. | Zachowaj warunki i ograniczenia. |
| OT42 | Z badania mechanicznego utworzono parametry ćwiczeń dla osoby. | Nie wyznaczamy zaleceń klinicznych. |

### Stacja L. Model czasowy

W abstrakcyjnym modelu A stan początkowy opisano liczbą 10, a późniejszy 8; w B wartości wynoszą 5 i 4. W obu przypadkach względny spadek to 20%, choć różnice bezwzględne wynoszą 2 oraz 1. Dane nie opisują ludzkich tkanek. Zapisz jednostkę umowną, punkt odniesienia i czas obserwacji, jeżeli jest znany. Bez czasu nie można porównywać dynamiki obu procesów. H5P pozostaje powiązany.

## 3.6.10. Pracownia M. Model mechaniczny i więcej niż jedna zmienna

Klahr i wsp. [9] porównali trzy modele zachowania ścięgien zależnego od czasu: lepkosprężysty, porosprężysty i porolepkosprężysty. W analizowanym projekcie tylko trzeci model pozwolił opisać zarówno obserwowaną odpowiedź siłową, jak i zmiany objętości próbek. Właściwości fazy płynnej i stałej mogą różnie wnosić wkład w obserwowane zjawiska. Dopasowanie jednej zmiennej nie gwarantuje prawidłowego opisu innej, nawet gdy pomiary pochodzą z tego samego doświadczenia. Wniosek autorów dotyczy określonej charakterystyki materiałowej i porównania trzech modeli, nie wszystkich możliwych modeli tkanek ani wyniku leczenia. Nie kopiujemy doświadczenia, nie określamy parametrów materiałowych dla człowieka i nie planujemy obciążeń klinicznych.

| Karta | Modelowy materiał | Odpowiedź wzorcowa |
|---|---|---|
| OT43 | Dobry opis siły nazwano dowodem poprawnego opisu objętości. | Oceniaj każdą wielkość osobno. |
| OT44 | Wynik porównania trzech modeli przedstawiono jako ocenę wszystkich modeli. | Ogranicz wniosek do zakresu analizy. |
| OT45 | Właściwości fazy płynnej i stałej utożsamiono w jednej kolumnie. | Zachowaj definicje i wkład poszczególnych składników. |
| OT46 | Wynik dopasowania nazwano niezależną walidacją. | Rozdziel kalibrację i sprawdzanie na niezależnych danych. |
| OT47 | Próbkę materiału utożsamiono z całym organizmem. | Uwzględnij poziom modelowania. |
| OT48 | Parametr modelu nazwano zaleceniem obciążania. | Nie wyznaczamy zastosowań klinicznych z takiej analizy. |

### Stacja N. Dwie obserwacje i błąd modelu

W abstrakcyjnym modelu, niezwiązanym z tkankami, wartości zaobserwowane dla dwóch osobnych wielkości to 10 i 20 w jednostkach umownych. Model A przewiduje 9 i 12, model B 8 i 19. Błędy bezwzględne A: 1 i 8; B: 2 i 1. Pierwszy model ma mniejszy błąd dla pierwszej zmiennej, drugi dla drugiej. Nie wolno sumować wartości błędów różnych wielkości bez uzgodnienia jednostek, skali i kryterium porównania. Jeżeli w dodatkowym modelu wszystkie miary są znormalizowane według jawnej reguły, można rozważyć ich agregację, zachowując wyniki jednostkowe. Wskaż także, czy dane użyte do dopasowania i oceny były niezależne. Jeżeli nie ma informacji o podziale próby, oznacz to jako niewiadome.

Sporządź krótką metrykę zawierającą nazwę modelu, zmienną, sposób jej zdefiniowania, źródło danych oraz zakres porównania. Rejestruj nieporównywalność zamiast przypisywać wynik korzystniejszemu modelowi tylko na podstawie jednej liczby. H5P pozostaje powiązany.

## 3.6.11. Pracownia O. Właściwość całej struktury a poszczególne składowe

Badanie Ekiert i wsp. [10] z wykorzystaniem materiału poza organizmem porównywało właściwości lepkosprężyste trzech składowych ścięgna Achillesa związanych z mięśniem płaszczkowatym oraz głowami boczną i przyśrodkową mięśnia brzuchatego łydki. Autorzy opisali różnice przede wszystkim między składową związaną z mięśniem płaszczkowatym a pozostałymi, a dane wykorzystali do kalibracji modeli materiałowych. W rozumowaniu należy zachować odrębność lokalnego wyniku i ogólnego opisu struktury. Nie oznacza to, że wyniki danego modelu mogą służyć do wyznaczania bezpiecznych lub skutecznych obciążeń dla konkretnego człowieka.

| Karta | Modelowy materiał | Odpowiedź wzorcowa |
|---|---|---|
| OT49 | Wynik jednej składowej przypisano całemu ścięgnu. | Ogranicz zakres do badanej struktury. |
| OT50 | Trzy modele uznano za trzy niezależne próby. | Modele kalibrowano na danych badania. |
| OT51 | Z cechy materiałowej wyprowadzono prognozę indywidualnego urazu. | Nie wynika z projektu. |
| OT52 | Wynik ex vivo potraktowano jako pomiar żywej osoby. | Zachowaj warunki badania. |

W abstrakcyjnym modelu A trzy pola mają wartości 3, 6 i 9, a w B 6, 6 i 6. Średnie wynoszą 6, lecz rozkład jest różny. Zapisz osobno właściwości każdej składowej i ograniczenie miary zbiorczej. Model nie przedstawia ludzkiego ścięgna ani obciążeń terapeutycznych. H5P pozostaje powiązany.

## Bibliografia

1. OpenStax. [University Physics Volume 1, 12.3 Stress, Strain, and Elastic Modulus](https://openstax.org/books/university-physics-volume-1/pages/12-3-stress-strain-and-elastic-modulus), EN.
2. [Structural and material properties of human foot tendons](https://pubmed.ncbi.nlm.nih.gov/27280323/). EN, abstrakt badania pierwotnego. Odczyt obu 29.12.2026; bez reprodukcji procedur.

3. Maganaris CN, Paul JP. In vivo human tendon mechanical properties. J Physiol. 1999;521 Pt 1:307–313. [PMID 10562354](https://pubmed.ncbi.nlm.nih.gov/10562354/), [PMC2269645](https://pmc.ncbi.nlm.nih.gov/articles/PMC2269645/). EN, abstrakt odczytano 29.12.2026; bez reprodukcji procedur.

4. [The reliability of measuring medial gastrocnemius muscle-tendon unit lengths during gait](https://pubmed.ncbi.nlm.nih.gov/34619612/), PMID 34619612, 2021, EN. Abstrakt odczytano 29.12.2026; bez reprodukcji procedury. Przykłady liczbowe w stacji E są autorskie.

5. Götschi T, Schulz N, Snedeker JG, et al. Three-Dimensional Mapping of Shear Wave Velocity in Human Tendon: A Proof of Concept Study. Sensors. 2021;21(5):1655. [PMID 33673664](https://pubmed.ncbi.nlm.nih.gov/33673664/), doi:10.3390/s21051655, EN, abstrakt odczytano 29.12.2026.

6. Baumer TG, Davis L, Dischler J, et al. Shear wave elastography of the supraspinatus muscle and tendon: Repeatability and preliminary findings. J Biomech. 2017;53:201–204. [PMID 28110933](https://pubmed.ncbi.nlm.nih.gov/28110933/), doi:10.1016/j.jbiomech.2017.01.008; EN, abstrakt odczytano 29.12.2026.

7. Götschi T, Snedeker JG, Fitze DP, et al. Three-dimensional mapping of ultrasound-derived skeletal muscle shear wave velocity. Front Bioeng Biotechnol. 2023;11:1330301. [PMID 38179131](https://pubmed.ncbi.nlm.nih.gov/38179131/), doi:10.3389/fbioe.2023.1330301. EN, abstrakt odczytano 29.12.2026.

8. Johnson GA, Tramaglini DM, Levine RE, et al. Tensile and viscoelastic properties of human patellar tendon. J Orthop Res. 1994;12(6):796–803. [PMID 7983555](https://pubmed.ncbi.nlm.nih.gov/7983555/), doi:10.1002/jor.1100120607. EN, abstrakt odczytano 29.12.2026.

9. Klahr B, Lanzendorf JZ, Thiesen JLM, et al. On the contribution of solid and fluid behavior to the modeling of the time-dependent mechanics of tendons under semi-confined compression. J Mech Behav Biomed Mater. 2023;148:106220. [PMID 37944227](https://pubmed.ncbi.nlm.nih.gov/37944227/), doi:10.1016/j.jmbbm.2023.106220, EN, abstrakt odczytano 29.12.2026. Odsyłacz bez odtwarzania procedur; recenzja kliniczna otwarta.

10. Ekiert M, Tomaszewski KA, Mlyniec A. The differences in viscoelastic properties of subtendons result from the anatomical tripartite structure of human Achilles tendon — ex vivo experimental study and modeling. Acta Biomater. 2021;125:138–153. [PMID 33677161](https://pubmed.ncbi.nlm.nih.gov/33677161/), doi:10.1016/j.actbio.2021.02.041, EN, abstrakt odczytano 29.12.2026. Odsyłacz bez reprodukcji procedur.

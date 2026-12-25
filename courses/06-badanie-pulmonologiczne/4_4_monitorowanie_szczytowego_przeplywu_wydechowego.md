# 4.4. Monitorowanie szczytowego przepływu wydechowego

**Status:** szkic dydaktyczny do niezależnego przeglądu klinicznego i pilotażu w Moodle. Ćwiczenie uczy odczytu fikcyjnego dzienniczka u dorosłych. Nie służy do ustalania sposobu samobadania, rozpoznania ani samodzielnej zmiany leczenia.

## 1. Co oznacza zapis PEF?

Szczytowy przepływ wydechowy (PEF) opisuje maksymalny przepływ podczas wydechu, a nie objętość wydmuchanego powietrza. PEF nie jest tym samym co FEV₁ ani FVC. Na wynik wpływają między innymi sposób wykonania i urządzenie, dlatego etykieta „pomiar dostępny” jeszcze nie zapewnia porównywalności. GINA [1] opisuje dzienniczek wykonywany na tym samym mierniku; traktuje PEF jako mniej wiarygodny niż spirometria. Przed ćwiczeniem rozpoznaj, czy pole podaje wartość, jednostkę, sesję i identyfikator miernika, czy jest tylko miejscem przewidzianym na wpis.

## 2. Zmienność dobowa a różnica pomiędzy dniami

W modelu obliczeniowym GINA [1, tab. 1, przyp. c] amplitudę dobową odnosi się do średniej z dwóch porównywalnych wartości danego dnia. W arkuszu ćwiczeniowym licz ją jako 100 × (większa wartość − mniejsza wartość) ÷ średnia obydwu wartości. Dopiero potem można obliczyć średnią z obliczonych wartości dobowych, zachowując informację o kompletności serii. Rozstęp między największą i najmniejszą liczbą z różnych dni nie zastępuje tego działania. Dwa poprawne wiersze z ćwiczenia nie zastępują pełnej serii klinicznej.

Wytyczne BTS/NICE/SIGN [2] opisują użycie zapisu PEF w określonym miejscu brytyjskiej ścieżki diagnostycznej, gdy nie można wykonać spirometrii albo trzeba na nią czekać. W raporcie nazwij dokument i cel, zamiast przenosić sposób interpretacji między wytycznymi. Osobisty najlepszy wynik służący indywidualnemu planowi i dzienna średnia używana tu jako mianownik to różne wartości. Nie wyznaczamy z próbki stref kontroli ani decyzji o leczeniu.

```mermaid
flowchart TD
    A["Ustal cel zapisu i źródło pomiaru"] --> B{"Dwie porównywalne wartości z tego dnia?"}
    B -->|Nie| C["Zapisz brak i jego powód"]
    B -->|Tak| D["Oblicz rozstęp i średnią tej pary"]
    D --> E["Opisz kompletność całej serii i granicę wniosku"]
    C --> E
```

**Tekstowy odpowiednik schematu:** sprawdź źródło i obie wartości. Jeśli jednej brakuje lub nie są porównywalne, zachowaj tę informację zamiast wymyślać wynik. Dla pary porównywalnej oblicz amplitudę; na końcu odnotuj, ile dni można porównać.

## 3. Fikcyjna karta dzienniczka

| Wiersz | Rano / wieczór, l/min | Miernik | Wniosek w ćwiczeniu |
| --- | --- | --- | --- |
| PD1 | 380 / 420 | A / A | 40 ÷ 400 = 10%. |
| PD2 | 420 / 420 | A / A | 0 ÷ 420 = 0% dla tej pary, nie rozpoznanie. |
| PD3 | 390 / brak wpisu | A / brak | Bez drugiej wartości nie obliczaj; zero byłoby innym wynikiem. |
| PD4 | 390 / 425 | A / B | Zaznacz zmianę miernika; nie łącz liczb automatycznie. |

Użyj [karty dzienniczka PEF](materialy/4_4_karta_dzienniczka_pef.csv) albo przepisz cztery kolumny. Dla PD1–PD2 średnia dwóch **ćwiczeniowych** wartości dobowych wynosi 5%. Raport powinien zawierać „2 z 4 wierszy porównywalne” oraz przyczyny wyłączenia PD3 i PD4. Nie oznaczaj takiej próbki jako prawidłowej lub nieprawidłowej klinicznie. Prowadzący może wykorzystać [pięć pytań GIFT](question-bank/4_4.gift); to plik źródłowy z kluczem, nie quiz uczestnika.

### 3.1. Ten sam odczyt, trzy różne odniesienia

Nie zapisuj samego „PEF 80%”, jeśli notatka nie pozwala ustalić, do czego odniesiono liczbę. W raporcie rozdziel wynik w l/min, rodzaj odniesienia i jego źródło. Średnia z porannego i wieczornego odczytu jest mianownikiem w obliczeniu amplitudy dobowej [1, tab. 1]. Najlepszy wynik osobisty to inny punkt odniesienia używany w niektórych planach indywidualnych. Wartość należna pochodzi z normy odniesienia, nie z historii tej osoby. Takie odsetki nie są wymienne; zmienia się także pytanie, na które mają odpowiadać. W brytyjskim NG245 regularnego użycia PEF do oceny kontroli nie przyjmuje się automatycznie; może ono mieć uzasadnienie u konkretnej osoby, np. w jej indywidualnym planie [2].

| Notatka z fikcyjnego arkusza | Co pozwala ustalić? |
| --- | --- |
| 360 i 440 l/min tego dnia, jeden miernik | Średnia pary to 400 l/min; amplituda dobowa to 20%. Nie klasyfikujemy jej klinicznie. |
| 360 l/min, udokumentowany najlepszy wynik osobisty: 450 l/min | Liczba stanowi 80% tego konkretnego odniesienia. Nie jest to amplituda dobowa. |
| 360 l/min, podana w scenariuszu wartość należna: 480 l/min | Liczba stanowi 75% wartości należnej. Ćwiczenie nie ustala normy dla rzeczywistej osoby. |
| 360 l/min i notatka „80%”, bez nazwy mianownika | Odnotuj nieokreślone odniesienie; nie odtwarzaj jego typu przez zgadywanie. |

**Zadanie:** w [karcie rozróżniania odniesień CSV](materialy/4_4_karta_rozrozniania_odniesien_pef.csv) zasłoń odpowiedzi i nazwij zarówno mianownik, jak i pytanie, na które można odpowiedzieć. W przykładzie OR4 poprawna odpowiedź to „brak podstaw do interpretacji odsetka”, a nie nowa strefa ani wniosek o kontroli. Liczby są wyłącznie ilustracją rachunku; nie wyznaczamy z nich stref ani decyzji o leczeniu. Źródła: [GINA 2026, część o indywidualnym planie, s. 34](https://ginasthma.org/wp-content/uploads/2026/07/GINA-Summary-Guide-2026-WEB-WMS.pdf#page=34) oraz [BTS/NICE/SIGN NG245, zalecenia](https://www.nice.org.uk/guidance/ng245/chapter/Recommendations).

### 3.2. Najwyższy wynik z sesji a najwyższy wynik znaleziony w pliku

**Cel:** sprawdzić, czy liczba w dzienniczku rzeczywiście reprezentuje sesję, do której ją przypisano. W sposobie zapisu GINA [1, tab. 1, przyp. c] z danej sesji zapisuje się najwyższy z trzech odczytów. To nie jest średnia trzech, ostatni wpis ani największa liczba z całego dnia. Poranną i wieczorną wartość wybiera się osobno; dopiero potem tworzy się parę z §2. Kursant opracowuje istniejące fikcyjne zapisy, nie prowadzi samodzielnych pomiarów ani nie interpretuje ich klinicznie.

| Wiersz | Fikcyjna dokumentacja z jednego miernika | Wniosek |
| --- | --- | --- |
| WS1 | Rano 390, 400, 385; wieczorem 410, 405, 420 l/min. Wpisano 400 i 420. | Zapis odpowiada najwyższym wynikom obu sesji. Para daje w ćwiczeniu 20 ÷ 410, czyli około 4,88%. |
| WS2 | Rano 400, 410, 390; wpisano 390. Wieczorem 400, 405, 420; wpisano 420. Datę, sesje i przypisanie raportu potwierdzono. | Poranny wpis odpowiada ostatniej próbie, nie maksimum. W ćwiczeniu udokumentuj zmianę 390 na 410 i zachowaj pierwotny zapis; po korekcie 10 ÷ 415 to około 2,41%. |
| WS3 | W eksporcie jest sześć liczb, ale bez dat i etykiet sesji. | Nie grupuj według pozycji w pliku i nie twórz pary z dwóch największych liczb. Przynależność do sesji jest nieustalona. |
| WS4 | Rano widoczne są dwa odczyty, trzeci wpis nieczytelny. Nie ma podsumowania sesji. Wieczorna sesja udokumentowana oddzielnie. | Najwyższa z dwóch widocznych liczb nie potwierdza wartości z trzech. Nie obliczaj dobowej zmienności z tej pary w ćwiczeniu; zanotuj powód braku. |

**Ćwiczenie:** [karta wyboru wartości sesyjnej PEF (CSV)](materialy/4_4_karta_wartosci_sesyjnej_pef.csv). Najpierw zatrzymaj się na kolumnach z dokumentacją: zaznacz, gdzie wolno odtworzyć wynik, a gdzie brakuje informacji. W WS2 podaj w notatce osobno wartość pierwotną, poprawioną i podstawę korekty. W WS3 odróżnij sześć dostępnych liczb od dwóch dostępnych wyników sesyjnych, których w tym zapisie nie da się ustalić. W WS4 nie zastępuj nieczytelnej informacji zerem ani nie opisuj jej jako „nie wykonano”: plik nie odpowiada na pytanie, czy próba się odbyła. Dane i obliczenia są wyłącznie dydaktyczne. [GINA, tab. 1, przyp. c](https://ginasthma.org/wp-content/uploads/2026/07/GINA-Summary-Guide-2026-WEB-WMS.pdf#page=8), odczyt 7 XII 2026.

<a id="procent-pef-i-kontekst"></a>

### 3.3. Gdzie w raporcie pojawiło się „20%”?

**Cel:** rozpoznaj procent różnicy pomiędzy zapisami, procent zmiany od wyniku wyjściowego oraz procent dobowy odnoszony do średniej pary. [GINA 2026](https://ginasthma.org/wp-content/uploads/2026/05/GINA-2026-Strategy-Report-WMS.pdf#page=30) odróżnia pomiar przed i po leku od dzienniczka. Zaleca używanie tego samego miernika, bo różne urządzenia mogą dawać różne wyniki. Opis różnicy między miernikami nie jest instrukcją kalibracji. [BTS/NICE/SIGN NG245](https://www.nice.org.uk/guidance/ng245/chapter/Recommendations) umieszcza dwutygodniowy dzienniczek w części brytyjskiej ścieżki diagnostycznej, gdy spirometria jest niedostępna lub opóźniona. Nie przenoś kryterium jednego dokumentu na inny protokół ani na pojedynczy dzień.

| Karta | Fikcyjna dokumentacja | Zapis i granica wniosku |
|---|---|---|
| PKT1 | W dwóch osobnych sesjach PEF wyniósł 400 i 480 l/min. Użyto różnych urządzeń. | Procent różnicy między zapisami nie określa odpowiedzi na lek. Zmiana urządzenia ogranicza porównywalność; nie koryguj jej stałym mnożnikiem. |
| PKT2 | Opis badania podaje wynik przed i po leku, z tej samej sesji; raport zapisuje wzrost PEF o 20% względem wartości przed próbą. | To zmiana względem wartości wyjściowej, a nie zmienność dobowa. Zachowaj typ próby, mianownik i zastrzeżenia raportu; nie orzekaj rozpoznania. |
| PKT3 | W jednym dniu zapisano 360 i 440 l/min z tego samego miernika. Uczestnik chce opisać «dwa tygodnie zmienności 20%». | Dla tej pary wynik rachunku wynosi 20%. Nie podano pozostałych dni, więc nie ma średniej dla pełnej serii. |
| PKT4 | Dzienniczek opisano jako dwutygodniowy, ale podsumowanie «PEF 20%» nie wskazuje mianownika ani liczby par w obliczeniu. | Nazwa okresu nie wystarcza do ustalenia miary. Wróć do tabeli pomiarów albo poproś o opis sposobu obliczenia. |

**Ćwiczenie:** [karta PKT (CSV)](materialy/4_4_karta_kontekstow_procentu_pef.csv) i [bank GIFT](question-bank/4_4.gift). W PKT2 zapisz kategorię zmiany bez kopiowania wzoru z §2. W PKT3 sprawdź rachunek: 100 × 80 ÷ 400 = 20% dla jednej pary, a nie dla dwóch tygodni. Dopisz, czym różni się wynik tej pary od nieopisanego procentu w PKT4. Wartości są fikcyjne. Nie stosuje się ich do samodzielnej interpretacji pomiarów lub modyfikacji leczenia. Źródła sprawdzono 8 XII 2026.


### 3.4. Warsztat: brakujące pary, nierównomierne pokrycie dzienniczka i selekcja kontekstu

📚 **Cel:** po tej stacji uczestnik rozróżnia liczbę zaplanowanych pól, liczbę wpisów, liczbę porównywalnych par oraz liczbę dni, których kontekst jest znany. Potrafi opisać nierównomierne pokrycie danych w dwóch z góry określonych warstwach, nie przypisując przyczyny braków na podstawie samego ich rozkładu. Uczy się, dlaczego poprawny rachunek na kompletnych parach nie zawsze opisuje cały zamierzony okres. Jest to rozszerzenie problemu kompletności z §2, a nie instrukcja pomiarów PEF. Wszystkie karty i wartości punktowe są syntetyczne, bez jednostek fizjologicznych. Pracujemy na kartce, bez urządzeń, manewrów oddechowych, odstawiania leków, tworzenia planu leczenia czy kwalifikowania rzeczywistej osoby. W realnej sytuacji ostrego zagrożenia natychmiastowa kompetentna pomoc ma pierwszeństwo przed uzupełnianiem dziennika.

#### A. Dzienniczek jako uporządkowany zbiór, a nie opowieść z liczb

Wynik PEF jest określoną miarą przepływu. Użyteczność opisu zawierającego serię pomiarów zależy nie tylko od pojedynczego wyniku, lecz także od tego, jakie obserwacje należą do serii, do jakich sesji zostały przypisane i czy są porównywalne. W GINA [1] i brytyjskim NG245 [2] dziennik ma konkretny cel, a nie jest dowolną tabelą liczb, którą zawsze wolno interpretować w ten sam sposób. W tej lekcji nie ustalamy długości rzeczywistych serii, nie stosujemy progów i nie dobieramy sposobu monitorowania. Zasada, którą można ćwiczyć bez zagrożenia, jest następująca: zbiór planowany i zbiór obserwowany należy nazwać osobno. Jeżeli tylko część zaplanowanych pozycji zawiera informację, raport powinien zachować ten fakt.

W §3 pokazano brak drugiego wpisu i przypadek różnego miernika. Rozwijamy tę obserwację o problem selekcji danych. Nawet przy dwóch istniejących liczbach na dzień porównanie może być nieustalone, gdy nie wiadomo, do jakich sesji należą lub czy odnoszą się do tego samego warunku. Kompletność komórek tabeli nie jest tożsama z kompletnością informacji potrzebnej do analizy. Przeciwnie, arkusz, w którym każde pole jest wypełnione, może zawierać dane nieporównywalne. Dodatkowo kompletność obliczeń nie gwarantuje reprezentatywności okresu: może się zdarzyć, że kompletne pary pochodzą głównie z jednego rodzaju dni. Jeżeli inne dni są słabo reprezentowane, podsumowanie kompletnych par odpowiada węższemu pytaniu, niż sugeruje tytuł całego dziennika.

Pojęcie reprezentatywności nie oznacza tu, że dziennik jednej osoby jest próbą losową populacji. Mówimy o pokryciu z góry zaplanowanych jednostek obserwacji w warstwach tego konkretnego modelu. Różne warstwy mogą oznaczać osobne rodzaje kart, inne warunki dokumentowania lub odrębne przedziały organizacyjne. Rzeczywista istotność różnicy wymaga oceny przez odpowiedni zespół. W modelu, aby niczego nie sugerować o czynności płuc, warstwy będą oznaczone wyłącznie X i Y. Nie przypisujemy im stresu, pracy, aktywności, ekspozycji ani stanu zdrowia. Są po prostu etykietami kontekstu nadanymi przed odczytem wyników.

Badania porównujące zapis papierowy i elektroniczny wykazały, że dostępność oraz zgodność wartości mogą być odrębnymi problemami [3, 4]. To nie znaczy, że każdy brak wynika z decyzji osoby prowadzącej dzienniczek ani że urządzenie elektroniczne jest nieomylne. Przyczyny różnic mogą obejmować niezgodność zapisów, dostępność narzędzia, błędne przypisanie sesji, utratę pliku lub brak potwierdzenia wartości. Nie oskarżamy osoby o niezastosowanie się do zaleceń na podstawie pustej komórki. Zachowujemy rozdział między obserwacją braku a wyjaśnieniem jego przyczyny.

#### B. Trzy mianowniki i dwie różne średnie

Na kartce definiujemy plan: dla każdego dnia przewidziano dwie komórki A i B, a każdy dzień należy do X albo Y. Nie są to pory rzeczywistego pomiaru, lecz oznaczenia dwóch abstrakcyjnych slotów w tabeli. Zapis K oznacza istnienie wpisu o potwierdzonym przypisaniu; U oznacza wpis o nieustalonym kontekście, BD brak wpisu. Dodatkowa flaga Q oznacza, czy cały zestaw informacji umożliwia użycie danej pary w wyliczeniu fikcyjnego wskaźnika. Q=T oznacza, że autor modelu potwierdził gotowość pary do użycia, Q=N jawne ograniczenie, Q=BD brak danych do ustalenia statusu. K i Q mają różne znaczenie. Nie odtwarzamy Q na podstawie samej liczby K, chyba że taką zależność wprost określa legenda, co w tym ćwiczeniu nie występuje.

Dla n zaplanowanych dni istnieje 2n zaplanowanych slotów. Udział dostępnych wpisów wśród slotów jest pierwszą miarą. Udział dni z obiema komórkami zawierającymi K to druga miara. Udział dni z Q=T to trzecia. Ich wartości mogą być różne; zaletą takiego zapisu jest to, że każdy wskaźnik odpowiada na osobne pytanie. Na przykład dzień z U oraz K zwiększa licznik dostępnych wpisów, ale nie licznik par dwóch K. Dzień z dwoma K i Q=BD zwiększa licznik kompletnych metadanych komórek, lecz nie należy do zbioru analitycznego. Brak Q nie jest negatywnym wynikiem pomiaru i nie mówi, że istniejący zapis jest błędny; oznacza brak podstaw do przyjęcia go do konkretnego obliczenia.

W następnym kroku obliczamy średnią wyłącznie z jawnie przekazanych punktów fikcyjnego wskaźnika W dla dni Q=T. W nie jest PEF, procentem zmienności, wartością należną, miarą objawów ani wynikiem jakiegokolwiek narzędzia klinicznego. Punkty W służą pokazaniu, jak struktura obserwacji wpływa na średnią. Średnia ze wszystkich dostępnych W jest ważona liczbą obserwacji z poszczególnych warstw. Natomiast średnia dwóch średnich warstwowych daje obu warstwom tę samą wagę. Jeśli liczebności warstw planowanych są jednakowe, można tę drugą operację przedstawić jako alternatywne podsumowanie o równych wagach warstw. Żadna z tych operacji nie odtwarza brakujących wartości. Nie należy określać jej jako „poprawionego wyniku” ani automatycznego usunięcia błędu selekcji.

```mermaid
flowchart TD
 A["Zaplanowane komorki dziennika"] --> B["Sprawdz kontekst i identyfikator"]
 B --> C["Policz dostepne wpisy osobno"]
 B --> D["Policz kompletne pary"]
 D --> E["Rozdziel warstwy kontekstu"]
 E --> F["Porownaj pokrycie warstw"]
 F --> G["Nazwij niewiadome bez imputacji"]
 C --> G
 G --> H["Opis ograniczen, nie decyzja kliniczna"]
```

**Tekstowy odpowiednik:** wyznacz zaplanowane komórki i dni, a następnie odczytaj dane oraz metadane. Osobno policz kompletność wpisów i par, pokaż pokrycie każdej z warstw kontekstu. Jeżeli pewne komórki lub pary pozostają nieustalone, zapisz ten fakt bez uzupełniania wyniku przez domysł. Nie zastępuj opisu braków oceną kliniczną.

#### C. Rozwiązany przykład: projekt „Kalendarz X/Y”

🧩 Autor fikcyjnego modelu zaplanował osiem dni, cztery w X i cztery w Y. Każdy dzień ma dwa sloty. Wartość W jest podana tylko wtedy, gdy istnieje potwierdzony zestaw analityczny. Nie wyprowadzamy jej ze wskazań urządzenia; nie znamy żadnych wartości PEF. Dane tworzą zwykłe żetony z punktami abstrakcyjnego wskaźnika.

| Dzień | Warstwa | A | B | Q | W |
|---|---|---|---|---|---|
| 1 | X | K | K | T | 2 |
| 2 | X | K | K | T | 4 |
| 3 | X | K | K | T | 6 |
| 4 | X | K | K | T | 8 |
| 5 | Y | K | K | T | 12 |
| 6 | Y | K | BD | N | brak |
| 7 | Y | U | K | N | brak |
| 8 | Y | K | K | BD | brak |

Liczba zaplanowanych slotów wynosi 16. Wpisy K lub U istnieją w 15; jedna komórka, B dnia 6, jest pusta. Z 15 dostępnych wpisów 14 ma status K, a jeden U. Kompletne pary K/K występują w dniach 1–5 i 8, czyli sześć par. Zbiór analityczny Q=T ma pięć dni: cztery X i jeden Y. Pokrycie slotów to 15/16, udział dni z parą K/K to 6/8, a pokrycie analizowalnych dni to 5/8. Zatem nie wolno w raporcie napisać „prawie pełny dzienniczek”, nie wyjaśniając, którą miarę mamy na myśli. Szczególne znaczenie ma dzień 8: dwie komórki są poprawnie przypisane, ale status umożliwiający obliczenie W pozostaje nieznany. Nie uzupełniamy go na podstawie podobieństwa do innych dni.

Warstwa X ma pokrycie analizowalnych dni 4/4, warstwa Y 1/4. Pokrycie całego zbioru 5/8 nie ujawnia samoistnie, gdzie skoncentrowały się braki. Średnia obserwowanych pięciu punktów W wynosi (2 + 4 + 6 + 8 + 12)/5 = 32/5 = 6,4. Średnia obserwowanych punktów X wynosi 5, a Y wynosi 12. Średnia dwóch obserwowanych średnich warstwowych, z jednakową wagą, wynosi 8,5. Różnica pomiędzy 6,4 a 8,5 wynika z innego ważenia dostępnych danych, a nie z rzeczywistej zmiany wskaźnika. W nie opisuje stanu człowieka i żadnej z liczb nie interpretujemy klinicznie.

Co oznaczają te liczby dla całego planowanego zbioru ośmiu dni? Tego nie wiemy. Ze względu na brak trzech punktów Y możemy symbolicznie zapisać pełną średnią jako (32 + w6 + w7 + w8)/8. Wartości w6, w7 i w8 są nieznane. Jeżeli ktoś założyłby, że wszystkie są równe obserwowanemu W dnia 5, uzyskałby 8,5. Ten wynik jest wprost konsekwencją arbitralnego założenia, a nie informacją z kart. Jeżeli w dodatkowym modelu ktoś podałby inne wartości, średnia byłaby inna. Nie zapisujemy żadnych takich liczb jako brakujących danych źródłowych. W rozbudowanych badaniach statystycznych analizę wrażliwości i postępowanie z brakami uzasadnia się metodologicznie [5, 6]. W tej stacji wystarczy zapisanie niewiadomych, przedstawienie pokrycia i wyjaśnienie ograniczeń.

Przykład neutralnego przekazu: „W modelu X/Y dostępnych jest 15 z 16 wpisów, ale do podsumowania W należy pięć z ośmiu dni. Cztery pochodzą z X, jeden z Y. Średnia 6,4 odnosi się do dostępnego zbioru; nie pozwala obliczyć pełnej średniej planu. Powody wyłączeń obejmują brak wpisu, niepotwierdzone przypisanie i nieznany status Q”. Nie ma w tym opisie informacji o zachowaniu osoby, przyczynie zdarzeń zdrowotnych lub skuteczności terapii. Dobre pytanie do fikcyjnego autora: „Czy istnieje odrębny zapis metadanych dla dnia 8 i czy wyjaśniono przypisanie U dnia 7?”. Nie jest to prośba o wykonanie dodatkowego badania.

#### D. Samodzielna praktyka i klucz

**Ćwiczenie 1.** W sześciodniowym modelu zaplanowano trzy dni X i trzy Y. Dostępnych wpisów jest 11 z 12, par K/K jest pięć, natomiast Q=T ma jeden dzień X oraz trzy dni Y. W obserwowanym X zapisano W=9, a w Y W=1, 3 i 5. Oblicz pokrycie wszystkich slotów, pokrycie par K/K i Q=T. Oblicz średnią obserwowanych punktów całego zbioru oraz średnią dwóch średnich warstwowych. Uzasadnij mianownik każdej wartości.

**Ćwiczenie 2.** W tabeli dodatkowej ktoś zastąpił wszystkie brakujące punkty W zerami i obliczył średnią dla sześciu dni. Czy to uprawniona rekonstrukcja danych? Zapisz wzór pełnej średniej przy nieznanych punktach X, zachowując symbole. Zwróć uwagę, że nie znamy wartości braków ani ich mechanizmu; nie można dowieść, że zero oznacza nieobserwowany wynik.

**Ćwiczenie 3.** W zestawie z poprzedniego zadania autor dostarczył potwierdzenie Q=T i wartość W=3 dla jednego wcześniej niedostępnego dnia X. W modelu inne dane pozostają bez zmian. Oblicz nowe pokrycie analizowalnych dni w X i Y oraz nową średnią obserwowanych W. Czy zmiana średniej może dowodzić zmiany rzeczywistego stanu zdrowia? Napisz komunikat pokazujący, że zmienił się zbiór danych i jego pokrycie. Nie przypisuj samej zmianie średniej skutku fizjologicznego.

**Klucz:** 1. Pokrycie slotów 11/12, par K/K 5/6, analizowalnych dni 4/6; X 1/3, Y 3/3. Średnia dostępnych W wynosi 18/4 = 4,5, a średnie warstw X=9 i Y=3 dają (9+3)/2 = 6. 2. Pełna średnia to (18 + wX2 + wX3)/6. Podstawienie zera jest dodatkowym założeniem, nie odzyskaniem danych. Zera nie należy zapisywać jako obserwacji. 3. Pokrycie X wzrasta do 2/3, Y pozostaje 3/3, ogółem 5/6. Średnia nowego dostępnego zbioru to 21/5 = 4,2. Różnica 4,2 względem 4,5 wynika z włączenia kolejnego punktu do zbioru. Nie mówi o zmianie stanu zdrowia. Przykładowy zapis: „Po dostarczeniu wiarygodnej karty zwiększyło się pokrycie X i ogółu; średnie odnoszą się do różnych zbiorów. Jeden planowany dzień X pozostaje bez W”.

**Rubryka (12 pkt):** 0–2 za odróżnienie slotu, pary i dnia; 0–2 za pokrycie z poprawnymi mianownikami; 0–2 za średnią dostępną oraz równo ważoną; 0–2 za odpowiednie potraktowanie niewiadomych; 0–2 za poprawne rozpoznanie zmiany składu zbioru; 0–2 za neutralny komunikat i bezpieczeństwo. Dwa punkty oznaczają poprawny wynik z uzasadnieniem, jeden częściowy wynik, zero brak lub błąd. Próby wykonywania pomiarów, dopasowywania rzeczywistego leczenia, zastępowania braków domniemanymi danymi medycznymi lub wydawania diagnoz wymagają korekty niezależnie od punktacji.

#### E. Źródła i materiały uzupełniające

- GINA 2026 [1] i BTS/NICE/SIGN NG245 [2], przywołane w bibliografii rozdziału, kontekst odrębnych celów rejestracji, bez wykorzystywania progów lub procedur w ćwiczeniu.
- [3] [Diary keeping in asthma: comparison of written and electronic methods](https://pubmed.ncbi.nlm.nih.gov/8448458/), badanie pierwotne 1993, angielski. Historyczny przykład różnic dostępności i zgodności wpisów; nie przenosimy jego odsetków na uczestników kursu.
- [4] [Clinical efficacy of web-based versus standard asthma self-management](https://pubmed.ncbi.nlm.nih.gov/22448451/), badanie pierwotne 2012, angielski, o porównaniu form dokumentowania i odrębnych miarach jakości danych. Nie jest podstawą wyboru sposobu samodzielnej opieki w tej stacji.
- [5] [EMA, Guideline on missing data in confirmatory clinical trials](https://www.ema.europa.eu/en/documents/scientific-guideline/guideline-missing-data-confirmatory-clinical-trials_en.pdf), UE, angielski, dokument z 2010 r. Wykorzystanie: znaczenie jawnych założeń i analizy wrażliwości w badaniach, nie przenoszenie metod imputacji do indywidualnego dzienniczka.
- [6] [Agencja Badań Medycznych, wzór protokołu badania klinicznego](https://abm.gov.pl/download/1/6999/Wzorprotokolubadaniaklinicznego.pdf#page=29), Polska, polski, dokument publiczny dostępny 25.12.2026. Kontekst planowania zbioru analitycznego i postępowania z brakami. Nie stanowi specyfikacji warsztatu ani instrukcji realnego badania.
- 🎥 [CORE Biostatistical Principles & Practices Seminar: Multiple imputation for handling missing data in clinical research](https://www.youtube.com/watch?v=oZUWt-T_wz0), Katherine Lee, seminarium 18.05.2022, angielski tytuł i opis. Materiał dodatkowy o odrębności obserwacji, modelu statystycznego i założeń; nie stosujemy imputacji w kartach. Zweryfikowano metadane publiczne, nie oglądano nagrania, nie potwierdzono audio i licencji na ponowne wykorzystanie. Bez kopiowania.

**Wniosek:** liczba istniejących wpisów, liczba porównywalnych par i pokrycie kontekstów odpowiadają na różne pytania. Niepełny zbiór pozostaje niepełny także po poprawnym wykonaniu rachunku na jego dostępnej części.

## 4. Źródła i wariant tekstowy

1. Global Initiative for Asthma. Summary Guide for Asthma Management and Prevention. 2026. [Tab. 1, przypisy b–c, s. 8](https://ginasthma.org/wp-content/uploads/2026/07/GINA-Summary-Guide-2026-WEB-WMS.pdf#page=8). Wydawca: GINA, wersja EN; odczyt 6 XII 2026. Wariant PL: obliczenia i ich ograniczenia w §§2–3.
2. British Thoracic Society; National Institute for Health and Care Excellence; Scottish Intercollegiate Guidelines Network. Asthma: diagnosis, monitoring and chronic asthma management. [NG245, zalecenia dotyczące obiektywnych testów u dorosłych](https://www.nice.org.uk/guidance/ng245/chapter/recommendations). NICE; 2024. Wersja EN, brytyjski kontekst organizacyjny; odczyt 6 XII 2026.

**Do uzupełnienia:** nadzorowana metodyka i dostępność narzędzi, strefy indywidualnego planu, niezależna recenzja kliniczna oraz pilotaż Moodle. Nie weryfikowano materiału na danych pacjentów.

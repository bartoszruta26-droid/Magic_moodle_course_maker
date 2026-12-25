# 4.7. Próby wysiłkowe i testy funkcjonalne

**Status:** szkic dydaktyczny do niezależnego przeglądu klinicznego i próbnego importu. Pracujemy na fikcyjnych raportach. Nie jest to instrukcja samodzielnego prowadzenia prób, doboru tlenu ani klasyfikowania osób do wysiłku. Punkt wyjścia: [lekcja 3.9 o wydolności funkcjonalnej](3_9_ocena_wydolnosci_funkcjonalnej.md).

## 4.7.1. Najpierw nazwij próbę i jej główny wynik

Po ćwiczeniu uczestnik potrafi wskazać protokół, główną miarę, warunki badania, jakość pomiaru saturacji i informację o zakończeniu. Dystans marszu nie jest tym samym co czas wytrzymałości ani szczytowy pobór tlenu. Sama nazwa „test wysiłkowy” nie rozstrzyga, co mierzono. Poniższe rozróżnienia opierają się na standardzie prób marszowych u dorosłych z przewlekłą chorobą układu oddechowego [1] i stanowisku ERS w sprawie CPET [2].

| Próba | Jakiego wyniku szukać w raporcie | Czego nie zamieniać na tę miarę |
| --- | --- | --- |
| Test sześciominutowego marszu, 6MWT | Dystans w metrach, warunki marszu i ewentualne przerwy. | Nie zastępuj nim szczytowego poboru tlenu. |
| Narastający test wahadłowy, ISWT | Dystans i nazwę protokołu, w którym tempo narasta w sposób wyznaczony z zewnątrz. | Nie porównuj metrów wprost do 6MWT tylko dlatego, że jednostka jest taka sama. |
| Wytrzymałościowy test wahadłowy, ESWT | Czas wytrzymałości i zapisaną prędkość protokołu. | Nie przedstawiaj czasu jako dystansu ani nie porównuj bez ustalenia prędkości. |
| Sercowo-płucna próba wysiłkowa, CPET | Protokół, obciążenie i pomiary wymiany gazowej, np. szczytowy pobór tlenu z jednostką. | Nie utożsamiaj każdej próby na ergometrze z CPET: sprawdź, czy rejestrowano wymianę gazową. |

## 4.7.2. Najniższa saturacja i wartość końcowa

W [standardzie ERS/ATS prób marszowych](https://doi.org/10.1183/09031936.00150314) [1] zwrócono uwagę, że najniższa zarejestrowana saturacja nie musi wystąpić na końcu marszu. Przy przekazaniu zachowaj oddzielnie wartość początkową, najniższą wiarygodną w dostępnej rejestracji oraz końcową, jeżeli każdą z nich faktycznie zapisano. Jeśli odczytano tylko wartość przed i po wysiłku, nie nazywaj niższej z nich minimum całej próby. Zastrzeżenie o jakości sygnału musi zostać przy wyniku. Nie wyznaczamy progu desaturacji, wskazań do tlenoterapii ani kryteriów kwalifikacji.

```mermaid
flowchart TD
    A["Ustal nazwę i protokół próby"] --> B["Odczytaj miarę główną i jednostkę"]
    B --> C["Oddziel SpO2 wyjściową, najniższą i końcową"]
    C --> D["Zachowaj jakość zapisu i powód zakończenia"]
    D --> E["Opisz różnicę tylko w granicach porównywalności"]
```

**Odpowiednik tekstowy:** ustal protokół i miarę, nazwij trzy różne momenty pomiaru saturacji, odnotuj ograniczenia zapisu i przyczynę zakończenia. Dopiero wtedy oceń, czy raporty można porównać opisowo.

### 4.7.2.1. Najniższa liczba a najniższy wiarygodny odczyt

Standard prób marszowych ERS/ATS [1] wiąże wiarygodność pomiaru SpO₂ z odpowiednią jakością sygnału tętna. W raporcie rozdziel wartość widoczną w zapisie, opis jakości sygnału oraz to, co pracownia uznała za najniższy wiarygodny odczyt. Nie przyjmuj, że każdy krótki spadek jest błędem urządzenia. Nie zastępuj też niewiarygodnego odcinka wartością z końca próby. FDA [4] przypomina, że na dokładność pulsoksymetrii wpływają m.in. krążenie obwodowe i pigmentacja skóry. Brak ostrzeżenia o jakości nie gwarantuje prawidłowości odczytu, a z samego raportu nie wylicza się indywidualnej korekty.

| Karta | Fikcyjna dokumentacja | Co można przekazać |
| --- | --- | --- |
| SJ1 | Najniższa liczba wystąpiła w odcinku z oznaczeniem słabego sygnału; w pozostałej części są ocenialne dane. | Podaj, że najniższa liczba pochodzi z odcinka zakwestionowanego. Nie przypisuj mu przyczyny na podstawie samego kształtu zapisu. |
| SJ2 | Zapis skrócony pokazuje tylko pomiar początkowy i końcowy, oba z potwierdzoną jakością. | Są dwie ocenialne wartości. Minimum w całej próbie nadal pozostaje nieznane. |
| SJ3 | Raport techniczny podaje minimum ocenione jako wiarygodne i odnotowuje lukę na początku. | Podaj odczyt wraz z zakresem obserwacji. Nie opisuj odcinka bez danych. |
| SJ4 | W notatce zapisano objaw, lecz w tej chwili nie ma wiarygodnego odczytu. | Przekaż objaw i osobno brak pomiaru. Nie ignoruj objawu z powodu luki ani nie dopisuj wartości. |

W [karcie jakości sygnału SpO₂ (CSV)](materialy/4_7_karta_jakosci_sygnalu_spo2.csv) dla SJ1 i SJ3 wskaż, w którym odcinku można odczytać wynik i czego nadal nie wiadomo. Nie oceniamy na tej podstawie kwalifikacji do wysiłku, doboru tlenu ani przyczyn objawów.

## 4.7.3. Cztery fikcyjne raporty

| Karta | Odczyt | Właściwe przekazanie |
| --- | --- | --- |
| WY1 | 6MWT: podano wartości SpO₂ przed i po, bez przebiegu. | Zachowaj obie wartości. Minimum w trakcie nie jest potwierdzone. |
| WY2 | Dwa testy mają wynik w metrach, ale jeden to 6MWT, drugi ISWT. | Podaj metodę przy każdym wyniku; nie wnioskuj o zmianie wydolności z różnicy samych metrów. |
| WY3 | W podsumowaniu jest ergometr i wartości mocy, brak opisu wymiany gazowej. | Potwierdzono rodzaj wysiłku i moc. Nie dopisuj pomiaru VO₂ ani nazwy CPET bez pełnej dokumentacji. |
| WY4 | Raport opisuje zakończenie przed czasem i podaje przyczynę. | Zachowaj rzeczywisty czas, zarejestrowane dane i przyczynę. Nie oznaczaj protokołu jako ukończonego zgodnie z planem. |

**Ćwiczenie:** uzupełnij [kartę odczytu próby wysiłkowej (CSV)](materialy/4_7_karta_odczytu_proby_wysilkowej.csv) i [11 pytań GIFT](question-bank/4_7.gift). Przy WY1 nazwij, która obserwacja jest nieobecna. Przy WY4 oddziel decyzję o zakończeniu od przyczyny opisanej w raporcie. W rzeczywistej pracowni kwalifikacja, przeciwwskazania, monitorowanie i decyzja o przerwaniu należą do właściwie przeszkolonego zespołu zgodnie z lokalną procedurą.

### 4.7.3.1. Dwie próby marszowe: odnotuj warunki przed porównaniem

Sam wynik w metrach nie opisuje całej próby. W porównaniu powtarzanych raportów 6MWT zwróć uwagę na przebieg trasy, sposób przekazywania wskazówek, odnotowane pomoce do chodzenia oraz warunki korzystania z tlenu, jeśli miało to zastosowanie. To pola do odczytu dokumentacji, nie instrukcja zmiany sprzętu lub tlenoterapii. Standard ERS/ATS [1] opisuje wpływ metodyki na wynik i efekt uczenia się przy powtarzaniu 6MWT i ISWT. Wyższy drugi wynik nie dowodzi więc samodzielnie poprawy po leczeniu. Efekt uczenia się jest możliwym wyjaśnieniem, nie rozpoznaniem przyczyny u danej osoby.

| Karta | Fikcyjna para raportów | Jak ograniczyć wniosek |
| --- | --- | --- |
| PM1 | Pierwszy i drugi 6MWT odbyły się tego samego dnia przy zapisanych tych samych warunkach; drugi dystans jest dłuższy. | Zapisz oba dystanse i kolejność. Zaznacz możliwość efektu uczenia się, nie przypisując mu całej różnicy. |
| PM2 | Oba raporty opisują 6MWT, ale zmienił się układ trasy. | Zachowaj wyniki osobno i nazwij zmianę warunków; nie wyciągaj wniosku z samych metrów. |
| PM3 | Pierwszy raport opisuje użycie pomocy do chodzenia, drugi nic o niej nie mówi. | Brak wpisu oznacz jako brak informacji, nie jako próbę bez pomocy. |
| PM4 | Podsumowanie podaje tylko lepszy wynik z dwóch prób i nie wskazuje, z której pochodzi. | Odróżnij wybrany wynik od obu wyników źródłowych. Bez pierwotnego zapisu nie odtwarzaj kolejności. |

W [karcie porównania powtórzeń (CSV)](materialy/4_7_karta_porownania_powtorzen.csv) zapisz: metodę, kolejność, warunki wspólne i różnice oraz ograniczony wniosek. Rozróżnij „warunki się zmieniły” (PM2) od „warunków nie udokumentowano” (PM3). Decyzja o wykonaniu lub powtórzeniu próby należy do właściwego zespołu; ćwiczenie nie ustala progów ani zaleceń klinicznych.

### 4.7.3.2. Szczytowy pobór tlenu nie potwierdza osiągnięcia maksimum

W raporcie CPET odróżniaj **VO₂peak**, czyli szczytowy pobór tlenu odnotowany w danej próbie zgodnie z jej sposobem opracowania danych, od **VO₂max**, czyli maksymalnego poboru tlenu. Stanowisko ERS [2] omawia plateau przy wzroście obciążenia jako sposób odróżniania maksimum od wartości szczytowej. Sam najwyższy wynik w raporcie ani samo zmęczenie tego nie potwierdzają. Jeżeli raport nie dokumentuje podstawy oceny, przepisz jego dokładne oznaczenie i ograniczenie. Nie zmieniaj etykiety, nie obliczaj własnego maksimum i nie wyciągaj wniosku o przyczynie przerwania na podstawie samego wyniku.

| Karta | Fikcyjna dokumentacja | Wpis do przekazania |
| --- | --- | --- |
| CT1 | Raport podaje VO₂peak i jednostkę, nie opisuje plateau. | Zachowaj VO₂peak. Brak zapisu plateau nie dowodzi ani osiągnięcia, ani nieosiągnięcia maksimum. |
| CT2 | Raport podaje VO₂peak i odnotowuje zakończenie z powodu objawu. | Przekaż obie informacje osobno. Nie zamieniaj wyniku w rozpoznanie przyczyny objawu. |
| CT3 | Dwa wyniki opisano jednostkami L/min i mL/kg/min. | Zachowaj jednostki przy liczbach. Nie porównuj wielkości bez ustalenia ich postaci i właściwego kontekstu. |
| CT4 | Podsumowanie zawiera słowo „maksymalny”, ale udostępniony zapis techniczny podaje wyłącznie VO₂peak. | Wskaż rozbieżność nazwy i dokument źródłowy. Poproś o weryfikację opisu zamiast dopisywać brakujące kryterium. |

W [karcie szczytowego poboru tlenu (CSV)](materialy/4_7_karta_szczytowego_poboru_tlenu.csv) dla CT1 i CT4 rozdziel obserwowany wynik od twierdzenia, którego nie potwierdzono. Dla CT2 odczytaj powód zakończenia z dokumentu, a nie z liczby. Nie stosujemy tu progów wysiłku, nie kwalifikujemy do próby ani nie podajemy instrukcji jej wykonania.


### 4.7.3.3. Nachylenie VE względem VCO₂ a najniższy iloraz

W CPET **VE** to wentylacja minutowa, a **VCO₂** to objętość wydalanego dwutlenku węgla na jednostkę czasu. **Iloraz VE/VCO₂** dotyczy określonej obserwacji albo okna uśrednienia. **Nadir ilorazu** to najniższa wartość ilorazu w analizowanym zakresie. **Nachylenie VE względem VCO₂** opisuje natomiast zależność między tymi wielkościami w wybranym odcinku danych, a nie dzielenie dwóch wartości z jednego pomiaru. Tabela 6 stanowiska ERS [2] wymienia nachylenie i nadir oddzielnie. W odczycie raportu sprawdź nazwę miary oraz sposób i zakres wyznaczenia; nie podstawiaj jednej w miejsce drugiej.

| Karta | Fikcyjny fragment raportu | Co zachować przy przekazaniu |
| --- | --- | --- |
| WC1 | „VE/VCO₂: 32”. Nie wiadomo, czy to nachylenie, minimum ilorazu czy iloraz w wybranej fazie. | Zachowaj dokładną etykietę i wskaż, że rodzaj miary jest nieustalony. |
| WC2 | Ten sam raport podaje „nadir ilorazu 29” oraz „nachylenie 31”. | Zachowaj obie miary. Wartości nie muszą się zgadzać i nie są dwiema wersjami jednej liczby. |
| WC3 | Jeden raport oblicza nachylenie do określonego punktu próby, drugi obejmuje cały wysiłek. | Zanotuj różne odcinki obliczeń. Nie interpretuj samej różnicy nachyleń jako zmiany stanu. |
| WC4 | W raporcie drugiej próby nie podano nachylenia, lecz podano nadir. | Nie uzupełniaj nachylenia wartością nadiru. Wskaż, której miary brakuje. |

**Przykład czysto rachunkowy:** dwa fikcyjne, współliniowe punkty to VCO₂ 1,0 i 2,0 L/min przy VE odpowiednio 32 i 58 L/min. Ilorazy w tych punktach to 32 i 29. Nachylenie prostej między nimi to (58 − 32)/(2,0 − 1,0) = 26. Najniższy iloraz spośród tych dwóch punktów nie musi być minimum całej próby. Przykład ilustruje różnicę pojęć, nie zastępuje opracowania przebiegu CPET.

Uzupełnij [kartę wentylacji i CO₂ (CSV)](materialy/4_7_karta_wentylacji_i_co2.csv). Dla WC1 i WC4 wpisz, jakiej informacji potrzebujesz przed porównaniem. Nie stosuj tych przykładów jako norm, progów ani dowodu na przyczynę ograniczenia wysiłku. Wnioski kliniczne opierają się na całym badaniu i jego kontekście.


### 4.7.3.4. RER: wskaźnik z określonej fazy, nie rozstrzygnięcie o maksymalnym wysiłku

W raporcie CPET współczynnik wymiany oddechowej (**RER**) jest ilorazem wydalania CO₂ (**VCO₂**) i poboru tlenu (**VO₂**), wyrażonych w tych samych jednostkach. Nie jest ilorazem wentylacji do wydalania CO₂ (**VE/VCO₂**) z poprzedniego ćwiczenia. Zapisuj, czy raport dotyczy spoczynku, określonego odcinka próby czy wartości szczytowej oraz jak opisano opracowanie danych. Jeśli momentu nie podano, zachowaj wartość z zastrzeżeniem, nie przypisuj jej do fazy.

Stanowisko ERS [2], w części dotyczącej oceny odpowiedzi wysiłkowej, opisuje RER jako jedną z przesłanek przy ocenie wysiłku, a nie samodzielny dowód jego maksymalności. RER w spoczynku wymaga osobnego odczytu. Nie wnioskuj z jednej liczby o motywacji badanej osoby ani o przyczynie przerwania próby. To ćwiczenie interpretacji raportu, nie instrukcja wykonania próby, doboru progów lub rozpoznania.

| Karta | Fikcyjna notatka | Co przekazać |
| --- | --- | --- |
| RE1 | Wydruk pokazuje RER 1,10, ale bez czasu względem początku lub oznaczenia fazy próby. | Zachowaj dokładną wartość i odnotuj, że nie wiadomo, w której fazie ją wyznaczono. |
| RE2 | Raport oddzielnie podaje RER w spoczynku i RER szczytowy. | Zapisz obie wartości z właściwymi etykietami. Nie porównuj ich tak, jakby pochodziły z jednej fazy. |
| RE3 | Zapis zawiera RER na końcu próby i podaje przyczynę zakończenia. | Zachowaj miarę i udokumentowaną przyczynę jako osobne informacje. Nie wywódź przyczyny z RER. |
| RE4 | Nagłówek tabeli używa nazwy RER zamiennie z VE/VCO₂. | Wskaż sprzeczność i poproś o odczyt definicji użytej miary. Nie dopasowuj nazwy na podstawie liczby. |

W [karcie odczytu RER (CSV)](materialy/4_7_karta_rer.csv) zaznacz, którą część notatki możesz przepisać bez zastrzeżenia, a której nie. Dla RE1 i RE4 przygotuj pytanie do osoby, która sporządziła raport.

### 4.7.3.5. Bieżnia i cykloergometr: ta sama miara, niekoniecznie porównywalna próba

Jeśli dwa raporty CPET podają szczytowy pobór tlenu w tych samych jednostkach, zapisz jeszcze **tryb wysiłku, protokół i użyte odniesienie**, zanim opiszesz zmianę. Stanowisko ERS [2] rozróżnia protokoły dla cykloergometru i bieżni; omawia też ograniczenia bezpośredniego porównania obu trybów. Zmiana trybu nie unieważnia pojedynczego odczytu, ale same dwie liczby nie pozwalają oddzielić wpływu metody od zmiany stanu badanej osoby. Wartość zmierzona i procent wartości należnej w raporcie pozostają osobnymi polami.

| Karta | Fikcyjna para raportów | Zapis do przekazania |
| --- | --- | --- |
| TC1 | W pierwszym raporcie bieżnia, w drugim cykloergometr. Nazwa i jednostka poboru tlenu są identyczne. | Zachowaj oba wyniki z oznaczeniem trybu. Nie interpretuj samej różnicy jako poprawy ani pogorszenia. |
| TC2 | Oba raporty opisują cykloergometr. Tylko jeden podaje protokół narastania obciążenia. | Ten sam typ urządzenia nie uzupełnia brakującego protokołu. Oznacz ograniczenie porównania. |
| TC3 | Oba raporty podają procent wartości należnej, ale używają różnych opisanych odniesień. | Podaj odniesienia oddzielnie. Nie traktuj zmiany procentu jako bezpośredniej zmiany pomiaru. |
| TC4 | Wydruk podaje szczytowy pobór tlenu. Pole trybu jest puste; wzmianka o chodzie dotyczy osobnego wywiadu. | Przepisz wynik i zaznacz brak trybu. Nie wywnioskuj użycia bieżni z wywiadu. |

W [karcie trybu CPET (CSV)](materialy/4_7_karta_trybu_cpet.csv) napisz dwie wersje przekazania TC1: najpierw liczby i metody, potem jedno zdanie o granicy wnioskowania. Nie przeliczaj wyniku między trybami ani nie wybieraj protokołu na podstawie ćwiczenia. Materiał dotyczy dokumentacji, nie decyzji klinicznych ani wykonywania próby.

### 4.7.3.6. Puls tlenowy: iloraz, nie bezpośredni pomiar objętości wyrzutowej

Puls tlenowy to iloraz poboru tlenu i częstości rytmu serca z odpowiadającego odcinka próby. Przepisując wynik, zachowaj jednostkę, moment pomiaru i opis przebiegu, jeśli są dostępne. W stanowisku ERS [2] iloraz ten jest jedną z dodatkowych miar interpretacji CPET. Zależy on od objętości wyrzutowej i różnicy zawartości tlenu między krwią tętniczą a żylną; nie odczytuj z niego objętości wyrzutowej jako wartości zmierzonej bezpośrednio. W [badaniu porównawczym Degani-Costa i wsp.](https://doi.org/10.1183/23120541.00108-2018) [5] analizowano przebiegi w określonych grupach. Nie traktujemy tego badania jako samodzielnej podstawy rozpoznania z jednego wykresu.

| Karta | Fikcyjna notatka | Co przekazać |
| --- | --- | --- |
| PT1 | Wydruk opisuje puls tlenowy w ml tlenu na uderzenie. | Zapisz nazwę i jednostkę. Nie przenoś liczby do rubryki objętości wyrzutowej. |
| PT2 | Dostępna jest wartość końcowa, bez wykresu w trakcie próby. | Zachowaj wartość końcową i zaznacz brak przebiegu. Nie potwierdzaj wypłaszczenia. |
| PT3 | W jednym raporcie zestawiono pobór tlenu przy szczycie i częstość rytmu z odpoczynku. | Nie wyliczaj z nich wspólnego ilorazu; pochodzą z różnych faz. |
| PT4 | Raport opisuje wypłaszczenie przebiegu, ale nie podaje jego przyczyny. | Przekaż zaobserwowany opis bez zamiany go na rozpoznanie. |

W [karcie pulsu tlenowego (CSV)](materialy/4_7_karta_pulsu_tlenowego.csv) oddziel samą miarę, dostępny fragment przebiegu i ograniczenie interpretacji. Dla PT2 i PT4 przygotuj zdania przekazania, które nie dodają niezaobserwanych informacji. To ćwiczenie odczytu raportu, nie instrukcja wykonania próby lub decyzji klinicznej.

### 4.7.3.7. ESWT: czas wyniku i przyczyna zakończenia

W opisie wytrzymałościowego testu wahadłowego zapisz osobno czas, prędkość protokołu i udokumentowany powód zakończenia. Standard techniczny ERS/ATS [1] opisuje czas wytrzymałości jako główną miarę ESWT i odróżnia go od parametrów wykonania. **Osiągnięcie limitu protokołu nie oznacza, że w tym samym momencie wystąpiło ograniczenie wysiłku.** Jeśli raport nie rozstrzyga, co zakończyło próbę, pozostaw tę informację jako nieustaloną.

| Karta | Fikcyjna notatka | Co przekazać |
| --- | --- | --- |
| ZE1 | Raport podaje zakończenie z powodu osiągnięcia limitu protokołu. | Zapisz czas i powód; nie dopisuj objawu ani dalszego możliwego czasu. |
| ZE2 | Dwie próby trwają tyle samo, ale mają różne udokumentowane prędkości. | Zostaw obie prędkości przy wynikach. Równe czasy nie dowodzą równoważności prób. |
| ZE3 | Próba kończy się wcześniej, a raport wskazuje przerwę techniczną. | Zanotuj odcinek zaobserwowany i przyczynę techniczną. Nie opisuj tego jako granicy tolerancji wysiłku. |
| ZE4 | Na wydruku jest czas, lecz brak prędkości i przyczyny zakończenia. | Przekaż to, co odczytano, i dwa odrębne braki. Nie odtwarzaj ich z pamięci. |

W [karcie zakończenia ESWT (CSV)](materialy/4_7_karta_zakonczenia_eswt.csv) określ, czy czas ma udokumentowaną przyczynę końca. Zestaw ZE1 z ZE3 i zapisz, dlaczego żaden z tych zapisów nie dowodzi samodzielnie maksymalnej tolerancji wysiłku. To ćwiczenie odczytu dokumentacji, nie instrukcja prowadzenia testu lub ustalania prędkości.

### 4.7.3.8. Rezerwa wentylacyjna w CPET: z czego powstał wynik?

**Cel:** odróżnić wentylację minutową w szczycie wysiłku (VEpeak) od wartości odniesienia, czyli maksymalnej dowolnej wentylacji (MVV). Przyjmij tylko tę postać wskaźnika, którą definiuje raport. W tym ćwiczeniu rezerwa bezwzględna to MVV minus VEpeak, a rezerwa względna to ta różnica podzielona przez MVV, podana w procentach. Procent wykorzystanej wentylacji to inna miara: VEpeak podzielone przez MVV. Dla tej samej pary wartości obie miary procentowe uzupełniają się do 100%, ale ich nazwy i kierunek nie są wymienne.

Stanowisko ERS [2, tab. 4] odróżnia bezpośrednio zmierzoną MVV od wartości oszacowanej i opisuje więcej niż jedną metodę estymacji. Zapisz, czy MVV zmierzono, oszacowano, czy metody nie podano. Zmiana podstawy może zmienić samą liczbę nawet przy niezmienionej VEpeak. Nie rozpoznawaj przyczyny ograniczenia wysiłku na podstawie jednej liczby. Nie stosujemy progów, nie dobieramy wzoru dla pacjenta i nie prowadzimy próby na podstawie tych kart.

| Karta | Fikcyjny zapis | Co zachować w przekazaniu |
| --- | --- | --- |
| RW1 | VEpeak 72 l/min. MVV zmierzona: 100 l/min. | Rezerwa 28 l/min i 28%. Wykorzystana część MVV wynosi 72%, nie 28%. |
| RW2 | VEpeak także 72 l/min, ale MVV 90 l/min z estymacji. | Rezerwa 18 l/min i 20%. Różnica względem RW1 nie dowodzi pogorszenia; zmieniono podstawę porównania. |
| RW3 | W podsumowaniu jest „80% MVV”. Nie podano osobnej wartości MVV ani sposobu jej uzyskania. | Zachowaj źródłową nazwę wskaźnika i brak danych. Nie dopisuj wartości w l/min ani nie nazywaj 80% rezerwą. |
| RW4 | Raport ma wartość VEpeak, ale przy MVV jest „brak danych”. | Zachowaj VEpeak. Nie podstawiaj zera ani nie licz rezerwy bez podstawy. |

**Ćwiczenie:** uzupełnij [kartę rezerwy wentylacyjnej (CSV)](materialy/4_7_karta_rezerwy_wentylacyjnej.csv). Wyjaśnij w jednym zdaniu, dlaczego RW1 i RW2 dają różne wyniki. Dla RW3 nazwij pola, o które trzeba dopytać przed porównaniem. To ćwiczenie rachunkowe i dokumentacyjne, nie instrukcja kliniczna.

### 4.7.3.9. Pojemność wdechowa: faza próby i jakość pomiaru

**Cel:** odróżnić pojedynczą pojemność wdechową (IC) od zmiany między porównywalnymi fazami próby CPET. Stanowisko ERS [2] omawia seryjne pomiary IC przy ocenie dynamicznej hiperinflacji, jeżeli są dostępne. W tym ćwiczeniu zmiana oznacza IC w opisanej fazie wysiłku minus IC w spoczynku. Odczytaj jednostkę, moment lub obciążenie oraz informację, czy obie wartości są przydatne do porównania. Spadek można opisać liczbowo bez rozstrzygania przyczyny duszności. Wnioskowanie o zmianie objętości końcowowydechowej na podstawie IC zakłada, że całkowita pojemność płuc jest w porównywanych momentach w przybliżeniu stała.

| Karta | Fikcyjna sytuacja | Co można przekazać |
| --- | --- | --- |
| IW1 | W wiarygodnych zapisach IC to 2,10 l w spoczynku oraz 1,70 l przy udokumentowanym obciążeniu. | Różnica w tej fazie wynosi −0,40 l. Nie nazywaj jej wynikiem szczytowym, jeśli pomiar nie pochodzi ze szczytu. |
| IW2 | Wpis z wysiłku podano bez wartości spoczynkowej. | Zachowaj podaną wartość i fazę. Nie licz zmiany od nieznanej podstawy. |
| IW3 | Obie liczby są dostępne, lecz przy wartości wysiłkowej zapisano, że pomiar jest nienadający się do interpretacji. | Nie traktuj różnicy arytmetycznej jako potwierdzonej zmiany fizjologicznej. |
| IW4 | W pierwszym raporcie IC podczas konkretnego obciążenia, w drugim tylko pomiar po zakończeniu wysiłku. | Zachowaj rozróżnienie faz. Sam wspólny nagłówek „IC po wysiłku” w podsumowaniu ich nie ujednolica. |

**Ćwiczenie:** na [karcie pojemności wdechowej (CSV)](materialy/4_7_karta_pojemnosci_wdechowej.csv) podaj dla IW1 kierunek i wartość zmiany wraz z fazą. Dla IW2 i IW3 nazwij dwa różne powody, dla których nie można przedstawić porównywalnej zmiany. To praca na fikcyjnych raportach, nie instrukcja pomiaru, diagnozy ani kwalifikacji do leczenia.

### 4.7.3.10. Spadek tętna po wysiłku: chwila odniesienia i warunki odpoczynku

W stanowisku ERS [2] obserwacja po wysiłku jest odrębną fazą próby CPET. Przy odczycie różnicy tętna zapisz **od jakiej wartości odejmowano, po ilu sekundach dokonano drugiego odczytu i co osoba robiła w tym czasie**. Tętno podczas powolnego ruchu w fazie odpoczynku nie jest odczytem w tych samych warunkach co tętno po całkowitym zatrzymaniu. Najwyższa zaobserwowana wartość i wartość z chwili zakończenia wysiłku nie muszą być jednakowe. W poniższych fikcyjnych danych różnicę definiujemy jako tętno z chwili zakończenia wysiłku minus tętno odczytane w opisanym momencie odpoczynku. Nie jest to uniwersalna definicja każdego pola HRR w raporcie ani próg kliniczny.

| Karta | Fikcyjna sytuacja | Co można przekazać |
| --- | --- | --- |
| HR1 | W chwili zakończenia wysiłku 150/min, po 60 s powolnego ruchu 128/min. | Spadek o 22/min do 60. sekundy, przy aktywnym odpoczynku. |
| HR2 | Zapis: 150/min przy zakończeniu, 128/min po 120 s. | Spadek liczbowo taki sam jak w HR1, ale dotyczy drugiej minuty i nie zastępuje odczytu po 60 s. |
| HR3 | Raport podaje 150/min jako maksimum, 143/min przy zakończeniu i 128/min po 60 s; osoba w tym czasie siedziała bez ruchu. | Według definicji ćwiczenia spadek wynosi 15/min. Odejmowanie od maksimum dałoby 22/min, ale byłaby to inna miara. Nie porównuj bezpośrednio z aktywnym odpoczynkiem z HR1. |
| HR4 | Po 60 s wpisano 128/min z adnotacją „sygnał nieczytelny”. | Nie przedstawiaj wyliczonego spadku jako potwierdzonego. Zachowaj informację o jakości sygnału i o dostępnych odczytach. |

**Ćwiczenie:** na [karcie spadku tętna (CSV)](materialy/4_7_karta_spadku_tetna.csv) odróżnij w HR2 czas od wielkości zmiany; w HR3 opisz dwie podstawy odejmowania, a w HR4 wpisz, dlaczego wynik nie został potwierdzony. To ćwiczenie z czytania raportu, nie instrukcja prowadzenia próby ani rozpoznawania przyczyny duszności.

### 4.7.3.11. Oceny objawów w skali Borga: duszność i zmęczenie nóg zapisuj oddzielnie

W stanowisku ERS [2] oceny odczuwanej duszności i zmęczenia nóg są odrębnymi informacjami z próby wysiłkowej. W przykładowym raporcie obie liczby mają wartość tylko wtedy, gdy wiadomo **czego dotyczą, w jakiej skali je zapisano i w której fazie próby je zebrano**. Zapis „Borg 4” nie rozstrzyga, czy osoba oceniała duszność, zmęczenie nóg, czy ogólny wysiłek. Wyniku przy ostatnim obciążeniu nie zastępuje się odczytem po odpoczynku. Ocen objawów nie sumuje się ani nie traktuje jako potwierdzenia przyczyny przerwania próby.

| Karta | Fikcyjna sytuacja | Co można przekazać |
| --- | --- | --- |
| BG1 | Przy ostatnim obciążeniu w tym samym formularzu zapisano duszność 4 i zmęczenie nóg 4. | Podaj obie oceny odrębnie. Taka sama liczba nie czyni z nich jednego objawu. |
| BG2 | „Borg 4 po zakończeniu”. Wpis nie określa objawu ani wersji skali. | Nie przypisuj liczby duszności ani nie porównuj jej z innym wynikiem bez wyjaśnienia. |
| BG3 | Duszność wpisano przy ostatnim obciążeniu, zmęczenie nóg po minucie odpoczynku. | Zachowaj dwie fazy, nie pokazuj liczb jako pomiarów równoczesnych. |
| BG4 | Duszność odnotowano liczbowo. Pole zmęczenia nóg jest puste; przyczynę przerwania podano osobno. | Puste pole nie oznacza zera. Przyczyny przerwania nie należy wyprowadzać z jedynej wpisanej oceny. |

**Ćwiczenie:** na [karcie objawów w skali Borga (CSV)](materialy/4_7_karta_objawow_borg.csv) wypisz przedmiot, skalę i fazę. Dla BG2 oznacz nieznane pola. Dla BG4 podaj dwa zdania: o odnotowanej ocenie i o ograniczeniu jej porównania z inną próbą. Wszystkie dane są fikcyjne. Karta służy analizie raportów, nie jest instrukcją przeprowadzania próby, interpretacji progów ani diagnozowania.

### 4.7.3.12. Moc na cykloergometrze i pobór tlenu to dwa różne wyniki

**Cel ćwiczenia:** wskazać, która kolumna opisuje zewnętrzne obciążenie mechaniczne (WR, w W), a która odpowiedź organizmu (V̇O₂, np. w L/min). W raporcie CPET ustal protokół, fazę i chwilę lub okno uśredniania każdej wartości. Stanowisko ERS wymienia osobno szczytową moc i szczytowy pobór tlenu. Odczyty opisane jako „szczytowe” nie muszą pochodzić z jednej chwili; ich iloraz nie jest nachyleniem zależności V̇O₂ od WR. Analiza nachylenia wymaga serii pomiarów i opisanej metody, a nie dzielenia dwóch maksimów.

| Karta | Fikcyjny zapis | Co można napisać na podstawie zapisu |
| --- | --- | --- |
| MT1 | 0 W dodatkowego obciążenia w fazie pedałowania bez obciążenia; V̇O₂ 0,48 L/min. | Zerowe nastawione obciążenie nie oznacza zerowego zużycia tlenu ani spoczynku. Zachowaj nazwę fazy. |
| MT2 | 100 W przy końcu narastania; V̇O₂peak 1,42 L/min z okna kończącego się 20 s wcześniej. | Podaj osobno obie wartości i ich odniesienia czasowe; nie przypisuj całego okna V̇O₂ do ostatnich 100 W. |
| MT3 | WR 70 W i V̇O₂ 1,05 L/min z tego samego etapu w raporcie; innych par nie ma. | Można opisać ten etap. Jedna para wartości nie wystarcza do wyznaczenia nachylenia. |
| MT4 | Udokumentowano WRpeak 95 W; kanał wymiany gazowej oznaczony jako technicznie nieocenialny. | Podaj moc i przyczynę braku wyniku V̇O₂, bez podstawiania zera ani szacowania szczytowego poboru tlenu z samych W. |

[Karta CSV](./materialy/4_7_karta_mocy_i_poboru_tlenu.csv). Wszystkie liczby są fikcyjne. Karta ćwiczy odczyt dokumentacji, nie ustala protokołu, normy ani kryteriów diagnostycznych. Porównanie różnych prób wymaga zgodności pytania i metodyki, nie tylko tych samych jednostek.

**Źródło:** Radtke T, Crook S, Kaltsakas G, et al. ERS statement on standardisation of cardiopulmonary exercise testing in chronic lung diseases. Eur Respir Rev. 2019;28(154):180101. doi:[10.1183/16000617.0101-2018](https://doi.org/10.1183/16000617.0101-2018). Tabela 4 i część o interpretacji; stanowisko europejskie, nie lokalna instrukcja wykonywania próby.

### 4.7.3.13. W 6MWT przerwa w marszu nie oznacza przerwy w pomiarze czasu

**Cel ćwiczenia:** oddzielić czas trwania próby, czas samego marszu, dystans i status zakończenia. Standard ERS/ATS [1] opisuje pomiar bez zatrzymywania zegara w czasie przerwy w marszu. Przy odczycie raportu sprawdź, czy opisano postój i wznowienie, wcześniejsze zakończenie przez zespół albo odstępstwo w działaniu zegara. Tych zdarzeń nie należy zapisywać jako jednego „przerwano”.

| Karta | Fikcyjna dokumentacja | Co można zapisać |
| --- | --- | --- |
| PR1 | Dystans 310 m. Postój od 2:10 do 2:30; pomiar obejmował pełne 6:00 i zegar biegł w czasie postoju. | Zapisz 310 m oraz 20 s postoju. Nie przeliczaj wyniku do sześciu minut samego marszu. |
| PR2 | Zespół zakończył obserwację przy 4:10; do tego momentu udokumentowano 180 m. W raporcie nie ma przyczyny. | Zapisz 180 m do wcześniejszego zakończenia, czas i brak zapisanej przyczyny. Nie dopisuj dystansu za pozostałe minuty. |
| PR3 | Raport podaje 320 m po „6:00”; notatka mówi, że zegar był zatrzymany przez 30 s postoju. | Zaznacz odstępstwo i zachowaj odczyt. Nie traktuj go jako prostego odpowiednika dystansu w standardowym oknie sześciu minut. |
| PR4 | Raport zawiera 250 m i przycisk „stop” w dzienniku urządzenia, bez objaśnienia. | Nie orzekaj, czy dotyczył zegara, marszu czy wcześniejszego zakończenia. Poproś o źródłowy zapis przebiegu, zamiast uzupełniać domysłem. |

[Karta przerw w 6MWT (CSV)](materialy/4_7_karta_przerw_6mwt.csv). To ćwiczenie z czytania gotowej dokumentacji, nie instrukcja wykonania, wznawiania lub przerywania próby. Nie stosuj tej reguły automatycznie do ISWT, ESWT ani innych protokołów. Decyzje dotyczące bezpieczeństwa należą do zespołu prowadzącego.

**Źródło:** Holland AE, Spruit MA, Troosters T, et al. An official European Respiratory Society/American Thoracic Society technical standard: field walking tests in chronic respiratory disease. Eur Respir J. 2014;44(6):1428–46. doi:[10.1183/09031936.00150314](https://doi.org/10.1183/09031936.00150314), część dotycząca 6MWT i dokumentowania wyniku.

### 4.7.3.14. Ten sam zapis przepływu nie oznacza tych samych warunków

**Cel:** rozpoznać, czy raporty powtórzonych prób 6MWT dokumentują porównywalne warunki podawania tlenu. W [standardzie ERS/ATS prób marszowych](https://publications.ersnet.org/content/erj/44/6/1428/) porównanie dystansu między pomiarami wymaga uwzględnienia porównywalności warunków. Gdy w raportach odnotowano tlen, odczytaj osobno przepływ lub ustawienie, urządzenie, tryb ciągły lub impulsowy i sposób transportu. Sama liczba w obu wpisach nie dowodzi, że podawanie było takie samo. To ćwiczenie dotyczy wyłącznie lektury dokumentacji, nie doboru tlenu.

| Karta | Fikcyjna dokumentacja | Odczyt zapisu |
| --- | --- | --- |
| WT1 | Dwa raporty 6MWT podają ten sam tryb dostarczania tlenu, przepływ, urządzenie i sposób przenoszenia. Pozostałe warunki opisano oddzielnie. | Warunki podawania tlenu zapisano jako zgodne. Nadal sprawdź pozostałe warunki porównania. |
| WT2 | W obu raportach wpisano tę samą liczbę przy tlenie, ale jeden wymienia podawanie ciągłe, drugi impulsowe. | Nie traktuj liczb jako równoważnych. Sposób podawania się różni. |
| WT3 | Urządzenie i przepływ opisano tak samo. Za pierwszym razem szedł z nim uczestnik, za drugim było przenoszone przez inną osobę. | Różni się sposób transportu. Wzrost dystansu sam nie rozstrzyga o zmianie wydolności. |
| WT4 | W pierwszym raporcie warunki opisano. Drugi zawiera tylko uwagę «z tlenem», bez urządzenia i trybu. | Warunki drugiej próby nie są dostatecznie udokumentowane. Nie stwierdzaj ani zgodności, ani konkretnej różnicy. |

**Debriefing:** użyj [karty warunków tlenowych (CSV)](materialy/4_7_karta_warunkow_tlenowych_6mwt.csv). Oddziel zgodność zapisu, potwierdzoną różnicę i dokumentację niewystarczającą do porównania. Zachowaj oba wyniki dystansu w raporcie, ale nie przypisuj różnicy samemu pacjentowi ani samemu sposobowi podawania tlenu. Nie jest to instrukcja przerywania, rozpoczynania ani modyfikowania tlenoterapii.

### 4.7.3.15. Zachęta jest warunkiem próby a nie neutralnym tłem

**Cel:** rozpoznać w raporcie porównywanych 6MWT standardowe komunikaty, dodatkową zachętę i brak opisu. [Standard ERS/ATS, część „Conduct” i tabela 6](https://publications.ersnet.org/content/erj/44/6/1428/) wskazuje, że sposób zachęcania wpływa na dystans. Przewiduje standaryzowane komunikaty i odróżnia je od dodatkowych zachęt słownych i pozawerbalnych. W tym ćwiczeniu nie odtwarzamy protokołu, treści komunikatów ani instrukcji prowadzenia badania.

| Karta | Fikcyjna dokumentacja | Odczyt zapisu |
| --- | --- | --- |
| ZM1 | Oba raporty 6MWT odnotowują użycie takich samych standardowych komunikatów i brak dodatkowej motywacji. | Oznacz ten element metodyki jako zgodny. Sprawdź pozostałe warunki, zanim porównasz dystans. |
| ZM2 | W pierwszej próbie zapisano standardowe komunikaty, a w drugiej częste dodatkowe zachęty. | Wskaż zmianę metodyki; nie przypisuj większego dystansu wyłącznie lepszej wydolności. |
| ZM3 | W jednym raporcie opisano tylko standardowe komunikaty, w drugim towarzysząca osoba sygnalizowała gestami tempo. | Odnotuj pozawerbalne podpowiedzi jako dodatkowy element. Nie utożsamiaj ich ze standaryzowaną zachętą. |
| ZM4 | Oba raporty podają dystans, ale tylko pierwszy opisuje sposób zachęcania. | Warunków drugiej próby nie potwierdzono. Brak dokumentacji nie jest informacją o braku zachęt. |

**Debriefing:** w [karcie zachęt 6MWT (CSV)](materialy/4_7_karta_zachet_6mwt.csv) wpisz informację z każdego raportu oddzielnie. Rozróżnij stwierdzoną zgodność, różnicę i brak wystarczających danych. Zachowaj dystanse, ale nie próbuj przeliczać wyniku na hipotetyczny dystans bez zachęty ani ustalać przyczyny zmiany tylko na tej podstawie.

### 4.7.3.16. Minimalna istotna różnica nie jest progiem rozpoznania

**Cel:** odróżnić oszacowanie minimalnej istotnej zmiany dystansu 6MWT (MID) od progu rozpoznania, błędu pomiaru lub indywidualnej oceny poprawy. [Standard ERS/ATS dla dorosłych z przewlekłymi chorobami układu oddechowego](https://publications.ersnet.org/index.php/content/erj/44/6/1428) omawia wartość około 30 m. Autorzy wskazują, że większość tych oszacowań opiera się na danych grupowych i najlepiej służy interpretacji zmian średnich. Nie oznacza to automatycznej decyzji dla pojedynczej osoby ani dla innego protokołu.

| Karta | Fikcyjna dokumentacja | Odczyt zapisu |
| --- | --- | --- |
| MD1 | Średnia zmiana w grupie dorosłych z przewlekłą chorobą oddechową wynosi +32 m. Metodykę ujednolicono; raport podaje przedział obejmujący wartości zarówno poniżej, jak i powyżej 30 m. | Punktowe oszacowanie jest nieco większe niż 30 m, lecz przedział zawiera zmiany po obu stronach tej wartości. |
| MD2 | Jedna osoba ma +32 m, ale odnotowano zmianę układu trasy. | Nie orzekaj poprawy na podstawie samego przekroczenia 30 m. Najpierw uwzględnij zmianę warunków i ograniczenia oszacowania grupowego. |
| MD3 | Raport podaje +28 m średnio i nazywa ten wynik dowodem braku efektu. | Nie utożsamiaj wartości poniżej przybliżonej różnicy istotnej z zerem efektu. Sprawdź niepewność i kontekst. |
| MD4 | Ktoś stosuje wartość 30 m do krótszego testu o innym protokole tylko dlatego, że oba wyniki zapisano w metrach. | Nie przenoś wartości między narzędziami ani populacjami bez weryfikacji. |

**Debriefing:** w [karcie zmiany dystansu (CSV)](materialy/4_7_karta_zmiany_dystansu_mid.csv) odnotuj, czy raport dotyczy grupy czy jednej osoby, czy warunki były zgodne i czy podano niepewność. Nie wyprowadzaj z wartości MID progu kwalifikacji, definicji poprawy pojedynczej osoby ani dowodu skuteczności leczenia.


<a id="pelne-odcinki-iswt"></a>

### 4.7.3.17. W ISWT pełne odcinki wyznaczają raportowany dystans

**Cel:** rozdzielić liczbę ukończonych odcinków, dodatkowy zapis czasu i przyczynę zakończenia. Standard [ERS/ATS dla prób marszowych](https://publications.ersnet.org/content/erj/44/6/1428/) [1] opisuje główny wynik ISWT jako sumę pełnych odcinków po 10 m. Uzupełniający zapis czasu może pomóc w sprawdzeniu ręcznego liczenia, ale nie jest głównym wynikiem ISWT. To nie ta sama miara co główny wynik ESWT (§4.7.3.7).

| Karta | Fikcyjna dokumentacja ISWT | Jak przeczytać wynik |
| --- | --- | --- |
| POI1 | Arkusz potwierdza 24 pełne odcinki i kilka metrów rozpoczętego 25. odcinka. | Zapisz 240 m w głównym polu. Nie zaokrąglaj nieukończonego odcinka do następnej dziesiątki. |
| POI2 | Próba rozpoczęta, ale pierwszy odcinek nie został ukończony. | Dystans według reguły wynosi 0 m. Odróżnij ten zapis od „nie rozpoczęto” lub od braku dokumentacji. |
| POI3 | Zapis czasu jest dostępny; nie podano liczby ukończonych odcinków ani arkusza przebiegu. | Zachowaj czas jako informację pomocniczą. Nie przeliczaj go według stałej prędkości, ponieważ tempo w ISWT narasta. Poproś o dokumentację wyniku. |
| POI4 | Raporty podają po 240 m, ale jeden wymienia zakończenie z powodu objawów, a drugi podaje wyłącznie „zakończono”. | Dystans jest taki sam; powód i warunki nie są równie dobrze udokumentowane. Nie odtwarzaj przyczyny z liczby metrów. |

**Ćwiczenie:** uzupełnij [kartę pełnych odcinków ISWT (CSV)](materialy/4_7_karta_odcinkow_iswt.csv). Zaznacz, gdzie dystans wynika z ukończonych odcinków, a gdzie brakuje informacji. To odczyt fikcyjnych raportów z protokołu opisanego dla dorosłych z przewlekłymi chorobami układu oddechowego, nie instrukcja prowadzenia lub przerywania próby.


<a id="vo2-bazowy-i-na-kilogram"></a>

### 4.7.3.18. W CPET zmiana masy ciała może zmienić wynik na kilogram

**Cel:** rozdzielić wartość bezwzględną VO₂peak od wartości odniesionej do masy ciała i od procentu wartości należnej. [Stanowisko ERS o CPET](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488712/) [2] omawia zapis w litrach na minutę i w mililitrach na kilogram na minutę oraz różne równania odniesienia. Gdy wiadomo, że raport użył podanej masy, wartość na kilogram można prześledzić: pomnóż L/min przez 1000 i podziel przez masę w kg. Procent wartości należnej nie jest żadną z tych jednostek i wymaga ustalenia podstawy odniesienia.

| Karta | Fikcyjna dokumentacja | Wzorcowy odczyt |
| --- | --- | --- |
| VMK1 | Pierwszy zapis: 1,80 L/min przy 90 kg. Drugi: ta sama wartość 1,80 L/min przy 75 kg. | Wartość na kilogram wynosi odpowiednio 20 i 24 mL/kg/min. Zmiana ilorazu wynika w tym przykładzie z mianownika, nie ze zmiany bezwzględnego poboru tlenu. |
| VMK2 | Raporty podają po 25 mL/kg/min, przy masach odpowiednio 60 i 80 kg. | Wartości bezwzględne to 1,50 i 2,00 L/min, jeśli podane masy były mianownikami. Równa wartość na kilogram nie oznacza równego wyniku bezwzględnego. |
| VMK3 | Raport podaje 22 mL/kg/min, lecz nie ujawnia użytej masy. W innej notatce jest pomiar masy z poprzedniego roku. | Nie podstawiaj go automatycznie. Zachowaj podany wynik i adnotację o brakującym mianowniku. |
| VMK4 | Porównanie zawiera dwa takie same wyniki w L/min, ale różne procenty wartości należnej. | Sprawdź równanie odniesienia, populację i dane wejściowe przed wnioskiem. Z samych procentów nie ustalisz przyczyny różnicy. |

**Ćwiczenie:** uzupełnij [kartę jednostek VO₂peak i masy (CSV)](materialy/4_7_karta_vo2_i_masy_ciala.csv). Zapisz jednostkę, mianownik lub równanie odniesienia, jeśli je udokumentowano. Arytmetyka służy wyłącznie czytaniu fikcyjnych raportów; nie wyznacza rozpoznania ani nie zastępuje kontroli jakości i warunków próby.

<a id="dystans-6mwt-i-trasa"></a>

### 4.7.3.19. Dystans 6MWT: jawnie zapisz trasę i niepełny odcinek

**Cel:** sprawdź, z czego pochodzi raportowany dystans. [Standard techniczny ERS/ATS dla dorosłych z przewlekłymi chorobami układu oddechowego](https://publications.ersnet.org/content/erj/44/6/1428/) [1] zaleca płaską trasę długości co najmniej 30 m i uwzględnienie końcowego niepełnego odcinka. Przed rachunkiem sprawdź, co w danym zapisie oznacza „odcinek” lub „okrążenie”. Na potrzeby kart odcinek oznacza pojedyncze przejście między końcami trasy; pełne przejście tam i z powrotem to dwa takie odcinki.

| Karta | Fikcyjna sytuacja | Zapis i granica wniosku |
|---|---|---|
| DTR1 | Trasa 30 m. Zapisano 12 pełnych odcinków po 30 m i jeszcze 8 m przejścia. | Dystans 368 m. Zapisz osobno liczbę pełnych odcinków i pomiar ostatniej części. |
| DTR2 | Trasa 30 m. Formularz definiuje okrążenie jako 60 m. Zanotowano sześć okrążeń i 8 m. | Dystans 368 m. Nie mnożysz liczby okrążeń przez długość jednego przejścia. |
| DTR3 | W raporcie widnieje 12 odcinków, lecz nie podano długości trasy ani ostatniej części. | Dystansu nie można odtworzyć z tego zapisu. Brak danych nie jest ani zerem, ani upoważnieniem do podstawienia długości ze standardu. |
| DTR4 | Archiwum: na trasie 20 m wynik 380 m; w kolejnym raporcie na trasie 30 m wynik 400 m. | Różnica raportowana to 20 m, lecz zmieniły się trasa i liczba nawrotów. Samo odejmowanie nie pozwala przypisać różnicy zmianie wydolności. |

**Praca własna:** [karta DTR (CSV)](materialy/4_7_karta_dystansu_i_trasy_6mwt.csv). W DTR1 i DTR2 opisz, dlaczego różne liczniki prowadzą do tego samego wyniku. W DTR3 odnotuj brak potrzebnej informacji, a w DTR4 oddziel rachunek od wniosku. To ćwiczenie z odczytu dokumentacji, nie instrukcja wykonania próby ani rozpoznanie. Źródło sprawdzono 9 XII 2026 czasu polskiego.

<a id="dystans-6mwt-i-odniesienie"></a>

### 4.7.3.20. Dystans 6MWT: metry a procent wartości należnej

**Cel:** rozdziel wynik pomiaru od wyniku odniesionego do przewidywanej wartości. [Standard techniczny ERS/ATS](https://publications.ersnet.org/content/erj/44/6/1428/) [1] wskazuje dystans jako główny wynik 6MWT. Jeżeli używa się równań referencyjnych, zaleca w miarę możliwości równanie opracowane i sprawdzone w miejscowej populacji. Przed porównaniem procentów sprawdź, czy podano równanie, warunki badania i potrzebne dane wejściowe. W kartach wartości należne są fikcyjnymi danymi do rachunku, nie normami.

| Karta | Fikcyjna sytuacja | Zapis i granica wniosku |
|---|---|---|
| WOD1 | Po dwóch odczytach dokumentacji dystans jest ten sam: 420 m. W raporcie A wartość należna wynosi 600 m, w B 525 m. | Procenty to odpowiednio 70% i 80%. Różnica pochodzi tutaj z mianownika, a nie z dystansu. |
| WOD2 | Dystans 360 m i 80% innej wartości należnej; w drugim przykładzie dystans 440 m i również 80%. | Jednakowe procenty względem różnych wartości należnych nie oznaczają tego samego dystansu ani wyników tej samej osoby. |
| WOD3 | Tabela zawiera 74% wartości należnej, ale brak dystansu w metrach, równania i wartości należnej. | Nie odtwarzaj pomiaru. Zaznacz, że dokument pozwala przepisać procent, ale nie odtworzyć podstawy obliczenia. |
| WOD4 | Oba raporty mają podany dystans i procent, ale w jednym nie opisano trasy i użytej populacji odniesienia. | Przepisz wyniki oddzielnie. Nie interpretuj różnicy jako zmiany wydolności bez sprawdzenia warunków oraz równania. |

**Praca własna:** [karta WOD (CSV)](materialy/4_7_karta_wartosci_odniesienia_6mwt.csv). W WOD1 sprawdź obie proporcje. W WOD3 wypisz dane, których nie dało się odczytać z raportu. Oddziel wynik w metrach, wynik względem odniesienia i ocenę kliniczną. To ćwiczenie z odczytu dokumentacji, nie instrukcja wykonania próby ani rozpoznanie. Źródło sprawdzono 9 XII 2026 czasu polskiego.

<a id="6mwt-najlepszy-wynik-czy-srednia"></a>

### 4.7.3.21. W 6MWT najlepszy dystans z dwóch prób nie jest ich średnią

**Cel:** oddziel dwa wyniki źródłowe, regułę wyboru i różnicę między wizytami. Standard ERS/ATS [1] dla dorosłych z przewlekłymi chorobami układu oddechowego zaleca dwie próby i zapis najlepszego dystansu, gdy pomiar służy ocenie zmiany w czasie lub odpowiedzi na leczenie. Uzasadnieniem jest wpływ powtórzenia próby na wynik. Nie wynika stąd, że każdy pojedynczy 6MWT jest nieważny: standard rozróżnia od tego jednorazowe użycie wyniku. Sam dokument nie jest instrukcją wykonywania lub kwalifikowania do próby.

Jeżeli masz dwa odpowiednie dystanse, do tego porównania wybierz większy; nie zastępuj go średnią ani automatycznie drugim wynikiem. Obok wartości zapisz liczbę i warunki prób, sposób wyboru i czego nie można potwierdzić. Nie odtwarzaj nieodnotowanego wyniku. Jeżeli warunki lub sposób wyboru różnią się między wizytami, wskaż tę różnicę przed interpretacją zmiany.

| Karta | Fikcyjny raport | Jak odczytać zapis |
| --- | --- | --- |
| WDM1 | Dwa kwalifikujące się 6MWT w tych samych warunkach: 305 m i 329 m. | 329 m według reguły najlepszego dystansu, nie średnia 317 m. Zachowaj oba odczyty. |
| WDM2 | Dwie porównywalne próby: najpierw 351 m, potem 340 m. | 351 m. Wynik lepszy nie oznacza obowiązkowo wyniku drugiej próby. |
| WDM3 | Raport z wizyty wyjściowej zawiera jeden wynik 290 m. Na następnej wizycie wpisano lepszy z dwóch: 319 m. | Różnica udokumentowanych wartości wynosi 29 m, ale sposób wyboru nie jest zgodny. Same liczby nie dowodzą odpowiedzi na leczenie. |
| WDM4 | Obie wizyty dokumentują po dwa porównywalne wyniki: 295 i 315 m, następnie 322 i 339 m. | Różnica najlepszych dystansów wynosi 24 m. Jest to obliczenie, nie wniosek o skuteczności ani praktycznym znaczeniu. |
| WDM5 | W podsumowaniu znajdują się 390 m i 365 m. Dłuższy marsz był na innej trasie, a odczyty nazwano równoważnymi. | Zachowaj oba zapisy i wskaż zmianę trasy. Nie wybieraj maksimum bez sprawdzenia, czy obie próby można zestawić. |
| WDM6 | W jednorazowym raporcie opisano 330 m i nie odnotowano drugiej próby. Cel raportu nie został podany. | Zapisz 330 m jako jeden udokumentowany wynik. Nie dopisuj drugiej próby ani powodu jej braku. |

**Ćwiczenie:** [karty WDM (CSV)](materialy/4_7_karta_wyboru_wyniku_6mwt.csv). Dla WDM1–WDM4 zaznacz wartości źródłowe, regułę podsumowania i wszelkie ograniczenia. Wyższy dystans nie rozstrzyga przyczyny zmiany i nie zastępuje oceny klinicznej.

**Źródło:** Holland AE, Spruit MA, Troosters T, Puhan MA, Pepin V, Saey D, et al. An official European Respiratory Society/American Thoracic Society technical standard: field walking tests in chronic respiratory disease. Eur Respir J. 2014;44(6):1428–46. [doi:10.1183/09031936.00150314](https://doi.org/10.1183/09031936.00150314), część o powtarzalności i efekcie uczenia się, odczyt 10 XII 2026.

<a id="cpet-nachylenie-a-splaszczanie"></a>

### 4.7.3.22. W CPET jednakowy przyrost łączny nie oznacza jednakowego przebiegu

W raporcie CPET odróżnij **nachylenie podane dla opisanego zakresu pomiarów** od tego, jak zależność poboru tlenu od mocy zmienia się pod koniec narastania wysiłku. Ten sam przyrost między punktami skrajnymi może ukryć wyraźnie różne przebiegi. Stanowisko ERS dla przewlekłych chorób układu oddechowego uwzględnia nachylenie zależności V̇O₂ od mocy oraz możliwość końcowego spłaszczenia. Wniosek kliniczny wymaga odpowiedniej jakości danych i oceny całej próby.

**Rachunek szkoleniowy:** trzy fikcyjne pary oznaczono P1, P2, P3. Dla każdej pary punktów od późniejszego V̇O₂ odejmij wcześniejsze V̇O₂ i podziel przez odpowiadający im przyrost mocy. Wynik ma jednostkę mL·min⁻¹·W⁻¹. Znak „—” oznacza brak podstaw do obliczenia, nie zero. To różnice dla dwóch punktów użyte jako demonstracja; nie zastępują dopasowania modelu do serii pomiarów ani nie wyznaczają progu rozpoznania. W pierwszych czterech kartach punkty pochodzą z narastającego wysiłku, a NSW5–NSW6 pokazują granice rachunku.

| Karta | Moc WR (W) | Pobór V̇O₂ (mL/min) | P1→P2 | P2→P3 | P1→P3 | Odczyt |
| --- | --- | --- | --- | --- | --- | --- |
| NSW1 | 20 / 40 / 60 | 600 / 800 / 1000 | 10 | 10 | 10 | W obu oknach pobór tlenu narasta w takim samym tempie na wat. |
| NSW2 | 20 / 40 / 60 | 600 / 920 / 1000 | 16 | 4 | 10 | Punkty skrajne są takie jak w NSW1, ale przyrost w końcowym oknie jest mniejszy. Sprawdź przebieg i jakość sygnału. |
| NSW3 | 20 / 30 / 60 | 600 / 700 / 1000 | 10 | 10 | 10 | Większy drugi przyrost poboru tlenu odpowiada większemu przyrostowi mocy. Nachylenia są jednakowe. |
| NSW4 | 20 / 40 / 60 | 600 / — / 1000 | — | — | 10 | Można policzyć przyrost między skrajnymi punktami. Bez punktu pośredniego nie da się porównać okien. |
| NSW5 | 20 / 40 / 40 | 600 / 800 / 850 | 10 | — | 12,5 | W drugim oknie moc się nie zmieniła. Nie dziel przez zero i nie opisuj tego okna jako końca narastania mocy. |
| NSW6 | 20 / 40 / 60 | 600 / 800 / 810 | 10 | 0,5 | 5,25 | Jeżeli ostatnia wartość ma niepotwierdzoną jakość, wyliczone z niej nachylenie jest tylko przykładem rachunku, nie potwierdzeniem spłaszczenia. |

**Ćwiczenie:** [karty NSW (CSV)](materialy/4_7_karta_nachylenia_vo2_wr.csv). Porównaj NSW1 i NSW2 bez patrzenia na wartości wyliczone. Następnie w NSW4–NSW6 zaznacz podaną wartość, wynik samego rachunku i to, czego nie wolno wnioskować. Przy odczycie prawdziwego raportu zapytaj o przedział dopasowania i jakość sygnału przed porównaniem nachyleń. Nie rozpoznawaj przyczyny na podstawie pojedynczego odcinka.

**Źródło:** Radtke T, Crook S, Kaltsakas G, Louvaris Z, Berton D, Urquhart DS, et al. ERS statement on standardisation of cardiopulmonary exercise testing in chronic lung diseases. Eur Respir Rev. 2019;28(154):180101. [doi:10.1183/16000617.0101-2018](https://doi.org/10.1183/16000617.0101-2018), część dotycząca interpretacji i raportowania. Odczyt: 10 XII 2026. Stanowisko europejskie, nie lokalna instrukcja wykonywania próby.


<a id="test-marszowy-odstep-i-powrot"></a>

### 4.7.3.23. Odstęp przed powtórnym marszem a powrót do wartości wyjściowych

**Cel:** sprawdź, czy dokumentacja pozwala oddzielnie potwierdzić odstęp czasu i odtworzenie warunków wyjściowych przed drugą próbą. Dla pary 6MWT lub ISWT wykonywanych tego samego dnia u dorosłych z przewlekłą chorobą układu oddechowego w celu ustalenia stabilnego punktu odniesienia standard ERS/ATS wskazuje **co najmniej 30 minut odstępu** oraz **powrót tętna i SpO₂ do wartości wyjściowych** przed drugą próbą. To przerwa między próbami, nie postój w trakcie sześciominutowego marszu.

W materiale do nauki odczytuj te dowody osobno. Sam czas nie potwierdza powrotu pomiarów. Brak wyniku przed powtórzeniem nie potwierdza ani powrotu, ani jego braku. Zapisz dokładnie, którego warunku nie udokumentowano, zanim zestawisz wynik z inną próbą.

| Karta | Odstęp | Powrót tętna | Powrót SpO₂ | Odczyt zapisu |
| --- | --- | --- | --- | --- |
| PTM1 | 30 min | tak | tak | Oba warunki dotyczące odstępu i powrotu do wartości wyjściowych udokumentowano. Nie jest to samodzielna kwalifikacja do próby. |
| PTM2 | 25 min | tak | tak | Powrót obu wskaźników nie zastępuje wymaganego odstępu. |
| PTM3 | 35 min | nie | tak | Odstęp jest wystarczający, ale nie odnotowano powrotu tętna do wartości wyjściowej. |
| PTM4 | 40 min | tak | nie | Sam powrót tętna nie potwierdza powrotu obu wskaźników. |
| PTM5 | 35 min | tak | brak zapisu | Nie wiadomo, czy SpO₂ wróciła do wartości wyjściowej. Brak zapisu nie jest wynikiem pomiaru. |
| PTM6 | brak zapisu | tak | tak | Oba powroty odnotowano, lecz odstęp między próbami pozostaje niepotwierdzony. |

**Ćwiczenie:** [karty PTM (CSV)](materialy/4_7_karta_odstepu_testu_marszowego.csv). Dopisz do każdej karty, czy brakuje dowodu, czy odnotowano niespełnienie warunku. Karty dotyczą fikcyjnej dokumentacji. Nie służą podejmowaniu decyzji o uruchomieniu, odroczeniu lub przerwaniu rzeczywistej próby; te zależą od oceny zespołu i procedury pracowni.

**Źródło:** Holland AE, Spruit MA, Troosters T, Puhan MA, Pepin V, Saey D, et al. An official European Respiratory Society/American Thoracic Society technical standard: field walking tests in chronic respiratory disease. Eur Respir J. 2014;44(6):1428–46. [doi:10.1183/09031936.00150314](https://doi.org/10.1183/09031936.00150314), część dotycząca powtarzanych prób tego samego dnia. Odczyt: 10 XII 2026.


<a id="6mwt-pomoc-do-chodzenia"></a>

### 4.7.3.24. Pomoc do chodzenia: element metodyki, nie domyślny warunek

**Cel:** w dwóch raportach 6MWT odczytaj osobno dystans, rzeczywiście zapisaną pomoc do chodzenia oraz stopień porównywalności warunków. Standard ERS/ATS [1] opisuje stosowanie zwykle używanej pomocy przy próbie marszowej i jej odnotowanie w formularzu. Zapis „chodzi z laską” z wywiadu nie jest jednak dowodem, że laska była użyta w konkretnym teście. Metodyka marszu może wpływać na wynik w metrach; dwóch wartości nie należy traktować jako czystej miary zmiany wydolności, jeśli warunki się różniły lub ich nie opisano.

| Karta | Fikcyjna dokumentacja | Odczyt zapisu |
| --- | --- | --- |
| PCH1 | 360 m; w obu protokołach ten sam opis chodzika; przy pierwszej próbie 345 m. | Odnotuj zgodność zapisu o pomocy. Sama nie potwierdza zgodności trasy, zachęt i pozostałych warunków. |
| PCH2 | 295 m z laską w raporcie pierwszym; 332 m z chodzikiem w drugim. | Zapisz oba dystanse i zmianę pomocy. Nie przypisuj całej różnicy zmianie wydolności. |
| PCH3 | W obu raportach wpisano 310 m. Pierwszy zapis: bez pomocy. Drugi: chodzik. | Równe dystanse nie oznaczają równych warunków wykonania ani nie rozstrzygają o zmianie wydolności. |
| PCH4 | W pierwszym raporcie wyraźnie zapisano marsz z chodzikiem. W drugim rubryka pomocy jest pusta. | Oznacz brak dokumentacji rodzaju pomocy w drugiej próbie. Nie wpisuj «bez pomocy». |
| PCH5 | Wywiad wymienia zwykle używaną laskę. Protokół próby 6MWT nie podaje, czy użyto jej na trasie. | Nie przepisuj wywiadu jako zaobserwowanego warunku próby. Oddziel zwykłe użytkowanie od tego, co zapisano w badaniu. |
| PCH6 | W obu formularzach zaznaczono «z pomocą do chodzenia», ale tylko drugi podaje chodzik. | Obecność pomocy udokumentowano w obu. Rodzaju pomocy w pierwszej próbie nie potwierdzono, więc nie wiadomo, czy była taka sama. |

**Ćwiczenie:** [karty PCH (CSV)](materialy/4_7_karta_pomocy_do_chodzenia.csv). Zaproponuj krótkie zdanie przekazania w układzie „dystans; pomoc do chodzenia; co w porównaniu jest zgodne lub nieustalone”. Dla PCH2 można wyliczyć różnicę arytmetyczną 37 m, ale nawet poprawnie policzona różnica nie przypisuje przyczyny. Karty nie służą wyborowi pomocy, kwalifikacji ani zmienianiu warunków prawdziwej próby.

**Źródło:** Holland AE, Spruit MA, Troosters T, Puhan MA, Pepin V, Saey D, et al. An official European Respiratory Society/American Thoracic Society technical standard: field walking tests in chronic respiratory disease. Eur Respir J. 2014;44(6):1428–46. [doi:10.1183/09031936.00150314](https://doi.org/10.1183/09031936.00150314), zalecenia dotyczące pomocy do chodzenia. Odczyt: 10 XII 2026. Standard dotyczy prób marszowych u dorosłych z przewlekłą chorobą układu oddechowego, nie zastępuje procedury polskiej pracowni.


<a id="6mwt-pora-dnia-i-przygotowanie"></a>

### 4.7.3.25. Pora dnia i przygotowanie przed 6MWT to odrębne informacje

**Cel:** sprawdź, czy porównywane protokoły dokumentują godzinę samego badania oraz warunki przed rozpoczęciem marszu. Standard ERS/ATS [1] zaleca zbliżoną porę kolejnych pomiarów, aby ograniczyć zmienność w ciągu dnia, m.in. związaną z użyciem leków rozszerzających oskrzela. W części o przygotowaniu nie przewiduje rozgrzewki przed próbą. Na potrzeby ćwiczenia odczytaj porę, odnotowane przygotowanie i odstęp od zwykłego leku jako oddzielne pola. Nie wyznaczamy progu dopuszczalnej różnicy godzin i nie zalecamy zmiany przyjmowania leków.

| Karta | Fikcyjna dokumentacja | Odczyt zapisu |
| --- | --- | --- |
| PDP1 | 6MWT o 09:00 i 09:10 w różne dni. Oba raporty opisują przygotowanie i podobny odstęp od zwykłego leku rozszerzającego oskrzela. | Pora i udokumentowane przygotowanie są zbliżone. Nadal sprawdź trasę, pomoc i inne warunki. |
| PDP2 | Pierwszy 6MWT o 08:15, drugi o 16:40. Dystans różni się o 30 m. | Zapisz różnicę pory dnia obok dystansu. Sama para nie pozwala oddzielić jej wpływu od innych zmian. |
| PDP3 | Oba raporty opisują marsz o 10:00. Tylko w drugim zapisano godzinę przyjęcia zwykłego leku. | Zgodna pora testu nie potwierdza zgodnego odstępu od leku. Nie uzupełniaj pustego pola domysłem. |
| PDP4 | Kartę podpisano o 12:00. Godzina rozpoczęcia marszu nie jest podana. | Nie podstawiaj godziny podpisu jako czasu badania. |
| PDP5 | W obu raportach zapisano godz. 09:30. W drugim opisano rozgrzewkę, której nie odnotowano w pierwszym. | Zgłoś odstępstwo zgłoszone podczas drugiej próby i brak informacji o pierwszej. Ta sama godzina nie usuwa różnicy w dokumentacji. |
| PDP6 | W jednym raporcie czas zwykłego leku zapisano bez godziny, w drugim podano godzinę. Raporty nie opisują przyczyny tej rozbieżności. | Zachowaj różną dokładność dokumentacji. Nie wnioskuj o faktycznej zmianie leczenia. |

**Ćwiczenie:** [karty PDP (CSV)](materialy/4_7_karta_pory_i_przygotowania_6mwt.csv). W PDP2, PDP3 i PDP4 oddziel udokumentowaną różnicę od braku informacji. W PDP5 wskaż, dlaczego zgodna pora nie zastępuje kontroli metodyki. Zachowuj oba wyniki, jeśli różne warunki ograniczają porównanie. To fikcyjny warsztat odczytu zapisów, nie instrukcja testowania pacjenta ani ustalania leczenia.

**Źródło:** Holland AE, Spruit MA, Troosters T, Puhan MA, Pepin V, Saey D, et al. An official European Respiratory Society/American Thoracic Society technical standard: field walking tests in chronic respiratory disease. Eur Respir J. 2014;44(6):1428–46. [doi:10.1183/09031936.00150314](https://doi.org/10.1183/09031936.00150314), część o przygotowaniu do próby. Odczyt: 10 XII 2026. Standard dotyczy dorosłych z przewlekłą chorobą układu oddechowego, nie zastępuje lokalnej procedury.


### 4.7.3.26. 📈 Szczytowy wynik zależy od długości i położenia okna uśredniania

**Czas:** 105 minut. Poziom: moduł 4, zajęcia teoretyczno-praktyczne. Materiały: papierowa seria ośmiu ponumerowanych kart, kalkulator i arkusz pochodzenia wyniku. Nie wykonujemy badań wysiłkowych, prób marszu, pomiarów poboru tlenu, ćwiczeń prowokujących objawy ani obsługi urządzeń. Wszystkie liczby Q są umowne, w jednostkach J, i nie odpowiadają rzeczywistemu VO₂, VO₂peak, VO₂max, RER, mocy, saturacji ani progowi wysiłku. Czas modelu T nie jest sekundą ani minutą. Ćwiczenie uczy interpretacji metryki opracowania danych i nie jest instrukcją prowadzenia CPET.

#### A. Cele i teoria

Uczestnik odróżnia najwyższą pojedynczą wartość od najwyższej średniej uzyskanej w ustalonej grupie kolejnych danych. Potrafi wyjaśnić różnicę między oknami rozłącznymi a przesuwanymi, obliczyć wynik dla obu sposobów przeszukiwania tej samej fikcyjnej serii, rozpoznać wpływ przesunięcia granic okien, a także podać ograniczenie wyniku w razie luki. Uczy się rozpoznawać sytuację, w której zmiana wyniku raportowanego wynika tylko z innego sposobu opracowania istniejącej serii, nie z nowej obserwacji. Potrafi odnotować brak definicji szczytowej miary i skierować pytanie do odpowiedzialnego zespołu bez samodzielnej interpretacji klinicznej.

W spiroergometrii dane o poborze tlenu i wydalaniu dwutlenku węgla mogą wykazywać zmienność w kolejnych odczytach. Wyniki raportowane w dokumentacji uzyskuje się z określonego sposobu analizy, a niekoniecznie poprzez wybranie jednej największej liczby. Stanowisko ERS dotyczące standaryzacji CPET w przewlekłych chorobach płuc jest wymienione już w bibliografii rozdziału. Badania dotyczące opracowania danych wskazują, że sposób uśredniania może wpływać na wartość raportowanego szczytowego poboru tlenu. Badanie z 2017 r. wykazało wpływ różnych interwałów na VO₂peak w określonych, porównywanych próbach [A]. Analiza osób z niewydolnością serca wykazała także zależność raportowanej wartości od przyjętej długości uśredniania [B]. Nowsze badanie przedoperacyjnego CPET zestawiało odmienne metody uśredniania stacjonarnego i przesuwanego [C]. Nie są to podstawy do wyboru uniwersalnego sposobu dla każdej populacji, aparatu i pytania klinicznego.

Znaczenie ma dokładne ustalenie, czy okno odnosi się do czasu, liczby oddechów (jeżeli metoda używa takiej definicji) czy innego rodzaju obserwacji. Równa liczba obserwacji nie musi odpowiadać równej długości czasu, jeżeli odstępy rejestracji są zmienne. Uśrednienie liczb zapisanych dla równych okresów jest odmiennym zadaniem od uśrednienia wartości odpowiadających różnym okresom. Nasza seria składa się wyłącznie z kart dla równych odcinków T. To jawne, sztuczne założenie pozwala wykonać prosty rachunek bez odwoływania się do rzeczywistej fizjologii, urządzeń i metod klinicznych.

#### B. Model szkoleniowy — ta sama seria, dwa położenia okien

Prowadzący przekazuje osiem kart Q1–Q8, każda reprezentuje tę samą długość odcinka T. Zdefiniowano trzy odmienne wyniki w grze: M1, największa pojedyncza wartość; M2R, największa średnia z dwóch sąsiednich kart przy podziale serii na cztery rozłączne pary zaczynające się od Q1; M2P, największa średnia z dwóch sąsiednich kart przy przesuwaniu pary o jedną kartę, bez pomijania żadnej pozycji.

| Karta | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q [J] | 2 | 4 | 4 | 10 | 10 | 4 | 4 | 2 |

Najwyższa pojedyncza wartość M1 wynosi 10 J. Rozłączne pary Q1/Q2, Q3/Q4, Q5/Q6 i Q7/Q8 dają średnie 3, 7, 7 i 3 J. M2R = 7 J, a maksimum występuje w dwóch rozłącznych parach. Zapisujemy obie pary, jeżeli wynik jest remisowy; nie wybieramy arbitralnie jednej z nich jako „prawdziwego punktu szczytu”.

Przesuwane pary dają siedem średnich:

| Para | Średnia Q [J] |
|---|---:|
| Q1–Q2 | 3 |
| Q2–Q3 | 4 |
| Q3–Q4 | 7 |
| Q4–Q5 | 10 |
| Q5–Q6 | 7 |
| Q6–Q7 | 4 |
| Q7–Q8 | 3 |

M2P = 10 J dla pary Q4–Q5. Wartość ta równa się M1 w tej szczególnej serii, ponieważ dwie sąsiednie karty mają wartość 10. W innych seriach M1 może być większe niż M2P. Jednocześnie oba wyniki M2R oraz M2P wynikają z tej samej długości okna (dwie karty). Różnią się jedynie zestawem dozwolonych położeń. Nie ma więc sprzeczności arytmetycznej, jeśli jeden raport zawiera 7, drugi 10. Bez sprawdzenia definicji nie wolno ustalić, który raport mówi o tej samej wielkości. W tym modelu zmianie nie uległy żadne źródłowe wartości.

Prowadzący układa kartoniki na stole, a uczestnik zaznacza każdą parę nawiasem. Następnie pozostawia kartoniki nieruchomo i zmienia jedynie położenie nawiasu. Celem jest zobaczenie, że zmiana zakresu analizy nie musi oznaczać zmiany danych ani wynikającego z nich rzeczywistego stanu. Nie wykonujemy tej czynności na sygnale osoby badanej lub rzeczywistym raporcie klinicznym.

#### C. Długość okna i krótkotrwała wysoka wartość

Rozważmy serię P = (3, 3, 12, 3, 3, 3). Najwyższa pojedyncza wartość wynosi 12. Najwyższa średnia z dwóch sąsiednich kart wynosi (12+3)/2 = 7,5. Najwyższa średnia z trzech sąsiednich kart to (3+12+3)/3 = 6. W trzech kolejnych raportach tej samej serii można więc otrzymać 12, 7,5 lub 6, zależnie od zdefiniowanego wyniku szkoleniowego. Wyniki nie opisują trzech różnych momentów pomiaru ani nie pozwalają ustalić, dlaczego na jednej karcie wystąpiło 12.

W drugiej serii R = (6, 6, 6, 6, 6, 6) wszystkie te miary wynoszą 6. W ten sposób uzyskujemy przykład niedyskryminujący: jeżeli ktoś porówna sposoby uśredniania wyłącznie na R, może błędnie uznać, że długość okna nie ma znaczenia. P pokazuje przeciwnie. W rzeczywistej analizie sygnału nie można diagnozować na podstawie różnic uzyskanych z takiego modelu. Również duża pojedyncza wartość nie musi być artefaktem tylko dlatego, że średnia jest mniejsza: interpretacja wiarygodności danych wymaga odpowiednich informacji i metody.

Prowadzący pyta, czy w dowolnej serii wydłużenie okna zawsze prowadzi do ściśle niższego maksimum. P wykazuje spadek, R wykazuje brak zmiany. Nie dowodzi to reguły monotoniczności dla wszelkich długości i zasad przesuwania, bo zestawy dozwolonych okien mogą się różnić. W naszej pracowni wyciągamy tylko wnioski dla konkretnych opisanych modeli. Nie dobieramy długości okna po zobaczeniu oczekiwanego wyniku w celu „poprawienia” raportu. Jeżeli porównujemy fikcyjne serie w czasie, najpierw ustalamy wspólną, zdefiniowaną metodę, a następnie uczciwie pokazujemy brak porównywalności, jeśli tej metody nie można ustalić.

#### D. Brak danych, ważność położenia i porównywalność

Wersja S-v1 ma następującą serię dla sześciu odcinków T: (4, 6, U, 10, 4, 2). U jest brakującym odczytem w miejscu Q3. Dla par przesuwanych dopuszczamy jedynie kompletne okna zawierające dwie sąsiednie pozycje, nie dwie dowolne dostępne wartości. Zatem Q1/Q2 daje 5, Q2/Q3 i Q3/Q4 pozostają niedostępne, Q4/Q5 daje 7, Q5/Q6 daje 3. Maksimum z kompletnych okien wynosi 7, a ich pokrycie 3/5 = 60%. Pokrycie samych pozycji wynosi 5/6 = około 83,33%. To odrębne mianowniki. Nie wolno usunąć U i potraktować Q2 oraz Q4 jako sąsiadujących czasowo. Taki zabieg dałby średnią 8 J dla niesąsiednich kart, niezgodną z ustalonym pytaniem.

Karta S-v2 uzupełnia U jako 12, z tego samego okresu. Powstałe dodatkowe średnie to (6+12)/2 = 9 i (12+10)/2 = 11. Maksimum wynosi teraz 11 i pokrycie okien 5/5 = 100%. Nie dodano nowego okresu ani nie wykonano ponownego pomiaru. Zmiana liczby z 7 do 11 jest skutkiem uzupełnienia zakresu informacji. Wcześniejsza wartość 7 była maksimum wyłącznie wśród trzech kompletnych okien. Jeżeli brakujący wynik byłby inny, pełne maksimum mogłoby być inne. Bez jego znajomości nie znamy pełnego maksimum.

W rzeczywistej dokumentacji usuwanie, uzupełnianie lub uśrednianie odczytów wymaga zdefiniowanej metody i kontroli jakości. Nie wolno stosować zasady gry do danych klinicznych. Jeżeli dostępny raport ma jedynie słowo „peak”, należy ustalić dokładną miarę, jednostkę, zakres fazy próby, okres lub liczbę obserwacji uwzględnioną w opracowaniu oraz wersję raportu. Nie oblicza się samodzielnie alternatywnej wartości na podstawie przypadkowego zdjęcia kilku odczytów.

#### E. 🗂️ Dokumentacja i diagram

Karta audytu zawiera nazwę miary, jej jednostkę, identyfikator serii, definicję okna, położenie dozwolonych okien, kompletność, datę i wersję oraz informację, czy wynik jest maksimum pojedynczych odczytów czy maksimum średnich. Oddzielnie zapisuje powód zakończenia próby z dokumentu, bez domyślania się go z liczby. Jeśli opis nie pozwala ustalić metody, nazwij brak i zwróć się do odpowiedzialnego zespołu. Jeżeli występuje rzeczywiste nagłe pogorszenie lub inny stan alarmowy, pomoc medyczna ma pierwszeństwo przed kompletowaniem metryki. Nie wywołujemy objawów dla weryfikacji raportu.

```mermaid
flowchart TD
    A["Ustal nazwe miary i wersje serii"] --> B["Sprawdz dlugosc i polozenie okna"]
    B --> C["Zidentyfikuj dozwolone pelne okna"]
    C --> D{"Czy wszystkie dozwolone okna sa kompletne?"}
    D -->|Tak| E["Podaj maksimum wedlug reguly gry"]
    D -->|Nie| F["Podaj maksimum znanych okien i pokrycie"]
    E --> G["Nazwij ograniczenia i remis"]
    F --> G
    G --> H["Porownaj tylko zgodne definicje"]
```

**Tekst alternatywny:** sprawdź nazwę miary i wersję serii, następnie długość oraz położenie okna. Ustal dozwolone okna i ich kompletność. Przy pełnych danych podaj maksimum według reguły, przy brakach podaj maksimum znanych okien i pokrycie. Opisz remis lub inne ograniczenia, porównuj tylko zgodne definicje. Diagram nie jest instrukcją opracowania klinicznego CPET.

#### F. ✍️ Ćwiczenia (35 minut)

1. **Okna rozłączne i przesuwane (3 pkt).** Seria (2, 4, 10, 10, 4, 2) ma sześć kart. Wyznacz M1, maksimum rozłącznych par od Q1 oraz maksimum par przesuwanych. Teraz w drugiej serii (2, 10, 10, 4, 4, 2) wykonaj te same trzy obliczenia. Wyjaśnij rolę położenia granic.

2. **Długość (2 pkt).** Seria (2, 10, 2, 2, 2). Podaj maksimum pojedyncze, maksimum średnich z dwóch kart i maksimum średnich z trzech kart. Wyjaśnij, dlaczego nie wolno uznać ich za trzy niezależne wyniki.

3. **Luki (3 pkt).** Seria (6, U, 10, 2, 4). Wskaż wszystkie kompletne pary przesuwane i ich średnie, pokrycie okien oraz maksymalną znaną wartość. Po uzupełnieniu U = 12 podaj pełne maksimum. Czy powstała nowa seria obserwacji?

4. **Remis (2 pkt).** Seria (8, 8, 2, 8, 8). Wskaż wszystkie pary o maksymalnej średniej w przesuwanych oknach. Czy raport zawierający jedynie wartość maksymalną dowodzi jej położenia w czasie?

5. **Raport (2 pkt).** Jedno podsumowanie opisuje „peak”, drugie „największa średnia z wyznaczonego okna”. Brakuje długości, położenia i jednostek. Napisz dwa zdania o ograniczeniu porównania i właściwym pytaniu dokumentacyjnym. Nie formułuj rozpoznania ani propozycji powtórzenia wysiłku.

#### G. Klucz i rubryka 12 pkt

- **1 (3 pkt):** pierwsza seria M1 = 10, okna rozłączne 3/10/3 i maksimum 10, przesuwane również maksimum 10 (1 pkt); druga M1 = 10, rozłączne 6/7/3 i maksimum 7, przesuwane maksimum 10 (1 pkt); przesunięcie wysokich wartości względem granic zmienia rezultat rozłączny (1 pkt).
- **2 (2 pkt):** odpowiednio 10, 6, 14/3 ≈ 4,67 (1 pkt); są to trzy opracowania tej samej serii (1 pkt).
- **3 (3 pkt):** kompletne Q3/Q4 = 6 i Q4/Q5 = 3; pokrycie 2/4 = 50%, maksimum znane 6 (1 pkt za kompletne pary i 1 pkt za pokrycie z maksimum); po uzupełnieniu Q2 = 12 największa średnia wynosi 11 dla Q2/Q3, jest to uzupełnienie okresu, nie nowe badanie (1 pkt).
- **4 (2 pkt):** Q1/Q2 i Q4/Q5 mają średnią 8 (1 pkt); jedna liczba maksymalna nie rozstrzyga, w której parze wystąpiła (1 pkt).
- **5 (2 pkt):** wymienia brak jednostki oraz co najmniej jednej cechy definicji okna (1 pkt); formułuje pytanie o metrykę i zapis źródłowy bez diagnozy albo instrukcji wysiłku (1 pkt).

Próg dodatkowej pracowni proponuje się na 9/12 przy zachowaniu bezpieczeństwa. Jest to ćwiczenie edukacyjne, nie miara uprawnień klinicznych. Dopuszczamy rozwiązanie ustne, tabelę pisaną albo karty dotykowe. W przypadku próby zastosowania papierowej metody do rzeczywistego wyniku należy powtórzyć część o granicach modelu.

#### H. 🔗 Materiały publiczne i międzynarodowe

- A. [The Gas Sampling Interval Effect on V̇O₂peak Is Independent of Exercise Protocol](https://pubmed.ncbi.nlm.nih.gov/28419026/), EN, 2017 — badanie wpływu interwału w określonych protokołach.
- B. [Effect of duration of data averaging interval on reported peak VO₂ in patients with heart failure](https://pubmed.ncbi.nlm.nih.gov/25665970/), EN, 2015 — badanie w określonej populacji klinicznej.
- C. [Influence of different data-averaging methods on mean values of selected variables derived from preoperative cardiopulmonary exercise testing](https://pubmed.ncbi.nlm.nih.gov/36928094/), EN, 2023 — porównanie metod opracowania danych.
- D. AOTMiT, [Przegląd wytycznych rehabilitacji niewydolności serca](https://www.aotm.gov.pl/wp-content/uploads/2023/01/BIBLIO4.pdf#page=14), PL, 2023 — kontekst profesjonalnego zastosowania prób czynnościowych.
- E. NZIP, [spiroergometrie](https://www.nzip.cz/rejstrikovy-pojem/1158), CS — terminologia badania czynnościowego, nie samodzielna procedura.
- F. Univerzitná nemocnica Bratislava, [Oddelenie telovýchovného lekárstva](https://www.unb.sk/oddelenie-telovychovneho-lekarstva/), SK — przykład instytucjonalnego zastosowania spiroergometrii.
- G. Ministerstwo Zdrowia Federacji Rosyjskiej, [zalecenia kliniczne nr 401_2](https://cr.minzdrav.gov.ru/view-cr/401_2), RU, 2024 — kontekst profesjonalnego kwalifikowania i oceny w określonej populacji, nie protokół do przeniesienia.
- H. NHC, [dokument dotyczący wskaźników kontroli jakości](https://www.nhc.gov.cn/yzygj/c100068/202302/5d9f7e4ef1d8472fa9ac6d19140dfb83/files/1733999837319_35389.pdf#page=20), ZH, 2023 — przykład organizacyjnego kontekstu CPET.
- I. Leeds Teaching Hospitals NHS Trust, [Cardio-pulmonary Exercise Testing](https://www.leedsth.nhs.uk/patients/resources/cardio-pulmonary-exercise-testing-cpx-2/), EN, 2025 — materiał dla osób kierowanych na badanie.
- J. [Cardio Pulmonary Exercise Testing (CPET)](https://www.youtube.com/watch?v=JYvVfxgwHnE), EN, YouTube, 2023 — opcjonalny przykład opisu wizyty; sprawdzono publiczny opis, nie odtwarzano materiału ani chronionej muzyki.

Datę sprawdzenia odnośników i opisów zapisano jako 25.12.2026. Wyników badań przeprowadzonych w jednej populacji nie przenosi się automatycznie na inne grupy i aparaturę. Autorski model Q nie jest odtworzeniem metody badawczej ani instrukcją kliniczną. Materiał wymaga niezależnej recenzji pulmonologicznej i dydaktycznej.

## 4.7.4. Materiały audiowizualne i źródła internetowe

**Materiał opcjonalny:** [Six Minute Walk Test](https://www.youtube.com/watch?v=2_Ygy-3xv7s), Maidstone and Tunbridge Wells NHS Trust, YouTube, 14 IX 2022. Sprawdzono stronę publikacji i [opis badania na stronie szpitala](https://www.mtw.nhs.uk/service-details/service/respiratory-lung-care-82/) 6 XII 2026. Tytuł i strona szpitala są po angielsku; nie sprawdzono języka ścieżki audio, odtwarzania, napisów ani licencji do ponownego użycia. Materiał pochodzi od brytyjskiego świadczeniodawcy i ma kontekst informacji dla pacjentów, nie stanowi instrukcji wykonania badania w polskiej placówce. Link nie jest dowodem, że zarejestrowano każde pole potrzebne do porównania raportów.

**Samodzielny wariant tekstowy PL:** 6MWT dostarcza wyniku dystansu dla określonych warunków próby. Przekazując wynik z fikcyjnego raportu, zapisz osobno miarę, warunki oraz kompletność obserwacji. Użyj kart WY1 i PM2. Z pierwszej dowiesz się, jakie wartości saturacji opisano przed wysiłkiem i po nim, lecz nie ustalisz najniższej wartości w trakcie. Druga pokazuje, że odmienne warunki trasy ograniczają porównanie dystansów. Ułóż dwa krótkie zdania przekazania. Nie wykonuj próby samodzielnie na podstawie filmu i nie zastępuj nieznanych danych domysłem.

Odsłuch nie jest potrzebny do zadania. Do dalszej rozbudowy: warunki kontroli jakości innych prób, weryfikacja dostępności nagrania, recenzja kliniczna i import Moodle.

1. Holland AE, Spruit MA, Troosters T, et al. An official European Respiratory Society/American Thoracic Society technical standard: field walking tests in chronic respiratory disease. Eur Respir J. 2014;44(6):1428–1446. [doi:10.1183/09031936.00150314](https://doi.org/10.1183/09031936.00150314). EN; standard międzynarodowy odnoszący się tu do dorosłych z przewlekłą chorobą układu oddechowego. Odczyt 6 XII 2026.
2. Radtke T, Crook S, Kaltsakas G, et al. ERS statement on standardisation of cardiopulmonary exercise testing in chronic lung diseases. Eur Respir Rev. 2019;28(154):180101. [doi:10.1183/16000617.0101-2018](https://doi.org/10.1183/16000617.0101-2018). EN; stanowisko dotyczące narastających prób CPET w określonym kontekście klinicznym. Odczyt 6 XII 2026.
3. Maidstone and Tunbridge Wells NHS Trust. [Six Minute Walk Test](https://www.youtube.com/watch?v=2_Ygy-3xv7s) [film, YouTube]. 14 IX 2022. Karta publikacji oraz [opis szpitala](https://www.mtw.nhs.uk/service-details/service/respiratory-lung-care-82/), EN; metadane odczytane 6 XII 2026. Bez kontroli odtwarzania i bez kopiowania nagrania.
4. U.S. Food and Drug Administration. [Pulse Oximeter Basics](https://www.fda.gov/consumers/consumer-updates/pulse-oximeter-basics). Informacja dla konsumentów, EN; odczyt 6 XII 2026. Przywołano ograniczenia pomiaru, nie progi ani algorytm decyzji.
5. Degani-Costa LH, Nery LE, Rodrigues MT, et al. Does oxygen pulse trajectory during incremental exercise discriminate impaired oxygen delivery from poor muscle oxygen utilisation? ERJ Open Res. 2019;5(2):00108-2018. [doi:10.1183/23120541.00108-2018](https://doi.org/10.1183/23120541.00108-2018). Badanie porównawcze w określonych grupach; odczyt metadanych i streszczenia 6 XII 2026, EN.

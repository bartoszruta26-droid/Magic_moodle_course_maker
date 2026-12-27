# 1.3. Fizjologia cyklu serca

[Spis kursu](../../course.md) · [1.2. Anatomia czynnościowa](../01-02/rozdzial.md) · [1.1. Cele konsultacji](../01-01/rozdzial.md)

Dwie osoby mają ciśnienie tętnicze 120/75 mmHg i częstość rytmu serca 75/min. Czy w ciągu minuty ich lewe komory przekazują do aorty tyle samo krwi? Do odpowiedzi brakuje informacji o objętości jednego wyrzutu. A gdyby obie osoby miały jeszcze taką samą frakcję wyrzutową? Nadal trzeba znać objętość, od której obliczono ten odsetek. Wrócimy do tych osób po przeanalizowaniu jednego cyklu.

Po zajęciach uczestnik powinien potrafić odtworzyć fazę cyklu z przebiegu ciśnienia i objętości, obliczyć objętość wyrzutową oraz rzut minutowy, a także rozpoznać, kiedy danych jest zbyt mało do wyciągnięcia wniosku klinicznego. Wszystkie przypadki są fikcyjne. Wartości w zadaniach dobrano do obliczeń i nie stanowią progów diagnostycznych.

## 1. Skurcz i rozkurcz

### Trzy zapisy tego samego uderzenia

Na wykresie Wiggersa kilka zjawisk ma wspólną oś czasu. Zanim spróbujesz odczytać całość, prześledź oddzielnie trzy zapisy [1, 2].

1. **EKG** pokazuje aktywność elektryczną. Załamek P odpowiada depolaryzacji przedsionków, zespół QRS depolaryzacji komór, a załamek T ich repolaryzacji. Zapis pozwala uporządkować czas zdarzeń, ale nie mierzy siły skurczu.
2. **Krzywe ciśnień** w lewym przedsionku, lewej komorze i aorcie pomagają ustalić, kiedy warunki sprzyjają otwieraniu i zamykaniu zastawek. Odczytuj dwie strony tej samej zastawki w tej samej chwili.
3. **Krzywa objętości lewej komory** pokazuje, czy w danym przedziale do komory netto napływa krew, czy jej ubywa. Poziomy odcinek oznacza stałą objętość w granicach dokładności modelu. W tym samym czasie ciśnienie może się szybko zmieniać.

W dalszym opisie „skurcz” i „rozkurcz” odnoszą się do komór. Skurcz przedsionków przypada na końcową część rozkurczu komór. Dzięki temu zdanie „przedsionek kurczy się w rozkurczu” ma precyzyjny sens, gdy wiadomo, o których jamach mowa.

### Jeden cykl od końca napełniania

Rozpatrzmy lewą komorę przy miarowym rytmie zatokowym i szczelnych zastawkach. W prawym sercu kolejność jest analogiczna, ale wartości ciśnień i dokładne momenty zdarzeń są inne.

| Faza | Zastawka mitralna | Zastawka aortalna | Co dzieje się w lewej komorze |
|---|---|---|---|
| Końcowe napełnianie | Otwarta | Zamknięta | Skurcz przedsionka uzupełnia objętość końcoworozkurczową. |
| Skurcz izowolumetryczny | Zamknięta | Zamknięta | Ciśnienie szybko rośnie przy niemal stałej, największej objętości. |
| Wyrzut | Zamknięta | Otwarta | Objętość maleje. Ciśnienie najpierw rośnie, a następnie może spadać jeszcze przed końcem wyrzutu. |
| Rozkurcz izowolumetryczny | Zamknięta | Zamknięta | Ciśnienie szybko spada przy niemal stałej, najmniejszej objętości. |
| Wczesne napełnianie | Otwarta | Zamknięta | Krew napływa z przedsionka do rozluźniającej się komory. |
| Wolne napełnianie, czyli diastaza | Otwarta | Zamknięta | Maleje różnica ciśnień między przedsionkiem a komorą i zwalnia napływ. Przy szybkim rytmie ta faza może być bardzo krótka. |

Pierwszy ton serca, S1, wiąże się z drganiami towarzyszącymi zamknięciu zastawek przedsionkowo-komorowych. W tym momencie lewa komora dopiero zaczyna budować ciśnienie potrzebne do wyrzutu. Drugi ton, S2, wiąże się z zamykaniem zastawek półksiężycowatych. Między S2 a początkiem napływu przez zastawkę mitralną upływa czas potrzebny na obniżenie ciśnienia w komorze. Dlatego nie należy utożsamiać całego skurczu z wyrzutem ani całego rozkurczu z napełnianiem.

```mermaid
flowchart TD
 A["Zamknięcie zastawki mitralnej"] --> B["Wzrost ciśnienia przy stałej objętości"]
 B --> C["Otwarcie zastawki aortalnej"]
 C --> D["Wyrzut i spadek objętości"]
 D --> E["Zamknięcie zastawki aortalnej"]
 E --> F["Spadek ciśnienia przy stałej objętości"]
 F --> G["Otwarcie zastawki mitralnej"]
 G --> H["Napływ krwi do komory"]
 H --> A
```

**Jak czytać schemat?** Przy każdym przejściu wskaż, w której jamie musi wzrosnąć lub spaść ciśnienie. W prawdziwym układzie o przebiegu przepływu współdecydują też bezwładność krwi i właściwości ścian. Schemat upraszcza krótkie momenty zmiany kierunku gradientu. Przy istotnej niedomykalności zastawki objętość komory może zmieniać się również w okresie, który na schemacie prawidłowego serca opisano jako izowolumetryczny.

### Rozkurcz wymaga energii

Po pobudzeniu komórki mięśnia sercowego wzrost stężenia wapnia w cytoplazmie umożliwia wytwarzanie siły przez aparat kurczliwy. Rozluźnienie wymaga obniżenia tego stężenia i odłączania mostków między aktyną a miozyną. Transport wapnia do siateczki sarkoplazmatycznej zużywa energię. Z klinicznego punktu widzenia warto rozdzielić dwie właściwości komory.

- **Relaksacja** określa, jak sprawnie mięsień wygasza napięcie po skurczu. Jeżeli przebiega wolniej, ciśnienie we wczesnym rozkurczu może obniżać się z opóźnieniem.
- **Podatność** opisuje zmianę objętości przypadającą na zmianę ciśnienia w danym zakresie. Jeżeli komora jest mało podatna, przyjęcie dodatkowej porcji krwi wymaga większego wzrostu ciśnienia.

**Przykład.** W dwóch modelach w późnym rozkurczu objętość wzrosła o 20 ml. W pierwszym ciśnienie wzrosło o 2 mmHg, w drugim o 5 mmHg. Średnia podatność na tych odcinkach wynosi odpowiednio 10 i 4 ml/mmHg. Drugi model przyjął tyle samo krwi przy większym wzroście ciśnienia. Do porównania zakładamy podobne warunki zewnętrzne i brak istotnej zmiany aktywnego napięcia. Zależność ciśnienia od objętości nie jest liniowa w całym zakresie. Tych liczb nie można przenieść na każdy moment cyklu ani wyliczyć z pomiaru na ramieniu.

### Ćwiczenie z zapisem bez podpisów

Prowadzący odsłania kolejno trzy pary próbek. W obrębie każdego wiersza druga próbka jest późniejsza. Najpierw zasłoń ostatnią kolumnę. Przyjmij prawidłowy kierunek przepływu i brak niedomykalności.

| Odcinek | Objętość lewej komory | Ciśnienie w lewej komorze | Interpretacja |
|---|---|---|---|
| A | 125 → 125 ml | 14 → 66 mmHg | Komora wytwarza ciśnienie przed wyrzutem. |
| B | 94 → 63 ml | 118 → 103 mmHg | Wyrzut nadal trwa pomimo spadku ciśnienia w komorze. |
| C | 52 → 52 ml | 82 → 16 mmHg | Po wyrzucie komora rozluźnia się, napływ jeszcze się nie rozpoczął. |

Najczęstsza pomyłka dotyczy wiersza B. Spadek ciśnienia bywa odczytywany jako początek napełniania. Sprawdź równocześnie objętość. Gdyby przeważał napływ, objętość rosłaby. W wierszach A i C sama informacja o zamknięciu obu zastawek nie pozwoliłaby odróżnić faz. Potrzebny jest kierunek zmiany ciśnienia.

### Jak częstość rytmu zmienia czas dostępny na napełnianie?

Przy regularnym rytmie długość cyklu w sekundach obliczysz, dzieląc 60 przez częstość rytmu wyrażoną w uderzeniach na minutę. Przy 60/min cykl trwa 1 sekundę, przy 100/min trwa 0,60 sekundy, a przy 150/min trwa 0,40 sekundy. Wraz ze wzrostem częstości zwykle szczególnie skraca się rozkurcz. Nie zakładaj jednak, że skurcz ma zawsze tę samą długość.

U osoby z wolną relaksacją skrócenie czasu napełniania może być dotkliwe. U zdrowej osoby podczas wysiłku jednocześnie zmieniają się m.in. powrót żylny, kurczliwość i szybkość relaksacji. Z samej częstości 110/min nie wiadomo więc, czy objętość wyrzutowa wzrosła, czy spadła. Zapytaj o warunki pomiaru, rytm, obciążenie i objawy. W rytmie niemiarowym wynik 60 podzielone przez średnią częstość opisuje przeciętny cykl, nie każdy kolejny odstęp.

## 2. Rzut serca

### Cztery wielkości i ich jednostki

| Symbol | Co określa | Jednostka |
|---|---|---|
| EDV | Objętość końcoworozkurczowa, czyli ilość krwi w komorze tuż przed skurczem | ml |
| ESV | Objętość końcowoskurczowa, czyli ilość pozostała po wyrzucie | ml |
| SV | Objętość wyrzutowa, czyli różnica EDV i ESV | ml/uderzenie |
| CO | Rzut minutowy, czyli objętość pompowana w ciągu minuty | l/min |

Dla częstości rytmu HR wyrażonej w uderzeniach na minutę i SV podanej w mililitrach na uderzenie stosujemy [3, 4]:

- **SV = EDV − ESV**
- **CO = HR × SV / 1000** w litrach na minutę
- **EF = SV / EDV × 100%**, gdzie EF jest frakcją wyrzutową badanej komory.

Dzielnik 1000 służy wyłącznie do zamiany mililitrów na litry. Jeżeli objętość jednego wyrzutu już podano w litrach, nie dziel ponownie. W obliczeniach przyjmujemy brak istotnych przecieków i cofania krwi oraz wartości reprezentatywne dla tego samego okresu.

### Rozwiązanie przypadku otwierającego wykład

| Dane modelowe | Osoba A | Osoba B |
|---|---:|---:|
| Ciśnienie na ramieniu | 120/75 mmHg | 120/75 mmHg |
| HR | 75/min | 75/min |
| EDV | 120 ml | 80 ml |
| ESV | 48 ml | 32 ml |
| SV | 72 ml | 48 ml |
| EF lewej komory | 60% | 60% |
| CO | 5,40 l/min | 3,60 l/min |

Osoba A wyrzuca przy każdym uderzeniu o 24 ml więcej. W ciągu minuty różnica wynosi 24 × 75 = 1800 ml. Obie komory opróżniają się w takim samym odsetku, lecz rozpoczynają skurcz z różną objętością. Frakcja 60% nie oznacza 60 ml, nie informuje też, że serce wykonuje 60% potrzebnej pracy.

**Czy osoba B ma niewydolność serca?** Tabela nie pozwala tego rozpoznać. Brakuje m.in. danych o wielkości ciała, zapotrzebowaniu metabolicznym, objawach, warunkach i metodzie pomiaru. Zachowana frakcja wyrzutowa nie wyklucza niewydolności serca. Pacjent może mieć istotnie podwyższone ciśnienia napełniania przy zachowanym odsetku wyrzucanej krwi [5]. Nie należy też uznawać samej różnicy między dwiema osobami za dowód choroby.

### Co zmienia objętość jednego wyrzutu?

**Obciążenie wstępne** wiąże się z rozciągnięciem włókien mięśnia pod koniec rozkurczu. EDV jest użytecznym przybliżeniem, ale to samo ciśnienie napełniania w dwóch komorach o różnej podatności może odpowiadać różnym objętościom. W fizjologicznym zakresie zwiększenie napełnienia może zwiększyć siłę kolejnego skurczu i SV. Jest to mechanizm Franka-Starlinga. Nie wynika z niego, że każdemu pacjentowi z małym rzutem pomoże podanie płynu.

**Kurczliwość** opisuje zdolność mięśnia do rozwijania siły przy porównywalnym obciążeniu wstępnym i następczym. Gdy wzrasta, komora może pozostawić po skurczu mniej krwi. Jeżeli przy EDV 130 ml ESV spada z 60 do 45 ml, SV zwiększa się z 70 do 85 ml. Rachunek pokazuje skutek. Bez wiedzy o obciążeniu nie ustala przyczyny zmiany.

**Obciążenie następcze** obejmuje warunki, które mięsień musi pokonać podczas wyrzutu. Znaczenie mają ciśnienie w aorcie, właściwości tętnic, geometria komory oraz ewentualne zwężenie drogi odpływu. Przy nagłym wzroście obciążenia następczego, bez innych zmian, komora może wyrzucić mniej krwi i zakończyć skurcz z większą ESV. Ciśnienie na ramieniu nie opisuje całego obciążenia, szczególnie gdy między komorą a aortą występuje istotna przeszkoda.

### Kiedy objętość opuszczająca komorę różni się od objętości płynącej do aorty?

W izolowanej niedomykalności mitralnej krew może podczas skurczu opuścić lewą komorę dwiema drogami. Część przepływa do aorty, część cofa się do lewego przedsionka. Różnica EDV i ESV obejmuje obie składowe [10].

**Przykład modelowy.** EDV wynosi 150 ml, ESV 60 ml, częstość rytmu 80/min. Niezależnym pomiarem ustalono, że w każdym cyklu średnio 30 ml cofa się przez zastawkę mitralną. Przyjmij brak innych wad i przecieków.

1. Całkowita SV wynosi 150 − 60 = 90 ml. EF lewej komory wynosi 90/150 × 100% = 60%.
2. Do aorty trafia 90 − 30 = 60 ml w jednym cyklu.
3. Przepływ do aorty wynosi 60 × 80 / 1000 = 4,8 l/min. Pomnożenie całych 90 ml przez 80/min dałoby 7,2 l/min i zawyżyłoby oszacowanie przepływu do aorty o 2,4 l/min.

Zadanie pokazuje znaczenie miejsca pomiaru. Nie służy klasyfikowaniu ciężkości wady. Objętości cofającej się krwi nie ustalimy z tętna, samej EF ani głośności szmeru.

## 3. Zależność ciśnienia i przepływu

### Od różnicy ciśnień do przepływu

Krew płynie przez dany odcinek układu naczyniowego pod wpływem różnicy ciśnień. W uproszczonym modelu średniego przepływu obowiązuje zależność **Q = (P₁ − P₂) / R**. Q oznacza przepływ, P₁ ciśnienie na początku odcinka, P₂ na końcu, a R opór tego odcinka. Wszystkie wielkości muszą dotyczyć tego samego fragmentu układu i porównywalnego przedziału czasu [4, 6].

Wyobraź sobie dwa odcinki naczyniowe o jednakowym oporze 20 mmHg·min/l. Na początku każdego jest 90 mmHg. W pierwszym ciśnienie odpływu wynosi 10 mmHg, więc przepływ to 80/20 = 4 l/min. W drugim ciśnienie odpływu wynosi 30 mmHg, więc przepływ spada do 60/20 = 3 l/min. Mimo identycznego ciśnienia na wejściu przez drugi odcinek przechodzi o jedną czwartą mniej krwi. To model fizyczny. W żywym narządzie opór może się dostosowywać, a ucisk z zewnątrz może dodatkowo zmieniać warunki odpływu.

Dla całego krążenia systemowego w stanie ustalonym można zapisać:

**MAP − RAP ≈ CO × SVR**

MAP to średnie ciśnienie tętnicze, RAP średnie ciśnienie w prawym przedsionku, a SVR systemowy opór naczyniowy. Przy CO w l/min i ciśnieniach w mmHg otrzymujemy SVR w mmHg·min/l. Przybliżenie pomijające RAP bywa użyteczne przy małej wartości tego ciśnienia względem MAP, ale staje się mniej trafne przy wyraźnie podwyższonym ciśnieniu żylnym.

### Średnia w czasie a średnia z dwóch liczb

Ciśnienie skurczowe (SBP) i rozkurczowe (DBP) opisują odpowiednio maksimum i minimum ciśnienia tętniczego w cyklu. Ich różnica to ciśnienie tętna. MAP jest średnią z całego przebiegu ciśnienia w czasie. Przy miarowym rytmie i typowej częstości spoczynkowej można je oszacować ze wzoru [4]:

**MAP ≈ DBP + (SBP − DBP) / 3**

Dla 120/75 mmHg ciśnienie tętna wynosi 45 mmHg, a orientacyjne MAP wynosi 75 + 15 = 90 mmHg. Prosta średnia z 120 i 75 dałaby 97,5 mmHg. Taki rachunek przypisywałby obu wartościom skrajnym tę samą wagę, pomijając czas trwania poszczególnych części fali. Również wzór z jedną trzecią jest tylko przybliżeniem. Przy znacznej tachykardii, niemiarowości lub zmienionym kształcie fali dokładność oszacowania może się pogorszyć.

### Powrót do osób A i B

Przyjmijmy dodatkowo, że u obu osób średnie ciśnienie w prawym przedsionku wynosi 5 mmHg. To informacja podana do ćwiczenia, której nie dostarcza ciśnieniomierz naramienny. U obu osób modelowa różnica ciśnień wynosi 90 − 5 = 85 mmHg.

| Wielkość | Osoba A | Osoba B |
|---|---:|---:|
| Rzut minutowy | 5,40 l/min | 3,60 l/min |
| Obliczenie SVR | 85 / 5,40 | 85 / 3,60 |
| Opór po zaokrągleniu | 15,7 mmHg·min/l | 23,6 mmHg·min/l |

W modelu ta sama różnica ciśnień współistnieje z mniejszym przepływem u osoby B, ponieważ jej opór jest większy. Nie wiemy, jaki mechanizm odpowiada za tę różnicę. Gdyby dostępne były jedynie ciśnienie na ramieniu i częstość rytmu, nie mielibyśmy podstaw do wyliczenia żadnej z tych dwóch wartości SVR.

### Dlaczego mała zmiana średnicy naczynia może mieć duże znaczenie?

W modelu przepływu laminarnego przez sztywną rurkę, przy stałej długości i lepkości płynu, opór jest odwrotnie proporcjonalny do czwartej potęgi promienia. Jeżeli promień spadnie do 80% wartości wyjściowej, opór wzrośnie około 2,44 razy. Przy niezmienionej różnicy ciśnień przepływ wyniesie około 41% wartości początkowej. Dlatego zmiany napięcia mięśni gładkich tętniczek są istotne dla rozdziału krwi między narządy [6].

Naczynia są jednak rozgałęzione i podatne na odkształcenia, przepływ jest pulsacyjny, a właściwości krwi zależą od warunków przepływu. Nie wolno na podstawie tego ćwiczenia przeliczać procentowego zwężenia tętnicy z opisu badania obrazowego na procent utraty ukrwienia narządu. Znaczenie mają też inne odcinki naczynia, krążenie oboczne i regulacja miejscowa.

## 4. Warsztat interpretacji przy stanowisku pomiarowym

### Zadanie A. Czy wynik można porównać?

Pani Elżbieta, 54 lata, zgłasza się na zaplanowaną kontrolę. Pierwszy pomiar wykonano tuż po wejściu po schodach, podczas rozmowy, z ramieniem opuszczonym wzdłuż tułowia. W dzienniczku widnieją niższe wartości spoczynkowe. Pacjentka pyta, czy „serce zaczęło pompować za mocno”.

1. **Sprawdź samopoczucie.** Ustal, czy występują nowe objawy. W sytuacji nagłej nie odkładaj wezwania pomocy w celu uzyskania standardowych warunków pomiaru.
2. **Jeśli stan pozwala na pomiar planowy, zapewnij spokojny odpoczynek przez co najmniej pięć minut.** Posadź pacjentkę z podpartymi plecami, stopami płasko na podłodze i nieskrzyżowanymi nogami. Podeprzyj odsłonięte ramię tak, aby środek mankietu znajdował się na wysokości serca.
3. **Sprawdź sprzęt.** Zastosuj zwalidowany aparat naramienny i mankiet dobrany do obwodu ramienia. Podczas pomiaru nie rozmawiaj. Powtórz odczyty zgodnie z przyjętym protokołem i zachowaj poszczególne wyniki [7, 8].
4. **Opisz warunki.** Zapisz stronę, pozycję, czas odpoczynku, objawy i wartości. Pierwszy pomiar oznacz jako wykonany po wysiłku. Nie łącz go bez komentarza z serią spoczynkową.

**Odpowiedź dla pacjentki.** „Pierwszy odczyt wykonaliśmy zaraz po wejściu po schodach. Powtórzymy pomiar w spoczynku, żeby móc porównać go z innymi wynikami. Sam wynik z mankietu nie mówi, jaką objętość krwi serce wypompowuje w ciągu minuty”.

### Zadanie B. Czy szybszy rytm zawsze zwiększa przepływ?

Dla tego samego wirtualnego pacjenta dostępne są trzy zapisy. W każdym znamy średnią objętość wyrzutową z tego samego okresu co częstość rytmu. Oblicz CO przed odsłonięciem ostatniej kolumny.

| Zapis | HR | SV | CO |
|---|---:|---:|---:|
| I | 70/min | 70 ml | 4,90 l/min |
| II | 100/min | 60 ml | 6,00 l/min |
| III | 130/min | 35 ml | 4,55 l/min |

W zapisie II wzrost częstości z nadwyżką kompensuje spadek objętości wyrzutowej względem I. W III objętość wyrzutowa jest o połowę mniejsza niż w I, a częstość nie wzrosła dwukrotnie. Wynik jest więc mniejszy. Dane nie dowodzą, że przyczyną spadku SV było wyłącznie skrócenie rozkurczu. Aby to rozważyć, trzeba znać rytm, obciążenie i warunki napełniania. Ćwiczenie wykonuje się na danych, bez prowokowania tachykardii u uczestników.

### Zadanie C. Co przekazać osobie prowadzącej?

Pan Witold, 67 lat, w trakcie planowej wizyty zgłasza nową, gwałtownie narastającą duszność i ucisk za mostkiem. W dokumentacji sprzed miesiąca widnieje EF 60%. Osoba towarzysząca przekonuje, że „wynik serca jest dobry”.

**Oczekiwana reakcja.** Przerwij planowe czynności, wezwij pomoc ratunkową pod numerem 999 lub 112 i postępuj zgodnie z instrukcjami dyspozytora. Obserwuj świadomość oraz oddech. Przekaż lokalizację, objawy, czas początku i rzeczywiście dostępne obserwacje. Nie opóźniaj działania, aby obliczyć MAP, odtworzyć dokumentację lub sprawdzić tolerancję wysiłku [9].

**Uzasadnienie.** Dawny wynik opisuje odsetek objętości wyrzuconej w warunkach poprzedniego badania. Nie rozstrzyga o bieżącym przepływie, ciśnieniach napełniania ani przyczynie nowych objawów.

### Granice kompetencji i błędy do wychwycenia

| Wypowiedź | Jak ją poprawić |
|---|---|
| „Na EKG widzę skurcz o prawidłowej sile”. | EKG rejestruje aktywność elektryczną. Do oceny mechaniki potrzebne są inne dane. |
| „Tętno promieniowe 76/min, więc HR na pewno wynosi 76/min”. | Podaj metodę. Przy deficycie tętna część pobudzeń może nie wytworzyć wyczuwalnej fali obwodowej. |
| „EF spadła z 60% do 55%, więc CO spadł o 5%”. | Zmiana wynosi pięć punktów procentowych EF. Do oszacowania zmiany CO potrzebne są EDV, HR oraz porównywalne warunki obu badań. |
| „Ciśnienie jest zachowane, więc każdy narząd otrzymuje wystarczający przepływ”. | Oceń stan pacjenta. O przepływie regionalnym współdecydują miejscowy opór i ciśnienie odpływu. |
| „Podamy płyn albo zmienimy dawkę leku na podstawie obliczeń”. | Student przekazuje dane opiekunowi. Decyzje o leczeniu wymagają uprawnień, oceny klinicznej i uwzględnienia ryzyka. |

## 5. Samokontrola

1. **Komora zawiera 50 ml krwi, obie zastawki są zamknięte. Czy to rozkurcz izowolumetryczny?** Sama objętość nie wystarcza. Sprawdź, czy ciśnienie maleje i czy właśnie zakończył się wyrzut.
2. **EDV wynosi 140 ml, ESV 56 ml, HR 65/min. Jakie są SV, EF i CO przy szczelnych zastawkach?** SV = 84 ml, EF = 60%, CO = 5,46 l/min.
3. **Co zmieni się przy stałym przepływie, jeżeli opór wzrośnie o połowę?** W modelu średniego przepływu potrzebna różnica ciśnień wzrośnie o 50%. Nie wiemy, jak zmienią się osobno ciśnienie wejściowe i wyjściowe.
4. **Co odpowiedzieć pacjentowi, który utożsamia zachowaną EF z wykluczeniem niewydolności serca?** „Ten wskaźnik mówi, jaką część krwi komora wyrzuca przy jednym uderzeniu. Do oceny objawów trzeba także sprawdzić, jak komora się napełnia i jakie są pozostałe wyniki badania”.
5. **Której danej zabraknie do obliczenia CO, jeżeli znamy tylko HR, EF i ciśnienie na ramieniu?** Brakuje objętości wyrzutowej lub danych umożliwiających jej ustalenie. Przy braku niedomykalności można wyliczyć SV z EDV i EF zapisanej jako ułamek.

## 6. Źródła i materiały do pracy własnej

1. [OpenStax, Rice University — Cardiac Cycle](https://openstax.org/books/anatomy-and-physiology-2e/pages/19-3-cardiac-cycle). Na ilustracji cyklu znajdź dwa okresy, w których objętość komory się nie zmienia.
2. [Duke University — Heart as Pump, wykres Wiggersa, PDF](https://histology.oit.duke.edu/MBS/Videos/Phys/Phys%204.2%20CV%20Heart%20As%20Pump/Phys%204.2%20CV%20Heart%20As%20Pump.pdf#page=5). Wskaż przedział między pierwszym tonem i początkiem wyrzutu.
3. [OpenStax, Rice University — Cardiac Physiology](https://openstax.org/books/anatomy-and-physiology-2e/pages/19-4-cardiac-physiology). Porównaj wpływ napełnienia, kurczliwości i obciążenia następczego na SV.
4. [Stanford University — CA-1 Tutorial Textbook, PDF](https://ether.stanford.edu/ca1_new/Stanford%20CA-1%20tutorial%20textbook%207-12-2022%20FINAL.pdf#page=106). Sprawdź jednostki we wzorach na CO i MAP.
5. [American Heart Association — Ejection Fraction](https://www.heart.org/en/health-topics/heart-failure/diagnosing-heart-failure/ejection-fraction-heart-failure-measurement). Materiał organizacji pozarządowej do rozmowy z pacjentem o ograniczeniach EF.
6. [OpenStax, Rice University — Blood Flow, Blood Pressure, and Resistance](https://openstax.org/books/anatomy-and-physiology/pages/20-2-blood-flow-blood-pressure-and-resistance). Prześledź wpływ promienia naczynia na opór.
7. [European Society of Cardiology — wytyczne z 2024 r. dotyczące podwyższonego ciśnienia i nadciśnienia tętniczego](https://doi.org/10.1093/eurheartj/ehae178). Materiał dla prowadzącego do weryfikacji warunków pomiaru.
8. [American Heart Association — Home Blood Pressure Monitoring](https://www.heart.org/en/health-topics/high-blood-pressure/understanding-blood-pressure-readings/monitoring-your-blood-pressure-at-home). Przygotuj na tej podstawie instrukcję ułożenia ramienia i doboru mankietu.
9. [Pacjent.gov.pl — Kiedy wezwać karetkę, PDF](https://pacjent.gov.pl/print/pdf/node/2575). Polska instrukcja wzywania pomocy do przypadku C.
10. [Multimodality Imaging of Mitral Regurgitation — część 4.1.6](https://pmc.ncbi.nlm.nih.gov/articles/PMC13666139/). Metoda objętościowa i rozróżnienie wyrzutu całkowitego oraz przepływu do aorty.
11. [Tulane University — Cardiac Physiology & Electrophysiology, PDF](https://tmedweb.tulane.edu/pharmwiki/doku.php/cardiac_physiology_electrophysiology?do=export_pdf#page=27). Powiąż transport wapnia z relaksacją kardiomiocytu.

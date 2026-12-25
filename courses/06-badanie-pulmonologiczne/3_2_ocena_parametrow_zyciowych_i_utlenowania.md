# 3.2. Ocena parametrów życiowych i utlenowania

> Szkic dydaktyczny: wiarygodność pomiaru, porównywalność zapisu i granice pulsoksymetrii. Nie zawiera docelowych zakresów, instrukcji zmiany tlenoterapii ani sposobu rozpoznawania przyczyny. W rzeczywistej opiece zakres badania i reakcję określa właściwy zespół zgodnie z obowiązującą procedurą.

## 1. Cele i punkt wyjścia

Po ćwiczeniu uczestnik potrafi odróżnić obserwację oddychania od odczytu urządzenia. Potrafi powiedzieć, czego odczyt dotyczy, w jakich warunkach powstał i czego nie dowodzi. Nie wpisuje „prawidłowy” zamiast „nie zmierzono” ani „nie można ocenić”. Rozdział rozbudowuje [obserwację w 3.1](3_1_ocena_ogolna_pacjenta.md): porównuje raporty z dwóch chwil, ale nie sprowadza opisu osoby do jednej liczby.

## 2. Częstość oddechów: liczba z opisem metody

Ustal, czy liczba pochodzi z obserwacji, z monitora czy z wcześniejszego zapisu. Zanotuj godzinę, pozycję i aktywność osoby, okres obserwacji, jednostkę i jakość sygnału. Jeśli rytm jest nieregularny lub przeszkoda uniemożliwiła wiarygodne zliczenie, zapisz to wprost. Nie traktuj liczby oszacowanej z krótkiego, przerwanego fragmentu jako pewnego pomiaru. RCUK w części B podejścia ABCDE odróżnia zliczanie oddechów od oceny ich głębokości, rytmu i ruchu klatki [1]. Używamy tej zasady jako wsparcia dokumentowania; brytyjskie postępowanie i wartości liczbowe nie są tu przenoszone jako polska procedura.

| Pole | Co zanotować w ćwiczeniu | Czego nie dopowiadać |
| --- | --- | --- |
| Czas i okoliczności | Godzina, spoczynek lub bieżąca aktywność, pozycja | Nie nazywaj pomiaru spoczynkowym po mowie lub ruchu bez potwierdzenia |
| Metoda i zakres | Obserwacja lub monitor; czas zliczania oraz rytm, jeśli oceniony | Nie zapisuj wyniku z urządzenia jako pomiaru ręcznego |
| Przerwa lub artefakt | Co utrudniło pomiar oraz czy ponowny zapis był wiarygodny | Nie zamieniaj brakującego wyniku na zero |
| Dane towarzyszące | Tętno, ciśnienie, temperatura i kontakt tylko jako osobne, oznaczone zapisy | Odczyt oddechu nie jest pomiarem pozostałych parametrów |

## 3. SpO₂: oszacowanie, a nie ocena całej wentylacji

Pulsoksymetria pozwala nieinwazyjnie szacować wysycenie hemoglobiny tlenem. Odczyt nie oznacza bezpośredniego pomiaru dwutlenku węgla i nie wyklucza zaburzeń wentylacji [1]. FDA wymienia warunki mogące pogarszać dokładność, w tym słabe krążenie, temperaturę skóry, jej pigmentację i lakier na paznokciach [2]. MHRA podkreśla użyteczność obserwowania trendu i ograniczenie pojedynczego odczytu [3]. Są to źródła odpowiednio z USA i Wielkiej Brytanii. Nie stosujemy ich jako polskich zasad doboru sprzętu ani jako przelicznika do samodzielnego „korygowania” widocznej liczby.

| Różnica między odczytami | Jak ją opisać | Co pozostaje nierozstrzygnięte |
| --- | --- | --- |
| Zmieniła się pozycja, aktywność lub wsparcie | Zapisz oba konteksty, urządzenie lub sposób pomiaru i godzinę | Czy różnica wynika wyłącznie ze zmian stanu osoby |
| Sygnał zmienny lub przerywany | Oznacz odczyt jako niestabilny i wyjaśnij dlaczego | Jaka jest wiarygodna wartość w tej chwili |
| Odczyt stabilny, objawy lub kontakt się pogarszają | Przekaż, co zaobserwowano, nie czekając na zgodność z monitorem w sytuacji alarmowej | Przyczyna pogorszenia i stan wentylacji |

Informację o powietrzu otoczenia albo już stosowanym wsparciu zapisuj na podstawie potwierdzonych danych. Nie zmieniaj wsparcia, by „ujednolicić” próbę. W ćwiczeniu niestabilny odczyt jest opisem jakości, nie pretekstem do odroczenia reakcji na pogorszenie według lokalnej procedury.

```mermaid
flowchart TD
    A["Zapisz czas i sposób pomiaru"] --> B{"Wiarygodny odczyt?"}
    B -->|Nie| C["Zapisz ograniczenie i przekaż obserwację"]
    B -->|Tak| D["Zapisz liczbę, jednostkę i warunki"]
    D --> E["Oddziel SpO₂ od oceny wentylacji i kontaktu"]
    C --> F["Zestaw ze stanem i udokumentuj przekazanie"]
    E --> F
```

Alternatywa tekstowa: najpierw podaj warunki i źródło pomiaru. Jeśli odczyt jest niestabilny, opisz ograniczenie. Jeśli jest wiarygodny, podaj wartość w kontekście, nie wyciągając z niej wniosków o całej wentylacji. W obu drogach przekaż obserwowany stan.

## 4. Tętno, ciśnienie, temperatura i kontakt: cztery różne informacje

NICE CG50 wymienia w ocenie hospitalizowanych dorosłych m.in. częstość pracy serca, skurczowe ciśnienie, świadomość i temperaturę obok oddychania i utlenowania [4]. To przykład zestawu obserwacji w ostrej opiece w Anglii, a nie gotowa karta, system punktowy lub harmonogram kontroli dla wszystkich polskich placówek. W tej lekcji ćwiczymy wiarygodność osobnych wpisów. Nie przenosimy progów NEWS2 ani decyzji o leczeniu i nie uzupełniamy bieżącej karty wynikiem z innej godziny.

| Pole | Co przenieść z karty pomiaru | Zapis, gdy porównanie byłoby mylące |
| --- | --- | --- |
| Tętno lub częstość pracy serca | Jednostka, czas i metoda; dla tętna rytm tylko wtedy, gdy rzeczywiście go oceniono | „Pulsoksymetr: odczyt zmienny; z odrębnej obserwacji tętno opisano jako nieregularne”. Nie uśredniaj wartości z dwóch metod i nie wpisuj z tego rozpoznania arytmii. RCUK rozdziela obecność, częstość, jakość i regularność tętna [1]. |
| Ciśnienie tętnicze | Czas, jednostka, ramię lub miejsce, pozycja i metoda; dopisz znany błąd aparatu lub niewłaściwy mankiet | „Aparat zgłosił błąd; brak wiarygodnego wyniku w tym momencie”. Warunki założenia mankietu i pozycja wpływają na porównywalność; AHA opisuje je dla pomiaru domowego [5], a nie jako warunki konieczne do rozpoczęcia pomocy nagłej. |
| Temperatura | Czas, wartość i jednostka, miejsce pomiaru i metoda, jeżeli są znane | „Pierwszego pomiaru dokonano inną metodą; zmiana nie jest prostym trendem”. Nie przeliczaj automatycznie różnic między urządzeniami lub miejscami w tym ćwiczeniu. |
| Kontakt i świadomość | Opisz konkretne zachowanie lub odpowiedź, porównanie z wcześniejszym stanem, czas oraz to, kto zaobserwował zmianę | „Według członka zespołu o T1 odpowiadał spójnie; o T2 wymagał powtórzenia polecenia”. Zapis opisu nie zastępuje odpowiednio przeprowadzonej skali. Ocena świadomości jest odrębnym obszarem podejścia RCUK [1]. |

**Oddziel stan, przyrząd i czas.** Dopisek „brak wartości” jest celowy: może oznaczać „nie mierzono”, „pomiar nieudany” albo „wynik nieporównywalny”. Te kategorie nie są zamienne. W meldunku nie podawaj częściowo zebranego kompletu jako „parametrów stabilnych”. Jeśli karta opisuje pogorszenie w trakcie obserwacji, przekaż tę zmianę bez czekania na brakującą liczbę zgodnie z rolą i lokalną procedurą.

### 4.1. Karty E–H: popraw jeden wpis

| Karta | Fikcyjna sytuacja | Co należy zachować w poprawionym wpisie |
| --- | --- | --- |
| E | Monitor wyświetla zmienne tętno podczas ruchu, a późniejsza osobna obserwacja ma zapis metody i czasu. | Dwa czasy i dwie metody; pierwszy sygnał oznacz jako niestabilny, nie twórz średniej. |
| F | Aparat nie kończy pomiaru ciśnienia. Do dyspozycji jest tylko starsza karta z innego stanowiska. | Dzisiejszy brak wiarygodnej wartości oraz starszy pomiar z pierwotną godziną; bez przepisywania go jako bieżącego. |
| G | Wpis T1 pochodzi z pomiaru pachowego, wpis T2 z urządzenia dousznego. | Zachowaj miejsca, metody i godziny. Nie opisuj samej różnicy jako dowodu wzrostu albo spadku temperatury. |
| H | Osoba odpowiada inaczej niż na początku obserwacji. Liczba wyświetlana na monitorze się nie zmieniła. | Zmianę zachowania, czas, źródło i czynność przekazania. Nie czekaj na rozbieżność na ekranie. |

[Karty E–H (CSV)](materialy/3_2_karta_porownywalnosci_parametrow.csv) powtarzają tekst z tabeli i można je rozdzielić między zespoły. Uczestnik podaje w jednym zdaniu czas i źródło, w drugim ograniczenie oraz następny krok. Obserwator wskazuje, czy poprawiony zapis nie wprowadził wniosku, którego na karcie nie ma.

### 4.2. 🫀 Warsztat: częstość pracy serca a częstość tętna obwodowego — źródło, czas i niezgodne pary

**Cel:** rozwinąć rozróżnienie między częstością pracy serca i tętnem z punktu 4. Uczestnik odróżni zdarzenie elektryczne, odpowiadającą mu mechaniczną czynność serca i sygnał fali tętna na obwodzie. Potrafi porównać dwie liczby tylko w granicach wspólnego okna czasu i znanego sposobu pomiaru, odróżniając brak odpowiedniego impulsu w dokumentacji od braku obserwacji. Zrozumie, dlaczego zgodna średnia nie oznacza zgodności każdego zdarzenia oraz dlaczego sama różnica częstości nie rozpoznaje przyczyny.

**Organizacja i bezpieczeństwo:** 60 minut analizy fikcyjnych kart z żetonami, kalkulatorem lub ołówkiem. Nie badamy tętna uczestników, nie wykonujemy EKG, nie używamy pulsoksymetrów ani innych czujników, nie prowokujemy wysiłku, nie zmieniamy położenia osób, nie modyfikujemy tlenoterapii ani leków. Ćwiczenie nie zawiera progów norm, instrukcji wykonywania badania lub interpretacji klinicznej. Wszystkie ciągi i wartości są od początku wymyślone, czasy są umownymi jednostkami, a nie oknami zalecanymi do pomiarów. W realnej opiece ocena niepokojącego stanu i reakcja należą do kompetentnego zespołu; nie można jej uzależniać od ukończenia ćwiczenia porównawczego.

#### 📚 Trzy różne poziomy tej samej historii fizjologicznej

Elektrokardiogram jest zapisem zmieniających się potencjałów elektrycznych związanych z aktywnością serca. Częstość pracy komór wyprowadzana z EKG odnosi się do rozpoznanych zdarzeń elektrycznych; nie jest bezpośrednim pomiarem objętości krwi wyrzucanej przy każdym pobudzeniu. Aktywność elektryczna i mechaniczna czynność serca są związane, ale nie są identycznymi zjawiskami. Jeżeli badacz obserwuje jedynie znacznik elektryczny, nie dysponuje na tej podstawie pełną miarą skuteczności mechanicznej każdego skurczu. Podobnie sygnał obwodowy jest rezultatem zjawisk krążeniowych, rejestracji i przetwarzania danych, a nie bezpośrednim obrazem elektrycznej aktywności serca.

Tętno opisuje falę związaną z przepływem i zmianą ciśnienia w naczyniu. Fotopletyzmografia (PPG) wykorzystuje zmiany właściwości optycznych tkanek związane ze zmianami objętości krwi. Pulsoksymetria korzysta z informacji optycznej do oszacowania wysycenia hemoglobiny tlenem, a także może prezentować częstość wykrywanych pulsacji. Liczba wyświetlana jako PR (pulse rate) może więc mieć inne pochodzenie niż liczba HR (heart rate) wyprowadzona z EKG. W wielu sytuacjach wartości są podobne, ale nie można gwarantować zgodności we wszystkich warunkach ani traktować nazwy na wyświetlaczu jako wystarczającego opisu metody.

Pojęcie deficytu tętna odnosi się do różnicy między częstością czynności serca a częstością tętna, ocenioną zgodnie z odpowiednią metodą i w porównywalnym czasie. W pewnych stanach nie każde pobudzenie elektryczne odpowiada równie wyraźnej fali obwodowej. Ponadto ruch, mała amplituda sygnału, sposób jego przetwarzania oraz niedoskonałości pomiaru mogą przyczyniać się do niedostrzegania lub nadmiarowego wykrywania zdarzeń. Rozbieżność dwóch liczb nie musi oznaczać rzeczywistego deficytu tętna, a nawet stwierdzenie rozbieżności nie wystarcza do ustalenia mechanizmu czy rozpoznania arytmii. Z tego względu w warsztacie używamy neutralnego określenia „różnica zapisanych częstości”, jeżeli brakuje szczegółowej dokumentacji.

Resuscitation Council UK w materiale ABCDE rozdziela ocenę obecności, częstości i jakości tętna od innych wskaźników krążeniowych. FDA zwraca uwagę na ograniczenia pulsoksymetrii i konieczność uwzględnienia szerszego obrazu. Badania obserwacyjne z 2017, 2019 i 2023 roku dotyczące porównywania tętna lub PPG z zapisem EKG pokazują, że średnia zgodność może być odmienna od zgodności poszczególnych odczytów, zwłaszcza w określonych warunkach. Nie przyjmujemy wartości liczbowych z tych badań jako uniwersalnych granic bezpieczeństwa, nie uczymy też sposobu wykrywania konkretnych arytmii.

#### 🔎 Nazwa, jednostka i okno czasu

| Rodzaj zapisu | Co reprezentuje w uproszczeniu | Czego sam nie potwierdza |
|---|---|---|
| HR z EKG | Częstość wykrytych zdarzeń elektrycznych | Że każdemu odpowiada identyczna fala tętna |
| Częstość akustyczna | Zdarzenia mechaniczno-akustyczne odnotowane w określonej metodzie | Że znana jest objętość wyrzutowa |
| PR z pulsoksymetru lub PPG | Częstość wykrytych pulsacji optycznych | Że wykryto wszystkie zdarzenia elektryczne |
| SpO₂ | Oszacowanie wysycenia hemoglobiny tlenem | Że ustalono wentylację i ilość tlenu dostarczanego tkankom |

Dwie liczby wyrażone w uderzeniach na minutę mogą odnosić się do różnych okresów i sposobów uśredniania. Jeden monitor może aktualizować odczyt na podstawie krótszego okna, drugi używać dłuższego fragmentu. Wspólna minuta wyświetlenia wartości nie gwarantuje wspólnego okresu obserwacji. Podczas zmiennej aktywności lub nieregularności rytmu różnica długości okien może zmienić odczyt nawet wtedy, gdy sposób wykrywania zdarzeń jest identyczny. To ograniczenie ma charakter pomiarowy i nie daje podstaw do wyznaczania nowej choroby.

Wynik częstości i jakość sygnału są dwoma osobnymi polami dokumentacji. Jeżeli sygnał jest niepełny, nie wiadomo, czy nieobecny znacznik oznacza nieobecną falę, czy brak jej wiarygodnego zapisu. Brak sygnału i zaobserwowany brak zdarzenia przy działającej obserwacji to różne sytuacje. W modelu, w którym wiemy, że rejestracja była kompletna, możemy porównać numery zdarzeń. Jeżeli mamy tylko dwie liczbowe średnie, nie da się odtworzyć pełnej sekwencji.

#### ✏️ Model zdarzeń: kiedy podobne sumy nie oznaczają zgodnych par?

Poniższe dwa ciągi to papierowe karty, nie zapis EKG ani pletyzmografii. Oś E1–E8 przedstawia osiem fikcyjnych zdarzeń odniesienia; przyjmujemy, że przypisanie znaczników do zdarzeń zostało już dokonane w modelu. R oznacza, że istnieje znacznik obwodowy przypisany danemu zdarzeniu, N że nie zarejestrowano przypisanego znacznika w kompletnym zapisie, a ? że brak odpowiedniego fragmentu danych. Nie odkrywamy tych przypisań samodzielnie z sygnałów biologicznych.

| Karta | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Dodatkowy nieprzypisany znacznik |
|---|---|---|---|---|---|---|---|---|---:|
| A | R | R | R | R | R | R | R | R | 0 |
| B | R | R | N | R | R | N | R | R | 2 |
| C | R | R | ? | R | R | N | R | ? | 0 |

Karta A ma osiem zgodnych par i osiem wszystkich znaczników obwodowych. Karta B ma sześć zgodnych par, dwa brakujące w kompletnym modelu i dwa dodatkowe nieprzypisane znaczniki; łączna liczba wszystkich znaczników obwodowych wynosi również osiem. Z jednakowej liczby zliczonych zdarzeń nie wynika, że każdemu zdarzeniu elektrycznemu odpowiadało takie samo zdarzenie obwodowe. Ten przykład dotyczy jakości dopasowania w modelu, nie rzeczywistego rozpoznania deficytu tętna.

Karta C zawiera pięć zgodnych par, jedną udokumentowaną niezgodność, dwa nieustalone przypisania. W zakresie ustalonych sześciu zdarzeń odsetek zgodnych wynosi 5/6, czyli około 83,3%. W całym zbiorze mamy 5/8 = 62,5% potwierdzonych zgodnych par. Jeżeli dwie nieustalone pozycje byłyby zgodne, górna logiczna granica wyniosłaby 7/8 = 87,5%. Nie jest to miara klinicznej trafności urządzenia ani przedział ufności. Nie wiemy, co działo się w brakujących fragmentach. Nie wpisujemy dwóch braków jako niezgodności tylko po to, aby łatwo wyliczyć odsetek.

#### 🧮 Przykład rozwiązany: różnica liczb i wspólny mianownik czasu

W hipotetycznej karcie X z jednego wspólnego okna umownych dziesięciu jednostek czasu źródło elektryczne podaje 20 zdarzeń, źródło obwodowe 18. Obydwa zapisy są opisane jako kompletne, lecz szczegółowe pary nie są dostępne. W tej samej jednostce okna częstości wynoszą 2,0 i 1,8 zdarzenia na jednostkę czasu. Różnica elektryczne minus obwodowe wynosi +0,2 zdarzenia na jednostkę czasu, co odpowiada różnicy dwóch zdarzeń w całym oknie. Nie znamy przyczyny tej różnicy i nie możemy ustalić liczby mechanicznie skutecznych skurczów.

Karta Y zawiera natomiast 20 zdarzeń z okna dziesięciu jednostek i 18 z odrębnego okna dziewięciu jednostek. Oba ilorazy wynoszą 2 zdarzenia na jednostkę czasu, ale okna nie są identyczne. Sama zgodność średniej nie zrównuje sekwencji ani nie dowodzi zgodnego stanu w dwóch chwilach. Jeżeli czas obserwacji nie został podany, nie wolno odtwarzać go z domysłu; zachowujemy źródłową liczbę i brak metadanych. Rzeczywistej długości okna nie zmieniamy w celu uzyskania spójności.

Przykładowy wpis: „Karta X podaje w jednym kompletnym umownym oknie 20 zdarzeń elektrycznych i 18 obwodowych. Różnica liczby zdarzeń wynosi dwa; brak danych o ich indywidualnym dopasowaniu i mechanizmie różnicy. W karcie Y porównanie średnich z dwóch różnych okien nie potwierdza zgodności pojedynczych zdarzeń”. Tak zapisany komentarz pozostaje opisem danych, nie diagnozą.

#### 🗺️ Diagram analizy papierowych kart

```mermaid
flowchart TD
 A["Karty HR i PR"] --> B["Źródło: elektryczne, akustyczne lub obwodowe"]
 B --> C{"Wspólne okno czasu i znana jakość?"}
 C -->|Nie| D["Oznacz brak porównywalności"]
 C -->|Tak| E["Zapisz różnicę ze znakiem i jednostką"]
 E --> F{"Czy istnieją dane poszczególnych zdarzeń?"}
 F -->|Nie| G["Nie określaj mechanizmu"]
 F -->|Tak| H["Opisz niezgodność par w modelu"]
 D --> I["Przekaż obserwację bez diagnozy"]
 G --> I
 H --> I
```

Alternatywa tekstowa: zaczynamy od dwóch kart HR i PR, określamy źródło pomiaru: elektryczne, akustyczne lub obwodowe. Ustalamy wspólne okno czasu i jakość danych. Przy braku tych informacji zapisujemy ograniczenie. Przy porównywalnych kartach podajemy różnicę ze znakiem i jednostką. Gdy nie znamy dopasowania pojedynczych zdarzeń, nie orzekamy o mechanizmie. Jeśli fikcyjna tabela zawiera pary, opisujemy ich niezgodność w modelu. Wniosek nie jest rozpoznaniem i nie zastępuje reakcji na stan osoby.

#### 📝 Ćwiczenia

1. **Równa suma.** Na papierze jest sześć zdarzeń elektrycznych, pięć przypisanych im znaczników obwodowych i jeden dodatkowy znacznik bez pary. Oblicz całkowitą liczbę znaczników obwodowych i liczbę zgodnych par. Czy obie wielkości są tożsame?
2. **Inne okna.** Fikcyjna karta D zawiera 24 zdarzenia w 12 umownych jednostkach czasu i 20 w innym oknie o długości 10 jednostek. Wyznacz częstości i napisz, czego nie dowodzi ich równość.
3. **Znak różnicy.** W karcie E z tego samego kompletnego okna 8 jednostek czasu źródło elektryczne podaje 16 zdarzeń, obwodowe 12. Oblicz różnicę liczebności i częstości, jawnie podając kolejność odejmowania.
4. **Brak danych.** W karcie F jest 10 zdarzeń odniesienia, 7 zgodnych par, jedno udokumentowane niedopasowanie, 2 fragmenty nieczytelne. Oblicz odsetek zgodnych wśród rozstrzygniętych i odsetek potwierdzony w całości. Co zrobić z nieczytelnymi kartami?
5. **Raport bez etykiety.** Zmień komunikat „liczba z pulsoksymetru jest niższa, więc pacjent ma arytmię, a odczyt SpO₂ jest fałszywy” na opis, którego jedynym źródłem są dwie różne liczby HR/PR i brak informacji o wspólnym oknie i jakości. Wskaż granicę interpretacji SpO₂.

#### ✅ Rozwiązania i rubryka

1. Sześć znaczników ogółem, pięć zgodnych par. Identyczność liczby zdarzeń odniesienia i znaczników nie dowodzi pełnej zgodności.
2. Oba wyniki to 2 zdarzenia na umowną jednostkę czasu, lecz okresy są różne. Nie można ustalić zgodności w tej samej chwili, przebiegu sekwencji ani dopasowania par.
3. Liczebność: 16−12 = 4 zdarzenia w zdefiniowanym oknie. Częstości to 2 i 1,5, więc różnica elektryczne minus obwodowe wynosi +0,5 zdarzenia na jednostkę czasu. Odwrotna kolejność daje liczbę ujemną; trzeba wskazać konwencję. Nie przypisujemy przyczyny.
4. 7/8 = 87,5% wśród rozstrzygniętych, 7/10 = 70% w całości. Dwa brakujące fragmenty pozostają nieustalone, nie liczą się jako pewne niezgodności. Górna logiczna granica wynosi 90%, lecz nie jest wynikiem pomiarowym.
5. „Odnotowano odmienną częstość w dwóch źródłach, ale brak informacji o wspólnym oknie i jakości sygnałów. Różnica nie rozstrzyga mechanizmu, a nie ma podstawy do oceny poprawności wartości SpO₂ wyłącznie na podstawie tych dwóch liczb”. Obserwacje stanu osoby wymagają odrębnego uwzględnienia.

**Rubryka (10 punktów dydaktycznych):** po dwa punkty za ćwiczenie, jeden za rachunek lub klasyfikację, drugi za uzasadnienie i zachowanie granic. Nie zalicza się bez korekty odpowiedzi formułującej diagnozę, polecenie zmiany tlenoterapii lub wykonywania rzeczywistego pomiaru przez kursanta. Forma ustna, tekstowa lub poprawnie opisana tabela są równoważne.

#### 🌍 Źródła i materiały uzupełniające

**Zawodowe i naukowe:** [Resuscitation Council UK – ABCDE Approach](https://www.resus.org.uk/library/abcde-approach), angielski, Wielka Brytania, pojęcia oceny tętna; [FDA – Pulse Oximeter Basics](https://www.fda.gov/consumers/consumer-updates/pulse-oximeter-basics), angielski, USA, ograniczenia pomiaru. [How Well Are Pulses Measured?, 2017](https://pubmed.ncbi.nlm.nih.gov/28235461/), badanie obserwacyjne z Afryki Subsaharyjskiej; [How well are heart rates measured by pulse oximeters?, 2019](https://pubmed.ncbi.nlm.nih.gov/31536051/), porównanie metod; [Utility of photoplethysmography for heart rate estimation among inpatients, 2018](https://pubmed.ncbi.nlm.nih.gov/29722189/), Australia; [badanie PPG i EKG z 2023 r.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10062358/), ograniczenia zgodności w wybranych warunkach. [Przegląd urządzeń nadgarstkowych, 2020](https://pubmed.ncbi.nlm.nih.gov/32552580/) z udziałem badaczy z Nanjing Medical University w Chinach, angielski: nie utożsamia urządzeń konsumenckich z pomiarami klinicznymi.

**Media społecznościowe:** [Physics Online – How a Pulse Oximeter works and Medical Physics at University](https://www.youtube.com/watch?v=KvS0png1F1s), 26.01.2020, angielski, rozmowa z Gemmą Bale, fizykiem medycznym z University College London. [Level Up RN – Assessing Pulse](https://www.youtube.com/watch?v=5k7utwizthg), angielski, indeksowany jako materiał z 2023 r., edukacyjno-promocyjne omówienie terminów przez pielęgniarkę Meris. Indeksowane opisy i adresy sprawdzono 25.12.2026; materiałów nie odtworzono, nie odtwarzamy pokazywanych czynności i nie uznajemy filmów za standard kliniczny. Nie znaleziono w tym przebiegu odpowiednio sprawdzonych filmów polsko-, czesko-, słowacko-, rosyjsko- ani chińskojęzycznych dotyczących dokładnie tej rozbieżności; nie wpisujemy niesprawdzonych linków.

**Wniosek:** częstość elektryczna, mechaniczna i odczyt obwodowy mają odrębne podstawy pomiarowe. Równa średnia nie oznacza zgodności zdarzeń, a różnica nie przesądza o przyczynie. W dokumentacji zachowujemy źródło, czas, jakość i granice danych.

## 5. Przypadki i pytania do omówienia

| Kod | Czas | Fikcyjna sytuacja | Zapis lub działanie | Czego nie przyjmować |
| --- | --- | --- | --- | --- |
| A | T1 | Urządzenie pokazuje zmienny odczyt podczas ruchu dłoni | Zapisz niestabilny sygnał i warunki | Nie utrwal jednej liczby jako pewnej |
| B | T2 | Drugi odczyt wykonano w innej pozycji i po udokumentowanej zmianie wsparcia | Zachowaj oba wyniki wraz z różnicą warunków | Nie przypisuj zmiany wyłącznie poprawie choroby |
| C | T3 | Rytm opisano jako nieregularny; brak czasu obserwacji | Zapisz rytm i brak okresu zliczania | Nie przedstawiaj niepełnej wartości jako zweryfikowanej |
| D | T4 | Wyświetlana liczba jest stabilna; w scenariuszu pogarsza się kontakt | Przekaż zmianę kontaktu i nie traktuj liczby jako uspokajającej | Nie wnioskuj o wentylacji z samego SpO2 |

[Karta pomiarów A–D (CSV)](materialy/3_2_karta_pomiarow.csv) powtarza klucz tabeli. Dla każdej sytuacji ułóż jedno zdanie o pomiarze i jedno o tym, czego nie wiadomo. Nie dopisuj przedziałów dopuszczalnych ani decyzji o leczeniu. Przy scenariuszu D porównaj pilność według obowiązującej ścieżki szkoleniowej, nie przez samą liczbę na ekranie.

## 6. Materiały internetowe i piśmiennictwo Vancouver

1. Resuscitation Council UK. [The ABCDE Approach: Breathing (B)](https://www.resus.org.uk/library/abcde-approach#breathing-b) [Internet; cyt. 4 gru 2026]. Oficjalny tekst po angielsku, Wielka Brytania. Ćwiczenie: wskaż, w których zdaniach odrębnie opisano częstość, rytm i ograniczenie pulsoksymetru.
2. U.S. Food and Drug Administration. [Pulse Oximeter Basics](https://www.fda.gov/consumers/consumer-updates/pulse-oximeter-basics) [Internet; cyt. 4 gru 2026]. Tekst regulatora USA, po angielsku. Ćwiczenie: podaj dwa źródła niedokładności i odróżnij je od opisu symptomów.
3. Medicines and Healthcare products Regulatory Agency. [The use and regulation of pulse oximeters](https://www.gov.uk/guidance/the-use-and-regulation-of-pulse-oximeters-information-for-healthcare-professionals) [Internet; cyt. 4 gru 2026]. Tekst regulatora brytyjskiego, po angielsku. Ćwiczenie: zapisz, dlaczego trend wymaga porównywalnych okoliczności.

4. National Institute for Health and Care Excellence. [Acutely ill adults in hospital: recognising and responding to deterioration. CG50, rozdział o obserwacjach fizjologicznych](https://www.nice.org.uk/guidance/cg50/resources/acutely-ill-adults-in-hospital-recognising-and-responding-to-deterioration-pdf-975500772037#page=11) [Internet; cyt. 4 gru 2026]. Oficjalne zalecenia po angielsku, Anglia; zakres: dorośli w ostrych warunkach szpitalnych, nie samodzielna interpretacja w domu.
5. American Heart Association. [Home Blood Pressure Monitoring](https://www.heart.org/en/health-topics/high-blood-pressure/understanding-blood-pressure-readings/monitoring-your-blood-pressure-at-home/) [Internet; cyt. 4 gru 2026]. Materiał edukacyjny stowarzyszenia, USA, po angielsku; przykład wpływu pozycji i doboru mankietu na pomiar, nie procedura dla ostrej opieki w Polsce. Nie kopiowano rycin; alternatywa tekstowa jest w tabeli §4.

Parafrazy polskie i karta są opracowaniem dydaktycznym. Odsyłacze prowadzą do tekstów źródłowych; nie kopiowano grafik ani nagrań. Niezależna recenzja kliniczna i próba importu Moodle pozostają przed akceptacją materiału.

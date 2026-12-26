# 12.7. Telemedycyna i zdalne monitorowanie

*Materiał szkoleniowy do recenzji klinicznej i prawnej. Zajęcia wykorzystują fikcyjne raporty. Nie wykonuje się badań, nie uruchamia urządzeń u pacjentów i nie zmienia leczenia.*

## Cele

Uczestnik wyjaśnia ograniczenia teleporady w pulmonologii, rozróżnia monitorowanie ciągłe i okresowe, identyfikuje błędy danych domowych oraz planuje bezpieczne przekazanie informacji do zespołu. Potrafi rozpoznać sytuację wymagającą natychmiastowej pomocy zamiast oczekiwania na zdalną odpowiedź. Rozumie, że zapis monitorowania nie stanowi diagnozy ani gwarancji bieżącej obserwacji przez personel.

## 1. Organizacja opieki zdalnej

Teleporada może wspierać omówienie wyników, edukację, ocenę zgłaszanych objawów i kontrolę uprzednio ustalonego planu opieki. Nie pozwala na pełne badanie fizykalne i może być niewystarczająca przy nowych albo nasilających się objawach. Portal Pacjent.gov.pl wskazuje potrzebę prywatnego miejsca, przygotowania dokumentacji i otwartej komunikacji o stanie zdrowia [1].

| Pytanie | Co ustalić w ćwiczeniu |
|---|---|
| Kto uczestniczy? | Role, zgoda na udział, właściwa identyfikacja przez uprawniony personel |
| Gdzie jest dana osoba? | Możliwość wezwania pomocy w razie zagrożenia; na karcie tylko dane fikcyjne |
| Jaki jest cel kontaktu? | Kontrola, pytanie, omówienie wyniku czy nowe pogorszenie |
| Jakie dane są dostępne? | Objawy, czas pomiaru, źródło i ograniczenia urządzenia |
| Kiedy będzie odpowiedź? | Uzgodnione godziny obsługi monitoringu i kanał pilnego kontaktu |
| Kiedy potrzebna jest wizyta? | Gdy nie można wiarygodnie ocenić stanu zdalnie; decyzja właściwego profesjonalisty |

W realnym przypadku nasilona duszność, utrata przytomności, silny ból w klatce piersiowej lub inne oznaki nagłego zagrożenia wymagają odpowiedniej pilnej reakcji. W Polsce w bezpośrednim zagrożeniu należy dzwonić pod 112 lub 999 [2]. Nie czekać, aż system zdalnego monitorowania potwierdzi odbiór danych.

## 2. Domowa pulsoksymetria i spirometria

Pulsoksymetr szacuje wysycenie krwi tlenem; nie mierzy bezpośrednio wentylacji ani stężenia dwutlenku węgla. FDA opisuje ograniczenia zależne m.in. od ukrwienia, temperatury, pigmentacji skóry i właściwości urządzenia [3]. Wartość może różnić się od rzeczywistego stanu, więc nie należy ignorować objawów na podstawie pozornie uspokajającego odczytu. Nie wszystkie urządzenia konsumenckie są przeznaczone do decyzji klinicznych.

Spirometria domowa może dostarczać danych trendu, ale zależy od właściwego sprzętu, przeszkolenia, jakości manewru i oceny przeciwwskazań. ATS/ERS omawiają wymagania pomiarowe, jakość, bezpieczeństwo i raportowanie w standardzie spirometrii [4]. Zdalne wyniki nie zastępują pełnowartościowego badania diagnostycznego, jeśli nie wykazano porównywalności. W trakcie kursu nie prowadzimy rzeczywistych manewrów oddechowych ani kwalifikacji do domowego badania.

```mermaid
flowchart TD
 A["Nowe dane lub zgłoszone objawy"] --> B{"Oznaki nagłego zagrożenia?"}
 B -->|Tak| C["Pilna pomoc ratunkowa"]
 B -->|Nie| D["Kontrola źródła i jakości"]
 D --> E["Przekazanie do właściwego zespołu"]
 E --> F["Uzgodniony termin oceny"]
```

Opis: najpierw bezpieczeństwo, potem jakość danych i przekazanie; nie jest to samodzielny algorytm diagnozy ani ustawiania urządzeń.

## 3. Pracownia A: dziennik i obliczenia (25 minut)

Fikcyjny zapis tygodniowy, wyłącznie do nauki jakości danych. Zespół miał otrzymać jeden raport dziennie; nie ma tu uniwersalnego zalecenia częstotliwości.

| Dzień | Raport | SpO2 z fikcyjnego urządzenia | Uwaga |
|---|---|---:|---|
| 1 | Tak | 96% | Brak dodatkowych informacji |
| 2 | Tak | 95% | Inna pora pomiaru |
| 3 | Nie | — | Brak transmisji |
| 4 | Tak | 96% | Niejasny identyfikator sprzętu |
| 5 | Tak | 94% | Zgłoszone nowe objawy |
| 6 | Nie | — | Przyczyna nieznana |
| 7 | Tak | 95% | Brak oceny jakości |

Kompletność raportów: 5/7 × 100% ≈ 71,4%. Brakujące raporty: 2/7 ≈ 28,6%. Rozstęp zapisanych wartości: 96−94 = 2 punkty procentowe. Nie interpretujemy tego rozstępu jako zmiany klinicznej, ponieważ pora, sprzęt, objawy i jakość różnią się lub są nieznane. Brak danych nie jest wynikiem równym zero. Średnia z dostępnych odczytów nie rozstrzyga bezpieczeństwa.

Dodatkowa karta spirometryczna: FEV1 wynosi fikcyjnie 2,10 L w okresie A i 1,95 L w B. Różnica B−A = −0,15 L (−150 mL), względnie −0,15/2,10 ×100% ≈ −7,1%. Przed interpretacją trzeba znać jakość, sposób pomiaru i warunki porównania; nie stosować przykładowej wartości jako progu alarmowego [5].

## 4. Pracownia B: sześć sytuacji (25 minut)

| Fikcyjny przypadek | Oczekiwana odpowiedź |
|---|---|
| Pacjent opisuje nasilającą się duszność mimo pozornie prawidłowego odczytu. | Nie uspokajać na podstawie liczby; rozpoznać potrzebę pilnej oceny, a w bezpośrednim zagrożeniu pomocy ratunkowej. |
| Urządzenie ma flagę niewystarczającego sygnału. | Oznaczyć niepewność i przekazać do weryfikacji, nie korygować ręcznie wyniku. |
| Dwa raporty spirometrii pochodzą z różnych urządzeń. | Nie zakładać zamienności; zweryfikować metadane i jakość. |
| Osoba zakłada, że jej aplikacja jest obserwowana całą dobę. | Wyjaśnić godziny obsługi oraz odrębne kanały pilnej pomocy. |
| Opiekun prosi o zwiększenie przepływu tlenu przez aplikację. | Nie zmieniać ustawień; skontaktować się z odpowiednim zespołem zgodnie z planem opieki. |
| System przypisuje wynik do niezweryfikowanej osoby. | Wstrzymać wykorzystanie błędnych danych, zgłosić zdarzenie zgodnie z procedurą. |

## 5. Pracownia C: projekt bezpiecznego monitorowania (30 minut)

Zaprojektuj fikcyjny formularz: data, czas, rodzaj danych, identyfikator syntetyczny, informacja o jakości, zgłoszone objawy, status odczytu przez personel, odpowiedzialna rola i kolejny termin. Uwzględnij możliwość braku sprzętu, łączności i kompetencji cyfrowych. Zapewnij alternatywę w postaci uzgodnionej wizyty lub kontaktu telefonicznego. Dane zdrowotne wymagają szczególnej ochrony na podstawie RODO art. 9; stosuje się minimalizację, kontrolę dostępu i bezpieczeństwo odpowiednie do ryzyka [6]. Nie umieszczaj prawdziwych raportów w publicznych formularzach ani repozytorium.

Ocena: 0–2 pkt za kompletność, jakość danych, matematykę, poprawną eskalację, prywatność i dostępność. Próg 10/12 z zaliczeniem bezpieczeństwa oraz ochrony danych. Nie zastępuje kwalifikacji medycznych.

## Bibliografia

1. Pacjent.gov.pl. [Jak w pełni skorzystać z wizyty](https://pacjent.gov.pl/jak-w-pelni-skorzystac-z-wizyty).
2. Pacjent.gov.pl. [Kiedy wezwać karetkę](https://pacjent.gov.pl/kiedy-wezwac-karetke).
3. FDA. [Pulse Oximeter Basics](https://www.fda.gov/consumers/consumer-updates/pulse-oximeter-basics).
4. Graham BL i wsp. [Standardization of Spirometry 2019 Update. ATS/ERS Technical Statement](https://pmc.ncbi.nlm.nih.gov/articles/PMC6794117/). Am J Respir Crit Care Med. 2019;200:e70–e88.
5. Stanojevic S i wsp. [ERS/ATS technical standard on interpretive strategies for routine lung function tests](https://publications.ersnet.org/content/erj/60/1/2101499). Eur Respir J. 2022;60:2101499.
6. UE. [Rozporządzenie 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj?locale=PL). Art. 5,9,32.

*Przed publikacją potrzebna niezależna recenzja kliniczna, prawna i próba importu Moodle.*

## 6. 📊 Zbiorcza liczba a kolejność zapisów: co pozostaje widoczne po agregacji

**Czas:** 155 minut, w tym 110 minut czterech pracowni, 25 minut wprowadzenia i 20 minut omówienia. Warsztat uzupełnia temat zdalnego monitorowania o analizę ograniczeń uproszczonego wyświetlania danych. Nie jest instrukcją obsługi urządzenia, konfiguracji aplikacji, interpretacji parametrów zdrowotnych, ustalania częstotliwości pomiarów, podejmowania decyzji klinicznych ani reagowania na rzeczywiste zdarzenia. Wszystkie dane są wymyślone i dotyczą wyłącznie liczby papierowych kart wystawy w umownych oknach katalogowania. Nie pobieramy danych rzeczywistych, nie wykonujemy żadnych pomiarów i nie uruchamiamy przyrządów. Żadna liczba, etykieta ani reguła gry nie ma znaczenia medycznego.

### 6.1. Cele i teoria: podsumowanie zachowuje jedne własności, a usuwa inne

Po zajęciach uczestnik rozróżnia pełną sekwencję od podsumowania, potrafi wskazać, które informacje zachowuje suma, średnia, mediana, minimum, maksimum lub rozstęp, odróżnia jedno okno od kilku okien, oblicza zakres możliwego wyniku przy jawnie ograniczonym zbiorze brakujących wartości i przedstawia konsekwencje zmiany reguły prezentacji. Umie odpowiedzieć, czy uproszczony wykres pozwala odtworzyć kolejność zapisów, a także czy zmiana wykresu oznacza zmianę pierwotnych danych. Przedmiotem oceny jest sposób czytania i opisu kart, nie ocena osoby, działania systemu klinicznego lub wartości medycznej pomiaru.

NIST w podręczniku statystyki inżynieryjnej opisuje średnią jako sumę wartości podzieloną przez ich liczbę, a medianę jako miarę opartą na uporządkowaniu. W zależności od danych obie mogą przedstawiać inny aspekt rozkładu. Podręcznik opisuje również analizę kolejności obserwacji, która może ujawniać strukturę niewidoczną w samych miarach zbiorczych. W naszej fikcyjnej grze te pojęcia służą wyłącznie zrozumieniu informacji zachowanej po streszczeniu. Nie przenosimy reguł z tej gry do systemów monitorujących ludzi.

Wyobraźmy sobie trzy kartki z liczbami 1, 4, 7. Średnia wynosi 4. Inny zestaw, 4, 4, 4, ma tę samą średnią, ale nie ten sam rozrzut. Zestaw 7, 4, 1 również ma średnią 4, tę samą medianę, minimum i maksimum co pierwszy, lecz ma odwróconą kolejność. Wystarczy więc jedno podsumowanie, żeby ukryć co najmniej dwa różne rodzaje informacji: rozkład wartości i ich kolejność. Samo dodanie drugiej miary nie zawsze rozwiązuje problem, ponieważ żadna miara nie musi przechowywać wszystkich szczegółów.

Termin **okno** oznacza określony umownie zbiór pozycji katalogowania. **Próbka** oznacza tutaj pojedynczą udostępnioną kartę z liczbą symboli, a nie materiał biologiczny lub zapis pomiarowy. **Agregacja** to zastąpienie kilku kart jednym podsumowaniem. **Brak** oznacza, że liczba z konkretnej pozycji nie została udostępniona. W szczególności nie oznacza zera, które w grze jest prawidłową liczbą symboli. **Rozstęp** to największa minus najmniejsza wartość w określonym zbiorze. Każde z tych pojęć wymaga wskazania, jakiego zestawu dotyczy.

Zanim ktoś skomentuje wzrost lub spadek, powinien zauważyć różnicę między kolejnością utworzenia kart a kolejnością ich pokazania. W tej pracowni otrzymujemy uporządkowane pozycje t1–t8; kolejność jest elementem definicji zadania. Gdy ktoś posortuje kartki według wartości, może poprawnie obliczyć medianę, ale utracić przypisanie do pierwotnego punktu czasowego. Jeżeli w raporcie pozostawi tylko posortowane liczby, inna grupa nie będzie mogła odtworzyć następstwa. Dobre podsumowanie nie musi zawierać wszystkich możliwych szczegółów, lecz powinno mieć jawny cel i ograniczenie.

### 6.2. 🧩 Pracownia A: trzy różne sekwencje i identyczna średnia (30 minut)

Fikcyjny organizer zestawia liczbę symboli na ośmiu papierowych kartach w trzech archiwach X, Y, Z. Każde archiwum ma tę samą liczbę kart, a symbole nie mają żadnego biologicznego znaczenia. Uczestnicy przygotowują tabelę, w której pozycja t1–t8 należy do identyfikatora archiwum. Nie są to minuty, wyniki pomiarów ani wartości referencyjne.

| Pozycja | X | Y | Z |
|---|---:|---:|---:|
| t1 | 1 | 7 | 4 |
| t2 | 1 | 7 | 4 |
| t3 | 1 | 7 | 4 |
| t4 | 1 | 7 | 4 |
| t5 | 7 | 1 | 4 |
| t6 | 7 | 1 | 4 |
| t7 | 7 | 1 | 4 |
| t8 | 7 | 1 | 4 |

Rozwiązanie: każdy zestaw ma sumę 32 i średnią 4. Mediana wszystkich zestawów również wynosi 4. Minimum i maksimum X oraz Y to 1 i 7, rozstęp 6; w Z obie wartości są równe 4, rozstęp 0. Podsumowanie średnią i medianą nie odróżni żadnego z tych zestawów. Podsumowanie dodatkowo minimum, maksimum i rozstępem odróżni Z od X/Y, lecz nadal nie odróżni X od Y. Jedynym sposobem rozróżnienia kolejności w ramach tej konkretnej tabeli jest zachowanie położenia albo miary uwzględniającej położenie.

Podziel każdy zestaw na dwa okna po cztery karty. Oblicz średnią najpierw dla t1–t4, potem dla t5–t8. X daje 1 i 7, Y daje 7 i 1, Z daje 4 i 4. Te pary opisują różne profile w modelu. Różnica między średnią drugiego a pierwszego okna wynosi odpowiednio +6, −6 i 0. Nie są to progi, wyniki zdrowotne ani kryteria interwencji. To różnice liczb symboli zgodnie z przyjętą definicją okien. Jeżeli raport podaje tylko globalną średnią 4, nie da się ustalić, który z trzech profili go wygenerował.

| Zestaw | Średnia globalna | Mediana | Rozstęp | Średnie dwóch okien |
|---|---:|---:|---:|---|
| X | 4 | 4 | 6 | 1;7 |
| Y | 4 | 4 | 6 | 7;1 |
| Z | 4 | 4 | 0 | 4;4 |

Zadanie 1: przygotuj ręcznie czwartą sekwencję V z czterech jedynek i czterech siódemek, naprzemiennie. Oblicz wszystkie miary oraz średnie pierwszego i drugiego okna. Porównaj z Z: średnie okien są takie same, rozstępy różne. Wskaż, której własności nadal nie odtworzysz z samych średnich okien. Zadanie 2: zaproponuj inną sekwencję o identycznych wartościach globalnych jak X, lecz odmiennym układzie t1–t8. Nie zmieniaj liczby kart. Zadanie 3: wyjaśnij różnicę między twierdzeniem „t5 ma większą wartość niż t4” a twierdzeniem „średnia drugiego okna jest większa niż pierwszego”. Pierwsze dotyczy dwóch konkretnych kart, drugie czterech kart w każdym oknie.

Ułóż kartki X i V na stole, sporządź dwa tekstowe opisy kolejności, a następnie zasłoń wszystkie etykiety t1–t8 i je posortuj. Zapytaj partnera, czy na podstawie posortowanych danych odróżni X od V. Po odsłonięciu etykiet dopisz, która informacja została utracona w reprezentacji bez kolejności. Nie twierdzimy, że jakiś profil jest lepszy: gry nie wyposażono w definicję takiej oceny.

### 6.3. 📋 Pracownia B: średnia średnich i odmienna liczba kart (25 minut)

Odrębne archiwum R składa się z trzech okien o różnej liczbie kart. Każdej liczbie przypisuje się tę samą jednostkę „symbol na karcie”. Nie jest to przeliczenie rzeczywistych danych monitoringu. Suma znanych kart w każdym oknie została podana w tabeli.

| Okno | Liczba kart | Suma symboli | Średnia |
|---|---:|---:|---:|
| A | 2 | 4 | 2 |
| B | 4 | 20 | 5 |
| C | 6 | 36 | 6 |

Zwykła średnia trzech średnich wynosi (2+5+6)/3=13/3, około 4,33. Średnia wszystkich 12 kart wynosi (4+20+36)/12=60/12=5. Są to obie prawidłowe liczby, jeśli opisujemy odpowiednio średnią z okien albo średnią z pojedynczych kart. Pierwszej wartości nie można nazywać średnią wszystkich kart, ponieważ okna mają różną liczebność. Druga odpowiada średniej ważonej wielkościami okien. Nie ma potrzeby arbitralnego wybierania jednej z nich jako „prawdziwszej” bez wskazania pytania.

Zadanie 1: połącz okna A i B w umowne okno AB, nie zmieniając kart. Ile kart i jaka suma w AB? Ile wynosi jego średnia? Następnie oblicz średnią dwóch średnich AB i C. Porównaj ją z pierwotną średnią globalną. Zauważ, kiedy obie się pokrywają i dlaczego. Zadanie 2: do A dodaj dwie nowe karty o wartości 8 każda, w odrębnej oznaczonej wersji danych. Oblicz średnią A oraz średnią wszystkich kart w nowej wersji. Nie opisuj wyniku jako korekty oryginału, lecz jako inny zestaw z nowymi elementami. Zadanie 3: jeśli średnia w oknie B została wydrukowana z błędnym mianownikiem 5 zamiast 4, jaka wartość pojawi się na wydruku? Wyjaśnij, dlaczego poprawa napisu nie jest zmianą pierwotnych kart.

Na końcu opracuj dwie etykiety raportu: „średnia równoważonych okien” i „średnia ważona liczbą kart”. Napisz, które pytanie odpowiada której etykiecie. Nie przypisuj liczbie znaczenia poza danymi gry. Gdy jeden opis nie podaje liczby kart, audytor może obliczyć średnią okien, jeśli otrzymał wszystkie średnie, ale niekoniecznie średnią kart. Informacja nierozstrzygnięta ma pozostać jawna.

### 6.4. 🕳️ Pracownia C: zakres możliwych wyników przy brakujących kartach (30 minut)

![Cztery warstwy podsumowania: karta, kolejność, okno, ograniczenie](assets/12_7_karta_kolejnosc_okno_ograniczenie.svg)

*Diagram autorski, statyczny; cztery ponumerowane pola. Alt: trzy sekwencje mogą mieć średnią cztery, a odmienne wartości i kolejność; zakres wniosku wymaga liczebności, okna i opisu braków.*

```mermaid
flowchart TD
 K["Karty z identyfikatorami"] --> O["Kolejność i okno"]
 O --> A["Podsumowanie: suma, średnia, rozstęp"]
 A --> B{"Znany zakres i liczebność?"}
 B -->|Tak| W["Wniosek w zdefiniowanym zbiorze"]
 B -->|Nie| U["Jawny brak lub zakres możliwy"]
 U --> W
```

Alternatywa: najpierw odnotowujemy karty i ich pozycje, następnie okno i miary. Wniosek zależy od liczby dostępnych kart oraz od tego, jakie informacje zachowano. Brak lub granice możliwych wartości pozostają jawne.

Odczytaj kolejny odrębny katalog S:

| Pozycja | Liczba symboli |
|---|---:|
| t1 | 2 |
| t2 | 4 |
| t3 | ? |
| t4 | 6 |
| t5 | ? |
| t6 | 4 |

W tej jednej grze z góry wiadomo, że każda brakująca karta może mieć 0–8 symboli całkowitych; jest to wymyślone ograniczenie arytmetyczne, nie zakres referencyjny. Znane karty mają sumę 16 i średnią 4. Średnia dostępnych kart nie jest tym samym co średnia sześciu kart. Przy obu brakach równych zero całkowita suma wyniesie 16, a przy obu równych 8 wyniesie 32. Możliwa średnia wszystkich sześciu kart mieści się w przedziale 16/6–32/6, czyli około 2,67–5,33. Nie twierdzimy, że brakujące wartości są równomiernie rozłożone w tym przedziale lub że skrajności są bardziej prawdopodobne. To wyłącznie zbiór wartości dopuszczonych regułą gry.

Zadanie 1: karta t3 została udostępniona z wartością 8. Ustal nową średnią znanych kart i możliwy zakres całej średniej, gdy t5 nadal ?. Zadanie 2: osobno wyobraź sobie, że nie znamy żadnego ograniczenia maksymalnej liczby symboli na brakującej karcie. Czy możemy nadal podać skończoną górną granicę średniej na podstawie wydruku? Odpowiedz bez zgadywania. Zadanie 3: w pierwotnej tabeli ktoś zastąpił oba znaki ? wartościami 4, dzięki czemu otrzymał średnią 4. Wyjaśnij, dlaczego nie dowodzi to faktycznej wartości braków. Zapisz dwa możliwe uzupełnienia, które dadzą tę samą średnią, ale inne wartości w t3 i t5.

Przedstaw wyniki jako tabelę „znane karty, suma znana, liczba braków, warunek zakresu, możliwy pełny wynik”. Jeżeli w nowej wersji pojawi się kolejna informacja, zakres może się zawęzić. Nie nadpisuj pierwotnej informacji o niepewności. Zapisz, kiedy dana karta stała się dostępna. Późniejsze uzyskanie liczby nie zmienia faktu, że wcześniej jej nie znaliśmy.

### 6.5. 📝 Pracownia D: raport a sposób pokazania danych (25 minut)

Redaktor przygotowuje trzy fikcyjne opisy. D1: „Każda karta X ma wartość cztery, bo średnia wynosi cztery”. D2: „Zmiana wykresu z jednej średniej na dwie dowodzi nowego zdarzenia”. D3: „Cztery widoczne karty S dają średnią cztery, zatem wszystkie sześć ma średnią cztery”. Popraw każde zdanie niezależnie, wskazując, którą informację nieuprawnienie wyprowadzono z agregacji. Zapisz własny raport, który przedstawia X i Y przy użyciu dwóch kolejnych średnich, a następnie Z i V, dodając rozstęp i opis kolejności. Każda liczba powinna mieć etykietę jednostki i okna.

W kolejnym zadaniu uczestnik otrzymuje opracowany wykres bez opisów osi, w którym dwie kolumny mają identyczną wysokość. Można je odczytać jako dwie średnie okien, ale równie dobrze jako liczby kart. Nie dopisujemy brakującego znaczenia. Przygotuj trzy pytania do abstrakcyjnego autora: jakiej jednostki dotyczy oś, jakie granice mają okna, ile kart rzeczywiście uczestniczy w obliczeniu? Dodatkowe pytanie o wersję jest istotne, gdy materiał został podmieniony. Gdy odpowiedzi nie ma, opisujemy tylko widoczne właściwości, nie przypisujemy wykresowi konkretnego znaczenia.

Na koniec sporządź równoważny opis tekstowy, który pozwala innej osobie odtworzyć rachunki bez rysunku. Zdefiniuj t1–t8, wartości, dwa okna i sposób liczenia, a w przypadku S podaj znak ? wraz z ograniczeniem. Nie oceniaj technologii ani osoby na podstawie fikcyjnego wyniku. Celem jest umiejętność rozpoznania brakujących podstaw do interpretacji skróconego widoku.

### 6.6. Klucz i rubryka

A1: V=1,7,1,7,1,7,1,7, suma32, średnia i mediana4, rozstęp6, oba okna4. Z również ma oba okna4, lecz rozstęp0. A2: np. V dowodzi niejednoznaczności globalnych miar. A3: różnica dwóch kart i różnica średnich to odrębne jednostki. B1: AB 6 kart, suma24, średnia4; średnia z AB i C wynosi5, bo okna mają jednakową liczebność. B2: A=20/4=5, całość=76/14≈5,43. B3: błędna średnia B=20/5=4, korekta nie zmienia kart. C1: znana suma24, średnia 24/5=4,8, pełna średnia 24/6–32/6 =4–5,33. C2: bez górnego ograniczenia nie ma podanej skończonej granicy. C3: t3,t5 przykładowo 0,8 lub 2,6 dają tę samą sumę24 i średnią4. D: etykiety, mianowniki, kolejność i brak jawne.

| Kryterium | 0 pkt | 1 pkt | 2 pkt |
|---|---|---|---|
| Miary A | błędne | część | rachunki i kolejność |
| Okna B | mylone | częściowo | oba pytania |
| Braki C | zero domyślnie | częściowo | zakres i założenie |
| Wersja | brak | część | jawna aktualizacja |
| Raport | nadinterpretacja | częściowo | zakres i ograniczenia |
| Dostępność | tylko grafika | część | równoważny tekst |

Maksimum 12 pkt, kryteria autorskie oceny danych gry, nie kompetencji klinicznych.

### 6.7. 🎞️ Powtórka interaktywna

[H5P: cztery warstwy podsumowania](h5p/12_7_cztery_warstwy_podsumowania.h5p): oryginalna mapa czterech punktów, ręczne odsłonięcie czterech slajdów, trzy pytania z objaśnieniami, opcjonalny jednokrotny GIF (4 klatki po 0,8 s). Alternatywa tekstowa: karta → kolejność → okno → ograniczenie. Pytania: czy X i Y mają tę samą średnią (tak); czy identyczna średnia zachowuje kolejność (nie); czy brak jest zerem (nie). Rozwiązania dostępne bez grafiki. Zweryfikowano strukturę statycznie, nie zaimportowano i nie testowano w Moodle.

### 6.8. Materiały publiczne i bibliografia

- NIST/SEMATECH, [Measures of Location](https://itl.nist.gov/div898/handbook/eda/section3/eda351.htm), EN; [Mean Plot](https://www.itl.nist.gov/div898/handbook/eda/section3/eda33k.htm), EN, kontekst różnych miar i okien.
- Khan Academy, [Średnia, mediana i dominanta – przykład](https://pl.khanacademy.org/math/statistics-probability/summarizing-quantitative-data/mean-median-basics/v/mean-median-and-mode), PL, 4:55 według strony, data nieustalona.
- Khan Academy, [Statistics intro: Mean, median & mode](https://www.khanacademy.org/math/probability/descriptive-statistics/central_tendency/v/statistics-intro-mean-median-and-mode), EN, data nieustalona.
- Česká televize, [Škola doma: Aritmetický průměr](https://edu.ceskatelevize.cz/video/5765-skola-doma-9-tr-aritmeticky-prumer), CZ, data nieustalona.
- Česká televize, [Škola doma: Slovní úlohy s grafy](https://edu.ceskatelevize.cz/video/6058-skola-doma-9-tr-slovni-ulohy-s-grafy), CZ, data nieustalona; analiza etykiet i zakresu wykresu.

Metadane i odnośniki sprawdzono 26.12.2026; nie odtwarzano materiałów ani ich nie kopiowano, licencje nagrań niepotwierdzone. Grafiki i animacja w pakiecie autorskie, bez muzyki. Wymagana niezależna recenzja dydaktyczna i techniczna.

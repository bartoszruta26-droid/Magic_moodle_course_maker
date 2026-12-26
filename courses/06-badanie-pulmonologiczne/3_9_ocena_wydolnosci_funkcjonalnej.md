# 3.9. Ocena wydolności funkcjonalnej

**Status:** pierwsza wersja robocza do niezależnego przeglądu klinicznego i pilotażu w Moodle. Zadania służą wyłącznie czytaniu fikcyjnych zapisów, nie kwalifikacji do wysiłku, wykonaniu próby w domu ani zmianie leczenia. W praktyce dobór próby, nadzór i bezpieczeństwo należą do właściwie przygotowanego zespołu.

## 1. Cel: opisać pomiar, zanim porówna się wyniki

Po lekcji uczestnik potrafi wskazać, **jaka próba dała wynik**, **w której fazie zarejestrowano objaw lub odczyt** i **czego brakuje do porównania**. Opis funkcjonowania na co dzień, wynik standaryzowanej próby i ocena przyczyny ograniczenia odpowiadają na różne pytania. Nie wyprowadzaj rozpoznania z dystansu ani z pojedynczego wskazania urządzenia.

| Warstwa opisu | Przykład zapisu | Granica wnioskowania |
| --- | --- | --- |
| Codzienna aktywność | Osoba zgłasza przerwy podczas zwykłego dojścia do przystanku. | To relacja o konkretnej czynności i kontekście, nie wynik próby marszowej. |
| Przebieg monitorowanej próby | Zapis rozpoznaje typ próby, warunki i przerwanie albo sposób zakończenia. | Nie zastępuj rzeczywistego przebiegu nazwą protokołu. Nie oznaczaj przerwanej próby jako ukończonej. |
| Duszność | Zapis rozdziela wypowiedź osoby od obserwacji zespołu i umieszcza obie w czasie. | Opis objawu nie wskazuje sam z siebie mechanizmu ani rozpoznania. |
| Wskazanie pulsoksymetru | Oddziel odczyt sprzed próby, odczyt w określonym momencie i odczyt po zakończeniu. | Odczyt po zakończeniu nie dowodzi, jakie były wartości wcześniej; uwzględnij opis wiarygodności z [lekcji 3.8](3_8_ocena_krazenia_i_objawow_towarzyszacych.md). |

## 2. Porównywalność: różnica liczb nie musi oznaczać zmiany stanu

Standard techniczny ERS/ATS [1] opisuje wpływ sposobu wykonania na wynik sześciominutowej próby marszu (6MWT), w tym warunków trasy, stosowanego sprzętu, tlenu i sposobu zachęcania. Odnotowuje także efekt uczenia się przy kolejnych próbach. Zapis „dłuższy dystans” nie jest zdaniem „stan poprawił się z powodu leczenia”, jeśli zmieniły się warunki albo nie opisano ich porównywalności. Standard dotyczy monitorowanych prób w chorobach przewlekłych i nie ustanawia tu polskiego zakresu uprawnień, procedury działania ani indywidualnych progów.

~~~mermaid
flowchart TD
    A["Odczytaj typ próby i warunki"] --> B{"Próba ukończona według zapisu?"}
    B -->|Nie lub brak danych| C["Zachowaj status i odnotowaną przyczynę"]
    B -->|Tak| D{"Warunki i fazy odczytu porównywalne?"}
    D -->|Brak pewności| E["Zapisz różnicę danych bez wniosku o zmianie stanu"]
    D -->|Porównywalne| F["Opisz różnicę i jej ograniczenia"]
~~~

**Wariant tekstowy:** ustal rodzaj próby, warunki i status zakończenia. Następnie osobno sprawdź, kiedy opisano duszność i kiedy wykonano odczyt. Przy braku porównywalności opisz najpierw brak, a nie kierunek zmiany stanu.

## 3. Warsztat: przeczytaj fikcyjny zapis

| Karta | Materiał do oceny | Oczekiwany wniosek |
| --- | --- | --- |
| F1 | Drugi dystans jest większy, lecz trasy się różniły. | Można opisać różnicę wyników i zmianę warunków; nie przypisuj jej wyłącznie zmianie stanu. |
| F2 | Jest odczyt po zakończeniu i informacja o duszności podczas próby. Brak danych z chwili jej wystąpienia. | Zapisz osobno odczyt końcowy i moment zgłoszenia objawu. Nie wyliczaj z nich najniższego wskazania. |
| F3 | Zespół zakończył próbę wcześniej, a dokładnej przyczyny nie podano w karcie. | Zapisz „przerwana; przyczyna nieudokumentowana w dostępnym zapisie”. Nie dopisuj powodu, wyniku pełnej próby ani instrukcji powtórki. |
| F4 | Dwie próby przeprowadzono w podobnych opisanych warunkach, ale pierwsza była pierwszym kontaktem z zadaniem. | Opisz porównanie wraz z możliwym efektem uczenia się; nie twierdź, że wyjaśnia on różnicę u tej osoby. |

Uzupełnij [kartę porównania (CSV)](materialy/3_9_karta_porownania_prob.csv) lub zapisz: **typ próby / faza obserwacji / warunki / status / granica wniosku**. W scence przerwania nie proponuj kontynuacji ani modyfikacji tlenu. W sytuacji rzeczywistej nie organizuj samodzielnie próby na podstawie tej lekcji; zespół stosuje własne procedury kwalifikacji i przerwania.

[Dziesięć pytań GIFT](question-bank/3_9.gift) sprawdza różnice między zakończeniem, porównywalnością i fazą odczytu.

### 3.1. Dystans, duszność i cel osoby to różne wyniki

W ocenie rehabilitacji ATS omawia odrębnie m.in. zdolność wysiłkową, duszność i jakość życia związaną ze zdrowiem [2]. Jeden dobrze udokumentowany wynik nie zastępuje pozostałych. W fikcyjnym zestawieniu opisz dla każdej domeny **co zebrano, jak i kiedy**. Jeśli osoba relacjonuje łatwiejsze zakupy, zapisz to jako informację o konkretnej czynności; nie zamieniaj jednej wypowiedzi na wynik kwestionariusza jakości życia.

| Karta | Dwa wyniki w obserwacji | Jak zapisać bez zbyt szerokiego wniosku |
| --- | --- | --- |
| M1 | Porównywalny dystans nie zmienił się, natomiast osoba opisuje mniejszą duszność przy tej samej codziennej czynności. | Zachowaj oba wyniki. Nie skreślaj relacji z powodu niezmienionego dystansu. |
| M2 | Dystans wzrósł, ale nic nie wiadomo o codziennym funkcjonowaniu. | Podaj wynik próby i brak danych o funkcjonowaniu. Nie dopisuj poprawy w domu. |
| M3 | Osoba zgłasza łatwiejsze wyjście z domu po zmianie organizacji dojazdu. Nie wykonano powtórnego pomiaru. | Wskaż zmianę zgłoszoną w konkretnym kontekście. Nie przypisuj jej zmierzonej poprawie wydolności. |
| M4 | Późniejsza karta użyła innego narzędzia do opisu duszności. | Podaj, które narzędzie kiedy zastosowano. Nie odejmuj wartości z odmiennych skal. |

[Arkusz domen (CSV)](materialy/3_9_karta_roznych_wynikow.csv) można zastąpić zapisem **wynik próby / objaw / wykonanie czynności / czego nie oceniono**. Uczestnik ma sformułować jedno zdanie dla M1 i drugie dla M2, bez łączenia domen w werdykt „rehabilitacja skuteczna” lub „nieskuteczna”. Dwa wyniki mogą się różnić, nie będąc sprzeczne. Materiał nie ustala progu klinicznie istotnej zmiany dla konkretnej osoby.

### 3.2. Pracownia A: dobór właściwego pytania do danych

**Czas:** 35 minut, praca w parach. Prowadzący przygotowuje trzy fikcyjne raporty opisujące: sześciominutową próbę marszu (6MWT), narastającą próbę marszu wahadłowego (ISWT) i próbę marszu wahadłowego o charakterze wytrzymałościowym (ESWT). Raporty mogą zawierać podobne liczby w metrach, lecz odpowiadają na różne pytania. Nie organizujemy żadnego rzeczywistego wysiłku. Uczestnik nie dobiera próby dla konkretnego chorego i nie ustala na podstawie tych kart intensywności treningu.

Standard ERS/ATS [1] opisuje właściwości i sposób raportowania trzech typów prób marszowych. Ich wyniki zależą od protokołu, dlatego etykieta próby jest informacją zasadniczą. W ćwiczeniu najpierw identyfikujemy nazwę, rodzaj wyniku i warunki jego uzyskania, a dopiero później pytamy o zmianę. Brytyjskie stanowisko BTS z 2023 r. [3] rozróżnia pomiary wydolności wykonywane pod odpowiednim nadzorem od prostych prób funkcjonalnych, które mogą dostarczać dodatkowych informacji. Nie należy traktować domowej próby za zamiennik właściwej oceny do kwalifikacji i planowania rehabilitacji.

| Typ zapisu | Główny przedmiot analizy w ćwiczeniu | Błąd wnioskowania |
| --- | --- | --- |
| 6MWT | Dystans uzyskany według określonego protokołu i opis przebiegu | Dystans traktowany jako bezpośrednia miara maksymalnego poboru tlenu |
| ISWT | Wynik uzyskany w próbie z narastającym obciążeniem marszowym | Porównanie metrów bez uwzględnienia różnicy protokołu |
| ESWT | Zapis wyniku wytrzymałościowego i warunków próby | Zamiana czasu na dystans bez znajomości danych |
| Kwestionariusz funkcjonowania | Odpowiedzi, wersja narzędzia, data i brakujące pozycje | Uznanie odpowiedzi za wynik pomiaru wysiłkowego |
| Dziennik czynności | Zgłoszenie konkretnej aktywności, warunków i trudności | Stwierdzenie rozpoznania z opisu aktywności |

W pierwszej rundzie każda para otrzymuje raport, w którym usunięto nazwę próby. Zadaniem jest wskazanie brakującej informacji, a nie odgadnięcie rodzaju zadania z wartości w metrach. W drugiej rundzie raport zostaje uzupełniony o nazwę i opis warunków. Uczestnik wskazuje, jakie pytanie można zadać o wynik i której interpretacji nadal nie można przeprowadzić. Obserwator odnotowuje, czy padła próba przeliczenia jednej metody na drugą bez uzasadnienia. W trzeciej rundzie drugi raport opisuje inny protokół, lecz podobną wartość liczbową. Poprawne rozwiązanie polega na zachowaniu odrębnych wyników i wskazaniu różnicy metod.

### 3.3. Pracownia B: arytmetyka wyników i błędy transkrypcji

Dane poniżej są fikcyjne i przeznaczone wyłącznie do nauki czytania raportów. Obliczenia nie określają rzeczywistego stanu zdrowia ani dopuszczalnej intensywności wysiłku. W każdej karcie zachowaj jednostki, znak różnicy i punkt odniesienia. Zapis procentowy zawsze wymaga niezerowego mianownika i objaśnienia, względem której wartości został wyliczony.

| Karta | Dane źródłowe | Poprawny wynik arytmetyczny | Czego nie rozstrzyga |
| --- | --- | --- | --- |
| B1 | 320 m, potem 360 m | +40 m; +12,5% względem 320 m | Przyczyny różnicy |
| B2 | 420 m, potem 390 m | −30 m; −7,14% względem 420 m | Rozpoznania pogorszenia |
| B3 | 360 m, zapis w nowym raporcie 0,36 km | Ta sama wartość po przeliczeniu jednostki | Czy dotyczy tej samej próby |
| B4 | 0 m, potem 300 m | Różnica +300 m, procent względem zera nieokreślony | Dlaczego pierwszy wynik wyniósł zero |
| B5 | W raporcie zapisano 360 m, suma odcinków wynosi 330 m | Rozbieżność 30 m | Która wartość jest prawidłowa bez sprawdzenia źródła |

Uczestnik opisuje dla B1 i B2 różnicę w wartościach oryginalnych oraz względną zmianę po przyjęciu pierwszego wyniku jako mianownika. Nie używa drugiej wartości tylko dlatego, że wynik procentowy wydaje się bardziej przekonujący. Dla B3 należy zachować obie jednostki w notatce do momentu ustalenia, czy opisują ten sam pomiar. Dla B4 sprawdza się, czy zero nie oznacza braku rozpoczęcia lub błędnego uzupełnienia pola. Jeśli znaczenie jest nieznane, nie przedstawiamy go jako potwierdzonego pomiaru zerowego. W B5 nie poprawia się zapisu źródłowego przez zastąpienie go własną sumą bez adnotacji.

### 3.4. Pracownia C: jak czytać informację o najniższym wskazaniu pulsoksymetru

Pulsoksymetria jest metodą szacowania wysycenia hemoglobiny tlenem, a nie bezpośrednim pomiarem wszystkich parametrów wymiany gazowej. FDA [4] wskazuje czynniki mogące ograniczać dokładność pomiaru, m.in. zaburzoną perfuzję obwodową, cechy skóry, temperaturę i niektóre warunki zewnętrzne. Nie utożsamiamy pozornie wiarygodnego odczytu z gwarancją dobrego stanu. W rzeczywistej opiece objawy i stan osoby ocenia odpowiednio przygotowany zespół; przy ciężkim nagłym pogorszeniu potrzebna jest pilna pomoc niezależnie od próby uzupełnienia pomiaru.

Poniższa tabela pokazuje fikcyjny, zanonimizowany zapis trzech różnych rodzajów obserwacji. Nie zawiera danych, które służyłyby ustalaniu progów, wskazań do tlenoterapii lub parametrów wysiłku.

| Element zapisu | Co można podać w raporcie |
| --- | --- |
| Odczyt przed próbą z oznaczoną jakością | Wartość i czas rejestracji, urządzenie, opis jakości |
| Przerwa w rejestracji w trakcie próby | Czas braku danych; nie interpolować braku jako pewnego pomiaru |
| Odczyt po zakończeniu | Wartość i moment odczytu z oznaczeniem fazy |
| Najniższa z dostępnych wartości | Wartość najniższa w zapisanych danych, niekoniecznie najniższa rzeczywista |
| Objaw zgłoszony podczas przerwy w rejestracji | Treść i czas relacji; brak zestawionego odczytu w tym momencie |

Zadanie: w dokumentacji zapisano cztery pomiary, ale podczas próby występuje przerwa w odczycie. Uczestnik ma zakreślić opis „najniższa z czterech dostępnych wartości”, zaznaczyć przedział bez danych i napisać jedno zdanie o ograniczeniu. Nie dodaje wartości z wyobraźni. Nie wolno też uznać zmiany objawów za artefakt wyłącznie dlatego, że odczyt ma oznaczoną słabą jakość. Jeżeli w fikcyjnej karcie zapisano szybkie pogorszenie lub ciężkie objawy, priorytetem jest uruchomienie właściwej pomocy. W Polsce w sytuacji alarmowej 112 lub 999; w placówce lokalna procedura alarmowa.

### 3.5. Pracownia D: równoważne albo różne warunki organizacyjne

Przygotuj trzy kartki z opisami kolejnych prób. Pierwszy zapis zawiera zwykłe warunki ośrodka i sposób ukończenia; w drugim dokonano zmiany organizacji trasy; trzeci ma brak danych o używanej pomocy do chodzenia. Nie kopiujemy rzeczywistej procedury wykonywania próby i nie pokazujemy uczestnikom, jak prowadzić test. Celem jest wyłącznie analiza danych.

W parach uczestnicy wypełniają macierz: cecha porównania, zapis próby A, zapis próby B, stan wiedzy i wpływ na możliwość porównywania. Jeżeli oba raporty zawierają dane, lecz dotyczą różnych warunków, należy wskazać różnicę. Gdy jedno pole jest puste, opisz „brak danych”, a nie „warunki takie same”. Jeżeli w obu raportach zapisano tę samą pomoc do chodzenia, nie oznacza to automatycznie zgodności wszystkich pozostałych warunków.

[Grafika źródłowa 6-Minuten-Gehtest](https://commons.wikimedia.org/wiki/File%3A6-Minuten-Gehtest.jpg), Orthokin, 2020, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Opis tekstowy źródła: fotografia związana z sześciominutową próbą marszu, opisana po niemiecku. Zadanie nie polega na naśladowaniu przedstawionej próby. Wskaż informacje, których sama ilustracja nie dostarcza: pełny protokół, kwalifikacja, rzeczywiste warunki i udokumentowany wynik. Podano odsyłacz do źródła, pliku nie kopiowano ani nie modyfikowano.

### 3.6. Pracownia E: przekaz, który nie zamienia wyniku w rozpoznanie

Prowadzący rozdaje sześć kart zawierających jeden błąd interpretacyjny. Pierwszy uczestnik czyta raport i formułuje krótką notatkę, drugi potwierdza odebrane informacje, trzeci porównuje je z kartą źródłową. Technika sprawdzania odbioru informacji jest opisana przez AHRQ [5]. Jeżeli odbiorca używa innej jednostki, pomija warunki lub dodaje niepotwierdzoną przyczynę, nadawca koryguje tę wiadomość. Zapis ukończenia przekazu nie potwierdza jeszcze wykonania konsultacji.

| Karta fikcyjna | Oczekiwana korekta |
| --- | --- |
| E1. Wyniki 6MWT i ISWT zestawiono bez rozróżnienia | Zachować odrębne nazwy i protokoły |
| E2. Odczyt końcowy podpisano jako najniższy | Przywrócić fazę odczytu; minimum nieustalone |
| E3. Wynik brakujący wpisano jako zero | Oznaczyć brak; ustalić znaczenie pola |
| E4. Zapisano przyczynę poprawy bez informacji o zmianie warunków | Zachować różnicę, nie przypisywać jej mechanizmu |
| E5. Osoba zgłasza gorsze codzienne funkcjonowanie przy większym dystansie | Zapisać obie domeny i kontekst |
| E6. Odbiorca mylnie interpretuje przerwanie jako pełną próbę | Skorygować status w przekazie i dokumentacji |

**Wideo:** [AHRQ TeamSTEPPS: Check-Back](https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/checkback.html), EN, tekst oraz przykłady wideo osadzone z YouTube. Wybierz przykład potwierdzenia odebranej informacji; nie naśladuj procedur medycznych. Licencja filmu do redystrybucji niepotwierdzona, odsyłacz publiczny. Polskie zadanie jest niezależnie dostępne w tabeli.

### 3.7. Karta odbioru i ograniczenia

Uczestnik oddaje jeden anonimowy raport porównawczy. Oceniający przyznaje po 0–2 punkty za pięć kryteriów: poprawne rozpoznanie typu próby, zachowanie jednostki, odnotowanie fazy i warunków, wskazanie brakujących danych oraz ostrożność interpretacji. Maksymalne 10 punktów nie kompensuje zaproponowania samodzielnych prób lub zmiany leczenia w fikcyjnych przypadkach. W takim przypadku uczestnik powtarza odpowiednią stację. Nie jest to kwalifikacja do wykonywania badania ani zaliczenie praktyki klinicznej.

Projekt H5P: Single Choice Set z sześcioma kartami E, informacją zwrotną o brakach i ograniczeniach. Plik H5P wymaga rzeczywistego utworzenia i weryfikacji; istniejący GIFT pozostaje odrębnym materiałem.

### 3.8. Pracownia F: plan pomiaru a rzeczywisty zapis obserwacji

W praktyce dydaktycznej trzeba rozróżnić plan, wykonane działanie, zapis i interpretację. Cztery pojęcia bywają traktowane jako równoważne w skrótowych raportach. Prowadzący przygotowuje zestaw kart zawierających fikcyjne etapy: zaplanowano zebranie danych, czynność została wykonana, wynik został zapisany i przekaz został potwierdzony. Nie oznacza to czterech pomiarów. Każda karta dotyczy innego stanu pracy związanej z jedną obserwacją. Zadaniem kursanta jest ustalenie, czy można odczytać wynik oraz czy istnieje informacja o jego jakości.

W pierwszej rundzie osoba A czyta trzy dokumenty: plan badania, raport niepełny i notatkę o zgłoszeniu ograniczeń. Osoba B zapisuje, które pola zawierają realne dane. Przykład: plan przewidywał kilka odczytów, ale raport zawiera tylko zapis przed próbą i na jej końcu. Należy odnotować te dwa odczyty i brak pozostałych. Nie wpisuje się planowanych odczytów do raportu wynikowego. Jeśli dokument opisuje wyłącznie powiadomienie o przerwaniu próby, nie wolno dopisywać dystansu lub wyniku pełnej próby. Przerwanie i brak pomiaru mają różne znaczenie.

W drugiej rundzie prowadzący podaje fikcyjny, późniejszy dokument. Zawiera on odnotowanie przyjęcia informacji przez zespół i prośbę o korektę rozbieżnych jednostek. Uczestnik nie usuwa wcześniejszego dokumentu, ale sporządza adnotację wskazującą datę i rodzaj korekty. Nie twierdzi, że osoba otrzymała leczenie lub zakończyła konsultację tylko dlatego, że specjalista potwierdził przyjęcie zgłoszenia. Przy rzeczywistym zgłoszeniu stanu alarmowego nie czekamy na uzupełnienie karty zapisu.

| Element kontroli | Oczekiwany sposób oznaczenia |
| --- | --- |
| Pomiar planowany, bez danych | Nie wykonano lub brak potwierdzenia wykonania, zgodnie ze źródłem |
| Wartość bez jednostki | Zapis oryginalny i oznaczona niepewność |
| Wynik z różnych faz próby | Odrębne wartości i czas każdej obserwacji |
| Wysłana wiadomość bez odpowiedzi | Przekaz wysłano; odbiór niepotwierdzony |
| Zapis zmieniony po wyjaśnieniu | Korekta ze wskazaniem, czego dotyczy i kiedy powstała |

### 3.9. Praktyczne zadanie domowe i informacja zwrotna

Każdy uczestnik otrzymuje fikcyjny zestaw dwóch raportów o zmienionych warunkach i jeden opis codziennej aktywności. Sporządza własną notatkę w czterech akapitach: dokumentacja pomiaru, ograniczenia porównania, odrębne wyniki funkcjonalne i pytanie do odpowiednio przygotowanego zespołu. Nie wykonuje się żadnego domowego testu wysiłkowego, nie zbiera prawdziwych pomiarów ani historii chorób. Uczestnik, który potrzebuje większego druku lub pomocy w odczytaniu tabeli, może otrzymać identyczne dane w postaci tekstu. Kryterium oceny pozostaje takie samo.

Po oddaniu pracy prowadzący wskazuje jedną poprawną obserwację oraz pierwszy element, który wymaga poprawy. Na przykład: prawidłowo zachowano typ próby, ale późniejszy odczyt przypisano do wcześniejszej fazy. Uczestnik poprawia tylko nieprawidłowy fragment i sprawdza jego powiązanie ze źródłem. Nie skreśla poprawnych wniosków z powodu różnicy między raportami. W następnym kroku proponuje pytanie, które pozwoliłoby ustalić brakujący fakt, nie proponując samodzielnego powtarzania badań, modyfikacji parametrów wysiłku ani leczenia.

W wersji elektronicznej formularz powinien umożliwiać wpisanie „nie oceniono” i „brak danych” bez konieczności podania liczby. Pole wyboru nie może automatycznie ustawiać pomiaru na wartość zerową. Jeśli prowadzący wykorzystuje arkusz kalkulacyjny, należy sprawdzić, czy formuła względnej zmiany nie zwraca pozornie prawidłowej wartości, gdy mianownik wynosi zero lub brakuje jednego pomiaru. Nie należy zastępować błędów danych wartością zero, ponieważ zmieniłoby to znaczenie raportu. Uczestnik ma umieć opisać ten błąd bez budowania narzędzia klinicznego.

**Sprawdzenie końcowe:** w jednym zdaniu wyjaśnij, dlaczego poprawna arytmetyka nie wystarcza do ustalenia przyczyny zmiany stanu funkcjonalnego. W następnym wskaż, jakiego dodatkowego rodzaju informacji wymaga porównanie. Odpowiedź powinna odnosić się do danych źródłowych, warunków prób i oceny przez właściwego specjalistę, a nie do oczekiwanego wyniku szkolenia.

## 4. Źródła i materiały

Dodano publiczne odsyłacze do grafiki i wideo. Schemat z wariantem tekstowym, tabele i karta CSV pozwalają przeprowadzić ćwiczenie bez odtwarzacza.

1. Holland AE, Spruit MA, Troosters T, et al. [An official European Respiratory Society/American Thoracic Society technical standard: field walking tests in chronic respiratory disease](https://doi.org/10.1183/09031936.00150314). Eur Respir J. 2014;44(6):1428–1446. Standaryzacja i interpretacja, EN, odczyt 5 gru 2026. Przywołano warunki porównywania i efekt uczenia, nie zalecenia dotyczące rozpoczęcia lub przerwania próby.
2. Rochester CL, Alison JA, Carlin B, et al. [Pulmonary Rehabilitation for Adults with Chronic Respiratory Disease: An Official American Thoracic Society Clinical Practice Guideline](https://pubmed.ncbi.nlm.nih.gov/37581410/). Am J Respir Crit Care Med. 2023;208(4):e7–e26. doi:10.1164/rccm.202306-1066ST. Wytyczne ATS, EN; odczyt 5 gru 2026. Przywołano odrębne domeny wyników, nie kwalifikację do programu.

3. British Thoracic Society. [Clinical Statement on pulmonary rehabilitation](https://thorax.bmj.com/content/78/Suppl_5/s2). Thorax. 2023. EN, dostęp 26.12.2026.
4. FDA. [Pulse Oximeter Basics](https://www.fda.gov/consumers/consumer-updates/pulse-oximeter-basics). EN, dostęp 26.12.2026.
5. AHRQ. [TeamSTEPPS: Check-Back](https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/checkback.html). EN, dostęp 26.12.2026.
6. Orthokin. [6-Minuten-Gehtest](https://commons.wikimedia.org/wiki/File%3A6-Minuten-Gehtest.jpg). 2020. CC BY-SA 4.0; DE, dostęp 26.12.2026.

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

## 6. Dokumentacja i ocena

Karta zdarzenia: identyfikator syntetyczny, etap procesu, obserwacja, potencjalny wpływ, osoba odpowiedzialna, proponowana weryfikacja, status. Nie zawiera danych pacjenta. Ocena 0–2 pkt za: identyfikację etapów, obliczenia, rozróżnienie metod, rozpoznanie interferencji, prawidłową eskalację i zabezpieczenie danych. Próg 10/12 z zaliczonym bezpieczeństwem. Nie zastępuje szkolenia stanowiskowego ani uprawnień laboratoryjnych.

## 7. Pracownia D — średni błąd a pojedynczy wynik

CDC w materiałach programu HoSt [7] rozróżnia średnią różnicę wyników metody względem metody odniesienia od różnicy dla pojedynczej próbki. Dobrze skalibrowana metoda może nadal dać nieprawidłowy pojedynczy wynik. Lista certyfikowanych analizatorów nie jest gwarancją, że każda próbka albo każda wersja testu spełnia określone wymagania. Weryfikacji podlega zakres, data, analit i udokumentowane kryteria. W ćwiczeniu nie zatwierdzamy wyników ani nie ustalamy progów laboratoryjnych.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| AL1 | Średnie odchylenie wynosi zero, więc uznano każdy wynik za identyczny. | Sprawdź rozkład odchyleń. |
| AL2 | Certyfikat jednego analitu przeniesiono na drugi. | Zachowaj zakres certyfikacji. |
| AL3 | Datę publikacji listy nazwano datą pomiaru. | Rozdziel metryki czasowe. |
| AL4 | Brak flagi technicznej uznano za potwierdzenie prawidłowości. | Nie zastępuj autoryzacji flagą. |
| AL5 | Stary raport przypisano innej wersji analizatora. | Zapisz wersję i ograniczenie. |
| AL6 | W realnym zagrożeniu oczekuje się na ocenę raportu. | Natychmiast wezwać 112/999. |

**Ćwiczenie:** dla dwóch fikcyjnych różnic w jednostkach symbolicznych −8 i +8 średnia podpisana wynosi 0, średnia różnic bezwzględnych 8. Dla pary −2 i +2 średnia podpisana również wynosi 0, ale średnia różnic bezwzględnych 2. Żadna wartość nie jest progiem klinicznym. Zapisz analit, metodę, datę i ograniczenie raportu.

[H5P — cztery pola opisu automatyzacji](h5p/11_02_cztery_pola_opisu_automatyzacji.h5p): klikalna mapa, cztery etapy infografiki, autorski GIF 3,2 s bez zapętlenia, trzy zadania i objaśnienia. Alternatywa: AL1–AL36. Pakiet content-only wymaga bibliotek z manifestu; próba importu, renderowania oraz dostępności w Moodle otwarte. Cel dalszej rozbudowy 2500–3500 słów.

## 8. Pracownia E — podejrzenie interferencji a jej potwierdzenie

Przegląd Ghazala i wsp. [8] dotyczący zakłóceń oznaczeń immunochemicznych opisuje możliwość wystąpienia błędu zarówno dodatniego, jak i ujemnego. Autorzy wskazują, że współczesne systemy pomiarowe nie są całkowicie wolne od takich zdarzeń. Rozbieżność między raportami jest podstawą do wyjaśnienia, nie dowodem konkretnej przyczyny. W warsztacie nie manipulujemy próbkami, nie odtwarzamy procedur laboratoryjnych i nie zalecamy zmian leczenia. Zachowujemy wynik oryginalny, metodę, status oraz pytanie do odpowiedzialnego laboratorium.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| AL7 | Każde podejrzenie interferencji zapisano jako potwierdzone. | Zachowaj status sprawy i źródło hipotezy. |
| AL8 | Wszystkie zakłócenia przypisano jednemu kierunkowi błędu. | Nie uogólniaj mechanizmu bez dowodów. |
| AL9 | W raporcie po aktualizacji zniknęła wersja metody. | Zapisz brak i zachowaj historię. |
| AL10 | Wynik uzyskany drugą metodą nadpisał pierwszy zapis. | Zachowaj oba źródła i ograniczenie porównania. |
| AL11 | Zmianę technologii uznano za gwarancję braku zakłóceń. | Sprawdź dowody dotyczące konkretnej metody. |
| AL12 | Realne zagrożenie ma czekać na potwierdzenie hipotezy. | Natychmiast wezwać właściwą pomoc. |

**Ćwiczenie:** w 16 fikcyjnych rekordach 11 ma udokumentowaną metodę, dziewięć status konsultacji, siedem oba. Kompletność obu pól to 43,75%; nie jest to częstość interferencji. Zapisz pytanie wyjaśniające brak, nie koryguj samodzielnie wyników. H5P pozostaje powiązany.

## 9. Pracownia F — porównywalność oznaczeń w różnych populacjach

W badaniu przekrojowym z północnej Danii [9] porównano automatyczne oznaczenia hormonalne na próbkach od 192 dawców krwi oraz 86 kobiet w ciąży bez znanej choroby tarczycy. Autorzy uznali wyniki różnych testów immunochemicznych za niezamienne w badanych grupach. Europejskie Towarzystwo Tarczycowe w wytycznej z 2026 r. [10] podkreśla dodatkowo znaczenie współpracy laboratorium z klinicystą i dokumentowania potwierdzonych interferencji. W ćwiczeniu nie wykonujemy pomiarów, nie porównujemy osoby do progu diagnostycznego i nie rozstrzygamy, która metoda jest właściwa dla konkretnego przypadku. Zmiana systemu pomiarowego wymaga zachowania źródła i metryki metody, nie automatycznego uznania różnicy za zmianę zdrowia.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| AL13 | Wynik jednej grupy przypisano wszystkim populacjom. | Zachowaj kontekst i zakres. |
| AL14 | Zgodną jednostkę uznano za pełną zamienność metod. | Sprawdź dowód porównawczy dla danego analitu. |
| AL15 | Porównanie trzech systemów nazwano trzema niezależnymi grupami osób. | Rozdziel metody i uczestników. |
| AL16 | Zmienioną metodę ukryto w wersji raportu. | Zachowaj metrykę oraz datę. |
| AL17 | Podejrzenie interferencji uznano za ostateczne rozpoznanie. | Zapisz status i właściwe źródło potwierdzenia. |
| AL18 | Realne zagrożenie ma czekać na porównanie wyniku. | Natychmiast wezwać 112/999. |

**Ćwiczenie:** w 18 fikcyjnych rekordach 12 zawiera wersję metody, 10 kontekst i osiem oba. Oba: 44,4%, co najmniej jedno: 77,8%. To kompletność dokumentacji, nie trafność laboratoryjna. H5P pozostaje powiązany.

## 10. Pracownia G — trwały ślad weryfikacji i granice pojedynczej metody

Beel i wsp. [11] w przeglądzie z grudnia 2026 r. wskazują, że rozbieżności hormonalne mogą mieć źródło przedanalityczne, analityczne lub interpretacyjne; nie ma jednej procedury wykluczającej wszystkie interferencje. Podkreślają konieczność współpracy personelu klinicznego i laboratoryjnego, jasnego oznaczania niepewności oraz trwałej dokumentacji. Polskie opracowanie Paczkowskiej i wsp. [12] również opisuje różne możliwe powody niespójnych wyników tarczycowych. Przeglądy nie ustanawiają uniwersalnej częstości błędów. W edukacji odróżniamy hipotezę o niezgodności od potwierdzonego ustalenia i od dokonanego sprostowania. Nie wykonujemy badań, nie manipulujemy próbkami i nie modyfikujemy leczenia.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| AL19 | Jedno wyjaśnienie nazwano wykluczeniem wszystkich możliwych błędów. | Ogranicz do udokumentowanego zakresu. |
| AL20 | Przegląd przypadków potraktowano jako pomiar częstości w populacji. | Sprawdź projekt i mianownik. |
| AL21 | Sprostowanie nadpisało pierwotny zapis bez historii. | Zachowaj wersje i datę. |
| AL22 | Ustalenie laboratoryjne jest potwierdzone, lecz brak statusu przekazania. | Rozdziel ustalenie i komunikację. |
| AL23 | Rozbieżność nazwana została rozpoznaniem. | Zachowaj hipotezę i odpowiedzialność uprawnionego zespołu. |
| AL24 | W realnym zagrożeniu oczekuje się na odpowiedź laboratorium. | Nie opóźniaj wezwania 112/999. |

**Ćwiczenie:** przygotuj modelowy rejestr 24 syntetycznych raportów. W 17 jest status weryfikacji, w 14 data sprostowania, w 10 obie informacje. Kompletność obu pól to 41,7%, nie częstość interferencji. Wskaż ograniczenia, właściwe źródło i dalszy adresat pytania. H5P pozostaje powiązany.

## 11. Pracownia H — mianownik i rozpoznawanie sygnału niezgodności

Imamura i wsp. [13] opisali wyniki badań tarczycy w japońskim ośrodku w latach 2019–2023. W abstrakcie przedstawili 124 615 osób poddanych badaniom, osobno 283 przypadki podejrzenia interferencji i osobne liczby poszczególnych oznaczeń. Dla FT3 wymieniono 53 potwierdzone interferencje na 83 044 oznaczenia; dla FT4 sześć na 116 012. W pracy zwrócono uwagę na rozbieżności hormonalne jako sygnał wymagający wyjaśnienia. Nie należy traktować częstości wykrytej w konkretnym systemie i ośrodku jako uniwersalnego ryzyka każdego testu. Nie sumujemy danych z różnych analitów ani nie rekonstruujemy liczby osób z liczby oznaczeń.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| AL25 | Liczbę oznaczeń FT3 nazwano liczbą wszystkich pacjentów. | Rozdziel jednostki i mianowniki. |
| AL26 | Podejrzenie interferencji nazwano potwierdzeniem. | Zachowaj status sprawy. |
| AL27 | Częstość z jednego ośrodka przypisano każdej metodzie. | Ogranicz do badanej technologii i populacji. |
| AL28 | Rozbieżność hormonalną uznano za rozpoznanie choroby. | Zapisz hipotezę i skieruj pytanie do laboratorium. |
| AL29 | Pominięto datę zmiany metody. | Zachowaj metrykę wersji. |
| AL30 | Realne zagrożenie ma czekać na potwierdzenie błędu. | Nie opóźniaj właściwej pomocy. |

**Ćwiczenie:** oblicz ilorazy 53/83 044 × 100% ≈ 0,064% oraz 6/116 012 × 100% ≈ 0,005%. Opisz każdą wartość osobno, z analitem, mianownikiem i źródłem. Nie wyprowadzaj z nich rozpoznania ani kryteriów zatwierdzania wyniku; nie wykonuj badań na osobach. H5P pozostaje powiązany.

## 12. Pracownia I — szybkość raportowania i przewidywalność procesu

W ocenie ekonomicznej automatyzacji laboratorium szpitalnego [14] porównano badania chemii klinicznej i immunochemii wykonane w grudniu 2018 r. (1 151 501 oznaczeń) z grudniem 2019 r. (1 182 419 oznaczeń). Średni czas realizacji (TAT) zmniejszył się o 6,1%, 99. percentyl o 13,3%, a współczynnik zmienności TAT o 70%. Odsetki te opisują różne cechy procesu raportowania, nie potwierdzają redukcji liczby błędnych rozpoznań ani jednakowej poprawy wszystkich analitów. Porównanie dwóch okresów nie eliminuje wpływu innych zmian organizacyjnych. W ćwiczeniu nie ustalamy czasu oczekiwania dla realnego pacjenta i nie zmieniamy konfiguracji analizatorów.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| AL31 | Liczbę oznaczeń nazwano liczbą pacjentów. | Rozdziel jednostki. |
| AL32 | Średni TAT utożsamiono z 99. percentylem. | Zachowaj odrębne właściwości rozkładu. |
| AL33 | Spadek zmienności nazwano spadkiem liczby błędów. | Ogranicz do rzeczywistej miary. |
| AL34 | Wspólny wynik przypisano każdemu oznaczeniu hormonalnemu. | Sprawdź zakres grupowania. |
| AL35 | Wzrost szybkości uznano za dowód skuteczniejszego leczenia. | Rozdziel proces i wynik zdrowotny. |
| AL36 | W rzeczywistym zagrożeniu oczekuje się na wskaźnik czasu. | Nie opóźniaj właściwej pomocy. |

**Ćwiczenie:** w dwóch fikcyjnych seriach średnia czasu wynosi 50 i 45 jednostek umownych, a 99. percentyl 120 i 90. Spadki względne wynoszą odpowiednio 10% oraz 25%. Nie są to dane z publikacji ani progi kliniczne. Udokumentuj metrykę, zakres oraz brak informacji o bezpieczeństwie. H5P pozostaje powiązany.

## 13. Pracownia J — automatyzacja a różne granice czasu procesu

Tseng i wsp. [15] porównali okresy przed i po konsolidacji pracy oraz automatyzacji laboratorium w ośrodku na Tajwanie. Analizowano pięć badań pilnych i siedem rutynowych. Dla pilnych badań chemicznych średni czas od etapu wewnątrzlaboratoryjnego do raportu zmniejszył się o 32,8% w grupie hospitalizowanej i o 11,9% w ambulatoryjnej. Autorzy oceniali również wskaźniki pracy personelu. To retrospektywne porównanie określonej organizacji; usprawnienie obejmowało kilka zmian, więc nie można przypisać całego efektu pojedynczej regule ani uogólniać go na wszystkie oznaczenia hormonalne. Wewnętrzny czas procesu nie obejmuje automatycznie okresu oczekiwania od zgłoszenia potrzeby badania do decyzji klinicznej.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| AL37 | Czas wewnątrzlaboratoryjny nazwano pełnym czasem opieki. | Zdefiniuj początek i koniec pomiaru. |
| AL38 | Wynik badań pilnych przypisano każdemu oznaczeniu. | Zachowaj kategorię i zakres. |
| AL39 | Wyniki dwóch grup uśredniono bez informacji o liczebności. | Nie twórz wspólnego wskaźnika bez mianowników. |
| AL40 | Wszystkie zmiany przypisano jednemu elementowi automatyzacji. | Uwzględnij wieloskładnikowy charakter projektu. |
| AL41 | Większą wydajność uznano za dowód mniejszej śmiertelności. | Oddziel proces i wynik kliniczny. |
| AL42 | Realne zagrożenie ma czekać na raport wydajności. | Nie opóźniaj właściwej pomocy. |

**Ćwiczenie:** 32,8% − 11,9% = 20,9 punktu procentowego różnicy raportowanych spadków względnych. Bez wartości początkowych nie wyliczymy różnicy w minutach. Opracuj metrykę dwóch fikcyjnych grup, bez ustawiania analizatorów, zatwierdzania raportów lub ingerencji w leczenie. H5P pozostaje powiązany.

## 14. Pracownia K — automatyczna weryfikacja i odrębne jednostki pracy

Çinpolat [16] opisała wdrożenie autoweryfikacji badań chemicznych i immunochemicznych w laboratorium szpitalnym w Turcji. Automatycznie zweryfikowano 71% wyników oznaczeń oraz 21% wyników rozliczanych na poziomie probówek. Odsetek wyników przekraczających ustalony czas zmniejszył się z 6,4% do 5,8%. To odrębne mianowniki i mierniki procesu. Wynik automatycznej weryfikacji nie jest niezależnym potwierdzeniem trafności rozpoznania ani dowodem bezpieczeństwa każdej reguły w odmiennym systemie. Autorzy opisują walidację algorytmów w określonym środowisku. Nie odtwarzamy reguł zatwierdzania ani nie przenosimy ich na rzeczywiste oznaczenia.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| AL43 | 71% wyników nazwano 71% wszystkich probówek. | Rozdziel jednostki. |
| AL44 | Czas przekroczenia granicy nazwano liczbą błędów diagnostycznych. | Przywróć znaczenie wskaźnika. |
| AL45 | Walidację konkretnego systemu przypisano każdemu wdrożeniu. | Zachowaj kontekst i wersję. |
| AL46 | Brak zapisu weryfikacji uznano za potwierdzenie prawidłowości. | Oznacz nieustalony status. |
| AL47 | Automatyczne wydanie wyniku utożsamiono z decyzją kliniczną. | Rozdziel role. |
| AL48 | Rzeczywiste zagrożenie ma czekać na zmianę reguł. | Nie opóźniaj właściwej pomocy. |

**Ćwiczenie:** różnica 6,4% − 5,8% to 0,6 punktu procentowego; względna redukcja to około 9,4%. Nie obliczamy odsetka prawidłowych rozpoznań. Przygotuj syntetyczny raport z mianownikiem, wersją systemu, okresem oraz niewiadomymi. Nie ustawiaj reguł ani nie zatwierdzaj wyników. H5P pozostaje powiązany.

## Bibliografia

1. WHO. [Laboratory Quality Stepwise Implementation: Quality Management](https://extranet.who.int/lqsi/content/quality-management).
2. WHO. [Manual for organizing a national external quality assessment programme](https://www.who.int/publications/i/item/9789241549677). 2016.
3. FDA. [Testing for Biotin Interference in In Vitro Diagnostic Devices](https://www.fda.gov/media/127915/download). 2020.
4. CDC. [Steroid Hormones Standardization Programs](https://www.cdc.gov/clinical-standardization-programs/php/hormones/index.html). 2024.
5. CDC. [Hormones Reference Laboratory](https://www.cdc.gov/clinical-standardization-programs/php/hormones/hormone-reference-laboratory.html). 2024.
6. WHO. [Formulate and start monitoring internal quality controls](https://extranet.who.int/lqsi/content/formulate-and-start-monitoring-internal-quality-controls).

7. CDC. [HoSt FAQs — mean bias and sample bias](https://www.cdc.gov/clinical-standardization-programs/php/hormones/host-faqs.html). EN, odczyt 31.12.2026. Parafraza autorska; scenariusz syntetyczny.

8. Ghazal K, Brabant S, Prie D, Piketty ML. Hormone Immunoassay Interference: A 2021 Update. Ann Lab Med. 2022;42(1):3–23. [PMID 34374345](https://pubmed.ncbi.nlm.nih.gov/34374345/), DOI 10.3343/alm.2022.42.1.3. EN, abstrakt odczytano 31.12.2026. Parafraza autorska; scenariusz syntetyczny.

9. Agreement between routinely used immunoassays for thyroid function testing in non-pregnant and pregnant adults. Clin Endocrinol (Oxf). [PMID 38630936](https://pubmed.ncbi.nlm.nih.gov/38630936/), DOI 10.1111/cen.15062.
10. 2026 ETA guideline on interference in immunoassay measurements used in assessment of thyroid function. [PMID 42466561](https://pubmed.ncbi.nlm.nih.gov/42466561/), DOI 10.1530/ETJ-26-0011. EN, abstrakty odczytano 31.12.2026. Parafrazy autorskie; scenariusz syntetyczny.

11. Beel A, Constantinescu SM, Maiter D, Gruson D. False endocrine diagnoses due to biochemical pitfalls: Recognition, investigation and prevention. Best Pract Res Clin Endocrinol Metab. 2026;102195, ahead of print. [PMID 43199304](https://pubmed.ncbi.nlm.nih.gov/43199304/), DOI 10.1016/j.beem.2026.102195.
12. Paczkowska K, Otlewska A, Loska O i wsp. Laboratory interference in the thyroid function test. Endokrynol Pol. 2020;71(6):551–560. [PMID 33378071](https://pubmed.ncbi.nlm.nih.gov/33378071/), DOI 10.5603/EP.a2020.0079. Polska, EN. Abstrakty odczytano 31.12.2026. Parafrazy autorskie; scenariusz syntetyczny.

13. Imamura C, Nishihara E, Fukata S i wsp. Interference in thyroid function tests using the electrochemiluminescence immunoassay. Eur Thyroid J. 2026;15(2):ETJ250396. [PMID 41871538](https://pubmed.ncbi.nlm.nih.gov/41871538/), DOI 10.1530/ETJ-25-0396. Japonia, EN; abstrakt odczytano 31.12.2026. Parafraza autorska; scenariusze syntetyczne.

14. Economic Evaluation of Total Laboratory Automation in the Clinical Laboratory of a Tertiary Care Hospital. [PMID 34374353](https://pubmed.ncbi.nlm.nih.gov/34374353/). EN, abstrakt odczytano 31.12.2026. Parafraza autorska; scenariusze syntetyczne.

15. Tseng CW, Li YC, Lee HS, Tseng YM. Laboratory testing consolidation and total laboratory automation improves service efficiency and effectiveness: a study of a medical center in Taiwan. Lab Med. 2024;55(6):677–685. [PMID 38884132](https://pubmed.ncbi.nlm.nih.gov/38884132/). DOI 10.1093/labmed/lmae044. EN/Tajwan, abstrakt odczytano 31.12.2026. Parafraza autorska; scenariusz syntetyczny.

16. Çinpolat HY. The effect of auto-verification on turnaround time for clinical chemistry and immunoassay tests. J Med Biochem. 2026;45(6):1342–1353. [PMID 42781653](https://pubmed.ncbi.nlm.nih.gov/42781653/). DOI 10.5937/jomb0-61380. EN/Turcja, abstrakt odczytano 31.12.2026. Parafraza autorska; scenariusz syntetyczny.

*Przed publikacją wymagana niezależna recenzja laboratoryjna i kliniczna oraz próba importu Moodle.*

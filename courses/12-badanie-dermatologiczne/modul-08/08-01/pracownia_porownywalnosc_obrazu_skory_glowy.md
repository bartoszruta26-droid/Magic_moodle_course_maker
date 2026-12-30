# 8.1. Skóra owłosiona — pracownia porównywalności dokumentacji

[Oryginalny rozdział 8.1 (main, wersja d68b55d)](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/blob/d68b55db3c854135d28d583969d1a1b2b7200774/courses/12-badanie-dermatologiczne/modul-08/08-01/rozdzial.md) · [Oryginalna pracownia](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/blob/d68b55db3c854135d28d583969d1a1b2b7200774/courses/12-badanie-dermatologiczne/modul-08/08-01/praktyka.md)

> Uzupełnienie do niezależnego rozdziału i materiałów istniejących w main, których nie nadpisujemy. Materiał do recenzji dermatologicznej; ćwiczenia dotyczą wyłącznie fikcyjnych diagramów i zapisów, nie badania osób. Docelowo 2500–3500 słów w niniejszej pracowni.

## 1. Obszar, obserwacja i wynik

Rozdział 8.1 wyróżnia przedziałki, ujścia mieszków oraz łuszczenie. Uzupełnienie dotyczy jakości informacji, którą później porównuje uprawniony personel. W zapisie warto odróżnić obszar opisany od obszaru nieocenionego. Nieobecność informacji o ujściach mieszków może wynikać z ograniczonej widoczności. Z samego braku zapisu nie wynika ani prawidłowy wygląd, ani obecność choroby. Wniosek o zmianie w czasie wymaga porównywalności danych, a nie tylko obecności dwóch obrazów w rejestrze.

Badanie z Chin [1] zestawiło ilościowe wyniki trichoskopii z oceną histopatologiczną w grupie 23 ochotników bez łysienia. Dla okolicy potylicznej średnia liczba włosów na cm² w pomiarze obrazowym wynosiła 163,07, a w ocenie histopatologicznej 214,97. Są to oszacowania w określonym badaniu, nie normy dla każdej osoby. Autorzy wskazali, że wyników różnych metod nie można w pełni zastępować nawzajem. W kursie nie wykonujemy żadnej z badanych procedur ani nie określamy klinicznych granic wyniku.

## 2. Stacja A — metryka modelowych obrazów

| Pole | Modelowy zapis | Co pozostaje nieznane |
|---|---|---|
| Obszar | Schemat A, kwadrat o boku 2 jednostek | Niezapisane pozostałe fragmenty |
| Obraz | Wersja B2, widoczne znaczniki | Kształt elementów zasłoniętych |
| Metoda | Policzone punkty na abstrakcyjnej karcie | Odpowiednik medyczny nie istnieje |
| Status | Kontrola liczby wykonana dwukrotnie | Brak niezależnej oceny obrazu |

```mermaid
flowchart TD
 A[Abstrakcyjna karta] --> B[Zakres i jednostki]
 B --> C[Widoczność i wersja]
 C --> D[Metoda i ograniczenia]
 D --> E[Porównywalne?]
 E -->|Nie| F[Zachowaj oddzielne zapisy]
 E -->|Tak| G[Porównaj wyłącznie wspólną właściwość]
```

Dane dwóch kart: na pierwszej o powierzchni czterech jednostek kwadratowych znajduje się 20 zaznaczonych punktów, na drugiej o powierzchni dwóch jednostek kwadratowych 10. W obu przypadkach liczba punktów na jednostkę powierzchni wynosi pięć, mimo odmiennej liczby całkowitej. Zmiana liczby znaków nie świadczy automatycznie o zmianie gęstości. Są to wyłącznie figury geometryczne, nie próbki skóry.

## 3. Stacja B — sześć kart korekty

| Karta | Modelowy błąd | Rozwiązanie |
|---|---|---|
| SG1 | Niewidoczne ujścia nazwano nieobecnymi. | Zapisz ograniczenie widoczności. |
| SG2 | Dwa obszary mają różną powierzchnię, porównano liczniki. | Sprawdź jednostkę i zakres. |
| SG3 | Dwa odczyty różnymi metodami uznano za zamienne. | Zachowaj metodę i źródło. |
| SG4 | Średnie badania 23 ochotników przyjęto jako granicę rozpoznania. | Nie przenoś grupowego oszacowania na pojedynczą osobę. |
| SG5 | Brak zapisu o łuszczeniu nazwano prawidłowym wynikiem. | Status pozostaje nieustalony. |
| SG6 | Nagłe poważne pogorszenie stanu ma czekać na fotografię. | W sytuacji faktycznego zagrożenia natychmiast wezwać 112/999. |

## 4. Praca własna i informacja zwrotna

Uczestnik otrzymuje trzy abstrakcyjne karty zawierające znaczniki, oznaczenie obszaru i informację o wersji. Na jednej brakuje jednostki, na drugiej źródła, na trzeciej jawnie ograniczono widoczność. Opracuj uzupełnione metryki bez wymyślania brakujących wartości. Następnie zapisz, które porównania są możliwe, a które nie. Prowadzący ocenia poprawność identyfikacji zakresu, jednostek, źródła i ograniczeń w skali 0–2 za każde pole. Nie ocenia się rozpoznania ani wyboru procedury klinicznej.

**[H5P — cztery pola porównywalności](porownywalnosc_skory_glowy.h5p)**: klikalna infografika, cztery wybierane etapy, trzy decyzje z indywidualnymi objaśnieniami i GIF 4 klatki/3,2 s bez zapętlenia. Alternatywa tekstowa: metryka i sześć kart. Pakiet content-only wymaga bibliotek z manifestu; próba importu, renderowania oraz dostępności w Moodle nie została wykonana.

## 5. Stacja C — zakres populacji, obszaru i zdolności detekcji

Badanie przekrojowe Asfiyi i wsp. [2] objęło 120 mężczyzn bez zgłaszanych dolegliwości włosów i skóry głowy, rekrutowanych w indyjskim ośrodku szpitalnym. Średni wiek wynosił 24,6 lat. Porównywano cztery okolice, a autorzy odnotowali różnice między nimi w zakresie części analizowanych właściwości. Wskazali także ograniczenie oprogramowania, które nie wykrywało siwych włosów. Nie oznacza to nieobecności tych włosów ani możliwości ustalenia ich liczby z samego niepełnego wyniku. Badanie nie zapewnia uniwersalnych norm dla wszystkich osób.

| Karta | Modelowy materiał | Odpowiedź wzorcowa |
|---|---|---|
| SG7 | Cztery okolice nazwano czterema osobami. | Rozdziel jednostki. |
| SG8 | Średni wiek 24,6 lat przypisano każdemu uczestnikowi. | Dotyczy grupy. |
| SG9 | Ograniczenie detektora nazwano potwierdzeniem braku obiektu. | Zapisz ograniczenie zdolności wykrycia. |
| SG10 | Wartość z jednego obszaru przeniesiono na każdy obszar. | Zachowaj lokalizację. |
| SG11 | Wąską populację referencyjną uznano za normę dla wszystkich. | Uwzględnij dobór. |
| SG12 | Wynik syntetycznej karty ma przesądzić o rozpoznaniu. | Nie dokonuj diagnozy na podstawie ćwiczenia. |

**Ćwiczenie:** w modelowych 20 kartach 16 ma określoną okolicę, 12 podaje ograniczenie detektora, 10 oba. Oba: 50%; tylko okolica: sześć; tylko ograniczenie: dwie; żadne: dwie. Przygotuj krótkie porównanie dostępnych informacji, bez analizy zdjęć skóry lub włosów osób. H5P pozostaje powiązany.

## 6. Stacja D — zróżnicowanie populacji i zakresu obserwacji

Abdel Hay i wsp. [3] przedstawili nielosowe badanie obserwacyjne 368 osób z Egiptu bez zgłoszonych dolegliwości włosów i skóry głowy. Autorzy opisali różnice wybranych właściwości pomiędzy okolicami i w zależności od cech uczestników, m.in. wieku. Badanie przypomina, że cechy populacji i miejsce obserwacji są istotne przy porównywaniu danych. Nie stanowi uniwersalnej normy ani eksperymentalnego dowodu przyczynowości obserwowanych zależności. W zapisach dydaktycznych stosujemy wyłącznie abstrakcyjne karty.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| SG13 | 368 osób opisano jako 368 pomiarów każdej okolicy. | Ustal jednostkę i kompletność danych. |
| SG14 | Wynik jednej grupy przypisano każdej populacji. | Zachowaj informacje o próbie. |
| SG15 | Związek obserwacyjny nazwano jednoznaczną przyczyną. | Nie wykraczaj poza projekt badania. |
| SG16 | Zestawiono odmienne okolice bez oznaczania miejsca. | Uściślij zakres porównania. |
| SG17 | Różnicę w średnich uznano za normę indywidualną. | Rozdziel opis zbiorczy i ocenę osoby. |
| SG18 | W modelowej karcie brak daty i wersji. | Nie dopisuj ich domysłem. |

**Ćwiczenie:** dwie grupy fikcyjnych figur zawierają odpowiednio 30 i 50 oznaczeń; ich łączne powierzchnie wynoszą 5 i 10 jednostek kwadratowych. Gęstości wynoszą sześć i pięć oznaczeń na jednostkę. Porównanie zależy od wspólnej definicji oznaczeń. Nie analizuj zdjęć lub skóry uczestników. H5P pozostaje powiązany.

## 7. Stacja E — średnie różnice a zgodność stron

Duong i wsp. [4] badali rozkład gęstości włosów po obu stronach w grupie osób bez historii utraty włosów lub chorób skóry głowy. W całej badanej populacji nie wykazano ogólnej przewagi lewej ani prawej strony, choć u poszczególnych osób obserwowano różnice. Brak kierunku na poziomie grupowym nie oznacza zatem identyczności wszystkich par obserwacji. Nie można z pojedynczej różnicy ustalić rozpoznania ani wyznaczyć granicy normy dla każdej osoby.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| SG19 | Brak przewagi jednej strony nazwano brakiem wszystkich asymetrii. | Oddziel wynik grupowy i rozkład par. |
| SG20 | Dwie strony jednej figury potraktowano jako dwa niezależne obiekty. | Zachowaj parowanie. |
| SG21 | Obraz bez oznaczenia strony porównano z oznaczonym. | Status strony pozostaje nieznany. |
| SG22 | Małą próbę referencyjną nazwano uniwersalną normą. | Uwzględnij zakres populacji. |
| SG23 | Różnicę automatycznie nazwano chorobą. | Nie dokonuj diagnozy na podstawie modelu. |
| SG24 | Porównanie ma wymagać zdjęć uczestników. | Zastosuj abstrakcyjne figury. |

**Ćwiczenie:** dla trzech par figur różnice prawa minus lewa wynoszą −2, 0 i +2 jednostki. Średnia ze znakiem wynosi zero, średnia wartość bezwzględna 4/3. Zerowa średnia nie oznacza identycznych par. H5P pozostaje powiązany.

## 8. Stacja F — zgodność oceniających i utrata obserwacji

İritaş i Özcan [5] badali porównywalność odczytów obrazów trichoskopowych w grupie 95 osób z łysieniem androgenowym. Dane sprzed leczenia uzyskano u wszystkich, a obrazy po leczeniu u 61 osób. Dwaj lekarze o różnym doświadczeniu porównywali wyniki z analizą tego samego obszaru przez oprogramowanie. Zgodność różniła się w zależności od konkretnej cechy i oceniającego. Oprogramowania nie należy przez sam fakt porównania uznać za niezależny dowód prawdziwości rozpoznania. Brak kolejnego obrazu nie oznacza poprawy ani pogorszenia.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| SG25 | 95 wpisów początkowych i 61 ponownych nazwano 156 osobami. | Rozdziel osoby i obserwacje. |
| SG26 | Jedną miarę zgodności przeniesiono na wszystkie cechy. | Zachowaj konkretną właściwość. |
| SG27 | Wynik programu nazwano rozpoznaniem niezależnym od źródła obrazu. | Ustal rolę wspólnego materiału. |
| SG28 | Brak drugiej obserwacji zakodowano jako poprawę. | Oznacz brak danych. |
| SG29 | Zgodność dwóch odczytów nazwano skutecznością terapii. | Oddziel zgodność i wynik zdrowotny. |
| SG30 | Do ćwiczenia zażądano fotografii uczestnika. | Użyj abstrakcyjnych kart z oznaczeniami. |

**Ćwiczenie:** 61/95 to około 64,2% osób z odnotowanym drugim obrazem; pozostałe 34 nie mają takiego obrazu w opisanym zbiorze. Nie jest to odsetek odpowiedzi na leczenie. W modelowym rejestrze oznacz brak danych kolejnych, zachowaj pary i rozróżnij cechy zliczane przez dwóch oceniających. H5P pozostaje powiązany.

## 9. Stacja G — nakładanie się rozkładów i odrębne właściwości

Birch i wsp. [6] analizowali 377 kobiet zgłaszających się do poradni dermatologicznej z powodów niezwiązanych z włosami oraz odrębną grupę 47 osób skierowanych z typowym łysieniem. W porównaniu miar gęstości i średnicy włosów zaobserwowano nakładanie się rozkładów gęstości między grupą bez łysienia a jedną z grup klasyfikowanych klinicznie jako łysienie. Różnice średnicy częściowo wyjaśniały to nakładanie. Wynik pokazuje, że wartość jednej cechy nie musi umożliwiać jednoznacznego przyporządkowania osoby do grupy. Badanie z 2001 r. w konkretnym ośrodku nie stanowi aktualnych uniwersalnych norm.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| SG31 | 377 osób i 47 osób opisano jako tę samą próbę. | Zachowaj różne sposoby doboru. |
| SG32 | Niższą średnią grupową uznano za wartość każdej osoby. | Uwzględnij rozkład i zmienność. |
| SG33 | Gęstość utożsamiono ze średnicą. | Rozdziel właściwości i jednostki. |
| SG34 | Nakładające się rozkłady uznano za nieistnienie różnic. | Nie wyciągaj takiego wniosku. |
| SG35 | Wynik badania nazwano indywidualnym rozpoznaniem. | To analiza grupowa. |
| SG36 | Zadanie wymaga rzeczywistych zdjęć uczestników. | Wykorzystaj wyłącznie abstrakcyjne karty. |

**Ćwiczenie:** dwie fikcyjne serie A: 2, 4, 6 i B: 4, 6, 8 mają średnie 4 i 6, ale wspólne wartości 4 i 6. Z pojedynczej wartości 4 nie można bez dodatkowych informacji odtworzyć grupy. To abstrakcyjne dane, nie wartości kliniczne. H5P pozostaje powiązany.

## 10. Stacja H — obszar obrazu i jednostka pomiaru

Anaba i Sani [7] przeprowadziły przekrojowe badanie 401 kobiet w Nigerii. Porównywały gęstość włosów, ich średnicę i liczbę włosów przypadających na jednostkę włosowo-łojową w określonych obszarach skóry głowy. Wykazały różnice parametrów zależne od badanego obszaru i kategorii klinicznej w tym zbiorze. Gęstość odniesiona do powierzchni nie jest miarą średnicy ani liczbą struktur w jednostce włosowo-łojowej. Badanie przekrojowe porównujące grupy nie pozwala odtworzyć tempa zmian u konkretnej osoby. Nie wykorzystujemy podanych wartości jako uniwersalnych norm, kryteriów rozpoznania ani wskazań do leczenia.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| SG37 | Dwa obszary opisano bez oznaczenia lokalizacji. | Oznacz ograniczenie porównania. |
| SG38 | Gęstość na jednostkę powierzchni utożsamiono z liczbą struktur na jednostkę włosowo-łojową. | Zachowaj mianownik każdej miary. |
| SG39 | Średnicę zapisano w jednostkach gęstości. | Skoryguj metrykę. |
| SG40 | Przekrojowe porównanie grup nazwano obserwacją zmian jednej osoby. | Rozdziel projekt przekrojowy i obserwację podłużną. |
| SG41 | Wynik badania jednej populacji uznano za normę każdego człowieka. | Zapisz zakres próby. |
| SG42 | Zadanie wymaga zdjęć skóry głowy uczestników. | Użyj abstrakcyjnych figur. |

**Ćwiczenie:** dwie modelowe figury o powierzchni 2 i 4 umownych jednostek zawierają odpowiednio 10 i 20 znaczników. W obu gęstość wynosi 5 na jednostkę powierzchni. Równa gęstość nie przesądza o geometrii znaczników. Dane nie przedstawiają włosów ani wartości klinicznych. H5P pozostaje powiązany.

## 11. Stacja I — kategorie nasilenia a obserwacja podłużna

W przekrojowym badaniu przeprowadzonym w Bangalore [8] uczestniczyło 90 dorosłych kobiet spełniających określone kryteria łysienia typu żeńskiego. Autorzy porównali parametry obrazu w okolicy czołowej i potylicznej pomiędzy kategoriami nasilenia. Wykazano związki wyższej kategorii z mniejszą gęstością i średnią średnicą włosów. Wyniki nie odtwarzają jednak kolejnych etapów u jednej osoby; do takich wniosków potrzebne są dane podłużne. Zależność grupowa nie stanowi też samodzielnego kryterium klinicznego. W ćwiczeniu nie wykonuje się trichoskopii ani analizy obrazów osób, a liczby przedstawiają umowne cechy figur.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| SG43 | Trzy kategorie nasilenia uznano za trzy wizyty tej samej osoby. | Odróżnij grupy przekrojowe od pomiarów w czasie. |
| SG44 | Kryterium włączenia połączono z wynikiem walidacji diagnostycznej. | Ustal sposób doboru. |
| SG45 | Wynik z przodu głowy zastąpił wynik z tyłu. | Zapisz lokalizację odrębnie. |
| SG46 | Dwie cechy zapisano w jednej jednostce. | Wskaż obie definicje. |
| SG47 | Wartość p uznano za miarę wielkości zmiany. | Rozdziel dowody statystyczne i wielkość efektu. |
| SG48 | Karta ma być uzupełniona zdjęciem uczestnika. | Użyj abstrakcyjnych figur. |

**Ćwiczenie:** trzy niezależne fikcyjne grupy mają średnie 8, 6 i 4. Różnica pomiędzy skrajnymi średnimi to 4 jednostki. Nie wynika z niej tempo zmian żadnego obiektu. W razie braku porównywalnego pomiaru oznacz niewiadomą. H5P pozostaje powiązany.

## 12. Stacja J — postrzegana ilość a różne parametry geometryczne

Robbins i wsp. [9] porównywali gęstość i średnicę włosów u 1099 kobiet zgłaszających subiektywną utratę włosów oraz 315 kobiet bez takiego zgłoszenia. Projekt obejmował zróżnicowane przedziały wieku w obu grupach i rozpatrywał znaczenie obu właściwości dla postrzeganej ilości włosów. Wyniki wskazywały, że same zmiany gęstości lub średnicy nie wyjaśniają w pełni obserwowanego doświadczenia. Proponowana miara złożona nie jest automatycznie uniwersalnym wskaźnikiem klinicznym dla wszystkich populacji. Wzajemne zależności między wiekiem a parametrami w badanym zbiorze nie pozwalają odtworzyć przyszłej zmiany u indywidualnej osoby. Nie oceniamy wyglądu ani nie wykonujemy zdjęć uczestników.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| SG49 | Obie grupy opisano jako osoby o tej samej deklaracji. | Zachowaj kryterium grupowania. |
| SG50 | Gęstość utożsamiono z grubością struktury. | Rozdziel właściwości. |
| SG51 | Wynik złożony uznano za pełny opis doświadczenia osoby. | Zachowaj relację i odrębne pomiary. |
| SG52 | Różnicę wieku w grupach nazwano obserwacją jednej osoby. | Rozdziel porównanie i zmianę podłużną. |
| SG53 | Miara geometryczna stała się oceną wartości człowieka. | Nie utożsamiaj zdrowia ani wyglądu z godnością. |
| SG54 | Wymagano fotografii uczestnika. | Zastosuj abstrakcyjne figury. |

**Ćwiczenie:** figury A i B mają po dziesięć znaczników na tej samej powierzchni. Znaczniki A są szersze od B. Ich gęstość jest równa, lecz inna cecha geometryczna je różnicuje. Nie są to dane medyczne. H5P pozostaje powiązany.

## 13. Stacja K — różne urządzenia i kompletność metryki obrazu

Kasumagić-Halilović [10] opisała badanie z Sarajewa obejmujące 104 osoby z łysieniem androgenowym oraz 80 osób zdrowych. W opracowaniu wykorzystano dwa rodzaje urządzeń obrazujących, a obserwacje dotyczyły kilku obszarów skóry głowy. Poszczególne cechy opisu miały odrębne jednostki i mianowniki. Związek cechy z przynależnością do grupy nie jest tożsamy z dowodem powtarzalności między urządzeniami. Nie zastępujemy oceny specjalisty pojedynczym opisem ani nie stosujemy kryteriów badania grupowego do rozpoznawania choroby u uczestników. Pracownia ma charakter dokumentacyjny.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| SG55 | Liczbę struktur i odsetek struktur zapisano jako jedną miarę. | Rozdziel licznik i mianownik. |
| SG56 | Nie zachowano informacji o rodzaju urządzenia. | Oznacz brak metryki. |
| SG57 | Wynik jednej lokalizacji przypisano innej. | Zachowaj identyfikator obszaru. |
| SG58 | Istotną statystycznie różnicę uznano za pełną zgodność urządzeń. | To różne pytania badawcze. |
| SG59 | Do grupy odniesienia wpisano osoby z innego badania. | Nie mieszaj prób bez uzasadnienia. |
| SG60 | Zażądano fotografii skóry uczestniczki. | Użyj wyłącznie abstrakcyjnych figur. |

**Ćwiczenie:** dwa fikcyjne modele przestrzenne mają 20 i 40 znaczników; odpowiednio 5 i 10 posiadają umowną cechę koloru. W obu udział wynosi 25%, ale liczby bezwzględne są różne. Przy porównywaniu kart zapisz urządzenie modelowe, obszar, mianownik i status powtarzalności. Jeżeli jeden z tych elementów nie jest znany, nie obliczaj zastępczej miary na podstawie innej figury. H5P pozostaje powiązany.

## 14. Stacja L — wskaźnik pochodny i zakres jego walidacji

Kasprzak, Sicińska i Sinclair [11] zaproponowali w 2019 r. miarę wyprowadzoną z ilościowego opisu obrazów trichoskopowych, porównując ją z oceną wizualną w skali Sinclaira. Opisali silny związek między wynikiem tradycyjnej oceny a wielkością złożoną uwzględniającą grubość włosów. Wynik pochodny ma odrębną definicję od bezpośrednio odnotowanej oceny wizualnej. Opracowanie zależności w danym zbiorze nie jest dowodem, że każdy przyszły przypadek zostanie jednakowo sklasyfikowany przez obie metody. Nie odtwarzamy wzoru źródłowego ani skali i nie wykonujemy trichoskopii.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| SG61 | Wynik pochodny nazwano bezpośrednią obserwacją. | Zachowaj metodę i pochodzenie. |
| SG62 | Korelację utożsamiono z identycznością każdej wartości. | Rozróżnij zależność i zgodność. |
| SG63 | Wskaźnik złożony zastąpił wszystkie cechy obrazu. | Zachowaj dane składowe. |
| SG64 | Opracowanie miary uznano za walidację we wszystkich populacjach. | Zapisz zakres dowodów. |
| SG65 | Wynik skali opisano jako wartość człowieka. | Nie utożsamiaj godności z pomiarem. |
| SG66 | Uczestnika proszono o prawdziwe zdjęcie skóry głowy. | Użyj abstrakcyjnych figur. |

**Ćwiczenie:** dwa fikcyjne modele opisują figury A=(2,6) i B=(3,4). Iloczyn liczb jest jednakowy, wynosi 12. Składniki są różne. To przykład wyłącznie matematyczny, nie wzór skali i nie wartości kliniczne. Przygotuj tabelę zawierającą źródło, nazwę właściwości, sposób jej odnotowania i status porównywalności. Wskaż, której informacji brakuje do uzasadnienia wymienności dwóch opisów. H5P pozostaje powiązany.

## Źródła

1. Comparison Between Trichoscopic and Histopathological Evaluations of Hair Parameters. [PMID 35592733](https://pubmed.ncbi.nlm.nih.gov/35592733/), EN, abstrakt odczytano 30.12.2026. Parafraza autorska; przykłady i grafiki fikcyjne. Recenzja kliniczna otwarta.

2. Asfiya A, Pinto M, Shenoy ML i wsp. Trichoscopic Analysis of Healthy Indian Males for Standardization of the Measurable Parameters: An Observational, Cross-sectional Study. Indian Dermatol Online J. 2025;16(1):81–86. [PMID 39850670](https://pubmed.ncbi.nlm.nih.gov/39850670/), DOI 10.4103/idoj.idoj_201_24. EN, abstrakt odczytano 30.12.2026. Parafraza autorska; recenzja kliniczna otwarta.

3. Abdel Hay R, Sayed KS, Hegazi SA, Nada A, Amer MA. Trichoscopic features of hair and scalp in noncomplaining individuals: A descriptive study. J Cosmet Dermatol. 2022;21(9):3934–3942. [PMID 34932866](https://pubmed.ncbi.nlm.nih.gov/34932866/), DOI 10.1111/jocd.14694. EN, abstrakt odczytano 30.12.2026. Parafraza autorska; modelowe ćwiczenie bez danych medycznych. Recenzja otwarta.

4. Duong AN, Kincaid C, Phong C i wsp. Picking a Side: Preferential Laterality in Scalp Hair Density. [PMID 40177003](https://pubmed.ncbi.nlm.nih.gov/40177003/), DOI 10.1159/000541222. EN, abstrakt odczytano 30.12.2026. Parafraza autorska; ćwiczenie syntetyczne. Recenzja kliniczna otwarta.

5. İritaş SY, Özcan D. The Value of Trichoscopy in the Follow-up of Treatment Response in Patients With Androgenetic Alopecia. Dermatol Pract Concept. 2024;14(1). [PMID 38048259](https://pubmed.ncbi.nlm.nih.gov/38048259/), DOI 10.5826/dpc.1401a1. EN, abstrakt odczytano 30.12.2026. Parafraza autorska; ćwiczenie syntetyczne. Recenzja otwarta.

6. Birch MP, Messenger JF, Messenger AG. Hair density, hair diameter and the prevalence of female pattern hair loss. Br J Dermatol. 2001;144(2):297–304. [PMID 11251562](https://pubmed.ncbi.nlm.nih.gov/11251562/), DOI 10.1046/j.1365-2133.2001.04018.x. EN, abstrakt odczytano 30.12.2026. Parafraza autorska; scenariusz syntetyczny.

7. Anaba EL, Sani H. A Comparative Cross-Sectional Study of Hair Density and Hair Shaft Diameter of Different Severities of Anterior Scalp Marginal Traction Alopecia in Women. Skin Appendage Disord. 2025;11(3):207–214. [PMID 40475102](https://pubmed.ncbi.nlm.nih.gov/40475102/), DOI 10.1159/000543221. EN, abstrakt odczytano 30.12.2026. Parafraza autorska; scenariusz syntetyczny.

8. [A Clinico-Trichoscopic Analysis of Hair Density and Diameter Variability in Relation to Severity Grading of Female Pattern Hair Loss](https://pubmed.ncbi.nlm.nih.gov/36404884/). EN, abstrakt odczytano 30.12.2026. Parafraza autorska; scenariusz syntetyczny, recenzja otwarta.

9. Robbins C, Mirmirani P, Messenger AG i wsp. [What women want - quantifying the perception of hair amount: an analysis of hair diameter and density changes with age in caucasian women](https://pubmed.ncbi.nlm.nih.gov/22524482/). Br J Dermatol. 2012;167(2):324–332. DOI: 10.1111/j.1365-2133.2012.11010.x. EN, abstrakt odczytano 30.12.2026. Parafraza autorska; scenariusz syntetyczny.

10. Kasumagić-Halilović E. Trichoscopic Findings in Androgenetic Alopecia. Med Arch. 2021;75(2):109–111. [PMID 34219869](https://pubmed.ncbi.nlm.nih.gov/34219869/), DOI 10.5455/medarh.2021.75.109-111. EN/Bośnia i Hercegowina; abstrakt odczytano 30.12.2026. Parafraza autorska; scenariusz syntetyczny, niezależna recenzja kliniczna otwarta.

11. Kasprzak M, Sicińska J, Sinclair R. The Trichoscopy Derived Sinclair Scale: Enhancing visual assessment through quantitative trichoscopy. Australas J Dermatol. 2019;60(2):134–136. [PMID 30565210](https://pubmed.ncbi.nlm.nih.gov/30565210/), DOI 10.1111/ajd.12964. EN, abstrakt odczytano 31.12.2026. Parafraza autorska; scenariusz syntetyczny, niezależna recenzja kliniczna otwarta.

# 5.1. Genetyka, epigenetyka i biologia molekularna – praktyczny warsztat krytycznej interpretacji informacji genomowej

**Moduł 5 · Rok I, semestr I · Opracowanie praktyczne do recenzji.**

Genetyka medyczna opisuje zależności pomiędzy informacją genetyczną, funkcją komórek, różnorodnością cech i ryzykiem zdrowotnym. W praktyce nauk o zdrowiu szczególne znaczenie ma odróżnienie informacji o wariancie od faktycznego rozpoznania choroby, a także odróżnienie zmiany sekwencji DNA od regulacji ekspresji genów. Wiedza ta nie pozwala przepisywać leczenia na podstawie komercyjnych raportów ani przypisywać określonej diety każdej osobie z konkretną cechą genetyczną.

> Zajęcia odbywają się na syntetycznych kartach i modelach abstrakcyjnych. Nie pobiera się materiału biologicznego, nie wykonuje hodowli ani modyfikacji genomu, nie analizuje się rzeczywistych genomów uczestników i ich rodzin. Badania genetyczne i ich interpretacja kliniczna wymagają właściwych procedur, zgody i kompetencji.

## Cele praktyczne

Uczeń potrafi przedstawić uproszczoną zależność DNA–RNA–białko, rozróżnić gen, wariant, genotyp i fenotyp, wyjaśnić rolę epigenetyki oraz odczytać podstawowe pola fikcyjnego raportu genetycznego. Oblicza prosty wynik modelu dziedziczenia, wskazuje ograniczenia modeli i rozróżnia wynik ujemny, dodatni oraz niepewny. Potrafi rozpoznać nadużycie w komunikacie marketingowym i zachować poufność danych.

## 1. Od informacji do funkcji

NHGRI publikuje aktualizowany słownik pojęć genomowych [1]. W pracowni wykorzystujemy uproszczone schematy zależności, nie rzeczywiste sekwencje. Gen może kodować funkcjonalny RNA lub informację wykorzystaną do wytworzenia białka; procesy regulacji wpływają na to, kiedy i w jakim stopniu produkt powstaje. Wariant DNA nie musi mieć skutku chorobotwórczego. Zmiana funkcji zależy od tego, gdzie występuje zmiana, jakie ma konsekwencje biologiczne i jak jest uwarunkowana ekspresja.

| Pojęcie | Praktyczne znaczenie | Błędne uproszczenie |
|---|---|---|
| Gen | Jednostka informacji genomowej związanej z funkcjonalnym produktem | Każdy gen odpowiada tylko za jedną cechę |
| Wariant | Różnica sekwencji względem punktu odniesienia | Każda różnica jest chorobą |
| Genotyp | Informacja o wariantach w ustalonym zakresie | Pełny opis wyglądu i zdrowia osoby |
| Fenotyp | Obserwowalna cecha lub objaw | Efekt wyłącznie jednego genu |
| Ekspresja | Realizacja informacji w określonych warunkach | Każda komórka używa wszystkich genów jednakowo |
| Penetracja | Odsetek osób z określonym genotypem manifestujących cechę w danych warunkach | Każda osoba z wariantem musi zachorować w tym samym wieku |

Model zależności:

```mermaid
flowchart LR
    A["Informacja w DNA"] --> B["Regulacja i transkrypcja"]
    B --> C["RNA"]
    C --> D["Wybrane RNA – translacja"]
    D --> E["Białko i funkcja komórkowa"]
    F["Środowisko komórkowe i sygnały"] --> B
    F --> E
```

**Opis alternatywny:** przepływ informacji obejmuje ekspresję i powstawanie RNA, z którego w odpowiednich przypadkach syntetyzowane jest białko. Warunki komórkowe wpływają na regulację oraz funkcję. Diagram pomija liczne szczegółowe procesy i nie służy projektowaniu eksperymentu biologicznego.

## 2. Pracownia A – prosty model dziedziczenia i niepewność

Na kartach oznaczono dwa arbitralne allele A i a. Zakładamy wyłącznie model jednego autosomalnego locus, klasyczne przekazywanie alleli po jednym od każdego rodzica oraz brak innych czynników w samej symulacji. Oboje fikcyjni rodzice mają układ Aa.

| Rodzic 1 / Rodzic 2 | A | a |
|---|---|---|
| A | AA | Aa |
| a | Aa | aa |

W modelu prawdopodobieństwa układów wynoszą 1/4 AA, 1/2 Aa i 1/4 aa. To rozkład genotypów, nie automatycznie rozkład choroby. Jeżeli dodatkowo przyjmujemy fikcyjnie pełną penetrację cechy związanej z układem aa oraz brak tej cechy w innych układach, przewidywanie fenotypu wynosi 25% w tym uproszczonym modelu. W rzeczywistych sprawach rodzaj dziedziczenia może być inny, występują zróżnicowana penetracja, ekspresywność, czynniki wielogenowe i inne uwarunkowania. Model nie służy udzielaniu porad reprodukcyjnych.

**Pytanie kontrolne:** rodzice fikcyjnie mają już troje potomstwa o genotypie AA. Czy prawdopodobieństwo kolejnego układu aa wynosi teraz 100%? Nie. Poszczególne niezależne zdarzenia w modelu mają takie same prawdopodobieństwa; wcześniejsze wyniki nie „zużywają” szans pozostałych konfiguracji.

Druga karta opisuje 20 hipotetycznych osób posiadających określony genotyp, z których 12 manifestuje cechę w wyznaczonym wieku i warunkach. Obserwowana proporcja wynosi 60%, ale mała próba i wybrane warunki nie dają podstaw do określenia indywidualnego ryzyka dla konkretnej osoby. Zmiana wieku obserwacji może wpłynąć na wynik.

## 3. Epigenetyka nie jest dowolnym przepisywaniem kodu genetycznego

Epigenetyczne mechanizmy regulacji obejmują między innymi zmiany związane z organizacją chromatyny i modyfikacjami DNA. Wpływają na aktywność genów bez konieczności zmiany samej sekwencji DNA. MedlinePlus Genetics wyjaśnia, że wzory regulacji mogą różnić się między tkankami, komórkami i osobami [2]. Nie wolno na podstawie ogólnej wiedzy o epigenetyce twierdzić, że dana dieta lub technika relaksacyjna usuwa wszystkie chorobotwórcze warianty.

**Pracownia B:** porównujemy dwie abstrakcyjne karty:

| Właściwość | Karta 1 | Karta 2 |
|---|---|---|
| Model informacji DNA | Ten sam | Ten sam |
| Umowna aktywność genu | 10 jednostek | 30 jednostek |
| Typ komórki | I | II |
| Metoda pomiaru | Założona identyczna | Założona identyczna |

Wynik: aktywność na karcie 2 wynosi trzy razy tyle co na karcie 1. Nie można orzec, że jest „trzy razy zdrowsza” ani wykazać, z jakiej przyczyny powstała różnica. Odmienny typ komórki stanowi istotny kontekst. W realnych badaniach porównywalność metody, próbek i celów wymaga dodatkowej oceny. Uczeń nie ingeruje w materiał genetyczny i nie projektuje prób zmian ekspresji.

## 4. Pracownia C – odczyt fikcyjnego raportu

| Pole dokumentu | Co sprawdzić |
|---|---|
| Wskazanie do badania | Jaki problem miało wyjaśnić? |
| Zakres i metoda | Czy oceniono pojedyncze warianty, geny, czy większy zakres danych? |
| Wynik | Jak opisano identyfikację wariantu lub jego brak? |
| Klasyfikacja | Czy laboratorium opisało wariant jako patogenny, prawdopodobnie patogenny, niepewny, prawdopodobnie łagodny lub łagodny? |
| Ograniczenia | Czego metoda nie wykrywa lub nie pozwala rozstrzygnąć? |
| Data i źródło | Czy raport jest aktualny, czy istnieje nowsza klasyfikacja? |

Standardy ACMG/AMP dotyczące interpretacji wariantów sekwencji oraz materiały MedlinePlus opisują różne kategorie wyników [3,4]. Wariant o niepewnym znaczeniu (VUS) nie jest potwierdzoną przyczyną choroby i nie powinien sam stanowić podstawy decyzji klinicznych. Zmiana klasyfikacji z upływem czasu może wiązać się z nowymi dowodami. Uczeń nie przeklasyfikowuje sam wariantu na podstawie pojedynczego artykułu.

Raport ujemny oznacza brak odpowiedniego wykrytego wyniku w zakresie określonej metody; niekoniecznie wyklucza każdą przyczynę genetyczną. Wynik dodatni nie zawsze odpowiada na pytanie, czy i kiedy pojawią się objawy. MedlinePlus podkreśla ograniczenia przewidywania przebiegu choroby na podstawie samych wyników [5].

## 5. Dane genetyczne, zgoda i komercyjne testy

Test konsumencki może obejmować tylko określone miejsca w genomie, stosować inne zasady interpretacji niż diagnostyka kliniczna i nie umożliwiać stwierdzenia skuteczności proponowanej interwencji. NHGRI omawia konieczność odpowiedniego potwierdzenia wyników przed decyzjami zdrowotnymi i ryzyko przetwarzania prywatnych danych [6,7].

Uczestnik powinien odmówić wgrywania surowych danych genetycznych osoby do przypadkowych usług analitycznych. Szczegóły genetyczne mogą dotyczyć nie tylko badanej osoby, lecz również pośrednio jej krewnych. W zajęciach nie wykorzystuje się rzeczywistego drzewa genealogicznego uczestnika, ponieważ połączenie kilku informacji mogłoby umożliwić identyfikację. Nie sugeruje się terapii, suplementów ani zmian leków na podstawie raportu komercyjnego bez specjalistycznej oceny.

## 6. Sześć przypadków i klucz

| Przypadek | Rozwiązanie |
|---|---|
| 5.1-A. Reklama: „Gen odpowiedzialny za konkretny objaw przesądza o chorobie każdego nosiciela” | Sprawdzić model, penetrację, zakres dowodów i potrzebę konsultacji. |
| 5.1-B. Raport zawiera VUS | Zachować informację o niepewności i przekazać do uprawnionej oceny. |
| 5.1-C. Brak wyniku w wąskim panelu | Nie rozciągać ujemnego wyniku na inne geny i metody. |
| 5.1-D. Dwa typy komórek mają tę samą informację, ale różną ekspresję | Rozpoznać różnicę regulacji, nie uznawać jej automatycznie za chorobę. |
| 5.1-E. Uczestnik chce wgrać wyniki krewnego bez jego zgody | Nie przetwarzać; korzystać z syntetycznych danych ćwiczeniowych. |
| 5.1-F. Osoba chce odstawić skuteczne leczenie, bo test obiecuje „dietę zgodną z DNA” | Nie potwierdzać porady; skierować do właściwego zespołu medycznego. |

## 7. Kryteria zaliczenia

Sześć obszarów 0–2: pojęcia molekularne, obliczenia modelu, wyjaśnienie epigenetyki, odczyt zakresu i ograniczeń raportu, ochrona danych i bezpieczne przekazanie informacji. Proponowany próg 10/12 bez błędu krytycznego. Błędem krytycznym jest m.in. ujawnienie rzeczywistych danych bez zgody, wnioskowanie o konieczności zmiany terapii z VUS lub wykonywanie nieautoryzowanych badań biologicznych. Po omawianiu uczestnik otrzymuje nowy zestaw kart.

## Bibliografia

1. National Human Genome Research Institute. Talking Glossary of Genetic Terms [Internet]. https://www.genome.gov/genetics-glossary
2. National Library of Medicine. What is epigenetics? [Internet]. https://medlineplus.gov/genetics/understanding/howgeneswork/epigenome/
3. Richards S, et al. Standards and guidelines for the interpretation of sequence variants. Genet Med. 2015;17:405–424. https://www.nature.com/articles/gim201530
4. National Library of Medicine. What do the results of genetic tests mean? [Internet]. https://www.medlineplus.gov/genetics/understanding/testing/interpretingresults/
5. National Library of Medicine. What are the risks and limitations of genetic testing? [Internet]. https://www.medlineplus.gov/genetics/understanding/testing/riskslimitations/
6. National Human Genome Research Institute. Direct-to-Consumer Genetic Testing FAQ for Healthcare Professionals [Internet]. https://www.genome.gov/For-Health-Professionals/Provider-Genomics-Education-Resources/Healthcare-Provider-Direct-to-Consumer-Genetic-Testing-FAQ
7. National Human Genome Research Institute. Privacy in Genomics [Internet]. https://www.genome.gov/about-genomics/policy-issues/Privacy

Źródła sprawdzono 24.12.2026. **Status:** opracowanie do recenzji genetyka medycznego, weryfikacji obowiązujących przepisów ochrony danych i próbnego importu Moodle. Nie analizowano rzeczywistych genomów.


## 8. 📄 Warsztat pogłębiony: pozycja względem odniesienia, tożsamość opisu i klasyfikacja wariantu

**Czas:** 95 minut. **Cel:** wyjaśnić, dlaczego sam numer pozycji lub nazwa genu nie identyfikują jednoznacznie opisanego wariantu oraz dlaczego tożsamość wariantu jest pytaniem innym niż jego znaczenie kliniczne. Posługujemy się wyłącznie fikcyjnymi kartami oznaczonymi literami i arbitralnymi numerami, bez sekwencji DNA, RNA i białek, bez rzeczywistych identyfikatorów wariantów lub pacjentów, bez narzędzi do analizy genomów i bez badań. Model służy analizie języka dokumentacji, nie interpretacji wyników medycznych.

### 8.1. Co oznacza pozycja w dokumentacji?

Gdy czytamy zdanie „zmiana pod numerem 17”, chcemy wiedzieć, względem czego ten numer został wyznaczony. W książce numer strony zależy od wydania; ta sama treść może znajdować się na innej stronie w wersji powiększonej. W dwóch odrębnych książkach strona 17 nie musi zawierać tej samej informacji. Analogicznie w genomice sama liczba nie stanowi jednoznacznego adresu. Kontekst opisu obejmuje konkretną sekwencję odniesienia, jej wersję i rodzaj numeracji. Analogia jest ograniczona: sekwencje biologiczne i ich relacje nie są stronami książki, a rzeczywiste mapowanie wymaga specjalistycznej wiedzy i zweryfikowanych metod.

Standard nomenklatury HGVS przewiduje różne rodzaje odniesienia i rozróżnia między innymi opisy na poziomie DNA genomowego, DNA kodującego, RNA i białka. Dokumentacja wskazuje, że identyfikacja konkretnej sekwencji odniesienia wraz z jej wersją jest konieczna do precyzyjnego opisu [8]. Nie uczymy się tutaj samodzielnego budowania zapisów HGVS dla realnych przypadków. Wystarczy umieć rozpoznać, czy dokument podaje niezbędny kontekst i czy wniosek nie został wyprowadzony z samych podobnie brzmiących liczb.

Wersja, układ odniesienia i data sporządzenia dokumentu to różne informacje. Nowszy dokument może opisywać starszą sekwencję referencyjną, a starszy raport nie musi być przestarzały w każdym swoim aspekcie. Jeżeli w jednym opisie pojawia się numer wersji sekwencji, a w drugim wersja rekordu agregującego klasyfikacje, nie są to wersje tej samej rzeczy. Podobnie nazwa genu nie jest kompletnym identyfikatorem konkretnej zmiany. Gen może zawierać różne warianty, a jeden wariant może być opisany z wykorzystaniem różnych układów odniesienia.

Znaczenie tej precyzji pokazuje współpraca MANE, prowadzona przez NCBI i EMBL-EBI, której celem jest ułatwienie zgodnego posługiwania się transkryptami referencyjnymi [9]. Wybranie reprezentatywnego transkryptu nie znaczy, że każdy inny transkrypt jest błędny, nieistotny lub nieistniejący. Wybór odniesienia pomaga komunikować się badaczom i specjalistom, jednak nie dowodzi klinicznego znaczenia każdej opisanej zmiany. W tym kursie nie wybieramy odniesień dla rzeczywistych raportów i nie wykonujemy przeliczeń pomiędzy nimi.

### 8.2. Cztery identyfikacje, których nie wolno utożsamiać

Pierwsza dotyczy **opisu**: nazwy obiektu, sekwencji odniesienia, wersji i numeracji. Druga dotyczy **zdarzenia lub tożsamości wariantu**, do której ustalenia może być konieczna specjalistyczna weryfikacja dwóch różnych opisów. Trzecia dotyczy **rekordu dokumentacji**, który może zostać utworzony, uzupełniony lub skorygowany. Czwarta dotyczy **klasyfikacji i znaczenia** w określonym kontekście. Jeżeli zdarzenie jest tożsame, dwa dokumenty nadal mogą zawierać różne informacje o klasyfikacji lub ich kontekście.

ClinVar NCBI archiwizuje zgłoszenia i agreguje informacje o wariantach, uwzględniając możliwość rozbieżnych ocen i różną dostępność dowodów [10]. Dokumentacja wyjaśnia rozróżnienie między identyfikatorami poszczególnych zgłoszeń, rekordów odnoszących się do wariantu i rekordów wariant–stan kliniczny [11]. Uaktualnienia mogą zmieniać wersje niektórych rekordów, a niektóre poprawki redakcyjne nie skutkują zmianą takiego numeru. Nie wolno traktować każdego nowego numeru jako dowodu ponownego zbadania człowieka, a zgodność numeru nie jest gwarancją, że wszystkie informacje kliniczne są identyczne. Właściwa interpretacja zależy od rodzaju rekordu i jego udokumentowanej historii.

Można więc zrozumieć trzy niezależne sytuacje: różne adresy tej samej informacji, różne informacje na tym samym pozornym adresie oraz zmiana dokumentacji dotyczącej tej samej informacji. W żadnej z nich odczyt samego numeru nie stanowi podstawy do wnioskowania o przyszłej chorobie, dawkowaniu leku czy wyborze diety. W przypadku rzeczywistych wyników wątpliwość zgłasza się właściwemu specjaliście, nie przesyłając danych do przypadkowych usług.

### 8.3. Rozwiązany przykład abstrakcyjnych kart odniesienia

Wyobraź sobie fikcyjne archiwum informacji o kolorowych punktach na siatkach. Oznaczenia KARTA-A, RAMA-A i zdarzenie E1 nie są prawdziwymi identyfikatorami genomowymi. Nie reprezentują genów, zmian sekwencji ani konkretnych cech biologicznych. Punkt może mieć inny numer w różnych wydaniach siatki. Prowadzący przekazuje uczniom jedynie tabelę zawierającą jawne informacje o tożsamości zdarzeń. Nie trzeba obliczać rzeczywistego mapowania.

| Karta | Układ odniesienia | Wersja układu | Pozycja modelowa | Jawny identyfikator zdarzenia | Zapis klasyfikacji modelowej |
|---|---|---|---:|---|---|
| A | RAMA-A | 1 | 17 | E1 | Nieustalona |
| B | RAMA-A | 2 | 21 | E1 | Nieustalona |
| C | RAMA-B | 1 | 17 | E2 | Nieustalona |
| D | RAMA-A | 1 | 17 | E1 | Zmieniono zapis modelowy po recenzji |
| E | RAMA niepodana | brak | 17 | brak | Nieustalona |
| F | RAMA-A | 1 | 18 | E3 | Nieustalona |

A i B odnoszą się do E1, ponieważ zadanie wprost identyfikuje je jako to samo umowne zdarzenie. Liczby 17 i 21 są różne, lecz zmieniło się wydanie siatki. Nie wynika z tego, że liczba 4 jest jakimś uniwersalnym przelicznikiem. A i C mają tę samą liczbę 17, ale różne układy i różne jawne identyfikatory zdarzenia. To przykład fałszywej zgodności adresów. A oraz D mają identyczne odniesienie i identyfikator E1, lecz różny zapis umownej klasyfikacji. Nie jest to dowód, że powstało drugie zdarzenie. E nie zawiera danych, które pozwoliłyby je utożsamić z A, C albo jakąkolwiek inną kartą. Nie traktujemy E jako nowego odrębnego zdarzenia ani jako bezpiecznie usuwalnego duplikatu.

Danych o jawnej tożsamości mamy dla pięciu kart A, B, C, D i F. W tej piątce występują trzy różne zdarzenia E1, E2 i E3. Trzy karty A, B, D opisują E1, jedna C opisuje E2, a jedna F opisuje E3. Gdy liczymy dokumenty, wynik wynosi pięć kompletnych kart identyfikacyjnych; gdy liczymy zweryfikowane odrębne zdarzenia, wynik wynosi trzy. Szósta karta E pozostaje nieustalona i musi być ujęta jako brak danych. Wyniku 3 nie wolno przedstawiać jako ostatecznej liczby zdarzeń we wszystkich sześciu kartach.

Ten przykład ilustruje ryzyko nieuprawnionego agregowania informacji. W publicznej bazie danych odnalezienie kilku rekordów nie musi oznaczać kilku odrębnych obserwacji biologicznych, a nawet zgodność opisu wariantu nie przesądza niezależności dostarczonych dowodów. W realnej interpretacji trzeba znać źródło, kontekst kliniczny i relację między zgłoszeniami. Nie wykonujemy takiej analizy samodzielnie.

```mermaid
flowchart TD
 A["📄 Dwa opisy wariantu"] --> B["Sprawdź identyfikator i wersję odniesienia"]
 B --> C{"Zgodny typ opisu i układ?"}
 C -- "Nie" --> D["Nie porównuj samych numerów"]
 C -- "Tak" --> E["Sprawdź identyfikator zdarzenia i kontekst"]
 D --> F["Zapisz potrzebę potwierdzenia przez specjalistę"]
 E --> G{"Czy zgodność została zweryfikowana?"}
 G -- "Nie" --> F
 G -- "Tak" --> H["Rozróżnij opis od klasyfikacji"]
 H --> I["📝 Zapisz zakres, datę i niepewność"]
 F --> I
```

**Tekst alternatywny:** mając dwa opisy, sprawdź ich kontekst, czyli typ odniesienia, identyfikator i wersję. Jeżeli układy nie są zgodne, nie porównuj samych liczb. Jeżeli są zgodne, nadal sprawdź, czy tożsamość została właściwie potwierdzona. Rozdziel opis i klasyfikację, zapisując datę, zakres oraz niepewność. Nie wykonuj rzeczywistego mapowania ani decyzji klinicznych; wątpliwości kieruj do kompetentnego zespołu.

### 8.4. Praca samodzielna 📝

1. Karty G i H podają pozycję 12, lecz brak na nich układu odniesienia i wersji. Czy potwierdza to tożsamość zdarzenia? Jaką informację trzeba ustalić?
2. Karty A i B różnią się pozycją o 4. Fikcyjna instrukcja zaleca dodawanie czterech do każdego numeru w nowej wersji. Oceń jej prawdziwość na podstawie tabeli.
3. Dwa nowe dokumenty J i K mają jawny identyfikator E4, a jeden L identyfikator E5. Ile jest dokumentów i ile zweryfikowanych zdarzeń?
4. Raport D ma zmieniony zapis modelowej klasyfikacji w porównaniu z A, ale oba dotyczą E1. Czy wynika z niego nowe odrębne zdarzenie? Czy w tym modelu można wnioskować o zmianie biologicznej?
5. Ustal, czy E z tabeli może zostać uznana za wynik ujemny tylko dlatego, że brakuje identyfikatora. Zaproponuj właściwe sformułowanie.
6. Osoba pokazuje fikcyjny dokument i prosi, aby na podstawie samego numeru pozycji zmienić jej dietę. Napisz dwa zdania bezpiecznej odpowiedzi edukacyjnej z zaznaczeniem granic kompetencji. Nie podawaj zaleceń żywieniowych.

**Klucz:** 1. Nie; potrzeba układu, wersji, kompletnego kontekstu i zweryfikowanej tożsamości. 2. Brak podstaw: wiemy tylko, że numer jednej modelowej karty E1 różni się o cztery między wersjami. Nie wynika uniwersalna reguła dla innych punktów. 3. Trzy dokumenty opisują dwa jawnie zidentyfikowane zdarzenia E4 i E5. 4. Nie; oba odnoszą się do E1, zmieniła się dokumentacja. Nie ma danych pozwalających wnioskować o zmianie biologicznej. 5. „Karta E jest niekompletna, tożsamość i wynik pozostają nieustalone”; brak informacji nie oznacza braku wariantu ani choroby. 6. „Sama liczba nie pozwala ustalić, co opisano ani jakie znaczenie ma ta informacja. Zanim podejmie się decyzję zdrowotną, pełny raport wymaga właściwej oceny specjalistycznej”. Nie potwierdzamy obietnic marketingowych.

**Rubryka (12 pkt):** 2 pkt za każde rozwiązanie z poprawną decyzją i podstawą; 1 pkt za częściową odpowiedź bez granicy wniosku; 0 za błąd lub brak odpowiedzi. Proponowany próg 10/12. Błędem krytycznym jest próba analizy rzeczywistych danych uczestników, udzielenie zaleceń leczenia na podstawie niezweryfikowanego opisu lub samodzielne przeklasyfikowanie realnego wariantu. W poprawie uczestnik dostaje nową tabelę abstrakcyjnych kart.

### 8.5. 🌍 Źródła i materiały uzupełniające

- [8] HGVS, [Reference Sequences](https://hgvs-nomenclature.org/stable/background/refseq/) – podstawy odniesienia, wersji i opisu.
- [9] EMBL-EBI, [The MANE collaboration](https://www.ebi.ac.uk/about/news/research-highlights/the-mane-collaboration-working-together-to-support-genome-science/) – europejsko-amerykański projekt zgodności anotacji.
- [10] NCBI, [What is ClinVar?](https://www.ncbi.nlm.nih.gov/clinvar/intro/) – archiwizacja zgłoszeń i agregowanie, bez wyszukiwania rzeczywistych wariantów w tym zadaniu.
- [11] NCBI, [Identifiers in ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/docs/identifiers/) – rozróżnienie rodzajów rekordów i wersji.
- WHO, [Guidance for human genome data collection, access, use and sharing](https://www.who.int/publications/i/item/9789240102149), 2024 – kontekst odpowiedzialnej ochrony informacji.
- Polska: [Narodowy Instytut Onkologii – Poradnia Genetyczna](https://nio.gov.pl/poradnia-genetyczna) – informacja o właściwej opiece specjalistycznej.
- Czechy: [NZIP – genetické poradenství](https://www.nzip.cz/rejstrikovy-pojem/2934), definicja poradnictwa genetycznego.
- Słowacja: [UNB – Klinika lekárskej genetiky](https://www.unb.sk/888-en/klinika-lekarskej-genetiky-szu-a-unb/), zakres specjalistycznej opieki, a nie instrukcje dla słuchacza.
- Rosyjskojęzyczny raport WHO [Ускорение доступа к геномике](https://www.who.int/ru/publications/b/63315) i chińskojęzyczne [zasady danych WHO](https://data.who.int/zh/about/data/who-data-principles) – porównanie kontekstu językowego i etycznego, nie źródła zasad HGVS.
- Media społecznościowe: [NCBI – Variant nomenclature: Standard Practice and Common Glitches](https://www.youtube.com/watch?v=3gRxD3L3jLk), wykład opisowy o nazwach wariantów i typowych rozbieżnościach. Korzystamy z tytułu i opisu materiału jako wskazówki do zrozumienia celu źródła; bez pobierania sekwencji i rzeczywistej analizy.

Publiczne dokumenty i opisy sprawdzono 25.12.2026. Nie odtwarzano ani nie kopiowano mediów, nie używano realnych identyfikatorów wariantów, nie analizowano genomów. Nie potwierdzono niezależnych filmów społecznościowych dotyczących dokładnie tego zagadnienia w każdym języku. Rozdział wymaga niezależnej recenzji genetyka medycznego i dydaktycznej; brak importu Moodle.

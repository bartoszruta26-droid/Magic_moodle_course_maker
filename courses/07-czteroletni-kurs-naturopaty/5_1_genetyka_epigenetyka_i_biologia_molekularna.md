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

## 8. Pracownia D — prawdopodobieństwo genotypu a obserwacja cechy

Tabela z czterema polami z §2 jest modelem pojedynczego losowania, nie terminarzem przyszłych zdarzeń. [MedlinePlus Genetics – ryzyko dziedziczenia](https://medlineplus.gov/genetics/understanding/inheritance/riskassessment/) [8] opisuje różne typy dziedziczenia i niezależność kolejnych zdarzeń w prostym modelu. Na potrzeby zajęć nie przypisujemy umownym allelom cech rzeczywistych chorób. Studenci otrzymują 4 ponumerowane karty i zapisują wynik odpowiadający każdej z nich.

| Karta | Układ | Prawdopodobieństwo w modelu |
| --- | --- | ---: |
| 1 | AA | 1/4 |
| 2 | Aa | 1/4 |
| 3 | aA | 1/4 |
| 4 | aa | 1/4 |

Karty 2 i 3 to dwa uporządkowane wyniki, lecz odpowiadają temu samemu genotypowi heterozygotycznemu. W [interaktywnym H5P – cztery konfiguracje](h5p/05_01_cztery_konfiguracje.h5p) (639812 B) klikana infografika, ręczny wybór czterech stanów, autorski GIF (4 klatki, 3,2 s, bez zapętlenia) oraz trzy decyzje z objaśnieniami służą rozpoznaniu rozkładu. Grafika numeruje pola, a w tekście rozróżniamy wielkość litery A i a. Animacja nie pokazuje biologicznego procesu zapłodnienia ani nie przewiduje kolejności prawdziwych zdarzeń. Alternatywa tekstowa: tabela czterech konfiguracji. Pakiet content-only wymaga bibliotek z manifestu; nie testowano jeszcze działania w Moodle.

### 8.1. Sprawdzenie rachunków

| Fikcyjne zadanie | Rozwiązanie |
| --- | --- |
| Jakie jest prawdopodobieństwo Aa lub aA w jednej próbie? | 1/4 + 1/4 = 1/2 = 50%. |
| Jakie jest prawdopodobieństwo dwóch wyników aa w dwóch niezależnych próbach? | 1/4 × 1/4 = 1/16 = 6,25%. |
| Jakie jest prawdopodobieństwo braku aa w dwóch niezależnych próbach? | 3/4 × 3/4 = 9/16 = 56,25%. |
| Jakie jest prawdopodobieństwo co najmniej jednego aa w dwóch próbach? | 1 − 9/16 = 7/16 = 43,75%. |

Nie zamieniamy tych wartości w indywidualne prawdopodobieństwo choroby; rachunki obowiązują tylko przy przyjętych założeniach modelu. Prowadzący prosi studenta o wyjaśnienie, skąd bierze się działanie na dopełnieniu zbioru. Odpowiedź nie wymaga wymieniania chorób ani analizowania historii rodzinnej.

## 9. Pracownia E — penetracja i ekspresywność w danych syntetycznych

[MedlinePlus – reduced penetrance and variable expressivity](https://medlineplus.gov/genetics/understanding/inheritance/penetranceexpressivity/) [9] rozróżnia występowanie cech u osób z wariantem od zróżnicowanego obrazu cech. W fikcyjnym modelu 100 obiektów oznaczono jako mające pewien genotyp. U 60 model przedstawia cechę w założonym okresie obserwacji. U 20 z tych 60 cechę oznaczono jako łagodniejszą. Odsetek obiektów z cechą wynosi w modelu 60%, a odsetek wariantu łagodniejszego wśród obiektów z cechą to 20/60, czyli około 33,3%. Jeżeli pytamy o udział tej łagodniejszej cechy w całej grupie, wynosi 20/100 = 20%. Różnica polega na wyborze mianownika.

Grupa porównuje dwa hipotetyczne raporty o tej samej proporcji osób z cechą, ale różnym wieku obserwacji. Nie stwierdza równoważności ryzyka u rzeczywistych osób, ponieważ wiek, sposób doboru próby, definicja fenotypu i kontekst mogą zmieniać interpretację. Wykonanie ćwiczenia nie uprawnia do porad reprodukcyjnych, decyzji genetycznych ani zmiany terapii.


## 10. Pracownia F — trzy wymiary wiarygodności testu

[MedlinePlus – ocena trafności i użyteczności testu](https://medlineplus.gov/genetics/understanding/testing/validtest/) [10] pozwala odróżnić trzy pytania, które w reklamie łatwo zlać w jedno. Trafność analityczna dotyczy poprawnego wykrywania oznaczanego wariantu, trafność kliniczna związku wyniku z określonym stanem zdrowia, a użyteczność kliniczna konsekwencji zastosowania wyniku w opiece. Nie są to synonimy. Uczestnicy przygotowują trzy kolorowe arkusze i na każdym wpisują inny rodzaj dowodu. W ćwiczeniu nie wykonuje się badania ani nie ocenia rzeczywistych ofert laboratoryjnych.

| Arkusz | Pytanie do źródła | Co pozostaje nierozstrzygnięte po samej odpowiedzi |
| --- | --- | --- |
| A | Czy w zadanym materiale metoda odróżnia wariant obecny od nieobecnego? | Czy w konkretnym wskazaniu wariant ma znaczenie kliniczne? |
| B | Czy wykazano związek określonej cechy genomowej z określonym wynikiem zdrowotnym? | Czy postępowanie oparte na wyniku przynosi korzyść? |
| C | Czy strategia wykorzystująca wynik poprawia istotne wyniki opieki w odpowiedniej populacji? | Czy korzyść dotyczy tej samej osoby, warunków i wskazania? |

Prowadzący rozdaje trzy fikcyjne streszczenia. Pierwsze opisuje zgodność oznaczeń w powtarzanych pomiarach. Drugie przedstawia badanie związku określonej cechy z zachorowaniem. Trzecie porównuje strategie postępowania w grupach o jasno zdefiniowanych kryteriach włączenia. Zadaniem jest przyporządkowanie streszczeń do arkuszy oraz zapisanie jednego pytania na temat ograniczeń każdego badania. Nie przyznajemy jakości badaniu tylko dlatego, że obejmowało dużą próbę. Interesuje nas również dobór osób, sposób porównania, brakujące obserwacje i rzeczywisty cel badania.

### 10.1. Rachunki na kartach z modelowymi mianownikami

Na karcie laboratoryjnej A widnieje 80 obiektów oznaczonych jako mające umowną cechę referencyjną. Metoda modelowa zgadza się z tym oznaczeniem u 76 z nich. Druga karta zawiera 120 obiektów bez cechy referencyjnej, wśród których metoda poprawnie rozpoznaje 114. Student oblicza 76/80 = 95% oraz 114/120 = 95%. Zgodność całkowita to (76 + 114)/200 = 95%. To dane umowne, nie parametry istniejącej metody i nie uzasadnienie zamówienia testu. W szczególności nie obliczamy prawdopodobieństwa konkretnej choroby u pacjenta na podstawie tych kart: przedmiotem porównania jest oznaczenie cechy, a nie stan chorobowy.

Następna karta pokazuje dwie hipotetyczne populacje. U 4 spośród 100 osób z grupy X i u 2 spośród 100 osób z grupy Y zaobserwowano w modelu pewien wynik w tym samym czasie. Różnica wynosi dwa punkty procentowe; iloraz proporcji to dwa. Samo hasło „dwukrotnie częściej” nie przekazuje wielkości różnicy, nie uwzględnia niepewności i nie dowodzi przyczynowości. Uczestnik formułuje jedno zdanie neutralne dla obu grup. Nie wolno przedstawiać tych liczb jako prognozy dla słuchacza kursu.

### 10.2. Dyskusja o ryzyku wielogenowym

W [słowniku NHGRI – Polygenic Risk Score](https://www.genome.gov/genetics-glossary/Polygenic-Risk-Score-PRS) [11] opisano wskaźnik wykorzystujący wiele informacji genomowych. Nie jest on wyczerpującą prognozą zdrowia. W fikcyjnym modelu dwa obiekty mają ten sam wynik wskaźnika, ale różny kontekst środowiskowy i wiek obserwacji. Student wyjaśnia, dlaczego samo porównanie wyniku nie pozwala obliczyć indywidualnego ryzyka. W dokumentacji zajęć odnotowuje populację, horyzont czasowy i brak informacji o dopasowaniu modelu. Nie wyprowadza rekomendacji suplementacyjnej ani rozpoznania z liczby podanej bez opisu metody.

## 11. Pracownia G — przekład wyniku na uczciwy komunikat

W poradnictwie genetycznym profesjonalny zespół pomaga zrozumieć możliwości, ograniczenia i następstwa badania. [CDC – Genetic Counseling](https://www.cdc.gov/genomics-and-health/counseling-testing/genetic-counseling.html) [12] opisuje zarówno wsparcie przed wyborem badania, jak i po uzyskaniu wyniku. Ten warsztat nie jest szkoleniem do samodzielnego poradnictwa genetycznego. Uczy natomiast przygotowania bezpiecznej rozmowy z osobą, która chce zrozumieć otrzymany dokument, i rozpoznawania granicy własnych kompetencji.

### 11.1. Sześć nowych kart komunikacyjnych

| Nr | Fikcyjna sytuacja | Oczekiwana odpowiedź i następny krok |
| --- | --- | --- |
| G1 | Raport marketingowy przedstawia wysoką zgodność techniczną jako dowód skuteczności diety. | Rozdzielić wykrywanie wariantu, jego związek z cechą i dowody korzyści ze strategii; nie rekomendować produktu. |
| G2 | Wskaźnik wielogenowy podano bez populacji odniesienia i okresu prognozy. | Zapisać oba braki, nie przekładać wyniku na rokowanie; zachęcić do omówienia z właściwym specjalistą. |
| G3 | Osoba żąda zapewnienia, że wynik ujemny wyklucza wszystkie rodzinne choroby. | Wyjaśnić zakres badania i granice wnioskowania oraz pozostawić ocenę dalszych wskazań zespołowi medycznemu. |
| G4 | Uczestnik chce przesłać otrzymany raport do grupowego komunikatora. | Nie przesyłać dokumentu; do zajęć użyć niepowiązanej karty syntetycznej, omówić prywatność. |
| G5 | Osoba obawia się, że niepewny wynik oznacza obowiązek powiadomienia wszystkich krewnych. | Nie stwierdzać takiego obowiązku na podstawie samego wyniku; omówić wątpliwość z uprawnionym zespołem, uszanować prywatność. |
| G6 | Raport podaje dwa różne wyniki z różnych laboratoriów, bez wskazania porównywalności metod. | Zachować oba dokumenty i ich daty oraz pytania o zakres; nie wybierać samodzielnie wyniku „prawdziwego”. |

W parach student A czyta kartę, student B odpowiada czterema krótkimi zdaniami: czego dotyczy wynik, czego nie wiemy, czego nie należy z niego wyprowadzać i jakie pytanie pozostawić kompetentnemu zespołowi. Obserwator odnotowuje, czy odpowiedź była zrozumiała bez odwoływania się do specjalistycznego słownictwa. Zamiana ról odbywa się z nową kartą; nie ujawniamy własnych historii rodzinnych. W rzeczywistej rozmowie należy respektować decyzję osoby o zakresie ujawnianych informacji, a nie wymuszać opowiadania o krewnych czy testach.

### 11.2. Formularz zakończenia stacji

- Identyfikator fikcyjnej karty i data zadania.
- Główne pytanie, na które miał odpowiadać dokument; dokładny opis zakresu i rodzaju wyniku.
- Jedno potwierdzone ograniczenie oraz jedna informacja potrzebna przed dalszą interpretacją.
- Neutralny komunikat dla osoby zainteresowanej, bez obietnicy efektu leczenia.
- Pytanie do właściwego specjalisty, bez wymogu udostępniania surowego pliku osobom postronnym.
- Oznaczenie „nie rozstrzygnięto” tam, gdzie brakuje dowodów.

Ocena 0–2 dla każdego z pięciu elementów: poprawność rozróżnienia trzech wymiarów, rachunki z właściwym mianownikiem, adekwatność języka, prywatność i granice kompetencji. Próg ćwiczeniowy 8/10 punktów, bez błędu krytycznego. Za krytyczne uznajemy zmianę postępowania medycznego zaleconą na podstawie karty fikcyjnej albo ujawnienie rzeczywistych danych. Po błędzie uczestnik powtarza zadanie na innej karcie, uzyskując informację zwrotną odnoszącą się do konkretnego zdania, nie do jego cech osobistych. To zaliczenie dydaktyczne, nie uprawnienie do wykonywania badań.


### 11.3. Powtórzenie przy ograniczonym czasie rozmowy

Na zakończenie prowadzący prosi o streszczenie karty G2 w ciągu pół minuty. Modelowa odpowiedź brzmi: „Ten dokument podaje wskaźnik, ale nie opisuje jego populacji odniesienia ani czasu prognozy. Nie wystarczy to do oceny ryzyka dla konkretnej osoby. Przygotujmy pytanie o te ograniczenia do osoby uprawnionej do interpretacji”. Następnie uczestnik dostaje informację, że poprzednie ustalenie było niepełne, i ma uzupełnić zapis, zamiast usuwać wcześniejszą adnotację. W ten sposób ćwiczy odpowiedzialne poprawianie dokumentacji bez fałszywego poczucia pewności.

## Bibliografia

1. National Human Genome Research Institute. Talking Glossary of Genetic Terms [Internet]. https://www.genome.gov/genetics-glossary
2. National Library of Medicine. What is epigenetics? [Internet]. https://medlineplus.gov/genetics/understanding/howgeneswork/epigenome/
3. Richards S, et al. Standards and guidelines for the interpretation of sequence variants. Genet Med. 2015;17:405–424. https://www.nature.com/articles/gim201530
4. National Library of Medicine. What do the results of genetic tests mean? [Internet]. https://www.medlineplus.gov/genetics/understanding/testing/interpretingresults/
5. National Library of Medicine. What are the risks and limitations of genetic testing? [Internet]. https://www.medlineplus.gov/genetics/understanding/testing/riskslimitations/
6. National Human Genome Research Institute. Direct-to-Consumer Genetic Testing FAQ for Healthcare Professionals [Internet]. https://www.genome.gov/For-Health-Professionals/Provider-Genomics-Education-Resources/Healthcare-Provider-Direct-to-Consumer-Genetic-Testing-FAQ
7. National Human Genome Research Institute. Privacy in Genomics [Internet]. https://www.genome.gov/about-genomics/policy-issues/Privacy

8. National Library of Medicine. [If a genetic disorder runs in my family, what are the chances that my children will have the condition?](https://medlineplus.gov/genetics/understanding/inheritance/riskassessment/), EN, dostęp 26.12.2026.
9. National Library of Medicine. [What are reduced penetrance and variable expressivity?](https://medlineplus.gov/genetics/understanding/inheritance/penetranceexpressivity/), EN, dostęp 26.12.2026.

10. National Library of Medicine. [How can I be sure a genetic test is valid and useful?](https://medlineplus.gov/genetics/understanding/testing/validtest/), EN, dostęp 26.12.2026.
11. National Human Genome Research Institute. [Polygenic Risk Score (PRS)](https://www.genome.gov/genetics-glossary/Polygenic-Risk-Score-PRS), EN, dostęp 26.12.2026.
12. Centers for Disease Control and Prevention. [Genetic Counseling](https://www.cdc.gov/genomics-and-health/counseling-testing/genetic-counseling.html), EN, dostęp 26.12.2026.

Źródła sprawdzono 24 i 26.12.2026. **Status:** opracowanie do recenzji genetyka medycznego, weryfikacji obowiązujących przepisów ochrony danych i próbnego importu Moodle. Nie analizowano rzeczywistych genomów.

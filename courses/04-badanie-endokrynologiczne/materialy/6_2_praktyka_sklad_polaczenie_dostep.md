# 6.2. 🧩 Pracownia formy złożonej: tożsamość elementu, połączenie, dostępna cecha i funkcja

Dobrowolne ćwiczenie uzupełniające do modułu 6, temat 6.2 w programie, który wymienia m.in. zagadnienie form wieloskładnikowych. Materiał dotyczy **wyłącznie ogólnych pojęć struktury i fikcyjnego papierowego modelu elementów układanki**. Nie opisuje rzeczywistych hormonów, konkretnych kompleksów biologicznych, próbek, metod laboratoryjnych, rozpoznania, leczenia, kryteriów ani wartości klinicznych. Nie proponuje przekształcenia ani badania żadnych substancji. Litery nie kodują nazw molekuł; nie przypisuje się im jednostek stężenia. Nie posługujemy się zdjęciami, sprzętem, materiałem ludzkim ani danymi osób.

## 🎯 Cztery odrębne właściwości

Zrozumienie, że obiekt może składać się z więcej niż jednego elementu, jeszcze nie pozwala określić jego funkcji. W ogólnej nauce o strukturze białek rozróżnia się poziomy opisu: tożsamość oraz organizację pojedynczych łańcuchów i sposób współdziałania podjednostek. W terminologii IUPAC *supramolecular assembly* dotyczy złożonych układów jednostek utrzymywanych przez oddziaływania międzycząsteczkowe; *molecular recognition* odnosi się do selektywnego oddziaływania partnerów. Te definicje przytaczamy jako kontekst naukowy. Nasza układanka nie jest modelowaniem konkretnego związku ani jego działania w organizmie, nie pozwala wnioskować o oddziaływaniach rzeczywistych molekuł. Kartonowe zaczepy nie odwzorowują wiązań chemicznych lub ich parametrów.

Przydatna umiejętność polega na odnoszeniu opisu do właściwego poziomu organizacji. Przyjrzymy się czterem odrębnym pytaniom S/P/D/F:

| Pole | Treść | Czego nie wolno wnioskować automatycznie |
|---|---|---|
| S — składnik | który element i która jego cecha pozostaje określona | że w złożeniu wciąż jest dostępna z każdej strony |
| P — połączenie | w jaki sposób elementy tworzą jeden układ | że dwa układy o takim samym składzie mają identyczne połączenie |
| D — dostępność | czy określony znak widoczny jest z zadanego kierunku lub bez rozdzielenia części | że brak widoczności znaku oznacza brak składnika |
| F — funkcja | czy układ odpowiada jawnie określonej regule fikcyjnej gry | że odpowiedź na jedną regułę przesądza odpowiedź na każdą inną |

W odróżnieniu od porównania puli i frakcji nie będziemy obliczać udziałów elementów, nie będziemy także używać liczby widocznych znaków jako miary czegokolwiek biologicznego. Najważniejszą czynnością jest **rozpoznanie rodzaju zmiany**: zmieniła się tożsamość elementu, jego relacja z partnerem, dostęp do znaku, czy wspólna funkcja określona dla konkretnego modelu? Te zmiany mogą wystąpić razem, ale żadna z nich nie jest mechanicznie równoznaczna z pozostałymi.

Na stole nie ma kart ani elementów fizycznych. Wszystkie konstrukcje są wyłącznie opisami symboli na papierze. W razie potrzeby można wybrać wariant tekstowy bez rozpoznawania kształtów i kolorów. 

## ✅ Przykład rozwiązany: katalog czterech wersji

W fikcyjnej bibliotece gier logicznych zarejestrowano kartę A, pokrywę B oraz kartę zastępczą C. A ma własny numer A i znak k na górnej powierzchni. B ma własny numer B, może w fabule gry sąsiadować z A albo przykryć jej znak k. C nosi znak k, ale jest innym elementem niż A. Umowna reguła funkcji F1 brzmi: „znak k na elemencie A jest widoczny od góry”. F2 brzmi: „A i B tworzą parę w określonym ułożeniu bocznym”. To dwie reguły gry, a nie funkcje biologiczne. Ich treść jest podana z góry; nie wymaga eksperymentu.

| Wersja | Elementy | Relacja | Dostępność k na A | F1 | F2 |
|---|---|---|---|---|---|
| V1 | A | bez partnera | tak | spełniona | nie |
| V2 | A, B | B obok A według reguły F2 | tak | spełniona | spełniona |
| V3 | A, B | B nad A, zakrywa k | nie | nie | nie |
| V4 | C, B | B obok C | k na C widoczny, A nie występuje | nie | nie |

Przejście V1→V2 nie wymaga zmiany samego składnika A. Dodano relację i nową właściwość układu względem F2. Przejście V2→V3 zmienia położenie partnera, dostępność k oraz spełnianie reguł. W V3 A pozostaje w katalogu i nadal ma swój znak. Stwierdzenie „nie widać k na A” nie oznacza „A zniknęło” ani „A straciło k”. Natomiast w V4 zmienia się tożsamość elementu; obecność znaku o tym samym wyglądzie nie wystarcza do przypisania go A. Tożsamość oceniana według katalogu zawiera więcej informacji niż sam znak.

Bibliotekarz chce zarejestrować V3 jako „A nie ma znaku”. Wersja sprostowania brzmi: „A jest obecne; według podanego opisu jego znak jest zakryty przez B. Reguła F1 nie jest spełniona w V3, choć znak pozostaje właściwością A”. Nie mamy potrzeby pytać o działanie rzeczywistego obiektu. Nie wykonujemy żadnego rozdzielania materiału ani pomiarów. Wszystkie właściwości zostają odczytane z zadanych danych.

![Cztery odrębne pytania o kartę A, partnera B, znak k oraz regułę fikcyjnej gry.](../assets/6_2_praktyka_mapa_sklad_polaczenie.svg)

```mermaid
flowchart TD
  A["Model papierowego katalogu"] --> S["S: element i tożsamość"]
  A --> P["P: relacja elementów"]
  A --> D["D: Dostępność znaku k"]
  A --> F["F: spełnienie konkretnej reguły"]
  S --> R["Oddzielnie opisz zmiany"]
  P --> R
  D --> R
  F --> R
```

Alternatywa: najpierw identyfikujemy element, następnie jego powiązania, potem opis dostępu do wskazanej cechy, a na końcu odczytujemy z danych, czy dana reguła gry jest spełniona. Każde pytanie zachowuje własny zakres.

## Stacja 1. Czy zmienia się element, czy układ?

Mamy cztery zadane karty A z odrębnymi wariantami opisu. A1: „element A z k, bez B”; A2: „element A z k, B obok”; A3: „element A z k, B zasłania k”; A4: „element A z zastępczym znakiem j, B obok”. Przyjmij reguły F1 i F2 z przykładu. Ułóż tabelę porównawczą zmian A1→A2, A2→A3, A2→A4. Dla każdej pary wypisz, co pozostaje identyczne, co się zmienia i których reguł dotyczy konkretna zmiana. A4 zachowuje identyfikator elementu, ale nie zachowuje znaku k. Nie utożsamiaj zmiany właściwości elementu ze zmianą jego identyfikatora.

Zdefiniuj dodatkową grę F3, w której liczy się obecność B po dowolnej stronie A, bez względu na znak. Odczytaj F3 w czterech zadanych wariantach. Następnie wyjaśnij, dlaczego jeden opis A3 może prawidłowo zawierać „nie spełnia F1” i „spełnia F3”. Użycie słowa „funkcja” musi wskazywać, o którą regułę chodzi.

## Stacja 2. Ta sama zawartość, różne relacje

Nowy katalog składa się z elementów U, V i W. Każdy zachowuje swój identyfikator. Znak r występuje na U. Definicje gier są podane wyłącznie symbolicznie:

- G1: U pozostaje bezpośrednio obok V;
- G2: r jest widoczny z góry;
- G3: W jest ustawiony ponad V.

Dane:

| Karta | Układ | Widoczność r |
|---|---|---|
| B1 | U obok V, W ponad V | tak |
| B2 | U obok W, V ponad W | tak |
| B3 | U obok V, W ponad U | nie |
| B4 | U obok V, W ponad V | nie podano |

Odczytaj osobno G1, G2, G3, korzystając wyłącznie z opisu. B4 wymaga jawnego odnotowania nieustalonego G2; nie należy kopiować widoczności z B1, nawet gdy zapis ogólnego układu jest podobny. Napisz dwa zdania o tym, czego sam skład zawartości nie rozstrzyga. Wybierz parę kart o tej samej odpowiedzi na G2, ale przeciwnych odpowiedziach na G1, i parę kart, która ma to samo G1, ale różne G2. Wyjaśnij, dlaczego nie wolno posługiwać się jednym ogólnym słowem „aktywne” bez nazwania reguły.

## Stacja 3. Znak nie należy do jednego elementu

W kolejnym fikcyjnym katalogu znak trójkąta znajduje się na D1 i D2, znak kwadratu na D3. Podana kategoria E oznacza dowolny element mający trójkąt, a identyfikator I oznacza wyłącznie D1. Zapis K1 stwierdza „widać trójkąt”. K2 mówi „widać trójkąt z identyfikatorem D2”. K3: „potwierdzono D1, znak zasłonięty”. K4: „rozpoznano kwadrat na D3”.

Przygotuj dla każdego opisu dwie odrębne noty: co wiadomo o kategorii E i co wiadomo o I. Nie dopowiadaj, że jakiś inny element na pewno nie istnieje w katalogu, jeśli karta mówi tylko o jednym widocznym elemencie. Dla K1 zaproponuj dwa różne modele treści zgodne z zapisem: trójkąt należy do D1 lub do D2. Dla K2 wykaż, że potwierdzono D2, ale sama obecność D2 nie rozstrzyga, czy D1 znajduje się poza opisem. Dla K3 odróżnij tożsamość wskazaną niezależnie w katalogu od informacji o znaku. Przygotuj krótkie wyjaśnienie dla czytelnika, dlaczego etykieta kategorii nie jest jednoznacznym identyfikatorem.

## Stacja 4. Powrót konfiguracji a historia elementu

Na czterech fikcyjnych kartach redakcji zapisano ten sam identyfikator A oraz wersje C1–C4:

| Karta | A ma znak | Partner | Dostęp do znaku A |
|---|---|---|---|
| C1 | k | brak | tak |
| C2 | k | B nad A | nie |
| C3 | k | brak | tak |
| C4 | j | brak | tak, lecz dotyczy j |

Porównaj kolejno C1→C2→C3→C4. Dla każdej zmiany rozróżnij konfigurację, właściwość wewnętrzną oraz widoczność określonego znaku. C1 i C3 mają taki sam zestaw cech zapisanych w tabeli, ale nie są tą samą kartą historii. Z samego zdania, że konfiguracja wróciła, nie wynika, że między C2 a C3 nie było innych stanów. Nie opisujemy sposobu dochodzenia do kolejnej konfiguracji. Jest to zadany ciąg tekstów, nie instrukcja wykonywania czynności fizycznych.

Napisz zdanie wyrażające różnicę między powrotem do opisanego ułożenia a zmianą znaku w C4. Następnie wyjaśnij, dlaczego „znak jest widoczny” w C3 i C4 nie oznacza spełnienia F1 w obu przypadkach. Wybierz najkrótszy opis, który nie traci informacji o tożsamości symbolu.

## Stacja 5. Recenzja dwóch modeli wspólnej funkcji

Fikcyjna gra Y posiada jedynie trzy elementy A, B, C. Reguła Y1 wymaga widocznego znaku k na A. Y2 wymaga relacji bocznej A–B. Y3 wymaga obu warunków Y1 i Y2, jednocześnie, dla tego samego modelu. Na karcie D1 A i B stoją obok, a k jest zakryte przez C. D2 ma A z k widocznym, B stoi w innym miejscu. D3 ma A i B obok oraz widoczne k. D4 podaje „Y2 potwierdzono; Y1 nie określono”. 

Rozwiąż dla każdej karty Y1, Y2 i Y3. Następnie oceń zdanie redaktora „D1 i D2 razem spełniają Y3”. Czy z dwóch różnych konfiguracji można stworzyć potwierdzenie wspólnej funkcji, która według definicji wymaga obu cech tego samego układu? Odpowiedz odnosząc się do dokładnej reguły. Na D4 wykaż różnicę między „Y3 nie spełniono” a „nie określono Y3”. 

Na koniec sporządź dwa opisy tego, co uzasadnia D3. Pierwszy ma dotyczyć tylko właściwości układu w granicach gry Y. Drugi ma ostrzegać przed przenoszeniem wniosków z papieru do rzeczywistego organizmu. Wyjaśnij, dlaczego obecność złożenia i jego funkcja nie są jednym terminem. Nie przypisuj literom żadnych rzeczywistych molekuł ani wartości.

## 🎮 Interaktywna pracownia i źródła

[H5P: mapa czterech pytań](../h5p/6_2_praktyka_mapa_sklad_polaczenie.h5p) — cztery hotspoty, cztery fazy, autorski GIF bez dźwięku oraz trzy pytania z feedbackiem. Pakiet utworzony zgodnie ze sprawdzonym lokalnym formatem, walidacja statyczna; działania w Moodle nie potwierdzono. Pełny równoważny opis tekstowy znajduje się w przykładzie, diagramie i kluczu. [Klucz do stacji](6_2_praktyka_sklad_polaczenie_dostep_klucz.md), [samotest 12 pytań](6_2_praktyka_sklad_polaczenie_dostep_samotest.md). Nie są elementem egzaminu ani systemu ocen.

🌍 IUPAC Gold Book, [supramolecular assembly](https://goldbook.iupac.org/terms/view/09576), [molecular recognition](https://goldbook.iupac.org/terms/view/08187/html), wyd. 5, EN; [OpenStax Biology 2e, 3.4 Proteins](https://openstax.org/books/biology-2e/pages/3-4-proteins), EN, ogólna struktura podjednostek. Zasady układanki nie pochodzą ze źródeł klinicznych.

- Khan Academy, [Overview of protein structure](https://www.khanacademy.org/science/biology/macromolecules/proteins-and-amino-acids/v/overview-of-protein-structure), EN, ogólne poziomy struktury; data niewskazana na stronie.
- Khan Academy, [Introducción a la estructura de las proteínas](https://es.khanacademy.org/v/overview-of-protein-structure), ES, wersja językowa tego samego filmu, nie odrębne świadectwo; data niewskazana.
- Khan Academy in Spanish, [Tertiary Structure of Proteins](https://www.youtube.com/watch?v=ezkh0HoqlKw), ES, metadane wskazują ok. 2015–2016, data dokładna niezidentyfikowana.
- Khan Academy, [Structure of proteins – Part 2](https://www.khanacademy.org/science/telengana-class-11-botany/xdc79b78835d064b7%3Abiomolecules/xdc79b78835d064b7%3Adifferent-types-of-biomolecules/v/structure-of-proteins-part-2), EN (kurs India/Telangana), data niewskazana, materiał o ogólnej strukturze.
- Zweryfikowano tytuły i opisy, nie oglądano nagrań. Nie potwierdzono licencji pozwalających kopiować filmy, zatem pozostają odsyłaczami. Własne wizualizacje przedstawiają jedynie abstrakcyjne karty, nie modele biologiczne.

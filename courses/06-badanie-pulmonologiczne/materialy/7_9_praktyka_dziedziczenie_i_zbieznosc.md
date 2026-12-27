# 7.9 — Ćwiczenie formujące: dziedziczenie znaku, utrata i zbieżność historii

Samodzielny nieoceniany materiał do rozdziału [Nowotwory układu oddechowego](../7_9_nowotwory_ukladu_oddechowego.md). Nie zastępuje części medycznej. Wykorzystujemy wyłącznie fikcyjne papierowe karty, odręczne znaki i dowolnie nazwane gałęzie; nie są to rzeczywiste dane biologiczne, geny, warianty, rodowody ludzi, wyniki badań, obrazy, wskazania do badań ani parametry kliniczne. Nie podejmujemy żadnych decyzji zdrowotnych. Nie wykonujemy procedur na osobach. Zagadnienie pomaga zrozumieć strukturę rozumowania o wspólnym pochodzeniu, nie interpretować konkretnych wyników.

## 🎯 Efekty

Po ćwiczeniu potrafisz:
- odróżniać znak wspólny dla potomków od znaku rzeczywiście pochodzącego z jednego zdarzenia;
- czytać drzewo z jawnym korzeniem i wykazać, dlaczego obrót gałęzi na rysunku nie zmienia historii;
- rozpoznawać zgodność znaków z założeniem pojedynczego przyrostu i braku utraty;
- wskazywać dwa możliwe wyjaśnienia konfliktu między znakami i rozumieć zależność wniosku od założeń;
- zapisywać pola nieznane jako nieznane oraz wykazać, kiedy wspólny znak obejmuje jedynie zbiór obserwowanych kart.

## 1. Od różnorodności do modelu historii

W biologii historia populacji elementów może być rozgałęziona. Podstawowe pojęcia wspólnego pochodzenia i zbieżnego podobieństwa stosuje się w różnych dziedzinach biologii. Praca Jamal-Hanjani i współautorów z 2017 r. w programie TRACERx pokazała znaczenie różnorodności wewnątrznowotworowej w badaniach nad ewolucyjną historią nowotworów płuca. To kontekst naukowy tematu; w niniejszym materiale nie przytaczamy konkretnych danych, metod pomiarowych ani rezultatów klinicznych tej pracy. Model kart jest niezależnym dydaktycznym uproszczeniem.

Przygotuj cztery do pięciu papierowych kartek nazwanych A, B, C, D, ewentualnie E. Każda ma pola P, Q, R, S, T, w które wpisujemy 0 (znak nieobecny), 1 (znak obecny), ? (brak informacji). Znak nie jest genem ani wynikiem pomiaru, lecz własnością fikcyjnej karty. Wyobrażamy sobie, że przy każdym rozgałęzieniu powstają kopie kart, które mogą zachowywać lub zmieniać znaki zgodnie z przyjętymi regułami.

**Model idealny** dla pierwszych zadań zakłada:
1. korzeń O ma początki wszystkich znaków równe zero;
2. każdy typ znaku może zostać dodany najwyżej jeden raz w całym drzewie;
3. po dodaniu znak jest dziedziczony przez wszystkie potomne karty;
4. znak nie znika;
5. drzewo ma jeden korzeń i nie ma łączenia dwóch gałęzi.

Założenia są częścią umowy ćwiczenia, nie uniwersalnym opisem rzeczywistości. W tym modelu znak obecny w kilku kartach końcowych jest śladem jednego przyrostu w ich wspólnej historii. Nosiciele konkretnego znaku tworzą zbiór potomków odpowiedniego miejsca drzewa (w obrębie obserwowanych kart). Dwa takie miejsca są na tej samej drodze w dół od korzenia albo w rozłącznych odgałęzieniach. Jeśli ich zbiory się przecinają, jeden musi zawierać drugi. Jeżeli występują trzy końcowe karty o układach P/Q wynoszących 11, 10, 01, to ani jeden zbiór nie zawiera drugiego, ani nie są rozłączne. Nie da się pogodzić tych dwóch znaków z idealnym modelem przy dokładnie ustalonych stanach i założeniu korzenia 00.

Można jednak zastanowić się nad inną historią, jeżeli jawnie rozluźnimy reguły. Dwa podobne znaki mogą powstać niezależnie (w analogii: dwa osobne użycia tego samego stempla). Możliwy jest też wspólny początek, po którym jedna z linii traci znak. Nie wolno na podstawie samej sprzeczności z modelem idealnym automatycznie rozstrzygać, że zdarzyło się jedno konkretne zjawisko. Wybór między alternatywami wymaga dodatkowego uzasadnienia. W ćwiczeniach liczymy zdarzenia tylko dla porównania jawnie zapisanych wersji; mniejsza liczba zdarzeń to prostota opisu, nie dowód prawdziwości.

## 2. Rozwiązany przykład W

Karty pokazują poniższe stany. Korzeń nie posiada żadnego znaku.

| Karta | P | Q | R | S |
|---|---:|---:|---:|---:|
| A | 1 | 1 | 0 | 1 |
| B | 1 | 1 | 0 | 0 |
| C | 1 | 0 | 1 | 0 |
| D | 1 | 0 | 1 | 0 |

Najpierw wypisujemy nosicieli: P = ABCD; Q = AB; R = CD; S = A. Q i R są rozłączne; S zawiera się w Q, a oba wraz z S zawierają się w P. Nie występuje konflikt zbiorów. Możemy zatem zbudować historię idealną: P przed wspólnym rozgałęzieniem wszystkich czterech znanych kart, Q w odgałęzieniu AB, R w odgałęzieniu CD, S w końcowej linii A. Każdy znak został dodany raz i nie znika.

```mermaid
flowchart TD
 O["Korzeń O: brak znaków"] --> P["Dodanie P"]
 P --> Q["Dodanie Q"]
 P --> R["Dodanie R"]
 Q --> A["A: P,Q,S (dodano S)"]
 Q --> B["B: P,Q"]
 R --> C["C: P,R"]
 R --> D["D: P,R"]
```

Alternatywa: wszystkie cztery karty mają P; A i B dzielą Q, C i D dzielą R, a S występuje tylko w A. Obrócenie prawej i lewej gałęzi, tak aby D widniała po lewej, nie zmienia zależności pochodzenia. Pozycja kart na stronie nie jest chronologią. Nie podano długości etapów ani wieku kart.

![Rodowód przykładu W: wspólne P, rozgałęzienie Q/R, osobne S, a obok konflikt Q obejmującego AB i R obejmującego AC.](7_9_praktyka_dziedziczenie_i_zbieznosc.svg)

Dwie karty końcowe C i D mają identyczne znaki. Model dopuszcza zarówno bardzo niedawne rozgałęzienie, jak i dłuższe etapy bez pojawienia znaku: sama identyczność przedstawionej tabeli nie pozwala obliczyć czasu. Nie rozstrzygamy też, że P powstał przed wszystkimi innymi kartami, których nigdy nie obserwowano. Mówimy, że P jest na wspólnym odcinku dla czterech przedstawionych końców w zbudowanej historii.

## 3. Cztery stacje papierowe

Nie dopisuj stanów spoza tabeli. Używaj rysunków, zbiorów oraz opisów zdarzeń. Każdą odpowiedź uzasadnij, a w razie niezgodności rozdziel pytanie „czy istnieje historia zgodna z regułami?” od „czy jest ona jedyna?”.

### A — Zagnieżdżenie i różna informacyjność znaków

| Karta | P | Q | R | S | T |
|---|---:|---:|---:|---:|---:|
| A | 1 | 1 | 1 | 0 | 0 |
| B | 1 | 1 | 0 | 0 | 0 |
| C | 1 | 0 | 0 | 1 | 1 |
| D | 1 | 0 | 0 | 1 | 1 |
| E | 1 | 0 | 0 | 0 | 0 |

1. Wypisz zbiory nosicieli pięciu znaków. Rozdziel wspólny dla wszystkich, wspólny dla części, prywatny dla jednej karty oraz dwa znaki mające ten sam zbiór.
2. Dla par Q/R, Q/S i S/T określ relację: właściwe zawieranie, rozłączność, równość lub konflikt. Pokaż to za pomocą liter kart zamiast samych nazw relacji.
3. Zbuduj zgodne drzewo idealne, w którym korzeń O nie ma znaków. Na rysunku zaznacz miejsce dodania każdego znaku, w tym E bez dalszego przyrostu po P.
4. Czy S i T powstały w określonej kolejności, skoro C i D mają oba znaki? Narysuj dwie wersje różniące się kolejnością tych zdarzeń i wskaż, dlaczego odczyty obu są jednakowe.
5. Czy zamiana miejsc A i B po obu stronach węzła Q zmienia wspólne pochodzenie A i C? Uzasadnij, odwołując się do miejsca wspólnego rozgałęzienia.
6. Zapisz, jakie wnioskowanie jest możliwe o karcie F, której nie uwzględniono w tabeli. Rozważ odrębnie wersję, w której F odłącza się przed P, oraz wersję, w której powstaje po Q. Nie przypisuj F stanu bez nowych danych.

### B — Konflikt i dwa możliwe wyjaśnienia

| Karta | P | Q | R |
|---|---:|---:|---:|
| A | 1 | 1 | 1 |
| B | 1 | 1 | 0 |
| C | 1 | 0 | 1 |
| D | 1 | 0 | 0 |

1. Wypisz nosicieli Q i R. Znajdź w tabeli końcowe karty wspólne oraz należące wyłącznie do jednego zbioru; wykaż konflikt modelu idealnego.
2. Zachowaj Q jako przyrost na gałęzi AB i P na wspólnej drodze. Przyzwól na dwa niezależne pojawienia R, bez utraty. Narysuj historię i sprawdź każdy wiersz.
3. Nadal zachowaj Q na gałęzi AB, ale R dodaj przed rozgałęzieniem wszystkich czterech kart. Zezwól na utratę R przy B i D. Sprawdź każdy wiersz i policz liczbę zdarzeń R.
4. Porównaj historie z zadań 2 i 3: co zostało zmienione względem idealnych reguł, ile zdarzeń R zapisano i jakie dodatkowe ślady pozwoliłyby je odróżnić w papierowym archiwum?
5. Odwróć rolę Q i R: skonstruuj historię, w której R pojawia się raz na gałęzi AC, a Q dwukrotnie na osobnych końcach A i B. Czy tabela ulega zmianie? Czy miejsce wspólnego przodka A i B jest wtedy takie samo jak w zadaniu 2?
6. Wyjaśnij, dlaczego stwierdzenie „R musiał pojawić się dwa razy” jest zbyt mocne. Przygotuj precyzyjne zdanie o sprzeczności idealnego modelu, a nie o konkretnym prawdziwym przebiegu.

### C — Brakująca karta informacji i możliwość uzupełnienia

| Karta | P | Q | R |
|---|---:|---:|---:|
| A | 1 | 1 | 1 |
| B | 1 | 1 | ? |
| C | 1 | 0 | 1 |
| D | 1 | 0 | 0 |

Pole ? nie jest zerem. Nie wiemy, czy w papierowym archiwum stan R na B jest obecny czy nieobecny.

1. Wypełnij dwie odrębne hipotezy stanu R dla B: 0 i 1. Zapisz oba zbiory nosicieli R, bez zmieniania innych pól.
2. Dla każdej pełnej tabeli sprawdź relację Q/R, stosując wcześniej ustalone założenia idealnego modelu.
3. Jeśli istnieje zgodne uzupełnienie, narysuj jego drzewo. Pokaż w szczególności, na której gałęzi można dodać Q i na której R.
4. Czy wniosek „stan R w B musi wynosić 1” jest prawdziwy bez żadnych założeń? Wskaż jawnie, że niepełne dane dopuszczają także wersję z inną historią (jak w stacji B), jeśli zmienimy reguły.
5. Rozważ dodatkową niepewność: R dla C również zostaje zasłonięte. Wypisz wszystkie cztery uzupełnienia pary (B,C). Sprawdź, które są zgodne z modelem idealnym.
6. Zapisz krótki wniosek dla osoby czytającej kopertę. Oddziel obserwowane symbole od uzupełnienia wynikającego z modelu. Nie zastępuj nieznanych pól pewnym stanem bez dowodu.

### D — Pień obserwowanych kart nie jest całym rodowodem

Zachowaj W, ale dodaj informację, że w archiwum jest jeszcze niewidoczna karta E. Znamy jedynie jej stan Q równy zero i R równy zero. P jest zasłonięty, S również. Drzewo ma nadal ten sam korzeń O.

1. Zaproponuj historię, w której E oddziela się przed P. Wpisz jej P i S zgodnie z idealnymi regułami, przyjmując, że nie dodano jej dalszych znaków.
2. Zaproponuj historię, w której E oddziela się po P, ale przed Q oraz R. Jakie będą P i S w tej konstrukcji? Czy obie historie zgadzają się z obserwowanymi czterema kartami i informacją o E?
3. Porównaj zdanie „P jest wspólne dla A–D” ze zdaniem „P jest wspólne dla A–E”. Które można uznać za odczyt danych? Które jest hipotezą wymagającą dalszej informacji?
4. Rozważ teraz, że R i Q z E nadal są zerami, ale dodatkowy odczyt P z E wynosi 1. Czy w założonym modelu E musi odłączyć się po dodaniu P? Jaką część drzewa nadal można zmieniać bez wpływu na znane stany?
5. Jeśli odczyt S z E wynosi 1, przy zachowaniu S pierwotnie tylko w A, oceń zbiory S i Q przy P = 1. Czy nadal zgodne są idealne założenia? Wskaż trzy potrzebne karty dokumentujące ewentualny konflikt.
6. Napisz dwa zdania podsumowujące różnicę między zakresem obserwacji a zakresem historii. Wyjaśnij także, dlaczego nie wolno utożsamiać ukrytej karty z kartą pozbawioną wszystkich cech.

## 4. Materiały

🧩 [H5P: mapa dziedziczenia i zbieżności](../h5p/7_9_praktyka_dziedziczenie_i_zbieznosc.h5p): cztery hotspoty, cztery przewijane fazy, własny czteroklatkowy GIF 300 × 160 (1,8 sekundy na klatkę, niezapętlony), trzy pytania z informacją zwrotną oraz alternatywa tekstowa. Model można odtworzyć bez animacji z tabel i Mermaid. Walidacja statyczna pakietu, bez importu i testowania renderu Moodle.

[Klucz i rubryka samooceny](7_9_praktyka_dziedziczenie_i_zbieznosc_klucz.md); [12 pytań nieocenianego samosprawdzenia](7_9_praktyka_dziedziczenie_i_zbieznosc_samosprawdzenie.gift).

### Źródła i materiały multimedialne

- Jamal-Hanjani i wsp., 2017, [Tracking the Evolution of Non-Small-Cell Lung Cancer](https://pubmed.ncbi.nlm.nih.gov/28445112/), EN, TRACERx, Wielka Brytania, praca pierwotna; publiczny abstrakt służy wyłącznie jako kontekst naukowy różnorodności.
- OpenStax, [Biology 2e, 20.2 Determining Evolutionary Relationships](https://openstax.org/books/biology-2e/pages/20-2-determining-evolutionary-relationships), EN, USA, dostęp publiczny; podstawowe pojęcia wspólnej historii i cech pojawiających się niezależnie.
- Biol-Chem z Bobrem, [Matura z biologii – drzewa filogenetyczne](https://www.youtube.com/watch?v=o-7CaUOysv0), 2024-06-06, PL; ćwiczenie słownictwa związanego z odczytem diagramu, materiał niezależny, nie oficjalny klucz CKE.
- Con Bota y Bata, [Cómo leer árboles filogenéticos y por qué las gallinas son dinosaurios](https://www.youtube.com/watch?v=PDm6ivZ0ev8), 2022-10-17, ES; według metadanych węzeł i wspólne pochodzenie.
- Amoeba Sisters, [Intro to Cladograms and Phylogenetic Trees](https://www.youtube.com/watch?v=cIQobFHFwcM), EN, opublikowany w 2025 według indeksu; omówienie wspólnych cech i kladogramów.

Weryfikacja 27.12.2026: publiczne strony, tytuły i opisy filmów, nie odtwarzano nagrań. Dokładna data ostatniego filmu, dostępność napisów, prawa do ponownego użycia i dostęp w poszczególnych regionach niepotwierdzone. Nie kopiujemy żadnego filmu, obrazu ani muzyki. Diagramy przygotowano samodzielnie; nie opisują klinicznych przypadków.

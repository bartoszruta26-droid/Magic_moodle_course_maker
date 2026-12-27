# 4.12. Praktyka formująca: własna średnia, reszty i stopnie swobody

🧩 **Moduł 4, temat 4.12.** Niezależny materiał do samodzielnej pracy, nieoceniany, bez progu zaliczenia. Uczymy się algebraicznej zależności między liczbami w fikcyjnej papierowej kartotece, gdy od każdej liczby odejmuje się średnią tego samego zestawu. Nie są to dane medyczne, laboratoryjne, parametry kliniczne, rzeczywiste odczyty, wyniki pomiarów, normy ani informacje o ludziach. Nie planujemy badań, nie szacujemy parametrów rzeczywistej populacji, nie uczymy testów statystycznych, kontroli aparatury, poprawiania wyników lub podejmowania decyzji zdrowotnych. Wyrazy „reszta”, „średnia” i „stopnie swobody” mają tu ścisłe znaczenie algebraiczne.

**Czas orientacyjny 150 minut**, w tym 105 minut pięciu praktycznych stacji. Wystarczą wszystkie widoczne karty, kartka i ołówek. [Klucz do samodzielnej pracy](4_12_praktyka_centrowanie_swoboda_klucz.md), [12 pytań samosprawdzenia](4_12_praktyka_centrowanie_swoboda.gift).

## 🎯 Oczekiwane efekty
- Rozróżniam odchylenia od stałego zewnętrznego odniesienia i reszty względem średniej wyliczonej z tej samej listy.
- Wyprowadzam tożsamość sumy reszt bez informacji o mechanizmie powstania liczb.
- Wykazuję, dlaczego n pól nie oznacza n swobodnie zmienianych wartości po nałożeniu jawnego ograniczenia algebraicznego.
- Rozpoznaję, że powtórzenie tej samej równości nie zmniejsza liczby stopni swobody po raz drugi.
- Rozróżniam centrowanie wspólne i oddzielne oraz zachowuję potrzebne informacje o poziomie pierwotnego zestawu.

## 1. Dwie różne definicje odniesienia
Niech x1,…,xn będzie dowolną niepustą listą n liczb rzeczywistych, zapisanych na papierowych kartach fikcyjnego katalogu. Długość listy jest znana i stała w granicach pojedynczego zadania. Nie zakładamy losowości, mierzenia czegokolwiek, określonej dokładności ani niezależności probabilistycznej. Jeżeli autor katalogu podaje stałą k, możemy wyznaczyć różnice d_i=x_i−k. Wtedy ich suma wynosi suma x_i minus n razy k. To wyrażenie może mieć dowolny znak, a jego wartość zero wystąpi wtedy, gdy k równa się średniej listy. Nie podano tu obowiązku, aby suma różnic była zerem.

Inna operacja to obliczenie średniej m z całej tej samej listy, m=(x1+…+xn)/n, a następnie odjęcie m od każdej liczby. Definiujemy r_i=x_i−m. Suma r_i to suma x_i minus n·m. Ponieważ średnia m została zdefiniowana przez sumę tych samych liczb, n·m jest właśnie tą sumą. Otrzymujemy zatem r1+…+rn=0. To tożsamość wynikająca z definicji, nie niezależne świadectwo poprawności kart, brak błędów, zgodność z zewnętrznym odniesieniem ani dowód losowości.

Istotne jest słowo „ta sama”. Średnia obliczona z innej listy, nawet opisanej podobną nazwą, nie musi powodować zerowej sumy reszt w aktualnej liście. Średnia wyznaczona z listy przed rozszerzeniem również może różnić się od średniej nowej listy. W dokumentacji matematycznej zapisujemy oddzielnie zakres źródła średniej i zakres odchyleń. W tym ćwiczeniu nie wykonujemy żadnych rzeczywistych korekt ani kalibracji.

Rozważmy teraz same wycentrowane reszty. Jeżeli znane są pierwsze n−1 wartości, ostatnia jest określona jako minus suma wcześniejszych. Wybrać można jednak dowolne n−1 współrzędnych; ostatnia nie musi być ostatnią w kolejności katalogowej. Każde pojedyncze pole da się wyznaczyć algebraicznie z wszystkich pozostałych, jeżeli wiadomo, że lista zawiera dokładne reszty względem własnej średniej. Nie dotyczy to dowolnych brakujących pierwotnych liczb ani sytuacji, w której zapis fragmentu nie jest pełną listą.

Mówimy, że przestrzeń takich wektorów reszt ma n−1 algebraicznych stopni swobody: n współrzędnych ogranicza jedna niezależna równość liniowa. Jest to pojęcie liczby swobodnych współrzędnych w danym modelu. Nie mówi o statystycznej niezależności empirycznych obserwacji, ich wariancji, liczbie pomiarów medycznych czy jakości modelu. Gdy n=1, reszta jest zawsze zerowa, więc w tym algebraicznym sensie ma zero stopni swobody; pierwotna liczba może być jednak dowolna. Gdy n=0, średnia nie jest zdefiniowana, więc nie stosujemy formuły n−1.

Jeśli centrowanie odbywa się w dwóch rozłącznych, niepustych grupach, otrzymujemy dwie równości: suma reszt w każdej grupie jest zerem. Przy n1 i n2 współrzędnych zostaje (n1−1)+(n2−1)=n1+n2−2 swobodnych współrzędnych. Suma obu równości mówi dodatkowo, że globalna suma jest zerem, ale to nie jest trzecie niezależne ograniczenie. Wynika już z dwóch pierwszych. Nie liczymy liczby napisanych zdań, tylko rzeczywiście niezależne algebraiczne relacje. Pusta grupa nie ma własnej średniej, więc nie można przypisać jej tej równości.

| Kod | Znaczenie przyjęte w ćwiczeniu |
|---|---|
| X | pierwotna lista zachowana w całości |
| K | niezależnie zadane stałe odniesienie |
| M | średnia wyliczona z dokładnie oznaczonej listy |
| R | reszty względem M tej samej listy |
| D | różnice względem K |
| G | oddzielne niepuste grupy z własnymi M |

Nie używamy reguły n−1 jako uniwersalnej instrukcji statystycznej. W innych kontekstach istnieją inne rodzaje ograniczeń i inne definicje stopni swobody; nasze zadanie dotyczy wyłącznie powyższych tożsamości. W odróżnieniu od sprawdzania reszt względem podanych wcześniej przewidywań tutaj zero sumy wynika automatycznie z definicji odniesienia, nie z dobrej jakości dopasowania. Nie porównujemy rozproszenia, wag, kowariancji, odchyleń standardowych ani nie próbujemy korygować brakujących rzeczywistych wartości.

## 2. Rozwiązany przykład
Karty X=(2,6,10), zewnętrzne K=4. D=(−2,2,6), suma D=6. Własna średnia M=6, R=(−4,0,4), suma R=0. Lista ma trzy reszty, ale ich wzajemne zależności w przyjętym modelu wyznacza jedna równość, więc dowolne dwie określają trzecią. Jeżeli znamy tylko R1=−4 i R2=0, R3=4 wynika z definicji pełnej listy. Nie uzyskamy z tych dwóch reszt pierwotnych wartości X bez dodatkowej informacji o M.

Druga hipotetyczna lista Y=(12,16,20) ma M=16 i identyczne R=(−4,0,4). Z wycentrowanych reszt nie można rozstrzygnąć, czy pierwotną listą było X czy Y. Wystarczy podać średnią tych samych kart i ich identyfikatory, aby każdą pierwotną liczbę wyznaczyć jako m+r_i. To algebraiczny zapis odwrotny w fikcyjnym modelu, nie odtwarzanie rzeczywistych braków w dokumentacji. Zachowanie średniej wraz z resztami jest istotą tej reprezentacji: sama lista reszt opisuje położenia względne wobec własnego środka, bez wspólnego poziomu.

![Średnia własna i dwa rodzaje odchyleń](../assets/4_12_praktyka_centrowanie_swoboda.svg)
Własna infografika. Alternatywa: lista 2,6,10; odniesienie K=4 daje D −2,2,6 o sumie 6; M=6 daje R −4,0,4 o sumie 0; przesunięcie listy o 10 daje te same R, inne M. Dwie dowolne reszty przy dokładnym ograniczeniu wyznaczają trzecią.

```mermaid
flowchart TD
 A["📄 Pełna lista X"] --> K["Zewnętrzne K"]
 A --> M["Własna średnia M"]
 K --> D["D = X minus K"]
 M --> R["R = X minus M"]
 D --> X1["Suma nie musi wynosić zero"]
 R --> X2["Suma = 0 z definicji"]
 X2 --> Y["n pól, n−1 swobodnych współrzędnych"]
```
Tekstowo: odniesienie zewnętrzne nie nakłada tej samej tożsamości co średnia własna. Zerowa suma R jest ograniczeniem algebraicznym; nie dowodzi poprawności źródła.

## 🧩 3. Pięć stacji praktycznych

### A. Stałe odniesienie kontra średnia własna (20 minut)
| Karta | X | K |
|---|---|---:|
| A1 | (3,6,9) | 4 |
| A2 | (4,4,10) | 8 |
| A3 | (−4,0,4) | 0 |
| A4 | (7) | 1 |

Dla każdej wyznacz M i D oraz R, zachowując znaki i kolejność. Podaj sumę D i sumę R. Zaznacz, gdzie suma D przypadkowo w tym zestawieniu również wynosi zero, i wyjaśnij dlaczego nie jest to tożsamość dla każdej możliwej listy X. W A4 porównaj jedyną resztę z jedyną różnicą względem K. Własna średnia jednopolowej listy jest dokładnie jej jedyną liczbą, więc R nie zależy od jej poziomu.

Zbuduj jeszcze dwie własne listy trzech liczb, takie że w obu K=5, ale suma D ma różny znak. Dla każdej porównaj R. Nie należy traktować dodatniego znaku jako poprawy ani ujemnego jako szkody. To jedynie różnice liczb względem umownie zadanego odniesienia. Zapisz własnymi słowami, kiedy zero jest skutkiem definicji, a kiedy szczególną cechą wprowadzonego zestawu.

### B. Swobodne współrzędne i zakres informacji (20 minut)
| Karta | Definicja | Znane pola |
|---|---|---|
| B1 | dokładne R dla pełnej trójki | r1=−3, r2=5 |
| B2 | dokładne R dla pełnej czwórki | r2=1, r3=−2, r4=4 |
| B3 | D względem stałego K=2, pełna trójka | d1=−1, d2=3 |
| B4 | fragment R, nieznana długość pełnej listy | r1=−3, r2=5 |

Wyznacz brakujące pole B1 i B2 z jawnej tożsamości, zaznaczając, że dowolny wybór n−1 pól wystarcza do wyznaczenia ostatniego. W B3 podaj dwa możliwe d3 zgodne ze znanymi różnicami, aby pokazać brak tej samej tożsamości. Nie zakładaj, że K jest średnią nieznanej pełnej X. W B4 pokaż dwa możliwe pełne wektory R o różnych długościach zgodne ze znanym fragmentem. Nie obliczaj automatycznie „ostatniej” reszty, gdy nie wiadomo, czy lista ma tylko trzy pozycje.

Zaznacz w tabeli „pole wynikające algebraicznie z umowy” i „pole faktycznie zapisane”. Obliczona brakująca reszta w konkretnym zadaniu nie jest informacją o rzeczywistej karcie ani powodem, by zastąpić istniejący oryginalny zapis. W przypadku niepełnej umowy pozostaw pytanie nierozstrzygnięte. Celem stacji nie jest wykrywanie, umiejscawianie ani naprawianie błędów; chodzi o zakres tożsamości.

### C. Utrata wspólnego poziomu (20 minut)
Lista C1=(1,3,8), C2=(11,13,18), C3=(−4,−2,3). Wyznacz M i R dla każdej. Czy trzy listy mają te same reszty, choć ich średnie się różnią? Zapisz ogólną zależność między R dla X i dla X+t, gdzie t oznacza dodanie tej samej liczby do każdej pozycji. Wyjaśnij, dlaczego to nie dowodzi równoważności pierwotnych list dla innych pytań.

Dla znanych reszt R=(−2,1,1) odtwórz dwie hipotetyczne listy odpowiadające różnym M, na przykład M=0 i M=5. Następnie dla M=2 podaj jedyną listę zgodną z pełną informacją R i M. Zapisz, które pola pozwalają odtworzyć położenia pierwotne w tej jawnej reprezentacji. Jeśli znasz jedynie R, nie dopisuj brakującej M w postaci arbitralnego zera; jeśli wybierasz M w przykładzie hipotetycznym, oznacz to jawnie.

W ostatniej części porównaj liczbę algebraicznych stopni swobody dla R i dla kompletnej pary (M,R). Wykaż, że R ma n−1 współrzędnych swobodnych, lecz dodatkowa niezależna liczba M przywraca możliwość opisu dowolnej pierwotnej n-elementowej listy. Nie znikają „prawdziwe obserwacje”; zmieniono reprezentację i zdecydowano, czy zachować wspólny poziom.

### D. Jedna średnia czy dwie (20 minut)
Grupa P=(2,4,6), grupa Q=(8,10,12). Ustal najpierw wspólną średnią wszystkich sześciu liczb i wspólne reszty. Oblicz sumę reszt w P oraz Q oddzielnie i łącznie. Następnie oblicz oddzielne średnie P i Q oraz reszty względem własnych środków. Zapisz obie równości zerowych sum, a także wynikającą z nich równość dla całej listy. Porównaj liczbę algebraicznych stopni swobody w przypadku jednej wspólnej średniej i dwóch oddzielnych średnich. Nie oznacza to, że liczba kart w grupach uległa zmianie; zmieniła się liczba jawnych ograniczeń dotyczących reprezentacji.

Przepisz w fikcyjnym rejestrze trzy zdania: „R-P sumuje się do zera”, „R-Q sumuje się do zera”, „R-P i R-Q łącznie sumują się do zera”. Czy to trzy niezależne równości? Uzasadnij przez dodanie pierwszych dwóch. Następnie pokaż przykładową listę z zerową sumą globalną, lecz niezerowymi sumami grup: skorzystaj z reszt wspólnych lub własnego przykładu. Nie zamieniaj globalnej tożsamości w dowód dwóch tożsamości lokalnych.

### E. Niezależne i nadmiarowe ograniczenia (25 minut)
W papierowym formularzu są cztery liczby r1,r2,r3,r4. Reguła E1 wymaga sumy wszystkich równej zero. Reguła E2 zapisuje tę samą równość drugi raz jako dwa razy sumę równą zero. Reguła E3 wymaga dodatkowo, aby r1+r2=0. Przy E1 i E2 wybierz dowolne trzy współrzędne, następnie wyznacz czwartą. Wyjaśnij, dlaczego E2 nie zmniejszyła liczby swobodnych współrzędnych. Przy dodatkowej E3 wyznacz r2 z r1, a r4 z r3; otrzymasz dwa swobodne pola. Napisz, w jaki sposób z E1 i E3 wynika r3+r4=0.

Dla r1=4 i r3=7 skonstruuj wszystkie potrzebne pozostałe pola zgodnie z E1 i E3. Podaj też przykład spełniający wyłącznie E1, ale niespełniający E3. Nie jest to ćwiczenie o liczbie nieznanych w rzeczywistych danych; jest to jawny model równań z arbitralnymi wartościami.

Na zakończenie wyprowadź ogólną tożsamość sumy R względem własnej M w dwóch wierszach rachunku, a następnie zredaguj krótkie zdanie podsumowania: liczba n−1 opisuje określoną zależność algebraiczną, nie liczbę „wiarygodnych odczytów”, nie jakość źródła ani statystyczną niezależność. Jeżeli brakuje zakresu listy, definicji odniesienia lub informacji o dodatkowych ograniczeniach, nie stosuj tej liczby automatycznie.

## 4. 📚 Lektury i media
Źródła matematyczne, wyłącznie pojęcia: [KU Leuven — Statistics IV, one-way ANOVA](https://ppw-okpiv.pages.gitlab.kuleuven.be/education/statisticsiv/chapter1.html), fragment dotyczący tożsamości sumy reszt oraz n−1; [UC Davis — Applied Statistics, chapter ANOVA](https://psfaculty.plantsciences.ucdavis.edu/PLS120/PLS120Book/docs/chAnova.html), geometryczna interpretacja wymiaru przestrzeni reszt; [University of Edinburgh — Basic Statistics](https://www.ed.ac.uk/files/atoms/files/lecture_4_handout_-_statistical_inference_0.pdf#page=45), fragment o algebraicznej sumie odchyleń od średniej. Nie wykorzystujemy opisanych procedur wnioskowania czy przykładów empirycznych. Nasze listy i umowy są autorskie.

Media, metadane odszukane 27.12.2026, bez odtwarzania i bez kopiowania:
- [Degrees of Freedom, Actually Explained](https://www.youtube.com/watch?v=VDlnuO96p58), cykl The Geometry of Statistics, ok. 2025, EN; autor i licencja niepotwierdzeni. Kontekst dekompozycji średniej i reszt; nie pobieramy materiału ani towarzyszącej muzyki.
- [Degrees of Freedom](https://www.jove.com/science-education/v/17356/degrees-of-freedom), JoVE Core, EN; data i licencja reużycia niepotwierdzone. Odsyłacz do definicji pojęcia, nie zastosowań statystycznych.
- [ANOVA 2: Calculating SSW and SSB](https://www.exploring-economics.org/es/descubrir/anova-2-calculating-ssw-and-ssb-total-sum-of-squar/), Exploring Economics, wersja katalogowa ES, materiał filmowy z opisem; metadane wskazują Friedrun Quaas, język samego nagrania, data dzienna i licencja niepotwierdzone. Używaj wyłącznie kontekstu rozróżnienia wspólnych i oddzielnych średnich.
Wszystkie zadania są w pełni rozwiązywalne bez wyświetlania multimediów.

[H5P: średnia i ograniczenie](../h5p/4_12_praktyka_centrowanie_swoboda.h5p) — cztery hotspoty, cztery fazy suwaka, własny niemy opcjonalny jednokrotny GIF, pełny tekst i trzy pytania z feedback. Pakiet sprawdzony statycznie na lokalnym wzorcu, bez potwierdzenia renderu lub importu do Moodle.

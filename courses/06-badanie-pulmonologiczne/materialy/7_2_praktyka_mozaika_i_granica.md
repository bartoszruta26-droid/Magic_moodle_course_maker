# 7.2 · Skończona mozaika i wymiar graniczny
**Samodzielna praktyka formująca — bez formalnej oceny.** Powiązanie z metadanymi kursu M7.2: precyzja opisu struktur i granice wnioskowania z ich abstrakcyjnych reprezentacji. Niniejszy temat jest wyłącznie matematyką na papierze. Nie przedstawia prawdziwych płuc, organizmów, obrazów medycznych, pomiarów, progów, badań, procedur, diagnoz ani terapii. Wszystkie figury są arbitralnymi wzorami kwadratowych nalepek wymyślonymi do tego ćwiczenia. Liczymy wyłącznie podane umowne karty; nie analizujemy rzeczywistych zdjęć, tkanek czy narządów.

## Cel
W około 45–60 minut poznasz różnicę między skończonym wzorem samopodobnym a zbiorem granicznym zdefiniowanym przez nieskończone powtarzanie reguły. Obliczysz wymiar podobieństwa w wyraźnie ograniczonym modelu, sprawdzisz założenia dotyczące skali oraz liczby kopii, rozpoznasz niejednoznaczność skończonego prefiksu i odróżnisz wymiar od pola skończonej mozaiki. Przy każdym zadaniu wskaż, co wynika z podanej reguły, a czego nie można wywnioskować tylko z narysowanego prefiksu. Nie próbujemy ustalać żadnego wymiaru biologicznego ani analizować realnych struktur. Nie potrzebujesz kodu, sprzętu ani programu do obrazowania.

### 📚 Definicja modelu
Zaczynamy od jednostkowego kwadratu, którego początkowym polem jest 1. Dzielimy go na cztery równe ćwiartki. Każda ma długość boku 1/2 i pole 1/4. W regule F zachowujemy trzy z nich, usuwając zawsze ostatnią dolną prawą ćwiartkę. W następnym kroku stosujemy dokładnie tę samą regułę do każdej zachowanej części, w tej samej lokalnej orientacji. Otrzymujemy ściśle określoną sekwencję zbiorów malejących w sensie zawierania. Po n krokach bok pojedynczej zachowanej kratki ma długość 2 do potęgi –n, a liczba jej kopii wynosi 3 do potęgi n. Liczymy kratki o rozłącznych wnętrzach; ich stykające się krawędzie nie wnoszą dodatkowego pola.

Jeżeli proces powtarzamy bez końca i mówimy o przecięciu wszystkich zbiorów zachowanych na kolejnych etapach, definiujemy zbiór graniczny. W tym dokładnym, samopodobnym modelu, przy oddzielonych wnętrzach kopii (odpowiedni warunek rozdzielenia) i jednakowej skali r=1/2, wymiar podobieństwa D wynika z równania m r do potęgi D = 1, czyli D=log(m)/log(1/r). Dla m=3 jest to log(3)/log(2), około 1,585. Nie twierdzimy, że każdemu narysowanemu wzorowi można przypisać taki sam niecałkowity wymiar. W ogólności istnieją różne matematyczne definicje wymiaru, a ich zgodność wymaga założeń. Omawiamy wyłącznie wymiar podobieństwa i prostą zależność skali w tych szczególnych, z góry zdefiniowanych zbiorach. Pojęcie wymiaru nie jest liczbą gałęzi, wielkością pola ani długością obwodu.

W skończonej mozaice, zatrzymanej na etapie n, każdy zachowany kwadrat jest wypełniony. Figura zawiera kwadraty o dodatnim polu. W zwykłej geometrii płaszczyzny jej wymiar pokryciowy jest równy 2, ponieważ przy dalszym zagęszczaniu siatki wewnątrz zachowanych kwadratów liczba pól rośnie czterokrotnie przy każdym podziale boku na połowy. To nie jest to samo co wymiar graniczny zbioru samopodobnego, w którym na każdym kolejnym poziomie ponawiamy usuwanie jednej czwartej. Można narysować kilka kroków wzoru przypominającego fraktal, a mimo to powierzchnia skończonej mozaiki ma inną własność graniczną niż abstrakcyjny, nieskończony zbiór. Nie wnioskujemy o rzeczywistym wymiarze na podstawie skończonej ilustracji.

| Pole | Znaczenie |
|---|---|
| m | Liczba zachowanych kopii w jednym identycznym kroku. |
| r | Stosunek boku kopii do boku macierzystego. |
| n | Liczba wykonanych kroków w określonym rysunku. |
| N_n | Liczba zachowanych kratek etapu n. |
| D | Wymiar podobieństwa zbioru granicznego przy założonej regule. |

Ważna uwaga: powiększenie wydrukowanej, gotowej mozaiki nie jest wykonaniem kolejnej iteracji reguły. Zwiększenie rozdzielczości obrazu nie jest równoznaczne z ujawnieniem nieskończonego samopodobieństwa. W ćwiczeniu nie wykonujemy analizy rzeczywistych obrazów, obliczeń na danych ani oceny jakości struktury. Rozróżniamy jedynie te trzy pojęcia: liczba narysowanych kratek, skala kratki i prawo obowiązujące dla dowolnej dalszej liczby kroków.

![Trzy skończone poziomy reguły trzech ćwiartek i osobny symbol niezakończonej iteracji.](7_2_praktyka_mozaika_i_granica.svg)

```mermaid
flowchart TD
 A["📄 Kwadrat n=0"] --> B["Reguła: 3 kopie r=1/2"]
 B --> C["n=1, n=2, n=3 — skończone rysunki"]
 C --> D{"Czy regułę zadano dla każdego n?"}
 D -->|Tak| E["Warunkowy wymiar podobieństwa log 3 / log 2"]
 D -->|Nie| F["Tylko informacja o podanym prefiksie"]
 C --> G["Zatrzymana pełna mozaika: wymiar 2"]
```

Alternatywa tekstowa: z kwadratu otrzymujemy trzy ćwiartki, następnie dziewięć mniejszych kwadratów, następnie dwadzieścia siedem. Zakładając nieskończone powtarzanie tej samej reguły, określamy inny zbiór niż skończony rysunek. [Cztery fazy H5P](../h5p/7_2_praktyka_mozaika_i_granica.h5p) przedstawiają oryginalną mozaikę etapami i zawierają pytania z feedback; tekst i tabele umożliwiają pracę bez animacji. Sprawdzono tylko strukturę pakietu, nie uruchamiano jego renderu na Moodle.

## Rozwiązany przykład
W regule F mamy:
| n | bok | liczba kratek | suma pól |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 |
| 1 | 1/2 | 3 | 3/4 |
| 2 | 1/4 | 9 | 9/16 |
| 3 | 1/8 | 27 | 27/64 |

Niektóre osoby mylą wzrost liczby kratek z powiększaniem pola. Ponieważ bok kratki zmniejsza się, pole pojedynczej kratki maleje czterokrotnie, a liczba kratek rośnie trzykrotnie. Zatem łączna suma pól maleje w proporcji 3/4 w każdym kroku. Dla dowolnego n w opisanej regule N_n=3^n, a pole etapu jest (3/4)^n. W idealnym zbiorze granicznym miara pola jest zerowa, lecz zbiór nie musi być pusty: w każdym kolejnym etapie pozostaje na przykład lewy górny punkt kwadratu. D=log(3)/log(2) jest różny od zera i od 2. Pole nie jest tym samym co wymiar. Trzeci etap ma dodatnie pole 27/64 i pozostaje skończoną figurą. Sam fakt, że narysowaliśmy 27 kwadratów, nie dowodzi, że kolejny etap usunie konkretne części. Wynika to wyłącznie z dodatkowego założenia o kontynuacji F.

## 📝 Stacje papierowe
Wpisuj osobno regułę, etap, skalę, liczbę i warunek dalszego wniosku. Obliczenia wykonuj na kartce, bez programu. Wszystkie układy są z góry określonymi abstrakcjami.

### 1. Dwie reguły, dwie granice
W regule A zachowujemy lewą górną i prawą dolną ćwiartkę każdego kwadratu. W regule B zachowujemy wszystkie cztery. Początkowa figura jest ta sama. Zapisz liczby zachowanych kratek i ich boki dla n=0,1,2,3. Oblicz sumy pól w etapach n=2 i n=3. Ustal wymiar podobieństwa zbioru granicznego dla A i B, zakładając nieprzerwane powtarzanie danej reguły. Czy skończona figura A w etapie 3 ma wymiar podobieństwa zbioru granicznego A? Wyjaśnij różnicę poprzez zachowane pełne kwadraty i drobniejsze siatki. Zapisz krótki wniosek o dwóch wyraźnie nazwanych obiektach, nie o rzeczywistym kształcie tkanki.

### 2. Identyczny prefiks, różne dalsze prawa
Reguła C jest identyczna z F i powtarza się bez końca. Reguła D w pierwszych dwóch etapach zachowuje te same części co F, ale od trzeciego etapu zawsze zachowuje wszystkie cztery ćwiartki. Reguła E również zaczyna jak F, lecz od trzeciego etapu zachowuje tylko lewą górną ćwiartkę każdego dotychczasowego kwadratu. Porównaj liczby kratek i ich pola w etapach 2,3,4. Wskaż, czy można odróżnić C,D,E na podstawie rysunku po dwóch etapach. Jak wyglądają zbiory graniczne D i E? Porównaj ich wymiar pokryciowy z wymiarem granicznej F. Wyjaśnij, dlaczego samo dostrzeżenie tej samej lokalnej reguły na dwóch poziomach nie dowodzi nieskończonego samopodobieństwa. Nie prognozuj dalszego wzoru bez podanej reguły.

### 3. Zatrzymanie mozaiki i dokładniejsze pokrycia
Wydruk Z przedstawia figurę F zatrzymaną po dokładnie dwóch etapach. Ma dziewięć pełnych kwadratów boku 1/4. Jedna osoba opisuje liczbę zajętych pól w siatkach 1/4,1/8,1/16,1/32, dokładnie pokrywającą tę zatrzymaną figurę. Druga opisuje kolejne etapy 2,3,4,5 abstrakcyjnej F, która nie została zatrzymana. Wypisz oba szeregi liczb i porównaj ilorazy kolejnych wartości. Czy pierwszy szereg ma na tych skalach mnożnik 3? Wskaż różnicę między samym podziałem już wypełnionych kratek a ponawianiem reguły usuwania ćwiartek. Oblicz warunkowy wykładnik dla obu kontynuacji. Zapisz dwa zdania: jedno o skończonej ilustracji i drugie o abstrakcyjnym modelu granicznym.

### 4. Inna skala kopii
Reguła P rozdziela początkowy kwadrat na dziewięć równych kratek o boku 1/3; w każdym kroku zachowuje cztery narożne kratki. Reguła Q zachowuje cztery ćwiartki w siatce dwa na dwa. Porównaj m, r, liczby po dwóch krokach i łączną sumę pól. W której parze wyniki liczby kratek są identyczne pomimo innego wymiaru podobieństwa? Wylicz D dla obu z odpowiedniego równania. Czy z samego m=4 można odtworzyć D bez znajomości r? Uzasadnij, dlaczego wymiar nie jest liczbą zachowanych kopii ani liczbą początkowych elementów. Nie wyciągaj wniosków o żadnym rzeczywistym rozkładzie przestrzennym.

### 5. Równa liczba, ale różna geometria kopii
Reguła G zachowuje dwie ćwiartki stykające się krawędzią (górny wiersz), reguła H zachowuje dwie ćwiartki stykające się tylko narożnikiem (lewa górna i prawa dolna). W obu miejscach tę samą odpowiednią regułę stosujemy w nieskończoność. Porównaj liczbę i pole po trzech krokach, a następnie D. Naszkicuj różne rozmieszczenie przy n=1 i n=2. Czy uzyskany wspólny wymiar i równe wartości N_n wystarczają do jednoznacznego określenia geometrii? Wskaż konkretny kontrprzykład korzystając z reguł G,H. Nie podejmuj nowej analizy spójności lub długości obwodu. Zapisz, którą informację niesie wykładnik, a której nie zachowuje.

### 6. Założenie rozdzielenia
W umownej historii S opis mówi „trzy kopie o połowie boku”, ale dwie z nich znajdują się dokładnie w tym samym miejscu, a trzecia ma rozłączne wnętrze z tym wspólnym kwadratem. W historii T są trzy różne ćwiartki o rozłącznych wnętrzach. Oba opisy deklarują ten sam formalny współczynnik m=3. Ustal, ile odrębnych miejsc zajmują kopie w pierwszym etapie. Czy z opisu S wynika bezwarunkowo wymiar log(3)/log(2) zgodnie z przyjętym modelem? Przy dodatkowym założeniu, że S powtarza na wszystkich poziomach dokładnie dwa różne miejsca odpowiadające regule G, jaki wymiar ma jego zbiór graniczny? Wyjaśnij, czemu nie jest to ogólna metoda dla wszystkich nakładających się figur. Zapisz warunkowy raport zachowujący różnicę między liczbą wpisów a liczbą kopii geometrycznych.

## Źródła i materiały
- [University of Waterloo CEMC, Dynamical Systems and Fractals Part 2](https://cemc.uwaterloo.ca/sites/default/files/documents/2024/Grade1112_20230308_DynamicalSystemsAndFractals2.html), materiał matematyczny z definicją skali i wymiaru podobieństwa.
- [Dave Mount, CMSC 425 Lecture 12, Fractals](https://www.cs.umd.edu/class/fall2018/cmsc425/Lects/lect12-fractals.pdf), University of Maryland, akademickie omówienie zależności liczby pokryć od skali. Zadania używają wyłącznie odrębnych fikcyjnych kwadratów.

Materiały publiczne (metadane sprawdzono 27.12.2026; odtworzenie i indywidualne licencje niepotwierdzone; wyłącznie linki):
- [Fractal dimensions — Chaos](https://www.youtube.com/watch?v=Wc9lJbblZwI), A. Idini, Lund University, Szwecja, EN, około 2020; różne definicje wymiarów.
- [Drawing Fractals Through Similarity](https://www.youtube.com/watch?v=WrJd0nfDsSU), Pedro Miramontes, UNAM, Meksyk, hiszpańskojęzyczny cykl (audio niezweryfikowane), 06.08.2019; samopodobieństwo.
- [Season 12 Episode 5](https://www.maths.ox.ac.uk/outreach/oxford-online-maths-club/season-12-episode-5), University of Oxford, UK, EN, data nieustalona; matematyczne warunki wymiaru. 
Grafiki i animacja w pakiecie są autorskie; nie kopiowano materiałów ani rzeczywistych zdjęć.

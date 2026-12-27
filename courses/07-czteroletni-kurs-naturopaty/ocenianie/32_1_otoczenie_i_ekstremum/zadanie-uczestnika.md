# 32.1. Zadanie oceniane: punkt stacjonarny, otoczenie i lokalne ekstremum

**Czteroletni kurs naturopaty, semestr III, moduł 32.** Powiązanie programowe: orientacja w pojęciach mechaniki i krytyczne odczytywanie modeli. Materiał do recenzji prowadzącego, ocenianie wyłącznie rozumowania na zamkniętych, z góry wydrukowanych tabelach i abstrakcyjnych wykresach funkcji. Nie jest to ocena postawy, równowagi fizycznej osoby, sprawności, urazu, choroby, czynności ortopedycznej lub medycznej. Nie wykonujemy żadnych manewrów, pomiarów, doświadczeń, ruchów ani symulacji klinicznych. Liczby są umownymi wartościami funkcji V, nie siłami, energiami, parametrami sprzętu ani kryteriami klinicznymi.

## 🎯 Efekty i instrukcja

Po rozwiązaniu zadania uczestnik rozróżnia stacjonarność od lokalnego minimum oraz maksimum, odróżnia stały fragment od pojedynczego punktu o zerowym nachyleniu, wskazuje granice informacji w dyskretnej tabeli i rozpoznaje różnicę między lokalnym i globalnym stwierdzeniem. Potrafi odróżnić konsekwencję definicji funkcji od analogii do fizycznego pojęcia stabilności. Praca wymaga zrozumienia wartości funkcji kwadratowej, czwartej potęgi i porównania liczb. W każdym zadaniu dostarczamy wszystkie potrzebne dane. Oceniane są wyłącznie odpowiedzi do fikcyjnego katalogu, nie rzeczywiste kwalifikacje zawodowe.

Plan 155 minut: 20 minut teorii, 15 minut rozwiązany przykład, pięć stacji odpowiednio 20, 20, 25, 25 i 20 minut, 10 minut samosprawdzenia. Przygotuj papier i ołówek. Przejdź do kolejnej stacji po zapisaniu uzasadnienia. Nie trzeba testować działania jakiegokolwiek obiektu. Prowadzący ma oddzielny klucz z rubryką 12 punktów. Nie ustanawiamy progu zaliczenia kursu; bank 12 pytań GIFT zostaje przekazany jako odrębny materiał do recenzji, H5P jest formujący.

## 📖 Pojęcia: warunek równości nie określa otoczenia

Funkcja przypisuje argumentowi x pewną wartość V(x). W modelu dyskretnym może być określona jedynie dla oznaczonych kolumn, na przykład −2, −1, 0, 1 i 2. Wtedy nie znamy żadnych wartości pomiędzy kolumnami, o ile nie podano wzoru. W odrębnym modelu gładkim funkcja obowiązuje dla wszystkich argumentów wskazanej dziedziny i można użyć pochodnej. Nie utożsamiamy wyniku rachunku na tabeli z wartością pochodnej rzeczywistego obiektu.

Punkt stacjonarny w różniczkowalnej funkcji jednej zmiennej ma pochodną równą zero. Oznacza to brak liniowego nachylenia dokładnie w tym punkcie, ale nie rozstrzyga jeszcze, czy funkcja ma tam lokalne minimum, maksimum lub żaden z tych ekstremów. Dla funkcji V(x) = x² pochodna w x = 0 jest zerowa i w pobliżu każda niezerowa wartość x daje V(x) większe od V(0). Dla V(x) = −x² pochodna w tym samym punkcie również jest zerowa, lecz wartości w otoczeniu są mniejsze. Dla V(x) = x³ pochodna w zerze też wynosi zero, ale z lewej strony funkcja ma wartości mniejsze, z prawej większe. Każdy z tych przykładów ma taki sam warunek stacjonarności. Dopiero otoczenie odróżnia trzy kształty.

W fizyce, dla określonych gładkich modeli zachowawczych, lokalne minimum energii potencjalnej odpowiada stabilnemu położeniu równowagi, a lokalne maksimum niestabilnemu. Płaski obszar potencjału ma odmienną własność, czasem określaną jako równowaga obojętna. To twierdzenie obowiązuje przy odpowiednich założeniach modelu fizycznego, nie jest ogólną zasadą dla wszystkich rzeczywistych układów. Nasza funkcja V jest wyłącznie abstrakcyjnym opisem kształtu matematycznego. Uczymy się terminologii i odczytywania sąsiedztwa. Nie przypisujemy V fizycznej energii, nie planujemy przemieszczania obiektów ani nie obliczamy sił. Nie wnioskujemy o rzeczywistej stabilności z samych liczb.

| Opis lokalny w punkcie p | Porównanie z bliskimi punktami |
|---|---|
| ścisłe minimum | wszystkie inne wartości w pewnym otoczeniu są większe |
| ścisłe maksimum | wszystkie inne wartości w pewnym otoczeniu są mniejsze |
| stały fragment | wszystkie wartości w pewnym otoczeniu są równe |
| brak ekstremum | bez względu na małość otoczenia występują wartości mniejsze i większe |

Pojęcie lokalne wymaga jedynie pewnego otoczenia punktu. Pojęcie globalne odnosi się do całej zadeklarowanej dziedziny. Kiedy znamy tylko skończony fragment, możemy odczytywać najmniejsze wartości całej tablicy, lecz nie wolno utożsamiać jej z pełną funkcją. W szczególności nie wiemy, czy nie ma innych punktów o mniejszej wartości poza tabelą. Wartość minimalna może występować w kilku różnych miejscach. Ścisłe minimum lokalne może być jednocześnie jedynym minimum globalnym, ale nie musi.

## 🧩 Schemat rozumowania

![Cztery kształty lokalne: dolina, szczyt, płaski fragment i przejście przez punkt](../../assets/32_1_otoczenie_i_ekstremum.svg)

*Rysunek 1. Autorska ilustracja zależności matematycznej, nie obraz ciała lub urządzenia.*

```mermaid
flowchart TD
 A["Ustal dziedzinę i punkt"] --> B["Sprawdź dane sąsiedztwa"]
 B --> C["Wszystkie większe: minimum"]
 B --> D["Wszystkie mniejsze: maksimum"]
 B --> E["Wszystkie równe: płaski fragment"]
 B --> F["Mniejsze i większe: brak ekstremum"]
 C --> G["Odróżnij lokalność od globalności"]
 D --> G
 E --> G
 F --> G
```

Alternatywa tekstowa: ustal, czy znasz jedynie sąsiednie kolumny tabeli, czy pełny wzór funkcji; porównaj wartości po obu stronach wybranego punktu, odróżnij rodzaje lokalnego ekstremum, a na końcu wskaż, jak daleko można uogólnić wniosek. Nie przekładaj schematu na działanie fizyczne.

## 🔎 Rozwiązany przykład

Katalog A ma punkty −2, −1, 0, 1 i 2. Funkcja A1 ma wartości 4, 1, 0, 1, 4; A2 ma wartości −4, −1, 0, −1, −4; A3 ma wartości −8, −1, 0, 1, 8. Wszystkie trzy przy x = 0 mają wartość 0. Porównanie z najbliższymi kolumnami ujawnia: dla A1 z obu stron 1 jest większe od zera, dla A2 z obu stron −1 jest mniejsze od zera, dla A3 po jednej stronie −1 jest mniejsze, a po drugiej 1 większe. Otrzymujemy odpowiednio ścisłe minimum, ścisłe maksimum oraz brak ekstremum w dyskretnym sąsiedztwie punktu 0.

Jeżeli dodatkowo podamy, że A1 to x², A2 to −x² i A3 to x³ na całej osi rzeczywistej, uzyskujemy analogiczne stwierdzenie o gładkich funkcjach, a wszystkie pochodne w zerze są równe zero. Gdyby wzorów nie podano, tabela nie wystarczałaby do ustalenia pochodnej. Na przykład różne funkcje mogą być identyczne we wszystkich pięciu kolumnach. W szczególności funkcja może zmieniać się między kolumnami w sposób niewidoczny w wydruku. Dlatego poprawna odpowiedź zawsze zawiera dziedzinę wniosku: dane dyskretne albo jawnie określona funkcja ciągła.

## ✍️ Stacja 1. Wartość punktu i relacja z sąsiadami

W katalogu B cztery wiersze przypisują wartości do tych samych pięciu argumentów.

| Model | −2 | −1 | 0 | 1 | 2 |
|---|---:|---:|---:|---:|---:|
| B1 | 8 | 5 | 3 | 4 | 9 |
| B2 | −4 | 1 | 3 | 2 | −2 |
| B3 | 3 | 3 | 3 | 3 | 3 |
| B4 | 1 | 2 | 3 | 4 | 5 |

Dla każdego wiersza sporządź dwa porównania sąsiednich wartości z V(0). Możesz zapisać „mniejsza”, „równa” lub „większa”. Następnie przypisz jedną z czterech nazw dotychczas rozważanych w odniesieniu wyłącznie do widocznych sąsiadów. Wskaż, czy jakiekolwiek dwa wiersze mają różne wartości w punkcie centralnym. Zapisz osobno predykat S: „V(−1) = V(1)”. Który wiersz spełnia S? Czy sama równość wartości lewego i prawego sąsiada rozstrzyga o rodzaju lokalnego kształtu?

Przeformułuj zdanie „wartość centralna 3 oznacza równowagę”. Napisz, które dane i definicje są potrzebne, aby wnioskować o pojęciu matematycznym. Nie przenoś uzyskanego opisu na obiekt lub osobę. W tej stacji słowa minimum i maksimum opisują jedynie porządek liczb.

## ✍️ Stacja 2. Cztery gładkie funkcje jednego pochodnego warunku

W katalogu C wzory obowiązują dla wszystkich rzeczywistych x.

| Model | Wzór |
|---|---|
| C1 | V(x) = x² |
| C2 | V(x) = −x² |
| C3 | V(x) = 0 |
| C4 | V(x) = x³ |

Oblicz wartości w punktach −1, 0, 1, a następnie −1/2, 0, 1/2. Oblicz pochodną każdego wzoru i jej wartość w zerze; możesz korzystać ze wzorów: pochodna x do potęgi n to n razy x do potęgi n−1, pochodna stałej jest zerowa. Wskaż, co pozostaje stałe dla wszystkich czterech modeli, mimo różnic między wykresami. Uzasadnij rodzaj otoczenia w każdym modelu, odwołując się do znaku kwadratu, sześcianu lub stałości wartości, nie tylko do trzech przykładowych kolumn.

W oddzielnym wierszu wyjaśnij różnicę między „wszystkie pochodne zerują się w tym punkcie” a „wszystkie funkcje osiągają tam minimum”. Zapisz kontrprzykład także dla twierdzenia, że zerowa pochodna oznacza stałość funkcji w całym otoczeniu. Nie opisuj rzeczywistych reakcji; dysponujemy tylko jednoznacznymi wzorami.

## ✍️ Stacja 3. Zerowa druga pochodna i dwa różne kształty

Rozważ D1(x) = x⁴, D2(x) = −x⁴, D3(x) = x⁵ oraz D4(x) = 2. Wszystkie są gładkie na całej osi. Wyznacz pierwsze i drugie pochodne oraz wartości obu w x = 0. Następnie porównaj V(0) z V(−1/2) i V(1/2). Podaj typ lokalnego kształtu i uzasadnienie na podstawie znaku potęgi dla dowolnego niezerowego x bliskiego 0.

W której z funkcji stała wartość w całej dziedzinie występuje mimo że V(0) ma inną wartość niż w trzech pozostałych? Wyjaśnij, dlaczego wysokość centralna i zerowanie się obu pochodnych nie identyfikują jednoznacznie typu ekstremum. Sporządź krótkie zdanie: niezerowa druga pochodna przy zerowej pierwszej może rozstrzygać typ w zwyczajnym kryterium drugiej pochodnej, natomiast zerowa druga pozostawia wynik nierozstrzygnięty przez sam ten test. W takim przypadku można użyć bezpośrednio definicji ekstremum, o ile znany jest jawny wzór. Nie przypisujemy zerowej drugiej pochodnej nazwie rzeczywistego stanu mechanicznego.

## ✍️ Stacja 4. Lokalnie nisko, globalnie wyżej

Katalog E jest wyraźnie ograniczony do siedmiu wydrukowanych pozycji. Sąsiedztwo dyskretne oznacza w tym zadaniu wyłącznie bezpośrednią lewą i prawą kolumnę. Punkty skrajne mają po jednym sąsiedzie i nie klasyfikujemy ich według dwustronnego warunku.

| x | −3 | −2 | −1 | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| E1 | 4 | 1 | 5 | 8 | 6 | 3 | 7 |
| E2 | 7 | 3 | 6 | 8 | 6 | 3 | 7 |

Wyznacz wszystkie ścisłe minima lokalne według tych jawnych zasad. Podaj najmniejszą wartość całej tabeli i wszystkie jej miejsca dla E1 i E2. Które minimum E1 jest lokalne, lecz nie globalne? Czy symetryczne położenie dwóch minimów E2 względem zera oznacza koniecznie, że wyczerpaliśmy wszystkie możliwe minima poza wydrukiem? Nie mamy danych dla x większego od 3 lub mniejszego od −3 ani pomiędzy kolumnami.

Dla ilustracji rozszerz tabelę E2 wyłącznie jako nową fikcyjną wersję o x = 4 i wartość 0. Zaznacz różnicę między zdaniem o pierwotnej dziedzinie tabeli a zdaniem o nowej dziedzinie. Dotychczasowe wartości w punkcie −2 i 2 nie uległy zmianie, ale może zmienić się opis globalny. Oceniaj poprawność wniosku względem wskazanej wersji. Nie uzupełniaj danych w taki sposób, aby ogłaszać je odczytami rzeczywistymi.

## ✍️ Stacja 5. Tabela nie rozstrzyga kształtu między kolumnami

Katalog F zawiera trzy jawnie określone funkcje na przedziale od −1 do 1. Każda ma dokładnie wartości V(−1) = 1, V(0) = 0, V(1) = 1.

- F1(x) = x²
- F2(x) = 2x⁴ − x²
- F3(x) = x⁴

Sprawdź wskazane wartości. Następnie oblicz V(1/2) i V(−1/2) dla każdej funkcji. Porównaj znak V(x) dla F1 i F3 przy każdym niezerowym x; dla F2 porównaj znak, gdy 0 < |x| < 1/2. Czy centralny punkt jest lokalnym minimum, czy maksimum według pełnego wzoru? Czy każda z tych trzech funkcji ma pierwszą pochodną zerową w 0? Czy identyczność w trzech kolumnach wynika z identyczności funkcji, czy jest tylko zgodnością ograniczonego fragmentu danych?

Zredaguj krótką notę auditową do fikcyjnego katalogu. Ma zawierać rozróżnienie między dyskretnym minimum w trzech widocznych kolumnach a minimum lokalnym pełnej funkcji gładkiej. Podaj poprawiony opis po dodaniu wiedzy o wzorze F2, nie podważając wcześniejszych trzech wartości. Wnioski o fizycznym zachowaniu, stabilności rzeczywistego ciała, mechanice ruchu lub zdrowiu nie są tu oceniane i nie wynikają z katalogu.

## 🖥️ Materiały i źródła

[H5P formujący](../../h5p/32_1_otoczenie_i_ekstremum.h5p): cztery pola z hotspotami, cztery fazy suwaka, oryginalny czteroklatkowy GIF (jednorazowy), trzy pytania i informacje zwrotne. Dostępny opis tekstowy; nie trzeba oglądać animacji. Sprawdzono statycznie zgodność z lokalnym wzorcem, bez renderu lub importu do Moodle. [Oddzielny klucz](klucz-prowadzacego.md) i [12 pytań GIFT](../../question-bank/32_1.gift), statycznie sprawdzone bloki odpowiedzi, bez importowania.

- OpenStax, [University Physics Volume 1, 8.4 Potential Energy Diagrams and Stability](https://openstax.org/books/university-physics-volume-1/pages/8-4-potential-energy-diagrams-and-stability), EN, 2016, podręcznik akademicki. Tylko pojęcia i matematyczne wykresy.
- OpenStax, [College Physics 2e, 9.3 Stability](https://openstax.org/books/college-physics-2e/pages/9-3-stability), EN, 2022. Definicje równowagi stabilnej, niestabilnej i obojętnej; nie przeprowadzamy rzeczywistych doświadczeń z tekstu.

Publiczne multimedia, metadane sprawdzone 27.12.2026 bez odtwarzania i bez kopiowania nagrań. Licencje poszczególnych materiałów i zgody na dalsze wykorzystanie niepotwierdzone; podajemy jedynie linki i tytuły. Nie odtwarzamy doświadczeń.

- [MIT OpenCourseWare, 25.2 Stable and Unstable Equilibrium Points](https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-8-potential-energy-and-energy-conservation/25-2-stable-and-unstable-equilibrium-points/), Massachusetts Institute of Technology, USA, kurs 2016, EN.
- [Rovnovážná poloha tuhého tělesa – fyzika SŠ](https://www.youtube.com/watch?v=tqXKEmeV5aw), CZ, około 2024, indywidualny autor i kraj niepotwierdzone. Tylko nazewnictwo kategorii.
- [Equilibrio Estable e Inestable. CHX](https://www.youtube.com/watch?v=gmXZAqfqAUY), ES, około 2020, opis wskazuje program Asociación de Rectores de Ocaña, Colombia; autor nagrania niepotwierdzony. Służy porównaniu terminów, nie naśladowaniu demonstracji.

Nie wykorzystano zewnętrznych grafik ani filmów. Autorskie tabele, SVG i animacja obrazują fikcyjne funkcje; materiał wymaga recenzji dydaktycznej.

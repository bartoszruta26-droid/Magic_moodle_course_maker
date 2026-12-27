# 🧩 1.1. Ćwiczenie formujące: przemieszczanie się znacznika, dyfuzja i rozproszenie

**Powiązanie programowe:** [1.1 Podstawowe pojęcia i definicje](../1_1_podstawowe_pojecia_i_definicje.md), efekt dotyczący rozumienia sygnału, miejsca jego powstania i przestrzennego zasięgu. Przedstawione niżej przykłady to samodzielna praktyka pojęciowa na fikcyjnych pionkach, kratach i kartach, bez danych biologicznych. Nie są modelami przewidującymi rozmieszczenie rzeczywistych hormonów, nie dotyczą konkretnych tkanek, osób, chorób, badań, dawek ani terapii. Materiał nieoceniany, do recenzji dydaktycznej przed wykorzystaniem.

## 🎯 Cele

- Odróżnisz długość drogi od przemieszczenia ze znakiem i od bezwzględnej odległości od startu.
- Wykonasz obliczenie średniego przemieszczenia, średniego kwadratu przemieszczenia i jego pierwiastka (RMS).
- Wyjaśnisz, dlaczego w idealnym modelu niezależnych symetrycznych kroków rozproszenie rośnie inaczej niż droga w jednym kierunku.
- Porównasz rozkład końcowych pozycji przy odmiennych regułach ruchu i umownych granicach.
- Przedstawisz osobno liczbę pionków obecnych na papierowej planszy i rozkład pozycji tych pionków.

Wystarczy papier i ołówek. Narysuj linię z ponumerowanymi polami, od −5 do +5, albo posługuj się samą listą liczb, jeśli wolisz wersję tekstową. Nie musisz rzucać monetą ani wykonywać doświadczenia: wszystkie sekwencje i liczebności są zadane. Na cztery stacje przeznacz około 50 minut. Następnie przeczytaj [klucz](1_1_praktyka_ruch_i_rozproszenie_klucz.md). Samoocena nie daje oceny egzaminacyjnej.

## 1. Teoria w modelu papierowym

W opisie zjawisk fizycznych słowo „transport” może oznaczać przemieszczanie się materiału wskutek ruchu ukierunkowanego albo rozchodzenie się wynikające z wielu ruchów o losowych kierunkach. Pojęcia te są użyteczne przy nauce o sygnalizacji biologicznej, jednak rzeczywista przestrzeń biologiczna jest złożona. Samo stężenie albo przypisanie nazwy drogi nie opisuje dobrze tego, co dociera do odbiorcy. W ćwiczeniu nie modelujemy organizmu: ograniczamy się do abstrakcyjnych pionków przesuwanych według jasno określonych reguł.

Lokalne przesunięcie jednego pionka na jednowymiarowej linii zapiszemy jako +1 dla kroku w prawo oraz −1 dla kroku w lewo. Jeżeli pionek startuje z zera i wykonuje trzy kroki +1, −1, +1, całkowita długość przebytej drogi wynosi 3 jednostki kratki, a przemieszczenie końcowe +1. Odległość od startu wynosi 1. Pojęcia drogi, przemieszczenia i odległości są różne. Przy drodze powrotnej do tej samej pozycji przemieszczenie jest równe zero mimo ruchu.

Wyobraź sobie cztery pionki startujące z zera: dwa docierają do pola −2, dwa do +2. Średnie przemieszczenie ze znakiem wynosi zero. Nie oznacza to, że wszystkie pionki są w zerze ani że nie poruszały się. Średnia mówi o równowadze kierunków, nie sama o rozproszeniu. Średnia odległość bezwzględna wynosi 2, średni kwadrat przemieszczenia 4, a jego pierwiastek, RMS, także 2. Kwadrat usuwa znak i silniej uwzględnia duże odległości. W rozkładzie niesymetrycznym średnia kwadratu od startu różni się od wariancji względem średniej pozycji; nie należy ich wymiennie nazywać rozrzutem wokół środka.

Dla niezależnych symetrycznych kroków jednostkowych na nieograniczonej linii, średnie przemieszczenie po n krokach wynosi zero, średni kwadrat przemieszczenia wynosi n, a RMS wynosi pierwiastek z n. To wynik konkretnego idealnego modelu. Ruch ukierunkowany, w którym każdy krok wynosi +1, daje przemieszczenie n i RMS n od startu. Jeśli kolejne kroki są powiązane ze sobą, jeśli są odmiennie ważone, jeśli obszar ma granicę albo część pionków zostaje usunięta, nie wolno bez sprawdzenia stosować wyniku dla idealnej linii.

W sytuacji, w której pionki są rozmieszczone nierównomiernie, ruch jednostkowy w lewo lub prawo może mieć symetryczną regułę, a jednak liczby przechodzące między sąsiednimi polami w dwóch kierunkach nie muszą być jednakowe. Wyobraź sobie sześć pionków po lewej i dwa po prawej stronie umownej granicy. Jeśli połowa pionków z każdej strony w modelu przechodzi na drugą, otrzymujemy trzy przejścia w prawo i jedno w lewo. Dwa ruchy netto w prawo nie opisują wszystkich czterech przejść. Jest to papierowa ilustracja różnicy między indywidualnym ruchem a przepływem wynikowym, nie pomiar rzeczywistej dyfuzji.

| Wielkość | Znaczenie w zadaniu | Czego nie rozstrzyga |
|---|---|---|
| Długość drogi | Suma długości wszystkich kroków | Pozycji końcowej |
| Przemieszczenie | Pozycja końcowa minus start | Drogi ani rozproszenia grupy |
| Średnia odległość | Średnia wartości bezwzględnych | Kierunku |
| Średni kwadrat | Średnia kwadratów odległości ze znakiem | Dokładnego rozkładu |
| RMS | Pierwiastek ze średniego kwadratu | Maksimum ani czasu pierwszego dotarcia |
| Liczba obecnych | Pionki pozostałe na planszy | Ich rozmieszczenia |

## 2. Rozwiązany przykład W — cztery sekwencje po dwa kroki

Wypisujemy cztery jednakowo ważone sekwencje dwuetapowe.

| Sekwencja | Pozycja po kroku 1 | Pozycja po kroku 2 | Długość drogi | Kwadrat przemieszczenia |
|---|---:|---:|---:|---:|
| LL | −1 | −2 | 2 | 4 |
| LP | −1 | 0 | 2 | 0 |
| PL | +1 | 0 | 2 | 0 |
| PP | +1 | +2 | 2 | 4 |

Średnie przemieszczenie wynosi (−2+0+0+2)/4=0. Średnia bezwzględna odległość to (2+0+0+2)/4=1. Średni kwadrat wynosi (4+0+0+4)/4=2, RMS = √2, około 1,414. Każda sekwencja ma tę samą długość drogi 2, lecz dwa różne ciągi ruchów wracają do zera. Średnia odległość, RMS i długość drogi rzecz jasna nie są tu równe.

Jeżeli narzucimy wyłącznie kroki P, każdy pionek po dwóch krokach kończy na +2. Średnia pozycja i RMS od startu są wtedy równe 2, ale rozrzut względem średniej pozycji jest zerowy, ponieważ wszystkie pionki są razem. Porównanie dwóch wyników RMS od startu bez sprawdzenia środka rozkładu mogłoby więc prowadzić do fałszywego utożsamienia przemieszczenia całej grupy z rozchodzeniem się grupy.

```mermaid
flowchart TD
 S["🟦 Start: 0"] --> L["−1"]
 S --> R["+1"]
 L --> LL["−2"]
 L --> LP["0"]
 R --> PL["0"]
 R --> PP["+2"]
 LL --> K["Średnia 0, RMS √2"]
 LP --> K
 PL --> K
 PP --> K
```

**Tekstowy odpowiednik:** cztery jednakowo ważone zakończenia to −2,0,0,+2. Średnia ze znakiem wynosi zero, RMS √2, a wszystkie drogi mają po dwie jednostki.

![Model czterech etapów: pozycje, rozkład, ruch kierunkowy i granice](1_1_praktyka_ruch_i_rozproszenie.svg)

## 3. Stacja A — trzy kroki i osiem sekwencji

Każdy z ośmiu papierowych pionków zaczyna na 0. Pionki mają zapisane na kartach wszystkie możliwe trzy znaki z dwuelementowego zbioru L,P. Każdy ciąg występuje dokładnie raz. Reguła L oznacza −1, P oznacza +1.

1. Wypisz osiem sekwencji i pozycje końcowe; obok każdej wpisz także długość drogi. Sprawdź, czy nie pominąłeś żadnej sekwencji.
2. Przygotuj tabelę liczebności dla pozycji −3,−1,+1,+3. Wskaż, dlaczego pozycja 0 nie występuje po nieparzystej liczbie kroków jednostkowych.
3. Oblicz średnią pozycję i średnią bezwzględną odległość od zera. Zapisz osobno te dwa wyniki oraz długość drogi każdego pionka.
4. Oblicz kwadraty czterech możliwych pozycji wraz z ich liczebnościami. Wyznacz średni kwadrat i RMS.
5. Drugi zestaw ośmiu pionków wykonuje wyłącznie PPP. Oblicz średnią pozycję, RMS od startu i rozrzut względem średniej. Porównaj z pierwszym zestawem.
6. Zapisz dwa zdania wyjaśniające różnicę między „średnia pozycja jest zerowa” a „wszystkie pionki są w zerze”. Wykorzystaj konkretną liczebność na skrajnych pozycjach A.

## 4. Stacja B — zależność kolejnych kroków i skala rozproszenia

Trzy kartonowe zespoły startują z 0. W zespole B1 dwa pierwsze kroki są symetryczne i niezależne, dlatego LL,LP,PL,PP mają po jednej karcie. B2 zawiera dwie karty LL i dwie PP (drugi krok zawsze taki jak pierwszy). B3 zawiera dwie LP i dwie PL (drugi krok zawsze przeciwny). Wszystkie zespoły mają identyczne marginesy: oba typy kroku po połowie w każdej osobnej pozycji.

1. Zapisz rozkład pozycji końcowych B1, B2 i B3 w jednej tabeli. Dla każdej końcowej pozycji podaj liczebność i upewnij się, że sumy wynoszą 4.
2. Dla każdej partii oblicz średnią pozycję i średni kwadrat od startu. Wyjaśnij, dlaczego identyczna średnia nie oznacza identycznego rozkładu.
3. Oblicz trzy RMS. Wskaż, dla którego rozkładu reguła RMS = √2 jest spełniona. Czy same marginalne liczebności L i P stanowią dowód niezależności?
4. Rozpatrz idealny niezależny model po n=1,4,9,16 krokach. Wypisz średni kwadrat i RMS w każdym przypadku. Nie twórz sekwencji wszystkich 16 kroków; zastosuj podaną regułę tylko dla warunków idealnych.
5. Obok wypisz odległości końcowe i RMS dla wyłącznie ukierunkowanego kroku P po 1,4,9,16 krokach. Porównaj zmianę między 4 i 16 krokami dla obu modeli.
6. Wyjaśnij, dlaczego w zespole B2 lub B3 nie wolno automatycznie korzystać z idealnej reguły dla n kroków. Wskaż zadaną zależność pomiędzy kolejnymi krokami, nie przypisuj jej mechanizmu biologicznego.

## 5. Stacja C — granica na planszy

Przyjmijmy obszar papierowy zawierający liczby −1, 0 i +1. Cztery pionki zaczynają z zera; sekwencje LL,LP,PL,PP występują po razie. W modelu swobodnym pionki mogą opuścić obszar. W modelu C2 pionek próbujący przekroczyć granicę pozostaje na ostatnim polu: nazywamy to w tym zadaniu granicą zatrzymującą. W modelu C3 pionek próbujący przekroczyć granicę zostaje przeniesiony do koperty „poza planszą”, a jego dalsza pozycja nie jest zapisywana. To abstrakcyjne reguły kartonowej gry, nie rzeczywiste mechanizmy transportu.

1. Zapisz pozycje po pierwszym kroku. Wskaż, czy jakiekolwiek przekroczenie granicy jest możliwe w tym jednym kroku w zadanym modelu.
2. Po drugim kroku sporządź rozkład swobodny, a następnie C2. W każdym przypadku podaj liczby pionków na pozycjach i ich średnią.
3. W C2 oblicz średni kwadrat i RMS. Porównaj z modelem swobodnym W. Wyjaśnij, czemu sama liczba zaplanowanych kroków nie wystarcza do wyznaczenia RMS.
4. W C3 podaj liczbę pionków na planszy i poza planszą. Oblicz RMS pozycji tylko pionków pozostałych na planszy oraz porównaj go z RMS w W.
5. Czy C3 pozwala ustalić średnią pozycję wszystkich czterech pionków po drugim kroku, jeśli koperta nie ma przypisanej współrzędnej? Wskaż, jakie są znane liczby, a czego nie znamy.
6. Zbuduj krótką tabelę raportową, oddzielając liczebność początkową, liczbę obecnych, liczbę poza planszą, średnią/RMS obecnych oraz regułę granicy. Nie zastępuj nieznanej pozycji zerem.

## 6. Stacja D — przepływ wynikowy i kierunek

Dla papierowej przegrody istnieją sąsiadujące pola L i P. W D1 początkowo jest L:8 pionków, P:4. W jednym zadanym etapie dokładnie połowa z początkowej liczby na każdej stronie przechodzi na drugą, reszta pozostaje. W D2 start to L:6, P:6 przy tej samej regule. W D3 początkowo L:8 i P:4 jak w D1, ale wszystkie cztery wybrane pionki przemieszczają się z L do P, a żaden odwrotnie. Każda reguła dotyczy tylko fikcyjnych obiektów.

1. Dla D1 oblicz liczby przejść w obu kierunkach, łączną liczbę przejść, ruch netto w prawo oraz końcowe liczby po obu stronach.
2. Powtórz obliczenia dla D2. Wyjaśnij, dlaczego zerowe netto nie oznacza braku ruchu.
3. Powtórz dla D3. Porównaj z D1: czym różni się ruch netto, liczba przejść i końcowy rozkład mimo tej samej liczby początkowej.
4. Zapisz możliwą czwartą regułę dla początkowego L:8, P:4, w której ruch netto jest taki sam jak D1, lecz przejść jest mniej. Pokaż, jakie liczby końcowe wynikają z tej reguły.
5. Wyobraź sobie, że znasz tylko stan końcowy L:6, P:6 oraz stan początkowy D1. Czy możesz odtworzyć pełną liczbę przejść? Wykorzystaj D1 i wynik zadania czwartego jako kontrprzykłady.
6. Zapisz komunikat końcowy rozróżniający „liczba pionków z obu stron”, „łączna liczba przejść”, „netto” oraz „reguła ruchu”. Wyjaśnij, dlaczego bez dalszych informacji nie można z tych kart wyciągać wniosków o rzeczywistym zasięgu sygnału w organizmie.

## 7. Multimedia i samosprawdzenie

[Interaktywna mapa H5P](../h5p/1_1_praktyka_ruch_i_rozproszenie.h5p): cztery hotspoty, cztery kolejne plansze, autorski GIF czterech klatek 1,8 sekundy każda bez zapętlenia, trzy pytania i feedback. Wersja tekstowa jest równoważną pomocą edukacyjną, animacja nie jest wymagana. Pakiet zweryfikowano statycznie, nie sprawdzano renderu w Moodle. [Dwanaście pytań samosprawdzenia](1_1_praktyka_ruch_i_rozproszenie_samosprawdzenie.gift) stanowi odrębny zestaw, nie bank oceniania.

### 📚 Źródła i materiały uzupełniające

- [OpenStax College Physics 2e, 12.7 Molecular Transport Phenomena](https://openstax.org/books/college-physics-2e/pages/12-7-molecular-transport-phenomena-diffusion-osmosis-and-related-processes): pojęcia ruchu losowego i RMS.
- [MIT OpenCourseWare, Random Walks and Diffusion, Lecture 1](https://ocw.mit.edu/courses/18-366-random-walks-and-diffusion-fall-2006/aef0a2690183294e59ea8cb29f8dd448_lec01.pdf): skala rozproszenia przy idealnych założeniach.
- [MIT OpenCourseWare, 3.21 Kinetic Processes in Materials, LS11](https://ocw.mit.edu/courses/3-21-kinetic-processes-in-materials-spring-2006/fb4e139535f1d1dac26bffff1aca55e4_ls11.pdf): rozróżnienie niezależnych i skorelowanych kolejnych przesunięć.

Publiczne multimedia pomocnicze:
- [Random Walk Animation](https://ocw.mit.edu/courses/1-061-transport-processes-in-the-environment-fall-2008/resources/movie-1/), MIT OCW, USA/EN, kurs 2008, neutralny model jednowymiarowy.
- [Random Walks 1](https://www.youtube.com/watch?v=JjCipUD6f1s), NPTEL-NOC IITM, Indie/EN, 29.04.2020, pojęcia średniej i wariancji.
- [From the random walk to the diffusion equation](https://www.youtube.com/watch?v=KU3AO20cnZw), NPTEL-NOC IITM, Indie/EN, 11.10.2022, materiał zaawansowany o modelu dyskretnym.

Sprawdzono publiczne metadane 27.12.2026; nie odtwarzano materiałów ani nie potwierdzano napisów lub licencji reprodukcyjnych. Wyłącznie odsyłacze, bez kopiowania cudzej muzyki, nagrań lub grafik. Zadania i ilustracje są autorskie.

# 5.7 🎲 Praktyka formująca: mieszanka modeli liczbowych i warunkowy podział żetonów

**Powiązanie programowe:** [5.7 Pozytonowa tomografia emisyjna (PET/CT i PET/MR)](../5_7_pozytonowa_tomografia_emisyjna_pet_ct_i_pet_mr.md). Samodzielne, nieoceniane ćwiczenie podstaw pojęciowych statystyki. Rozróżniamy parametr modelu, przypadkową realizację, sumę niezależnych zmiennych i mieszankę rozkładów oraz wnioski warunkowe wobec bezwarunkowych.

Wszystkie liczby odnoszą się do fikcyjnej pracowni katalogowania papierowych żetonów. Nie oznaczają zliczeń aparatury, zdarzeń fizycznych, aktywności, dawek, obrazu ani wyników badań. Nie wykonujemy żadnych pomiarów lub procedur, nie określamy progów, rozpoznania ani decyzji klinicznych. Model pozwala uczyć się języka rozkładów liczbowych, lecz nie wolno go utożsamiać z rzeczywistym procesem obrazowania.

## 1. Od liczby do rozkładu

Liczba żetonów zapisana na karcie może być ustalona z góry lub wylosowana według określonej reguły matematycznej. W pierwszym przypadku każda kopia reguły daje tę samą liczbę. W drugim możemy otrzymać różne realizacje, mimo niezmiennej reguły i parametru. Zmienna losowa opisuje tę możliwość. W ćwiczeniach wykorzystujemy klasyczny rozkład Poissona, oznaczany Pois(λ), gdzie λ jest dodatnim parametrem. Jest to model statystyczny przyjmujący nieujemne liczby całkowite. Dla całkowitego k:

P(N=k) = exp(−λ) λ^k / k!.

Wartość oczekiwana i wariancja tak określonej zmiennej wynoszą λ. Nie oznacza to, że pojedyncza realizacja musi mieć tę wartość ani że średnia i wariancja niewielkiej próbki kart będą sobie dokładnie równe. Te własności dotyczą modelu teoretycznego. NIST podaje definicję oraz charakterystyki rozkładu; korzystamy z nich do zadań matematycznych, nie do ustalania właściwego modelu dla rzeczywistych danych medycznych.

Ważne rozróżnienie: przy losowaniu liczby z jednego ustalonego rozkładu zmienia się sama realizacja. Przy losowaniu typu karty, a następnie liczby z rozkładu zależnego od typu, zmieniają się dwie rzeczy: typ i liczba. Na przykład w katalogu typ T może mieć parametr λ=1, typ U parametr λ=5, oba z równą szansą wylosowania. Nie można wniosku o pełnym rozkładzie zastąpić średnią parametrów. Tę sytuację nazywamy mieszanką rozkładów.

Rozróżniamy także **sumę**: para niezależnych zmiennych N1~Pois(λ1), N2~Pois(λ2) ma sumę rozłożoną jak Pois(λ1+λ2). To twierdzenie wymaga niezależności, a nie tylko identycznych opisów pojedynczych wartości. W mieszance wybieramy jeden rozkład; w sumie otrzymujemy wkład z obydwu. Nawet jeśli obie konstrukcje używają tych samych parametrów, wynikają z odmiennych reguł. W ćwiczeniu nie rekonstruujemy żadnego fizycznego sygnału, tylko porównujemy fikcyjne zasady katalogowania.

### 1.1 Mieszanka i wariancja całkowita

Niech G przyjmuje dwa typy T i U, każdy z prawdopodobieństwem 1/2. Parametry zależne od typu oznaczamy λ_T oraz λ_U. Wartość oczekiwana N dla całego katalogu to ważona średnia wartości oczekiwanych w typach. Wariancja całkowita rozkłada się na średnią wariancji wewnętrznych i wariancję wartości oczekiwanych między typami:

Var(N) = E[Var(N|G)] + Var(E[N|G]).

Składnik pierwszy opisuje zwykłą zmienność losowania liczby w poszczególnych typach. Składnik drugi pojawia się, gdy typy mają różne średnie. Jeżeli typ zawsze jest taki sam albo obie średnie są identyczne, drugi składnik znika. Porównanie całkowitej wariancji ze średnią jest zatem zasadne tylko w kontekście jawnie zadanej reguły. Na podstawie samej różnicy nie identyfikujemy przyczyn rzeczywistych zjawisk.

### 1.2 Podział warunkowy i bezwarunkowy

W innej pracowni każdemu żetonowi, niezależnie od pozostałych, przypisujemy etykietę A z prawdopodobieństwem p lub B z prawdopodobieństwem 1−p. Jeżeli całkowita liczba jest ustalona i wynosi n, liczba A ma rozkład dwumianowy Bin(n,p). Liczba B to n minus liczba A. W obrębie tego ustalonego n nie są to zmienne niezależne, gdyż większy wynik A wymusza mniejszy wynik B. Wyjątki zdegenerowane, np. n=0 lub p=0, nie są przedmiotem zadania.

Jeżeli natomiast n samo jest wylosowane według Pois(λ), przy niezależnym losowaniu etykiet otrzymujemy bezwarunkowo dwie niezależne zmienne Poissona o parametrach λp i λ(1−p). To twierdzenie o rozdzielaniu zmiennej Poissona, wyjaśnione w materiałach MIT. Nie pozostaje w sprzeczności z poprzednim zdaniem: zmieniła się informacja, względem której opisujemy rozkład. Warunek „znamy sumę” ogranicza możliwe pary, a brak tego warunku obejmuje różne sumy.

| Konstrukcja | Reguła | Co trzeba zachować w opisie |
|---|---|---|
| Stała liczba | zawsze ta sama liczebność | wartość ustalona |
| Pois(λ) | losowa liczba, stały parametr | model i parametr |
| Mieszanka | wybór typu, następnie liczby | wagi typów i parametry warunkowe |
| Suma | oba wkłady, niezależne | założenie o niezależności |
| Podział | następcze losowanie etykiet | czy suma ustalona, czy losowa |

![Cztery fazy: stała liczba vs losowanie; mieszanka T/U; suma niezależna; podział przy ustalonej lub losowej sumie.](5_7_praktyka_mieszanka_i_podzial.svg)

```mermaid
flowchart TD
    A["🎲 Reguła katalogowania"] --> B["Jeden parametr"]
    A --> C["Mieszanka: wybór typu"]
    A --> D["Suma niezależnych wkładów"]
    A --> E["Podział etykiet"]
    E --> F["Ustalona liczba"]
    E --> G["Losowa liczba"]
```

Alternatywa: najpierw ustalamy czy katalog wybiera jeden rodzaj rozkładu, czy dodaje wkłady, czy dzieli żetony. Przy podziale pytamy osobno o stałość sumy. Wartość oczekiwana nie zastępuje opisu reguły.

## 2. Rozwiązany przykład W: jedna średnia, różne katalogi

Katalog W1 ma stałą liczbę 3. W2 losuje Pois(3). W3 wybiera T lub U z jednakową szansą, potem losuje Pois(1) albo Pois(5). Wszystkie trzy katalogi mają oczekiwaną liczbę żetonów równą 3.

W1 ma wariancję zero, ponieważ każda realizacja jest identyczna. W2 ma wariancję 3. W3 ma średnią wariancji wewnętrznych równą (1+5)/2=3. Wariancja średnich między typami wynosi [(1−3)^2+(5−3)^2]/2=4. Razem daje to wariancję 7. Ta różnica nie jest skutkiem zmiany wzoru Poissona w typach. Powstaje dlatego, że w dalszym losowaniu nie znamy typu karty.

Prawdopodobieństwo pustej karty w W1 to zero, ponieważ zawsze zapisano trzy żetony. W W2 jest to exp(−3), około 0,0498. W W3 wynosi 0,5 exp(−1)+0,5 exp(−5), około 0,1873. Zastąpienie mieszanki modelem Pois(3) zachowałoby średnią, ale zmieniłoby prawdopodobieństwo pustej karty. Obliczenie to należy do fikcyjnej gry katalogowej i nie wyznacza żadnej wartości granicznej dla rzeczywistych pomiarów.

Rozważ osobny katalog W4: w każdym losowaniu niezależnie generujemy dwa wkłady, Pois(1) i Pois(5), i dodajemy je do jednej karty. Oczekiwana suma wynosi 6, wariancja 6. W W3 tylko jeden typ uczestniczy w losowaniu, zaś w W4 uczestniczą oba. Łączna liczba parametrów zapisanych w instrukcji jest taka sama, lecz reguły są inne. Przy odczycie tabeli nie stosuj więc automatycznie operacji dodawania do wartości wydrukowanych obok siebie.

## 3. 📝 Stacje samodzielne

Zapisz odpowiedzi przed otwarciem klucza. Możesz użyć kalkulatora do potęg, silni i funkcji exp, ale wszystkie zadania są teoretyczne. Nie generujemy danych rzeczywistych ani nie wykonujemy doświadczeń. Wystarczy podać przybliżenie do czterech miejsc dziesiętnych przy prawdopodobieństwie, zachowując dokładną postać wyrażenia.

### A. Stała, losowa i mieszana liczba

| Katalog | Reguła |
|---|---|
| A1 | dokładnie 4 żetony |
| A2 | Pois(4) |
| A3 | po połowie Pois(2) i Pois(6) — wybór jednego typu |
| A4 | po połowie Pois(0,5) i Pois(7,5) — wybór jednego typu |

1. Oblicz średnią każdego modelu i opisz, czy parametr jest stały czy zależny od typu.
2. Oblicz teoretyczną wariancję każdego modelu; przy A3 i A4 osobno wypisz oba składniki wariancji całkowitej.
3. Porównaj prawdopodobieństwo pustej karty w A1–A4. Zapisz dokładną postać przed zaokrągleniem.
4. Wyjaśnij różnicę między pustą kartą z potwierdzonym wynikiem 0 a kartą, której liczby nie zapisano. Jak uwzględnisz je w opisie?
5. Trzy przykładowe realizacje A2 to 3, 5, 4. Czy ten zestaw dowodzi, że każda kolejna karta ma mieć wartość 4? Oblicz średnią realizacji i objaśnij jej związek z parametrem.
6. Przygotuj krótką notatkę, która odróżnia A2, A3 i A4 pomimo zgodności średniej. Nie używaj pojedynczego słowa „zmienność” bez podania, z którego składnika wynika.

### B. Suma a wybór

B1: dwa niezależne losowania, Pois(2) oraz Pois(4), po których sumujemy wkłady. B2: wybieramy jeden spośród tych dwóch rozkładów z równą szansą. B3: losujemy jedną liczbę Z~Pois(3) i zapisujemy ją dwukrotnie pod nazwami X i Y. B4: losujemy dwie niezależne liczby o rozkładzie Pois(3).

1. Oblicz średnią i wariancję B1. Uzasadnij zastosowanie twierdzenia o sumie niezależnych zmiennych.
2. Oblicz średnią i wariancję B2. Porównaj z B1 i z jednym rozkładem o parametrze 3.
3. Oblicz średnią i wariancję sumy X+Y w B3. Nie traktuj duplikatu jako nowego losowania.
4. Oblicz średnią i wariancję sumy w B4. Porównaj z B3: która własność pojedynczych wartości pozostała identyczna, a która uległa zmianie?
5. Porównaj prawdopodobieństwo wyniku 0 w B1, B3 i B4. Uzasadnij warunek uzyskania zera w każdej konstrukcji.
6. Zaproponuj kartę metadanych zawierającą dwa niezbędne pola, które odróżnią B3 i B4 nawet wtedy, gdy przypadkowo X i Y mają tę samą liczbę w konkretnym losowaniu.

### C. Podział warunkowy

Katalog C1 zawsze umieszcza cztery żetony na kartce, przy czym każdy niezależnie dostaje etykietę A lub B z jednakową szansą. C2 losuje całkowitą liczbę Pois(4), a następnie stosuje te same niezależne reguły etykietowania. Nazwy A i B nie mają znaczenia poza ćwiczeniem.

1. W C1 wypisz możliwe pary (A,B). Oblicz prawdopodobieństwo każdej pary i sprawdź, czy suma prawdopodobieństw wynosi 1.
2. Podaj wartość oczekiwaną i wariancję A dla C1. Czy A i B mogą być jednocześnie równe 4? Wyjaśnij, skąd wynika zależność między nimi.
3. W C2 podaj bezwarunkowe rozkłady A i B oraz ich wartości oczekiwane i wariancje.
4. Oblicz P(A=0,B=0) w C1 i C2. Wyjaśnij, dlaczego dopiero losowy całkowity zasób dopuszcza obie puste etykiety naraz.
5. Ogranicz C2 do kart z sumą A+B=4. Podaj rozkład A w tej podgrupie i P(A=2,B=2). Porównaj z C1.
6. Opisz, dlaczego z jednej zaobserwowanej pary (2,2) nie można wybrać między C1 i C2. Wskaż, której reguły lub informacji brakuje.

### D. Informacja o typie

Typ T pojawia się z prawdopodobieństwem 1/4, typ U z prawdopodobieństwem 3/4. W T liczba ma rozkład Pois(1), w U Pois(5). Typ jest losowany na nowo dla każdej karty. Wiemy, że wszystkie obserwacje w zadaniu są jedynie matematycznymi możliwościami, nie danymi.

1. Oblicz bezwarunkową średnią i wariancję katalogu zgodnie z regułą mieszanki.
2. Oblicz prawdopodobieństwo karty pustej z uwzględnieniem rzeczywistych wag typów. Porównaj z Pois o tej samej średniej.
3. Wybierz z katalogu tylko potwierdzone puste karty. Ustal udział T w tej grupie, używając ilorazu P(T i N=0) / P(N=0). Nie mówimy o rozpoznaniu, tylko o warunkowaniu w grze.
4. Porównaj uzyskany udział T z jego pierwotnym udziałem 1/4. Wyjaśnij, dlaczego selekcja według liczby zmienia reprezentację typów w grupie.
5. Karta E nie ma wpisu w polu liczby. Czy wolno automatycznie włączyć ją do grupy N=0? Wskaż brakującą informację i zapisz odpowiedź nierozstrzygniętą.
6. Inny organizator podaje tylko średnią 4 i nie ujawnia reguły ani wag typów. Zbuduj drugi model o tej średniej, ale innej wariancji i prawdopodobieństwie zera. Wyjaśnij, która informacja pozwalałaby odróżnić konstrukcje.

## 4. 🎞️ Infografika i materiały uzupełniające

[Interaktywny H5P](../h5p/5_7_praktyka_mieszanka_i_podzial.h5p) zawiera mapę z czterema hotspotami, cztery ręcznie przeglądane fazy, autorską animację GIF po 1,8 sekundy na klatkę i trzy pytania z feedbackiem. Pełny odpowiednik tekstowy jest dostępny bez animacji. Pakiet zapisano i sprawdzono statycznie w repozytorium, nie importowano do Moodle i nie sprawdzono renderu.

- NIST/SEMATECH, [Poisson distribution](https://www.itl.nist.gov/div898/handbook/eda/section3/eda366j.htm), EN, podręcznik statystyczny aktualizowany; definicja, średnia i odchylenie.
- MIT OpenCourseWare, Robert Gallager, [Discrete Stochastic Processes, Chapter 2](https://ocw.mit.edu/courses/6-262-discrete-stochastic-processes-spring-2011/3a19ce0e02d0008877351bfa24f3716a_MIT6_262S11_chap02.pdf), 2011, EN; rozdzielanie niezależnych zdarzeń w matematycznym modelu Poissona.
- MIT OCW, USA, John Tsitsiklis, [L23.2 The Sum of Independent Poisson Random Variables](https://www.youtube.com/watch?v=_IX_9ajyOxI), 24.04.2018, EN, opis wskazuje CC BY-NC-SA; tylko odsyłacz, nie kopiujemy materiału.
- NPTEL-NOC IITM, Indie, [Lecture 06: Poisson Distribution](https://www.youtube.com/watch?v=8MpgZJHcB8w), 06.05.2019, EN, wprowadzenie do rozkładu.
- IIT Kanpur NPTEL, Indie, [noc18-me62 Lec 42: Probability distributions](https://www.youtube.com/watch?v=c9lWdwJ6Yg8), 07.10.2018, EN, opis wymienia napisy regionalne i kilka rozkładów; dostępności napisów nie potwierdzono.

Sprawdzono publiczne metadane odsyłaczy, nie odtwarzano materiałów ani nie potwierdzono praw do ich reprodukcji. Grafiki i animacja są autorskie. Nie wykorzystujemy materiałów do porad klinicznych. Wykonaj [klucz samosprawdzenia](5_7_praktyka_mieszanka_i_podzial_klucz.md) i [osobny zestaw pytań](5_7_praktyka_mieszanka_i_podzial_samosprawdzenie.gift), nie jest to bank oceniania. Wymaga recenzji dydaktycznej przed wykorzystaniem.

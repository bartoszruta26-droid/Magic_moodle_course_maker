# 5.7 🔎 Klucz formujący: mieszanki, sumy i podziały

Klucz do [samodzielnych zadań](5_7_praktyka_mieszanka_i_podzial.md), bez punktacji. Wszystkie reguły dotyczą fikcyjnych papierowych kart. Nie interpretujemy żadnych rzeczywistych zliczeń, nie wyznaczamy progów i nie podejmujemy decyzji klinicznych. Zwróć uwagę, czy odpowiedź wymaga odtworzenia reguły, która wygenerowała liczbę.

## A. Stała, losowa i mieszana liczba

1. A1: liczba ustalona 4, średnia 4. A2: parametr 4 stały w każdym losowaniu, średnia 4. A3: parametr zależny od typu, 2 albo 6, średnia (2+6)/2=4. A4: parametr zależny od typu, 0,5 albo 7,5, średnia (0,5+7,5)/2=4. To cztery odrębne reguły, choć jednowymiarowy opis średniej byłby we wszystkich identyczny. Zapis parametru obok wyniku nie może sugerować, że obie liczby są tym samym; parametr rozkładu stanowi element definicji, a otrzymana liczba stanowi realizację.

2. A1 ma wariancję zero, A2 wariancję 4. W A3 średnia wariancji wewnętrznych wynosi 4. Średnie typów odchylają się o −2 i +2, więc wariancja międzytypowa wynosi 4; łącznie 8. W A4 średnia wariancji wewnętrznych również wynosi 4. Odchylenia średnich typów od 4 wynoszą −3,5 i +3,5, ich kwadraty to 12,25. Drugi składnik ma więc wartość 12,25, łączna wariancja 16,25. W każdym przypadku zmienność wewnątrz jednego typu jest opisana odpowiednim rozkładem Poissona. Różnice wynikają z tego, jak często wybieramy typy i jak różne są ich parametry. Nie wolno zastępować tej konstrukcji twierdzeniem o jakimkolwiek rzeczywistym źródle zmienności.

3. A1: 0. A2: exp(−4)≈0,0183. A3: [exp(−2)+exp(−6)]/2≈0,0689. A4: [exp(−0,5)+exp(−7,5)]/2≈0,3035. Możemy sprawdzić, że wartość dla mieszanki leży między prawdopodobieństwami obu typów. Zwróć uwagę, że mieszanka nie używa wyłącznie małego parametru: połowa szansy dotyczy typu o dużym parametrze. W A4 puste karty są częstsze niż w A2, a jednak średnie globalne są zgodne. To matematyczny skutek reguły, a nie twierdzenie o wartości pustego opisu w innym kontekście.

4. Potwierdzone 0 jest pełnoprawną wartością zmiennej N. Brak wpisu oznacza, że nie znamy wartości N. Jeśli dokonujemy zestawienia pustych kart, wliczamy tylko potwierdzone zera. Brakujące karty opisujemy oddzielnie. W ćwiczeniu nie modelowano częstości braków ani ich przyczyn. Gdy ktoś interpretuje wszystkie puste pola jako zero, zmienia definicję zbioru danych i nie ma podstawy do twierdzenia, że obliczone prawdopodobieństwo odpowiada podanemu rozkładowi.

5. Średnia realizacji to (3+5+4)/3=4. W tym małym przykładowym zestawie równa się parametrowi postawionemu w regule, ale to nie jest gwarancja dotycząca następnej realizacji. Gdyby pojawiły się wartości 2,3,3, ich średnia byłaby inna, mimo że wszystkie są możliwe według Pois(4). Średnia próbki może przypadkiem zgadzać się z parametrem. Nie zastępuje znajomości konstrukcji ani nie przesądza o przyszłym wyniku.

6. Notatka: „W A2 liczby losowane są z jednego rozkładu, którego średnia i wariancja teoretyczna wynoszą 4. W A3 typ zmienia się między parametrami 2 i 6, dodając wariancję międzytypową 4 do średniej wariancji wewnętrznych 4. W A4 rozbieżność parametrów jest większa i składnik międzytypowy wynosi 12,25. Średnia wszystkich trzech modeli wynosi 4, ale rozkłady różnią się również prawdopodobieństwem zera.” Pamiętaj, że wartości wariancji w tej odpowiedzi są parametrami teoretycznymi, nie statystykami z nieznanej próbki.

## B. Suma a wybór

1. W B1 N1 i N2 losowane są niezależnie, a zatem suma ma rozkład Pois(6), wartość oczekiwaną 6 i wariancję 6. Wariancje wolno tu po prostu dodać, ponieważ kowariancja jest zerowa. Twierdzenie o rozkładzie sumy wymaga niezależności całych zmiennych, nie tylko tego, że w dwóch kolumnach występują różne nazwy.

2. W B2 wybieramy jeden rozkład. Wartość oczekiwana to (2+4)/2=3. Średnia wariancja wewnętrzna wynosi 3. Wariancja średnich typów równa się [(2−3)^2+(4−3)^2]/2=1. Łączna wariancja 4. B2 różni się od B1 średnią i wariancją. Z kolei Pois(3) ma tę samą średnią co B2, ale wariancję 3 zamiast 4. Zapis dwóch parametrów nie określa operacji między nimi.

3. W B3 X=Z i Y=Z. Suma równa jest 2Z. Wartość oczekiwana wynosi 2·3=6, wariancja 2^2·3=12. Suma może przyjmować jedynie parzyste wartości, gdyż zawsze jest podwojeniem jednej liczby. Gdybyśmy przez pomyłkę zastosowali twierdzenie o sumie niezależnych zmiennych, otrzymalibyśmy wariancję 6, a także dopuszczalibyśmy wartości nieparzyste. To sprzeczne z jawną konstrukcją B3. Dobrym sposobem kontroli jest sprawdzenie nośnika rozkładu, czyli zbioru wartości, które w ogóle mogą się pojawić.

4. W B4 X i Y są niezależne, oba mają rozkład Pois(3), więc suma ma rozkład Pois(6). Średnia wynosi 6, wariancja 6. Obie kolumny w modelach B3 i B4 mają identyczne rozkłady brzegowe Pois(3). Różni się ich rozkład łączny: B3 leży na przekątnej X=Y, a B4 zawiera różne pary, nie tylko identyczne. Właśnie ta zmiana relacji między zmiennymi decyduje o różnej wariancji i możliwych wartościach sumy.

5. B1: suma jest zerem tylko wtedy, gdy oba niezależne wkłady są zerowe, więc exp(−2)·exp(−4)=exp(−6)≈0,0025. B3: 2Z=0 wtedy i tylko wtedy, gdy Z=0, czyli prawdopodobieństwo exp(−3)≈0,0498. B4: oba niezależne wkłady muszą być zerowe, exp(−3)·exp(−3)=exp(−6). Te wyniki nie opisują ryzyka rzeczywistego; pokazują, że średnia sumy nie wystarcza do wyznaczenia nawet jednego konkretnego prawdopodobieństwa.

6. Pole pierwsze: identyfikator losowania dla każdej kolumny, umożliwiający odróżnienie kopii od oddzielnych zdarzeń w grze. Pole drugie: reguła łączenia, np. „Y jest kopią X” albo „X i Y wylosowano niezależnie według Pois(3)”. Równa wartość dwóch niezależnych kolumn jest możliwa i nie oznacza sama w sobie kopii. Nierówne wartości wykluczają dokładną kopię w ramach B3. Zapis niepewności pozostaje poprawny, jeśli metadane nie zostały udostępnione.

## C. Podział warunkowy

1. Przy dokładnie czterech żetonach liczba A ma rozkład Bin(4,1/2), a B=4−A.

| A | B | P(A,B) |
|---:|---:|---:|
| 0 | 4 | 1/16 |
| 1 | 3 | 4/16 |
| 2 | 2 | 6/16 |
| 3 | 1 | 4/16 |
| 4 | 0 | 1/16 |

Liczby w licznikach są liczbami możliwych układów etykiet. Np. dokładnie dwa A można przypisać pierwszemu i drugiemu, pierwszemu i trzeciemu itd.; istnieje sześć par pozycji. Suma liczników to 16. Nie liczymy jednej pary (2,2) jako pojedynczej możliwości jednakowo prawdopodobnej z (0,4); rozróżniamy parę liczebności i liczbę układów etykiet prowadzących do niej.

2. Średnia A wynosi np=4·0,5=2, wariancja np(1−p)=1. B ma taką samą średnią i wariancję. Jednak obie liczby nie mogą jednocześnie wynosić 4. Zależność wynika z warunku sumy 4, nie z naruszenia założenia niezależnego etykietowania poszczególnych żetonów. W rzeczywistości w tym modelu kowariancja A i B wynosi −Var(A)=−1. Gdy A rośnie w ramach ustalonej sumy, B maleje o tę samą liczbę. Związek zachodzi między łącznymi liczebnościami, a nie między pojedynczymi losowaniami etykiet.

3. W C2 bezwarunkowo A i B są niezależne oraz mają rozkłady Pois(2). Ich średnie i wariancje wynoszą 2. Mimo zgodności wartości oczekiwanych z C1, wariancje są inne. Różnica wynika z losowania całkowitej liczby żetonów przed nadawaniem etykiet. Nie wystarczy odczytać „każdy żeton otrzymuje A z prawdopodobieństwem 1/2”; trzeba ustalić także status całkowitej liczby.

4. W C1 prawdopodobieństwo (0,0) wynosi zero, ponieważ suma jest zawsze 4. W C2 obie liczby są zerowe wtedy i tylko wtedy, gdy całkowita liczba jest zerem. Prawdopodobieństwo wynosi exp(−4)≈0,0183, równoważnie exp(−2)·exp(−2). Nie wolno liczyć tej możliwości w grupie kart, o których wiemy, że zawierały dokładnie cztery żetony. Porównywanie prawdopodobieństw bez zapisania warunku prowadziłoby do pozornej sprzeczności.

5. Przy warunku A+B=4 katalog C2 daje dokładnie rozkład Bin(4,1/2), tak samo jak C1. P(A=2,B=2|A+B=4)=6/16=0,375. Warunkowanie usuwa zmienność całkowitej liczby z tej podgrupy. Nie jest sprzeczne z bezwarunkową niezależnością. Wniosek praktyczny dla pracy papierowej: przy publikowaniu tabeli zaznacz, czy przedstawia cały katalog, czy jedynie karty o określonej sumie.

6. Para (2,2) jest możliwa zarówno w C1, jak i w C2. Sam zapis jednej pary nie określa konstrukcji. Potrzebujemy informacji, czy całkowita liczba jest ustalona w regulaminie, czy losowana przed etykietowaniem. Przy małej liczbie obserwacji nawet identyczne sumy mogłyby wystąpić przypadkowo w losowym katalogu. Zaznaczenie rozróżnienia między regułą a realizacją jest ważniejsze niż zgadywanie mechanizmu na podstawie wyglądu jednej tabeli.

## D. Informacja o typie

1. Średnia wynosi (1/4)·1+(3/4)·5=4. Składnik wariancji wewnętrznej wynosi 4. Wariancja średnich typów to (1/4)(1−4)^2+(3/4)(5−4)^2=9/4+3/4=3, łącznie 7. Tym razem typy mają nierówne wagi, dlatego nie stosujemy prostego podziału przez dwa. Kontrola: oba składniki są nieujemne.

2. P(N=0)=(1/4)exp(−1)+(3/4)exp(−5)≈0,0970. Przy jednym rozkładzie Pois(4) byłoby to exp(−4)≈0,0183. Oba modele mają oczekiwaną liczbę 4, jednak prawdopodobieństwo konkretnego wyniku jest różne. Nie wolno z tego formułować wniosku o przyczynach rzeczywistych danych; obliczenie dotyczy dwóch jawnie zadanych reguł gry.

3. P(T i N=0)=(1/4)exp(−1)≈0,0920. Dzielimy tę liczbę przez 0,0970 (najlepiej niezaokrąglone wyrażenie z odpowiedzi 2). Otrzymujemy około 0,9479. Jest to udział typu T wśród pustych kart w tym modelu. Nie mówi o pewności typu pojedynczej karty i nie jest wskaźnikiem żadnej rzeczywistej klasyfikacji.

4. Początkowy udział T wynosi 0,25. Po wyborze wyłącznie pustych kart udział T rośnie, ponieważ pusta karta ma większe prawdopodobieństwo przy λ=1 niż przy λ=5. Nie zmieniliśmy początkowej reguły losowania typu. Zmieniliśmy grupę, względem której obliczamy prawdopodobieństwo. Jeśli później przedstawimy tę grupę jako cały katalog, błędnie przypiszemy jej pierwotny udział typów.

5. Nie. Karta E ma nieznaną liczbę. Być może jest pusta, być może zawiera dodatnią liczbę żetonów. Nie wiemy również, czy brak jest zależny od typu. Informacja „potwierdzono N=0” musi być oddzielona od stwierdzenia „brakuje pola N”. Obliczenia warunkowe opierają się na pierwszym zdarzeniu, nie na drugim.

6. Pois(4) jest przykładem o średniej 4, wariancji 4 i P(0)≈0,0183, w odróżnieniu od mieszanki o wariancji 7 i P(0)≈0,0970. Karta zawsze z czterema żetonami miałaby jeszcze inną wariancję, zero, i prawdopodobieństwo zera równe zero. Uczestnik może użyć któregokolwiek kontrprzykładu, o ile poprawnie opisuje konstrukcję. Pełny opis reguły obejmuje typy, wagi i parametry, a nie tylko średnią.

## 🌱 Rubryka samooceny

| Umiejętność | Wyjaśniam samodzielnie | Potrzebuję przykładu | Wracam do teorii |
|---|---|---|---|
| Parametr i realizacja | rozróżniam A1/A2 i pojedynczy wynik | wracam do W | przyjmuję średnią za gwarancję |
| Mieszanka | liczę dwa składniki wariancji | odtwarzam A3 | wstawiam średnią λ do funkcji zamiast mieszać |
| Suma | odróżniam B3 od B4 | porównuję sumy i zero | traktuję kopię jak niezależne losowanie |
| Warunek | rozpisuję pary C1 i wyjaśniam C2 | używam tabeli 16 możliwości | utożsamiam warunkowy i bezwarunkowy opis |
| Brak danych | oddzielam potwierdzone zero od pustego pola | wracam do D5 | wpisuję zero w nieznane pole |

Wybierz obszar do poprawy i powtórz odpowiednie zadanie. Zapisz pełne wyrażenie, a następnie liczbowy wynik. Feedback w [samosprawdzeniu](5_7_praktyka_mieszanka_i_podzial_samosprawdzenie.gift) wyjaśnia najczęstsze pomyłki. Nie wyprowadzaj z tych ćwiczeń wniosków o realnym obrazowaniu ani nie próbuj dopasować do rzeczywistych danych bez specjalistycznego kontekstu. Materiał nie został zaimportowany do Moodle.

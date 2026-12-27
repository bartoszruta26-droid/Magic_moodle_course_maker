# 6.5 🔎 Klucz formujący: reprezentant punktowy i obwiednia

Klucz do [samodzielnych zadań](6_5_praktyka_punkt_i_obwiednia.md). Nie stosujemy punktacji, nie interpretujemy żadnych rzeczywistych badań. Wszystkie operacje dotyczą fikcyjnych współrzędnych na papierze. Celem jest objaśnianie niezależnych własności geometrycznych i ograniczeń redukcji informacji.

## A. Wagi a położenie reprezentanta

1. Obliczenia:

| Wersja | Suma wag | Suma w·x | Suma w·y | Reprezentant |
|---|---:|---:|---:|---|
| A1 | 4 | 12 | 12 | (3,3) |
| A2 | 8 | 24 | 12 | (3; 1,5) |
| A3 | 16 | 48 | 24 | (3; 1,5) |
| A4 | 8 | 36 | 24 | (4,5; 3) |
| A5 | 8 | 24 | 24 | (3,3) |

Uwaga do przecinka dziesiętnego w polskim zapisie: A2 i A3 mają x=3, y=1,5. Używamy średnika jako separatora współrzędnych, aby nie pomylić go z przecinkiem dziesiętnym; w A4 odpowiednio (4,5; 3). Wszędzie, gdzie współrzędne są niecałkowite, należy zachować odrębne pola x oraz y. W innych przykładach z całkowitymi liczbami przyjęto zwykły zapis z przecinkiem oddzielającym współrzędne. To kwestia zapisu, nie arytmetyki.

2. A1 i A5 mają identyczne P=(3,3). Wagi A5 są dwukrotnością wag A1. A2 i A3 mają identyczne P=(3; 1,5). A3 jest dwukrotnością A2. Jednak liczby żetonów są różne. W obu przypadkach zarówno licznik, jak i mianownik każdej współrzędnej zostały podwojone. Iloraz pozostał niezmienny. Nie możemy na podstawie P odtworzyć, czy zastosowano jedną, dwie, czy sześć kopii pełnego układu wag.

3. A1→A2 daje zmianę x równą zero i zmianę y równą −1,5. Wagi zwiększono przy dwóch dolnych miejscach A i B, które mają y=0, lecz są równomiernie rozłożone poziomo. W A1→A4 y pozostaje równe 3, x zwiększa się o 1,5. Tym razem większe wagi przypisano dwóm prawym miejscom B i C o x=6, zrównoważonym w pionie. To dwa odrębne sposoby przesuwania matematycznego reprezentanta w tej samej geometrii.

4. Obwiednia R pozostaje kwadratem od zera do sześciu w obu osiach. Wyznacza ją lista czterech punktów odniesienia, nie wagi. Zmiana średniej ważonej nie jest zmianą obwiedni. Gdyby któraś z pozycji została usunięta z mapy odniesienia, wówczas należałoby przeliczyć obwiednię, ale nie zaszło to w poleceniu. Nie utożsamiaj dwóch warstw danych tylko dlatego, że mają wspólne współrzędne.

5. Przykład: A=1,5; B=0,5; C=1,5; D=0,5. Suma czterech wag wynosi 4. Poziomo mamy 6·(B+C)=6·2=12; pionowo 6·(C+D)=12. Po podzieleniu przez 4 uzyskujemy P=(3,3). Ten wynik jest identyczny jak A1, ale rozkład różni się między parami przekątnych. Otrzymaliśmy konstruktywny kontrprzykład dla twierdzenia, że nawet znajomość sumy i średniej wystarcza do ustalenia pełnego rozkładu.

6. Notatka: „W A2 i A3 reprezentant P jest taki sam; wagi A3 są dwukrotnością A2, a łączny wkład wynosi odpowiednio 8 i 16. Geometria miejsc i proporcje pozostają takie same. Do rozróżnienia wersji potrzebujemy sumy wag lub ich pełnych wartości.” W innych przypadkach nawet identyczna suma nie zapewni identyczności listy, jak pokazuje odpowiedź 5. Zapisuj więc nie tylko wynik punktowy, lecz także pochodzenie obliczenia.

## B. Równe pola, różne geometrie

1. B1: 6·2=12. B2: 3·4=12. B3: podstawa 6, wysokość 4; pole 6·4/2=12. W każdym przypadku pole jest takie samo, ale kształt i proporcje boków są różne. Nie można z pojedynczej liczby odtworzyć długości wszystkich boków. W modelu kratki liczby nie mają żadnego klinicznego znaczenia.

2. B1: 0≤x≤6 i 0≤y≤2. B2: 0≤x≤3 i 0≤y≤4.

| Punkt | B1 | B2 |
|---|---|---|
| Q1=(5,1) | wnętrze | poza |
| Q2=(1,3) | poza | wnętrze |
| Q3=(3,2) | brzeg | brzeg |
| Q4=(2,2) | brzeg | wnętrze |

Warunki są łączne: sprawdzenie tylko jednej osi pozostawiłoby drugi wymiar bez odpowiedzi. Q1 spełnia warunek pionowy B2, ale nie poziomy. Q2 spełnia warunek poziomy B1, ale nie pionowy. W obu obszarach Q3 jest na brzegu, lecz chodzi o różne boki. Tabela zachowuje tę informację zamiast zbiorczej etykiety, która zacierałaby różnicę między geometriami.

3. Prosta przechodzi przez punkty (6,0) i (0,4). W postaci odcinkowej mamy x/6+y/4=1, równoważnie 2x+3y=12. Dla trójkąta B3 warunki to x≥0, y≥0 i 2x+3y≤12. Dla Q3: 2·3+3·2=12, więc punkt leży na skośnym boku. Jego współrzędne są w zakresie odcinka między wierzchołkami. Nie rozciągamy samej prostej poza granice trójkąta i nie pomijamy innych boków.

4. Q1 jest we wnętrzu B1. W B3 suma 2·5+3·1=13 jest większa od 12, więc Q1 jest poza obszarem. Identyczność pól niczego tutaj nie przesądzała. W przykładzie W podobnie zmiana trójkąta odniesienia przy niezmienionym punkcie zmieniła relację geometryczną; obecnie nawet pole pozostaje stałe. To pokazuje, jakie informacje moglibyśmy utracić przy redukcji wielokąta do pola.

5. Q4=(2,2) jest na górnym boku B1, we wnętrzu B2 i we wnętrzu B3, ponieważ 2·2+3·2=10<12 i obie współrzędne są dodatnie. We wszystkich obszarach punkt należy do zbioru, ale szczegół tej przynależności nie jest ten sam. Jeżeli pytanie dotyczy tylko przynależności, odpowiedź „tak” jest zgodna z definicją zamkniętego obszaru. Jeśli pytanie dotyczy wnętrza, staje się niewystarczająca. Sprecyzuj właściwy zakres pytania.

6. Przykład B4 o wierzchołkach (0,0), (2,0), (2,6), (0,6). Pole 2·6=12, a Q2=(1,3) spełnia ścisłe nierówności 0<x<2, 0<y<6. Q1=(5,1) nie spełnia warunku x≤2. Dopuszczalnych odpowiedzi jest wiele, pod warunkiem zachowania własności z zadania. Niepotrzebne jest dobieranie obszaru do jakiejkolwiek sytuacji dotyczącej człowieka. To konstrukcja geometryczna istniejąca wyłącznie w zadaniu.

## C. Obwiednia a pełna lista

1. Obwiednię wyznaczają A,B,C,D. E i F leżą we wnętrzu kwadratu, więc przy eksporcie tylko listy wierzchołków nie są zachowane jako indywidualne wpisy. Kwadrat nadal je zawiera. Wniosek nie mówi, że punkty E lub F zostały usunięte z pierwotnego katalogu: mówi wyłącznie o sposobie jego streszczenia.

2. Usunięcie E nie zmienia wierzchołków ani pola 36. Zmniejsza liczbę punktów z sześciu do pięciu. Informacji tej nie przechowa sama obwiednia. To przykład operacji wykonanej na pełnym zbiorze, której nie widać w reprezentacji zredukowanej.

3. Bez D obwiednia jest trójkątem o wierzchołkach A,B,C. Poza nierównościami x≤6, y≥0 ma bok y=x, przy czym wnętrze jest poniżej tej przekątnej. E=(3,3) leży na boku A-C, a F=(3,1) we wnętrzu. Ani E, ani F nie rozszerzają trójkąta. Pole wynosi 18. Punkt E leży na brzegu, ale nie jest wierzchołkiem obwiedni: wypada pośrodku prostego odcinka A-C. To ważne rozróżnienie między punktem brzegowym a punktem skrajnym.

4. Zbiór pierwszy: A,B,C,D. Drugi: A,B,C,D,E,F. Obie obwiednie są identycznym kwadratem, ale liczebności zbiorów wynoszą 4 i 6. Istnieje nieskończenie wiele możliwych punktów wewnętrznych, które można dodać bez zmiany kwadratu. Nie ma jednoznacznego odwrotnego przekształcenia z obwiedni do pełnej listy. Gdyby dokument wymagał pełnej listy, należałoby zachować ją osobno, zamiast odgadywać z rysunku.

5. Punkty współliniowe mają obwiednię będącą odcinkiem od (1,2) do (5,2). Pole dwuwymiarowe wynosi zero. Długość odcinka wynosi 4 umowne jednostki. Zero pola nie oznacza braku punktów ani braku obwiedni. Kwadrat jest obszarem dwuwymiarowym; odcinek jest zbiorem jednowymiarowym osadzonym na tej samej płaszczyźnie.

6. Notatka: „Obwiednia to najmniejszy wypukły zbiór zawierający wszystkie znane punkty; nie przechowuje listy punktów wewnętrznych ani brzegowych niebędących wierzchołkami. W wersjach C udział poszczególnych punktów zależy od kompletnej listy, nie pola obwiedni. Sam eksport obwiedni nie jest pełnym eksportem zbioru.” Takie sformułowanie rozdziela geometrię od pochodzenia danych.

## D. Niepełna mapa

1. D1 daje kwadrat o boku 4. D2 daje trójkąt z trzema znanymi wierzchołkami, ponieważ (1,1) jest wewnątrz: 1+1<4. Nie powstaje dodatkowy bok. Przy innych nieopisanych wariantach geometria mogłaby jeszcze wyglądać inaczej.

2. D1: pole 16, P=(3,2) jest we wnętrzu kwadratu. D2: pole 8, P=(3,2) jest poza, ponieważ 3+2=5>4. Punkt P obliczono niezależnie; nie zmienia się w tych wariantach. Nie stosujemy własności średniej wypukłej punktów R, ponieważ P nie został określony jako średnia tych samych punktów.

3. Q=(1,1) należy do wnętrza obu obszarów. Dla porównywanych dwóch wariantów informacja o przynależności Q jest zgodna. Co więcej, każdy dodatkowy wierzchołek obwiedni zawierającej trzy znane punkty nie usuwa już ich trójkąta: Q pozostanie wewnątrz, przy założeniu niezmienionego zbioru potwierdzonych punktów. Nie oznacza to, że potrafimy ustalić pole pełnej obwiedni. Zidentyfikowaliśmy tylko własność odporną na rozważane uzupełnienie.

4. Prostokąt od (0,0) do (8,2) również ma pole 16. Nie jest jednak zgodny ze wszystkimi potwierdzonymi punktami D, ponieważ nie zawiera (0,4). Pole samo nie dowodzi identyczności z wersją D1. Potrzeba identyfikatora wersji, kompletnej listy punktów wraz z układem współrzędnych i potwierdzonego związku wydruku z tą listą. Wniosek „D1” bez tych danych byłby domysłem, nawet jeśli jedna liczba do niego pasuje.

5. Porównanie wymaga zgodnej skali współrzędnych, wspólnego początku i orientacji osi. „Podwojona kratka” może oznaczać inny sposób zapisu, a bez legendy nie ustalimy właściwego przeliczenia. Nie mnożymy automatycznie współrzędnych przez dwa; sprawdzamy definicję. Różne jednostki liczbowe nie powinny być traktowane jako bezpośrednio porównywalne.

6. Modelowa notatka: „Znane są trzy wierzchołki i punkt P w deklarowanej mapie. W wariancie D1 obwiednia obejmuje P we wnętrzu, w D2 P jest poza. Q należy do wnętrza obu wariantów. Czwarty wpis, pełna wersja mapy i legenda są niepotwierdzone; położenia P względem rzeczywistej kompletnej mapy nie rozstrzygnięto”. Doprecyzuj, że rzeczywista oznacza tutaj pełną fikcyjną mapę katalogu, nie dane osoby.

## 🌱 Rubryka samodzielna

| Cel | Wyjaśniam samodzielnie | Potrzebuję przykładu | Wracam do teorii |
|---|---|---|---|
| Średnia ważona | zapisuję obie sumy i mianownik | powtarzam A2 | mylę sumę z położeniem |
| Pole i kształt | przedstawiam trzy obszary o równym polu | porównuję B1/B2 | traktuję pole jak geometrię |
| Wnętrze i brzeg | wyjaśniam Q3/Q4 | rysuję warunki na kratce | używam tylko tak/nie |
| Obwiednia a dane | podaję kontrprzykład C | przypominam sobie E i F | odtwarzam listę z obwiedni |
| Brak informacji | odróżniam D1/D2 | wypisuję warunki | wybieram domyślną wersję |

Nie sumuj kategorii. Wybierz trudność, zapisz poprawioną odpowiedź, a następnie przejdź do [12 pytań](6_5_praktyka_punkt_i_obwiednia_samosprawdzenie.gift). Własności obwiedni i punktu są tu wyłącznie matematyczne; nie należy ich przenosić na rzeczywistą równowagę, ocenę funkcji lub bezpieczeństwo. Materiał wymaga recenzji dydaktycznej i nie został zaimportowany do Moodle.

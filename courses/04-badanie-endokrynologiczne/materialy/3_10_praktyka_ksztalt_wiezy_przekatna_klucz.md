# 3.10 🔑 Klucz formujący: figury i ograniczenia geometryczne

Poniższe rozwiązania są przeznaczone wyłącznie do nauki geometrii figur i sprawdzania konkretnych relacji w fikcyjnym modelu papierowym. Nie opisują stawów, kości, możliwości ruchu człowieka, mechanizmu urazu, badań, diagnoz lub terapii. Punkty samooceny mają wskazać, które pojęcia warto powtórzyć, a nie kwalifikować uczestnika do jakiejkolwiek praktyki. Nie wykonuj ruchów rzeczywistymi obiektami; wszystkie informacje do rozwiązania są zapisane w tekście.

## Stacja 1 — przystające figury i suma boków

Każda karta ma sumę długości 12, także E. E jest jednak zestawem zdegenerowanym: 2+4=6, czyli suma dwóch krótszych długości równa się najdłuższej. Przy próbie ułożenia trzech punktów na płaszczyźnie punkty musiałyby znaleźć się na jednej linii. Nie powstaje wewnętrzny obszar trójkąta o dodatnim polu. Zatem należy rozróżnić sumę trzech odcinków jako listę liczb od obwodu istniejącego, niezdegenerowanego wielokąta. Nie wystarczy, że trzy dodatnie długości po dodaniu dają poprawną liczbę.

A i B mają po trzy odpowiednio równe boki 3,4,5. Na podstawie cechy bok–bok–bok są przystające. C ma wszystkie boki 4; D ma dwa boki 5 i jeden 2, więc żaden z tych dwóch zestawów nie odpowiada zestawowi boków A. Mimo wspólnego obwodu figury nie są przystające. Cechę przystawania stosujemy do odpowiednich boków, nie tylko do przypadkowo zgodnych sum. Jeżeli w rozwiązaniu wskazałeś A i C ze względu na obwód 12, sprawdź, czy C ma bok długości 3 albo 5. Nie ma go, choć łączna długość jest zgodna.

Współrzędne A: punkt A=(0,0), B=(3,0), C=(3,4). Przesunięcie o (2,1) daje A'=(2,1), B'=(5,1), C'=(5,5). Odległość AB=3, BC=4, AC=5. Po przesunięciu A'B'=3, B'C'=4, A'C'=√(3²+4²)=5. Równość wszystkich odległości wewnętrznych zachowuje kształt i wielkość. Obwód pozostaje 12. Położenie zmieniło się względem początku układu, ponieważ każdy wierzchołek uzyskał inny adres.

Prawidłowy opis: „A i B są przystające; w B wszystkie współrzędne zwiększono o ten sam wektor (2,1), ale odległości pomiędzy odpowiednimi wierzchołkami pozostają niezmienione”. Z praktycznego punktu widzenia można podać dwa opisy tego samego wyniku: opis struktury figury zawiera jej boki, natomiast opis lokalizacji zawiera punkty. Jeśli opis ma być wykorzystany do ponownego narysowania obiektu w tym samym miejscu, dane o samym kształcie nie są wystarczające.

## Stacja 2 — romb i jego identyfikatory

W każdym wariancie długość jednego boku wyznacza pierwiastek z a²+b². W R jest to √(9+16)=5, w S √(16+9)=5, w T √(25/2+25/2)=5. Obwód wszystkich trzech rombów wynosi 20.

| Romb | AC | BD | pole |
|---|---:|---:|---:|
| R | 6 | 8 | 24 |
| S | 8 | 6 | 24 |
| T | 5√2 | 5√2 | 25 |

Pole każdego rombu obliczamy jako połowę iloczynu przekątnych: R ma 6×8/2=24, S 8×6/2=24, T (5√2×5√2)/2=25. T jest kwadratem ustawionym w innej orientacji niż typowy schemat o bokach równoległych do osi. R i S są przystające jako nieetykietowane figury: można obrócić jeden z nich o 90° wokół początku układu, aby otrzymać drugi zestaw wierzchołków. Jednakże po takim obrocie identyfikatory nie odpowiadają sobie w pierwotnej kolejności. Jeśli bezwzględnie wymagamy odpowiedniości A→A, C→C, to odległość A–C jest różna: 6 wobec 8. Nie istnieje wtedy przekształcenie zachowujące odległości i tę szczególną odpowiedniość, ponieważ odległości pomiędzy odpowiednio tymi samymi nazwami nie są równe. Mamy zatem dwa różne pytania: czy kształty figury mogą się pokryć przy odpowiednim przyporządkowaniu, oraz czy zachowują konkretne etykietowane relacje.

T nie jest przystające do R nawet przy dowolnym obrocie i właściwym przyporządkowaniu wierzchołków, ponieważ jego pole różni się od R, a odległości przekątnych mają inne wartości. Własności pozostające wspólne we wszystkich trzech: cztery boki po 5, obwód 20, geometryczne własności rombu. Pole R i S jest wspólne, a ich para przekątnych jest wspólna jako nieuporządkowany zbiór długości, nie jako przypisanie do konkretnych identyfikatorów. Pole T jest inne. Podpis powinien jawnie określać, czy porównanie wymaga utrzymania etykiet, czy jedynie istnienia odpowiedniego przyporządkowania. To drobna zmiana pytania, która może zmienić wynik porównania.

## Stacja 3 — przekątna i dopuszczalne położenia

Z A=(−3,0), C=(3,0) i B=(x,y) wynika AB²=(x+3)²+y², BC²=(x−3)²+y². Obie odległości to 5, więc obie kwadratowe wartości wynoszą 25. Odejmując równania, mamy (x+3)²−(x−3)²=12x=0, czyli x=0. Następnie dla odległości AB otrzymujemy 3²+y²=25, zatem y²=16. Możliwe położenie B to (0,4) lub (0,−4).

D także ma odległość 5 od obu końców przekątnej, bo wszystkie cztery boki mają długość 5. Dostajemy te same dwie możliwości. W wypukłym czworokącie wierzchołki B i D leżą po przeciwnych stronach przekątnej AC. Jeżeli B=(0,4), wtedy D=(0,−4). Jeżeli B=(0,−4), wtedy D=(0,4). W obu przypadkach BD=8, pole wynosi 6×8/2=24. Z dwóch rozwiązań jedno jest odbiciem drugiego przy zachowaniu A i C. Wewnętrzny kształt nie zmienia się, lecz położenia etykiet B i D względem przyjętej strony podstawy ulegają zmianie.

Jeżeli nie wymagamy przeciwnych stron i nie wymagamy różnych wierzchołków, równania odległości dopuszczają także B=D=(0,4) albo B=D=(0,−4). W tej sytuacji cztery odcinki zapisane w katalogu nie tworzą wypukłego czworokąta o czterech różnych wierzchołkach. Obie dodatkowe możliwości są odrzucone przez pierwotną definicję zadania, a nie przez same równania odległości. Nie stanowi to instrukcji konstrukcji realnego mechanizmu. Wskazuje, że oprócz liczb ważne są warunki geometryczne, bez których otrzymalibyśmy rozwiązania niepasujące do opisanego obiektu.

Jeżeli uczestnik wybrał B=(0,4) i D=(0,−4) od razu, lecz nie uzasadnił, dlaczego położenia są przeciwne, warto wrócić do warunku wypukłości. Gdy wprowadzamy dodatkową etykietę „B nad AC”, ustalamy jeden z dwóch konkretnych sposobów rozmieszczenia. Nie zmieniamy długości ani pola figury. W zakresie geometrii oznacza to przejście od przystawania do wybranego przedstawienia z ustalonymi adresami.

## Stacja 4 — współrzędne a odległości

| Karta | AB | BC | CA |
|---|---:|---:|---:|
| U | 4 | 3 | 5 |
| V | 4 | 3 | 5 |
| W | 4 | 3 | 5 |

W U B i C różnią się o 3 w osi pionowej, w V o −3, w W o 3. Długość jest nieujemna, więc wszystkie trzy odcinki BC mają 3. Odcinek CA to przeciwprostokątna o przyprostokątnych 4 i 3, zatem długość 5. Z cechy bok–bok–bok wszystkie trzy figury są przystające. U i V różnią się stroną względem linii AB; C leży odpowiednio nad i pod linią y=0. W jest przesunięciem U o (1,2), co zachowuje kształt i wszystkie odpowiadające sobie odległości, ale zmienia absolutne współrzędne każdego punktu. Linia podstawy W ma y=2, a nie y=0.

Kontrprzykład dla redaktora: „U i V są przystające, lecz C=(4,3) w U oraz C=(4,−3) w V, więc współrzędne nie są wspólne”. Etykieta o kształtach: „trójkąty o bokach 4,3,5, przystające”. Etykieta o adresach: „U i V mają wspólną podstawę AB, a C leży po różnych stronach tej podstawy. W ma ten sam kształt co U, lecz przesunięty o (1,2)”. Do odróżnienia U i V przy wspólnej podstawie wystarczy ustalenie, po której stronie podstawy znajduje się C, albo jego pełnych współrzędnych. Nie wolno przyjąć, że różnica znaku współrzędnej oznacza ujemną długość odcinka. Kierunek zobrazowany w zapisie nie jest wielkością odległości.

## Stacja 5 — wersje informacji

| Wersja | bok | AC | BD | pole | współrzędne |
|---|---|---|---|---|---|
| V1 | 5 | nieustalona | nieustalona | nieustalone | nieustalone |
| V2 | 5 | 6 | 8 | 24 | nieustalone bez ramy |
| V3 | 5 | 6 | 8 | 24 | B=(0,4), D=(0,−4) w zadanej ramie |
| V4 | nieustalony | nieustalona | nieustalona | nieustalone | nieustalone |

W V1 z definicji rombu wynika równość boków, a obwód 20 pozwala podzielić sumę przez 4. Nie znamy przekątnych, więc nie wyznaczamy pola. V2 przekazuje długość oznaczonej przekątnej, która wraz z bokami we wskazanym wypukłym kształcie wyznacza drugą przekątną i pole. V3 dodaje położenia A i C oraz informację, po której stronie odcinka jest B, dzięki czemu wyznaczamy konkretne współrzędne pozostałych punktów w wybranym układzie. V4 opisuje wyłącznie obwód bez podania rodzaju figury. Nie pozwala wyznaczyć długości pojedynczego boku. Nawet jeśli obwód takiej figury jest równy obwodowi rombu, nie ma podstawy do przypisania mu własności rombu.

Przykładowe etykiety: „Wiemy o kształcie: wypukły romb o bokach 5 i oznaczonych przekątnych 6 oraz 8”. „Wiemy o położeniu w V3: A i C mają wskazane współrzędne, B leży powyżej, D poniżej”. „Nie ustalono położenia V2 względem kartki”. Własny przykład: wybierz a=2, b=√21; suma kwadratów połówek wynosi 4+21=25. Przekątne 4 oraz 2√21 dają pole 4√21 około 18,3, odmienne od 24. Ten przykład spełnia warunki rombu i długości boków; nie jest przystający do R1. Inny poprawny przykład może wykorzystać a=b=5/√2, dając pole 25. Oba warianty pokazują, że w modelu V1 obwód nie wyznacza unikalnego pola.

## 📋 Rubryka samooceny (informacyjna, bez progu)

- **2 pkt:** poprawna identyfikacja trójkąta zdegenerowanego i pary przystającej, obliczenie przesuniętych współrzędnych.
- **2 pkt:** poprawne boki, przekątne i pola R,S,T, oraz rozróżnienie przystawania z etykietami i bez nich.
- **2 pkt:** poprawne równania odległości i dwa dopuszczalne położenia B/D, z uwzględnieniem wypukłości.
- **2 pkt:** prawidłowe odległości U,V,W, wyjaśnienie przystawania i różnego położenia.
- **2 pkt:** tabela V1–V4 z poprawnym opisem poszczególnych zakresów danych.
- **2 pkt:** własny dodatkowy romb ze zgodnym bokiem i zmienionym polem, poprawne podpisy o kształcie i lokalizacji.

Możesz przyznać sobie jeden punkt za częściowe wykonanie, zero za element pominięty. Suma dwunastu punktów jest informacją do własnej powtórki, nie oceną ani formalnym zaliczeniem. Jeżeli odpowiedź różni się od klucza, najpierw sprawdź, czy użyłeś takiej samej odpowiedniości etykiet i tych samych warunków geometrycznych. To ważniejsze niż mechaniczne poprawienie jednej liczby. Nie stosuj tych kart do rzeczywistych badań, ruchów ani oceny człowieka.

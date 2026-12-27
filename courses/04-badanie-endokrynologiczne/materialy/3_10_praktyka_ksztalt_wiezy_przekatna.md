# 3.10 📐 Pracownia formująca: sztywność figury, więzy geometryczne i zmiana kształtu

**Powiązanie:** moduł 3.10 badanie układu kostno-stawowego – bezpieczny, niezależny model edukacyjny służący rozumieniu pojęć geometrii i ograniczeń w opisie ruchu figur. Materiał formujący, nieoceniany, do samodzielnej pracy, bez progu zaliczenia.

> Wszystkie figury są abstrakcyjnymi schematami z papierowego katalogu geometrii. Nie przedstawiają kości, stawów, organizmu, pomiarów osoby, badania fizykalnego, rzeczywistych ruchów lub urządzeń. Nie wykonujemy żadnych manewrów, badania, ćwiczeń ruchowych, procedur, terapii ani diagnoz. Kąty i długości podano wyłącznie w ramach zadań geometrycznych. Nie interpretujemy ich jako parametrów anatomicznych lub klinicznych. Nie budujemy rzeczywistego mechanizmu: pracujemy na papierze.

**Czas:** 155 minut, w tym 115 minut praktyki. Wystarczy kartka, ołówek lub tabela tekstowa. Zadania nie wymagają rysunków w skali; można obliczać wartości na podstawie podanych współrzędnych. Nie wykorzystujemy danych osobowych, pomiarów ani fizycznych prób.

## 🎯 Efekty samodzielnej nauki

- Rozróżnienie niezmiennika długości od niezmiennika kształtu całej figury.
- Wyjaśnienie cechy przystawania bok–bok–bok w trójkącie i odróżnienie jej od porównania czterech boków czworokąta.
- Rozpoznanie roli przekątnej jako dodatkowej relacji geometrycznej w wypukłym czworokącie.
- Odróżnienie zmiany położenia sztywnej figury od zmiany jej wewnętrznego układu wierzchołków.
- Porównanie różnych konfiguracji papierowego rombu według obwodu, pola i przekątnych.
- Zapisywanie, czy dane określają kształt, położenie, orientację lub tylko wybrane relacje.

## 📘 Teoria: co pozostaje niezmienne?

W geometrii dwie figury są przystające, jeżeli można je wzajemnie na siebie nałożyć za pomocą przekształcenia zachowującego odległości, w tym przesunięcia, obrotu i odbicia. Takie przekształcenie może zmieniać współrzędne punktów względem kartki, lecz nie zmienia odległości między odpowiadającymi sobie punktami figury. Warto rozróżnić własności wewnętrzne figury od jej położenia, ponieważ zapis współrzędnych zależy od wybranego układu odniesienia. Gdy porównujemy wyłącznie kształt i wielkość, położenia mogą być różne. Jeśli rozpatrujemy konkretną mapę z ustalonymi adresami, różnica położeń również ma znaczenie. Nie ma jednego opisu odpowiedniego dla obu celów bez określenia zakresu.

Cecha przystawania trójkątów bok–bok–bok oznacza, że trzy odpowiednie długości boków wyznaczają ten sam kształt i wielkość trójkąta, jeśli taki niezdegenerowany trójkąt istnieje. Nie określają jednak jego bezwzględnego położenia na stronie ani tego, czy wierzchołek leży powyżej, czy poniżej wybranej podstawy. Dwa odbicia lustrzane są przystające, ale mogą mieć inny adres na siatce. Samo zachowanie obwodu trójkąta nie gwarantuje zachowania jego boków: różne trójki liczb mogą mieć tę samą sumę. Zatem nie wystarczy ogólne hasło o stałości obwodu, gdy pytamy o stałość geometrii.

Dla wypukłego czworokąta cztery długości boków nie muszą określać jego kształtu. Kwadrat i różne romby mogą mieć jednakowe cztery boki, lecz odmienne kąty i przekątne. W naszej fikcyjnej pracowni opisy nie są modelami biologicznymi, lecz ilustracjami tego matematycznego faktu. Schemat złożony z samych odcinków o ustalonej długości może mieć wiele dopuszczalnych konfiguracji. Dodanie do opisu długości jednej przekątnej tworzy dwa trójkąty o znanych odpowiednich bokach. Jeśli czworokąt jest wypukły, wierzchołki nieleżące na tej przekątnej znajdują się po jej przeciwnych stronach. W tych warunkach dwa trójkąty wyznaczają kształt czworokąta do przystawania. Nie wynika z tego, że w świecie materialnym dodanie elementu zawsze ma określoną wytrzymałość, funkcję lub wpływ na bezpieczeństwo. Badamy tylko relacje długości w abstrakcyjnej figurze.

W rombie przekątne są prostopadłe i dzielą się na połowy. Jeżeli ich długości to p i q, pole wynosi pq/2, a bok ma długość równą pierwiastkowi z sumy kwadratów połówek przekątnych. Otrzymujemy zatem kilka różnych własności, które mogą zależeć od siebie: stały bok nie oznacza stałego pola, natomiast znajomość pary przekątnych pozwala obliczyć pole w tym konkretnym typie figury. Jeżeli nie potwierdzono, że dana figura to romb, nie należy automatycznie stosować takiej samej reguły obliczenia boku. To ćwiczenie koncentruje się na prawidłowym stosowaniu modelu w zakresie jego założeń.

## 🖼️ Cztery warstwy

![Oryginalny schemat: trójkąt 3,4,5; dwa romby o bokach 5 i różnych przekątnych; pole z przekątnych oraz dodatkowa relacja.](../assets/3_10_praktyka_ksztalt_wiezy_przekatna.svg)

Alternatywa: trójkąt o bokach 3,4,5 zachowuje kształt mimo zmiany położenia. Romb o przekątnych 6 i 8 ma bok 5 i pole 24. Romb o przekątnych 2 i 4√6 ma także bok 5, ale inne pole 4√6. Dodatkowy zapis przekątnej ogranicza rodzinę dopuszczalnych figur.

```mermaid
flowchart TD
 A["📏 Ustal długości boków"] --> B["△ Rozróżnij trójkąt od czworokąta"]
 B --> C["◇ Porównaj przekątne i pole"]
 C --> D["🔒 Sprawdź dodatkową relację"]
 D --> E["📝 Opisz kształt, położenie i ograniczenia"]
```

Alternatywa: najpierw ustal, jakie boki należą do obiektu, następnie sprawdź, czy podano trójkąt czy czworokąt, porównaj przekątne i pole, a po dodatkowym ograniczeniu wskaż, co zostało ustalone i czego dane wciąż nie mówią.

[H5P cztery warstwy figury](../h5p/3_10_praktyka_cztery_warstwy_figury.h5p) to mapa z czterema punktami, cztery fazy/slajdy, opcjonalna krótka jednokrotna animacja i trzy pytania z feedbackiem. Alternatywa tekstowa umożliwia przejście całego materiału bez grafiki lub myszy. Pakiet sprawdzony statycznie, bez importowania do Moodle.

## 🔎 Rozwiązany przykład

Trójkąt T ma boki AB=3, AC=4, BC=5. Możemy przyjąć A=(0,0), B=(3,0), C=(0,4). Sprawdzając twierdzenie Pitagorasa dla odcinka BC, otrzymujemy √(3²+4²)=5. Odbicie względem osi poziomej daje C=(0,−4), a punkty A i B pozostają na swoich miejscach. Oba trójkąty są przystające, ponieważ ich trzy odpowiednie odległości między wierzchołkami są równe. Ich położenia są jednak różne względem podstawy AB. Jeżeli podpis rysunku ma wskazywać stronę podstawy, trzeba dopisać tę informację.

Romb R1 ma wierzchołki A=(−3,0), B=(0,4), C=(3,0), D=(0,−4). Każdy bok ma długość √(3²+4²)=5. Przekątne AC=6 i BD=8, pole 6×8/2=24. Romb R2 ma wierzchołki A=(−1,0), B=(0,2√6), C=(1,0), D=(0,−2√6). Każdy bok ma długość √(1+24)=5. Przekątne 2 i 4√6, pole 4√6 około 9,8. Obwód obu rombów wynosi 20. Nie są przystające, ponieważ ich przekątne i pola są różne. Widzimy, że cztery długości boków wystarczą do porównania obwodu tych dwóch figur, ale nie wystarczą do odtworzenia ich kształtu. W tej rodzinie dodanie długości oznaczonej przekątnej AC ogranicza możliwe konfiguracje, lecz nadal nie ustala bezwzględnego umiejscowienia na kartce.

## 🧩 Stacja 1 — obwód a kształt (20 min)

Otrzymujesz pięć kart trójkątów. W kolejności zapisano długości AB, BC, CA:

| Karta | AB | BC | CA |
|---|---:|---:|---:|
| A | 3 | 4 | 5 |
| B | 3 | 4 | 5 |
| C | 4 | 4 | 4 |
| D | 5 | 5 | 2 |
| E | 2 | 4 | 6 |

Najpierw oblicz obwody. Sprawdź, dla której karty suma dwóch krótszych długości równa się długości najdłuższej. Wyjaśnij, dlaczego taki zestaw nie daje niezdegenerowanego trójkąta o dodatnim polu. Wskaż parę przystających figur o odpowiednio równych bokach i pozostałe karty, które mimo równej sumy nie są przystające do A. Uzasadnij każde rozróżnienie odwołaniem do konkretnych boków.

Model A narysuj tekstowo jako A=(0,0), B=(3,0), C=(3,4). Następnie zaproponuj kartę B jako przesunięcie figur o (2,1). Wypisz współrzędne trzech wierzchołków B po przesunięciu i sprawdź przynajmniej dwie odległości. Czy taki ruch zmienia obwód lub kształt? Czy zmienia położenie względem początku układu? Zapisz te odpowiedzi osobno.

## 🧩 Stacja 2 — romb i jego przekątne (25 min)

Otrzymujesz trzy romby o wierzchołkach A=(−a,0), B=(0,b), C=(a,0), D=(0,−b), gdzie a i b są dodatnie. W tablicy zapisano połowy przekątnych.

| Karta | a | b |
|---|---:|---:|
| R | 3 | 4 |
| S | 4 | 3 |
| T | 5/√2 | 5/√2 |

Oblicz długość boku, obwód, obie oznaczone przekątne i pole. Sprawdź, czy R i S są przystające jako **nieetykietowane** figury, jeśli wolno je obrócić. Następnie rozważ ten sam zapis z niezmiennymi identyfikatorami A,B,C,D. Czy odległość A–C jest taka sama w R i S? Czy bez zamiany identyfikatorów można uznać, że wszystkie odpowiadające sobie odległości są równe? Odpowiedz na oba pytania odrębnie.

Porównaj T z R. Zauważ, że T ma równe przekątne; oblicz ich długość i pole. Wyjaśnij różnicę między stałością czterech boków a stałością wszystkich relacji wewnętrznych. Przygotuj podpis pod tabelą, w którym wskazujesz, co zachowano we wszystkich trzech figurach, co zachowano jedynie pomiędzy R i S przy zmianie identyfikacji, a co zależy od wybranego schematu.

## 🧩 Stacja 3 — dodatkowy warunek przekątnej (25 min)

Wypukły czworokąt ABCD ma wszystkie cztery boki długości 5. Katalog początkowo nie zawiera długości przekątnej AC. Rozważ modele z poprzedniego przykładu: R1 z AC=6 i R2 z AC=2. Następnie przyjmij nową kartę z dodatkową informacją AC=6 oraz że B i D leżą po przeciwnych stronach przekątnej. Połóż A w punkcie (−3,0), C w (3,0). Korzystając z równości AB i BC, wykaż, że punkt B leży na prostej x=0. Zastosuj twierdzenie Pitagorasa do odległości AB, ustal możliwe współrzędne B. Dla D wybierz położenie po przeciwnej stronie. Oblicz BD i pole.

Następnie zastąp założenie o przeciwległych stronach zapisem, w którym nie określono pozycji D względem AC. Jakie położenia dopuszcza teraz sam warunek długości? Czy mogą prowadzić do pokrycia się B i D? Wyjaśnij, dlaczego założenie o wypukłym czworokącie z różnymi wierzchołkami jest ważne. Nie traktuj geometrii konstrukcji papierowej jako opisu rzeczywistej stabilności mechanicznej. Wskaż jedynie, co można ustalić na podstawie równań.

## 🧩 Stacja 4 — położenie i orientacja (20 min)

Mamy trzy przedstawienia tej samej figury o oznaczonych bokach. U: A=(0,0), B=(4,0), C=(4,3). V: A=(0,0), B=(4,0), C=(4,−3). W: A=(1,2), B=(5,2), C=(5,5). Uzupełnij tabelę długości AB, BC i CA dla wszystkich trzech. Ustal, czy kształt jest przystający, a potem porównaj położenia w układzie. U i V różnią się stroną względem linii AB; W jest przesunięciem U, ale jego linia AB także zmieniła położenie względem początku układu.

Następnie redaktor katalogu twierdzi, że „wspólny kształt oznacza wspólne współrzędne”. Napisz poprawkę zawierającą konkretny kontrprzykład z U,V,W. Przygotuj dwie etykiety, jedną gdy katalog dotyczy tylko przystawania kształtów, drugą gdy trzeba zachować identyfikatory i adresy punktów. Nie zamieniaj różnicy położenia na różnicę długości boków. Wyjaśnij, co należy dopisać, aby odróżnić U od V przy tej samej podstawie AB.

## 🧩 Stacja 5 — co określa zestaw danych? (25 min)

Zespół papierowego muzeum przygotował cztery wersje karty figury, a każda jest niezależnym hipotetycznym zakresem informacji:

- V1: wypukły romb, obwód 20, brak przekątnych.
- V2: wypukły romb, wszystkie boki 5, oznaczona AC=6.
- V3: V2 oraz A=(−3,0), C=(3,0), B nad podstawą AC; D po przeciwnej stronie.
- V4: figura o obwodzie 20, ale nie określono, czy jest rombem, trójkątem lub innym wielokątem.

Opisz, jakie własności możesz wyliczyć dla każdej karty: długość boku, pole, długość AC, BD, współrzędne B i D. Zaznacz różnicę pomiędzy wartością nieznaną, wartością ustaloną warunkowo w przyjętym układzie oraz własnością geometryczną. Ustal, czy V3 zawiera więcej informacji niż V2 mimo tego, że kształt jest taki sam. Czy V1 prowadzi jednoznacznie do V2? Dlaczego V4 jest jeszcze słabszym opisem?

Przygotuj trzy krótko opisane etykiety końcowe: „wiemy o kształcie”, „wiemy o położeniu”, „nie ustalono”. Własny przykład końcowy: zaproponuj inną parę przekątnych rombu o boku 5 niż 6 i 8, wykaż zgodność boku oraz odmienne pole. Korzystaj z dowolnych dodatnich wartości, jeśli spełniają warunek sumy kwadratów połówek przekątnych równej 25. Nie przenoś wyniku na rzeczywiste układy anatomiczne ani konstrukcje techniczne.

## 📚 Źródła i materiały

Podstawy geometrii: [OpenStax Contemporary Mathematics, Key Concepts](https://openstax.org/books/contemporary-mathematics/pages/10-key-concepts), [ZPE / Politechnika Łódzka, Cechy przystawania trójkątów](https://zpe.gov.pl/a/cechy-przystawania-trojkatow/DNFsMdwmY), [ZPE, Podział czworokątów](https://zpe.gov.pl/a/1-podzial-czworokatow/D8EZVB89O). Nie reprodukujemy ich ilustracji; zadania są autorskie.

Multimedia, publiczne metadane sprawdzone 27.12.2026, bez odtwarzania i bez kopiowania grafik lub nagrań:
- [Przystawanie trójkątów](https://zpe.gov.pl/a/przystawanie-trojkatow/D5vaFG4SG), ZPE, PL, strona zawiera materiał filmowy, autor nagrania/data/licencja niepotwierdzone.
- [Škola doma (9. tř.): Trojúhelník](https://edu.ceskatelevize.cz/video/6008-skola-doma-9-tr-trojuhelnik), Česká televize, CZ, data nieustalona, licencja niepotwierdzona.
- [Triangle congruence postulates/criteria](https://www.khanacademy.org/math/ka-math-class-9/x152b0968b8680a8d%3Atriangles-ncert-new/x152b0968b8680a8d%3Acriteria-for-congruence-of-triangles/v/triangle-congruence-postulatescriteria-indian-accent), Khan Academy, wersja dla Indii (EN z akcentem indyjskim według metadanych), data i licencja nieustalone.
- [Rhombus diagonals](https://en.khanacademy.org/math/kor-8th/xdba808de96d7d4b3%3A2-4/xdba808de96d7d4b3%3A2-4-18/v/rhombus-diagonals), Khan Academy, wersja kursu koreańskiego, EN według strony, data i licencja nieustalone.

## 🔁 Samosprawdzenie

[Klucz i rubryka samooceny](3_10_praktyka_ksztalt_wiezy_przekatna_klucz.md), [12 pytań GIFT z feedbackiem](3_10_praktyka_ksztalt_wiezy_przekatna.gift), nieoceniane, bez progu i importu.

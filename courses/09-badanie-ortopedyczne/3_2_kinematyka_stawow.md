# 3.2. Kinematyka stawów

> Materiał dydaktyczny do recenzji ortopedycznej i fizjoterapeutycznej. Wszystkie modele, kąty i czasy są syntetyczne. Nie wykonujemy badań osób, mobilizacji, prób obciążeniowych, ruchów wymuszonych ani pomiarów rzeczywistej sprawności.

[Spis treści](course.md) · [H5P: cztery pola kinematyki](h5p/03_02_cztery_pola_kinematyki.h5p)

## 3.2.1. Podstawy teoretyczne i anatomia kliniczna

Kinematyka opisuje ruch bez wyjaśniania sił, które go powodują. W biomechanice stawów można opisywać położenie, orientację i zmiany w czasie dwóch segmentów względem siebie. Kinematyka różni się od kinetyki, która obejmuje m.in. siły i momenty sił. Sam zapis trajektorii nie pozwala obliczyć działających sił bez odpowiedniego modelu, informacji o masie i innych warunkach.

Ruch całego segmentu w przestrzeni nie jest automatycznie kątem w jednym stawie. Aby opisać taką relację, trzeba określić układy odniesienia segmentu bliższego i dalszego, kierunki osi oraz konwencję znaku. W schemacie płaskim można odjąć kąty orientacji dwóch segmentów, jeżeli są określone względem tej samej osi w tej samej chwili i z identycznym zwrotem dodatnim. W ruchu przestrzennym proste odejmowanie kątów nie zawsze jest poprawne, ponieważ orientacja zależy od konwencji opisu i kolejności obrotów.

| Parametr | Znaczenie | Jednostka modelowa |
|---|---|---|
| Położenie kątowe | Orientacja względem wybranego odniesienia | ° lub rad |
| Przemieszczenie kątowe | Różnica orientacji przy ustalonej konwencji | ° lub rad |
| Średnia prędkość kątowa | Przemieszczenie podzielone przez odstęp czasu | °/s lub rad/s |
| Droga kątowa | Suma bezwzględnych zmian kątów w uproszczonym modelu | ° lub rad |

Ruchy stawów opisuje się za pomocą terminów anatomicznych, np. zgięcia, wyprostu i rotacji. Przykłady w [OpenStax Anatomy and Physiology 2e, §9.5](https://openstax.org/books/anatomy-and-physiology-2e/pages/9-5-types-of-body-movements) stanowią ilustrację pojęć. Rzeczywiste stawy nie są tożsame z idealnymi zawiasami; nie należy przypisywać ruchu powierzchni stawowych lub obciążenia tkanek wyłącznie na podstawie prostego kąta. Definicje przemieszczenia i prędkości odpowiadają podstawom kinematyki obrotowej w [OpenStax University Physics, §10.1](https://openstax.org/books/university-physics-volume-1/pages/10-1-rotational-variables).

## 3.2.2. Warsztat bezpiecznej interpretacji

Przygotuj trzy kartoniki z narysowanymi odcinkami i umowną osią poziomą. Na papierze uczymy się oznaczania orientacji; nie porównujemy ciała uczestników, nie przykładamy przyrządów do stawów. Każdy zapis zawiera segment, układ odniesienia, czas oraz jednostkę.

~~~mermaid
flowchart LR
 A[Segment i odniesienie] --> B[Orientacja początkowa]
 B --> C[Orientacja końcowa i czas]
 C --> D[Różnica i ograniczenia]
~~~

Opis alternatywny: wybieramy układ odniesienia i dwa stany, obliczamy różnicę w określonym czasie, po czym opisujemy granice modelu.

### Stacja A. Dwa ruchome segmenty

W układzie płaskim odcinek bliższy w chwili A ma orientację 10°, dalszy 50°. W chwili B ich orientacje wynoszą odpowiednio 30° i 100°. Kąt względny modelu w A = 40°, w B = 70°; zmiana względna = 30°. Orientacja dalszego odcinka zmieniła się o 50°, a nie o 30°. To dwie różne wielkości.

### Stacja B. Kąt, czas i jednostka

Model obraca się od 20° do 80° w 2 s. Przemieszczenie = 60°, średnia prędkość kątowa = 30°/s, czyli π/6 rad/s. Jeśli następnie wraca do 20°, całkowite przemieszczenie jest zerowe; droga kątowa wynosi 120°. Nie wnioskujemy o rzeczywistym zakresie ruchu, sile mięśni ani tolerancji obciążenia.

## 3.2.3. Przypadek, dokumentacja i samoocena

| Karta | Modelowy problem | Kierunek rozwiązania |
|---|---|---|
| K1 | Dalszy segment zmienił orientację o 50°, bliższy o 20°. | Przy wspólnej konwencji zmiana względna wynosi 30°, nie 50°. |
| K2 | W raporcie zestawiono stopnie z radianami. | Zapisać jednostki i przeliczyć: 180° = π rad. |
| K3 | Dwa stany mają ten sam kąt, lecz model wykonał ruch w obie strony. | Zerowe przemieszczenie nie oznacza zerowej drogi. |
| K4 | Z trajektorii wyprowadzono pewną wartość siły. | Oddzielić kinematykę od kinetyki. |
| K5 | Nie podano orientacji segmentu bliższego. | Nie można ustalić kąta względnego w tym zapisie. |
| K6 | Opis modelu nazwano wynikiem badania osoby. | Sprostować pochodzenie danych; żadnego rzeczywistego badania nie wykonano. |

Karta prowadzącego: po dwa punkty za poprawną odpowiedź i cztery za obliczenia oraz wskazanie ograniczenia. Kryterium praktyczne to rzetelne rozróżnienie układu odniesienia, ruchu i wielkości mechanicznych, a nie odgadnięcie rozpoznania. Interakcja H5P zawiera mapę czterech pól, cztery wybierane etapy, animację i trzy decyzje z objaśnieniami. Alternatywą jest tabela; pakiet content-only do pilotażu i kontroli dostępności w Moodle.

## 4. Pracownia C. Rzut płaski a rzeczywisty ruch przestrzenny

Rzut odcinka na płaszczyznę pokazuje tylko część informacji o jego położeniu. W modelu rzutu prostokątnego na płaszczyznę xy wektor (x, y, z) przechodzi w (x, y, 0). Długość rzutu wynosi √(x²+y²), a długość przestrzenna √(x²+y²+z²). Równość zachodzi, jeśli z = 0. Nie jest to opis każdej kamery perspektywicznej; przy rzeczywistych materiałach obrazowych trzeba uwzględnić geometrię rejestracji, kalibrację i sposób wyznaczania punktów. Zalecenia International Society of Biomechanics dotyczące raportowania kinematyki stawów podkreślają znaczenie określenia układów odniesienia segmentów. Obliczenia tutaj są wyłącznie modelowe, nie stanowią implementacji standardu analizy konkretnego stawu.

### Stacja C1. Rachunki na kartach wektorowych

1. Wektor A = (3, 4, 12) ma długość 13 jednostek, a jego rzut na xy ma długość 5. Różnica długości wynosi osiem jednostek; nie jest to długość składowej z, która w tym przykładzie wynosi 12.
2. Wektory B = (1, 0, 1) i C = (1, 0, −1) mają iloczyn skalarny 0, zatem tworzą w przestrzeni kąt 90°. Oba rzutują się na identyczny wektor (1, 0, 0). Kąt między rzutami wynosi 0°. Rzut utracił informację o wzajemnym kierunku odcinków.
3. Dwa modelowe wektory różnią się znakiem składowej z, ale mają ten sam rzut. Nie można odzyskać znaku tej składowej z pojedynczego rzutu na xy.

### Stacja C2. Sześć przypadków i rozwiązania

| Karta | Modelowy problem | Kierunek rozwiązania |
|---|---|---|
| K7 | Wektor (3,4,12) opisano jako odcinek długości 5. | 5 to długość rzutu; długość 3D wynosi 13. |
| K8 | Kąt 0° między rzutami B i C nazwano przestrzennym kątem stawu. | Rozróżnić rzut i 90° w modelu przestrzennym. |
| K9 | Brak składowej z w danych zastąpiono zerem. | Brak pomiaru nie potwierdza zerowej wartości. |
| K10 | Zapis z osi innego układu porównano bez przekształcenia. | Sprawdzić orientację, jednostki i odniesienie. |
| K11 | Jedno płaskie ujęcie uznano za pełną rejestrację przestrzenną. | Wskazać ograniczenie geometrii i zakresu danych. |
| K12 | Model geometryczny nazwano rzeczywistym klinicznym pomiarem. | Sprostować pochodzenie danych, nie oceniać zdrowia osoby. |

Po dwa punkty za kartę i cztery za obliczenia oraz nazwanie ograniczeń rzutu. Uczestnicy korzystają z kart liczbowych i schematów, nie nagrywają osób i nie wykonują pomiarów stawów. Powiązany H5P pozostaje materiałem do powtórki.

## 5. Pracownia D. Prędkość średnia, czas rejestracji i brakujące próbki

Prędkość kątowa średnia opisuje zmianę orientacji w określonym przedziale czasu. Prędkość chwilowa jest odmiennym pojęciem, zdefiniowanym za pomocą pochodnej położenia kątowego w czasie (OpenStax University Physics, §10.1). Rzadkie dane dyskretne nie pozwalają bez dodatkowych założeń określić chwilowego maksimum. Średnia z kilku prędkości przedziałowych wymaga uwzględnienia różnej długości przedziałów.

### Stacja D1. Dane syntetyczne

| Czas [s] | Orientacja względem stałej osi [°] | Zmiana od poprzedniego zapisu [°] |
|---:|---:|---:|
| 0,0 | 10 | — |
| 0,5 | 30 | +20 |
| 2,0 | 60 | +30 |
| 3,0 | 40 | −20 |

Dla przedziałów kolejno: 20/0,5 = 40°/s, 30/1,5 = 20°/s, −20/1 = −20°/s. Całkowite przemieszczenie wynosi 30°, a średnia prędkość kątowa w trzech sekundach 10°/s. Zwykła średnia trzech prędkości to około 13,33°/s i nie opisuje prawidłowo całego przedziału. Średnia ważona czasem daje (40×0,5 + 20×1,5 − 20×1)/3 = 10°/s. Suma bezwzględnych obserwowanych zmian wynosi 70°, ale bez dodatkowego założenia o przebiegu ruchu pomiędzy próbkami nie określa dokładnej drogi kątowej ciągłego ruchu.

### Stacja D2. Sześć przypadków

| Karta | Modelowy problem | Kierunek rozwiązania |
|---|---|---|
| K13 | Przyjęto identyczny krok czasowy, choć odstępy wynoszą 0,5; 1,5; 1 s. | Obliczać z rzeczywistych różnic czasu. |
| K14 | Największą średnią prędkość przedziału nazwano maksimum chwilowym. | Zachować odrębne wielkości. |
| K15 | Zapis −20°/s opisano jako błąd bez sprawdzenia konwencji znaków. | Ustalić kierunek dodatni. |
| K16 | Pominięto próbkę, wstawiając wartość równą zero. | Oznaczyć brak; nie dopisywać pomiaru. |
| K17 | Średnia arytmetyczna prędkości z różnych przedziałów została uznana za średnią całego ruchu. | Uwzględnić czasy lub podzielić całkowite przemieszczenie przez całkowity czas. |
| K18 | Dane ze schematu nazwano kliniczną oceną ruchu kończyny. | Sprostować pochodzenie i zakres; nie wyciągać wniosków o zdrowiu. |

Po dwa punkty za kartę i cztery za obliczenia oraz nazwanie ograniczeń. Źródło [OpenStax, §10.1](https://openstax.org/books/university-physics-volume-1/pages/10-1-rotational-variables), EN, odczyt 28.12.2026, odsyłacz bez reprodukcji. Nie rejestrujemy rzeczywistych ruchów; H5P pozostaje powiązany.

## 6. Pracownia E. Przyspieszenie kątowe a warunki modelu

Przyspieszenie kątowe opisuje zmianę prędkości kątowej w czasie. W modelu obrotu wokół stałej osi przy stałym przyspieszeniu obowiązuje uproszczona zależność między prędkością początkową, końcową i czasem. [OpenStax University Physics, §10.2][5] wyprowadza te zależności z założenia stałego przyspieszenia. Nie wolno zastosować uproszczenia do każdego przebiegu ruchu stawu, zwłaszcza gdy brak danych o osi, przebiegu i czasie.

### Stacja E1. Rachunek modelowego obrotu

Na papierowym schemacie początkowa orientacja wynosi 5°, prędkość początkowa 10°/s, a stałe przyspieszenie 6°/s². Obserwacja trwa 3 s. Prędkość końcowa = 10 + 6 × 3 = 28°/s. Przemieszczenie = 10 × 3 + 0,5 × 6 × 9 = 57°. Orientacja końcowa = 62°. Średnia prędkość 57/3 = 19°/s, zgodna ze średnią skrajnych prędkości właśnie dzięki przyjętemu założeniu.

W modelu porównawczym prędkość utrzymywała się przez pierwsze dwie sekundy na 10°/s, a w trzeciej sekundzie wzrosła liniowo do 28°/s. Przemieszczenie wynosi wtedy 20 + 19 = 39°, nie 57°. Identyczne wartości początkowe, końcowe i czas nie zapewniają identycznej drogi, jeżeli zmienia się przebieg prędkości.

### Stacja E2. Sześć kart decyzyjnych

| Karta | Modelowy problem | Kierunek rozwiązania |
|---|---|---|
| K19 | Jednostkę °/s² zamieniono na °/s. | Oddziel przyspieszenie i prędkość. |
| K20 | Przemieszczenie 57° nazwano orientacją końcową. | Uwzględnij początkowe 5°. |
| K21 | Identyczna prędkość końcowa miała dowodzić identycznego ruchu. | Porównaj przebieg i założenia modelu. |
| K22 | Z dodatniego przyspieszenia wywnioskowano dodatnią prędkość w każdej chwili. | Sprawdź również wartość początkową i konwencję. |
| K23 | Brak danych o zmienności przyspieszenia uznano za stałość. | Nie zastępuj nieznanego przebiegu założeniem bez oznaczenia. |
| K24 | Rachunek zastosowano do oceny obciążenia tkanki. | Odróżnij analizę kinematyczną od modelu sił i danych klinicznych. |

Po dwa punkty za kartę i cztery za niezależne sprawdzenie obu obliczeń oraz założenia. Wszystkie wartości dotyczą abstrakcyjnego odcinka; nie wykonujemy pomiarów ani ruchów na osobach. H5P pozostaje powiązany.

## 7. Pracownia F. Zawijanie kąta i niejednoznaczność przebiegu

W płaskim modelu z określoną osią kąt 350° i kąt −10° opisują ten sam kierunek, jeśli konwencja dopuszcza pełny obrót 360°. Kąty o wspólnym ramieniu końcowym różnią się całkowitą wielokrotnością pełnego obrotu [6]. W cyfrowym zapisie orientacji przeskok na granicy przedziału (np. 0°–360°) może wyglądać na wielką zmianę, chociaż abstrakcyjny odcinek przemieścił się o mały kąt. Odtworzenie ciągłości zapisu wymaga założeń o możliwych zmianach między próbkami; nie pozwala odzyskać dowolnego nieobserwowanego przebiegu. Przykładową wielkością techniczną jest operacja *unwrap*, opisana w dokumentacji NumPy [7]. Nie jest to metoda klinicznej oceny stawu ani instrukcja modyfikacji danych medycznych.

### Stacja F1. Cztery próbki, dwie reprezentacje

| Czas [s] | Zapis w przedziale od 0° do poniżej 360° | Jedna możliwa ciągła reprezentacja [°] |
|---:|---:|---:|
| 0 | 340 | 340 |
| 1 | 355 | 355 |
| 2 | 10 | 370 |
| 3 | 25 | 385 |

Jeśli model zakłada, że pomiędzy zapisami bezwzględna zmiana kąta jest mniejsza niż 180°, przyrosty wynoszą +15°, +15°, +15°. Przemieszczenie całkowite to 45°, średnia 15°/s, a nie (25−340)/3 = −105°/s. Założenie dotyczy modelu obracającego się odcinka; nie stanowi dowodu, że jego rzeczywisty nieobserwowany tor był jednostajny. Przy innej możliwości ruchu między próbkami także −345° może łączyć 355° i 10°. Brak gęstych danych nie pozwala odróżnić takich trajektorii automatycznie.

Porównaj również model z dwiema próbkami 10° i 190°. Najkrótsze podpisane zmiany +180° oraz −180° są równoważne co do długości; bez dodatkowej informacji nie wybieramy kierunku. W ćwiczeniu nie wykonuje się pełnych obrotów na osobach, ruchów stawów ani nagrań.

### Stacja F2. Sześć kart decyzyjnych

| Karta | Modelowy problem | Kierunek rozwiązania |
|---|---|---|
| K25 | 350° i −10° uznano za różne kierunki. | Sprawdzić modulo 360° i konwencję. |
| K26 | Przejście 355° → 10° zapisano jako −345° bez podania założenia. | Zachować pomiar; rozważyć możliwe +15° przy określonym modelu. |
| K27 | Automatyczną korektę nazwano odzyskanym rzeczywistym torem. | Oddzielić reprezentację od nieobserwowanego przebiegu. |
| K28 | Odcinek zorientowany 10° → 190° przypisano jednoznacznie zwrotowi dodatniemu. | Rozpoznać niejednoznaczność przy 180°. |
| K29 | Dane w stopniach przeliczono algorytmem z okresem 2π bez konwersji. | Zachować spójność jednostek i okresu. |
| K30 | Przykład geometryczny opisano jako zmierzony zakres ruchu pacjenta. | Sprostować pochodzenie; to wyłącznie model. |

Po dwa punkty za kartę i cztery za obliczenia oraz uzasadnienie niejednoznaczności. Prowadzący sprawdza poprawność przyrostów oraz wyraźne oznaczenie warunków, a nie tylko zgodność wyniku liczbowego. Wszystkie dane są syntetyczne. Dotychczasowy H5P pozostaje powiązany.

## 8. Pracownia G. Kolejność obrotów i układ odniesienia w przestrzeni

Obrót w przestrzeni trójwymiarowej nie jest zwykłym dodawaniem liczb niezależnych od kolejności. Składanie dwóch obrotów wokół różnych osi może prowadzić do różnych orientacji końcowych w zależności od kolejności. Wynika to z własności mnożenia macierzy, które ogólnie nie jest przemienne [8]. W opisie kinematyki stawu trzeba ustalić konwencję układu odniesienia, rodzaj osi (stała albo związana z obracającym się segmentem) oraz kolejność przekształceń. Zalecenia ISB [4] pokazują znaczenie precyzyjnego definiowania układów odniesienia dla konkretnych stawów. Poniższe obliczenia są jednak wyłącznie ilustracją matematyczną, nie implementacją standardu klinicznego.

### Stacja G1. Dwie operacje na formalnym wektorze

Przyjmij prawoskrętny układ kartezjański i wektor kolumnowy e = (1, 0, 0). Dwie operacje oznaczają aktywne obroty o dodatnie 90° wokół *stałych* osi z oraz x. W zapisie macierzowym:

```text
Rz = [ 0 -1  0 ]     Rx = [ 1  0  0 ]
     [ 1  0  0 ]          [ 0  0 -1 ]
     [ 0  0  1 ]          [ 0  1  0 ]
```

W kolejności A najpierw stosujemy Rz, więc otrzymujemy (0, 1, 0), następnie Rx daje (0, 0, 1). W kolejności B najpierw Rx pozostawia (1, 0, 0) bez zmiany, następnie Rz daje (0, 1, 0). Dwie operacje o tej samej wartości kąta, lecz innej kolejności doprowadzają do różnych kierunków końcowych. W zapisie iloczynu macierzy działającego na wektor kolumnowy najpierw działa przekształcenie położone bezpośrednio przy wektorze: dla A zapis to Rx·Rz·e, dla B Rz·Rx·e.

~~~mermaid
flowchart TD
 E["e = (1, 0, 0)"]
 E --> A["A: najpierw Rz"]
 E --> B["B: najpierw Rx"]
 A --> A1["(0, 1, 0)"]
 B --> B1["(1, 0, 0)"]
 A1 --> A2["Rx: (0, 0, 1)"]
 B1 --> B2["Rz: (0, 1, 0)"]
~~~

Opis alternatywny: z tej samej orientacji początkowej przy pierwszej kolejności model uzyskuje kierunek osi z, przy drugiej kierunek osi y. Oba wektory pozostają jednostkowe; macierze nie opisują przyczyny ruchu, siły ani obciążenia stawu.

### Stacja G2. Sześć kart decyzyjnych z rozwiązaniami

| Karta | Modelowy problem | Kierunek rozwiązania |
|---|---|---|
| K31 | Dwa obroty wokół różnych osi zamieniono miejscami, zakładając ten sam wynik. | Sprawdź iloczyny macierzy i kolejność operacji. |
| K32 | W przykładzie A końcowa orientacja została opisana jako (0, 1, 0). | Zastosuj jeszcze Rx: wynik to (0, 0, 1). |
| K33 | Oś stała została bez oznaczenia zastąpiona osią obracającego się segmentu. | Rozpoznaj zmianę modelu, nie porównuj bezpośrednio. |
| K34 | Raport A używa wektorów kolumnowych, raport B innej konwencji, brak metryki. | Ustal sposób zapisu przed przekształceniem i porównaniem. |
| K35 | Jednostkowy wektor nazwano dowodem stałego klinicznego zakresu ruchu. | Długość formalnego wektora nie jest pomiarem klinicznym. |
| K36 | Brak kolejności obrotów uzupełniono domysłem. | Zapisz brak i zachowaj ograniczenie porównania. |

### Stacja G3. Kontrola rozwiązania

Wykonaj niezależnie oba iloczyny dla e. Sprawdź, czy długość wektora wynosi w obu przypadkach 1 oraz czy iloczyn skalarny wektorów końcowych jest równy zero. Tak: (0, 0, 1)·(0, 1, 0) = 0, zatem kierunki są prostopadłe. Nie wynika z tego porównanie zakresów ruchu stawu ani tolerancja ruchu przez osobę. Oceniający przyznaje dwa punkty za kartę i cztery za sprawdzenie wyników oraz określenie konwencji. Nie wykonujemy ruchów na uczestnikach, pomiarów, rejestracji obrazu ani prób klinicznych. Dotychczasowy H5P pozostaje powiązany.

## 9. Pracownia H. Rozdzielczość przyrządu i niepewność różnicy kątów

NIST TN 1297, sekcje 2 i 4 [9], odróżnia niepewność pomiarową od błędu oraz statystyczną ocenę niepewności na podstawie serii obserwacji od innych uzasadnionych źródeł informacji. Międzynarodowy słownik metrologii JCGM [10] wiąże powtarzalność z określonymi warunkami, m.in. tą samą procedurą i systemem pomiarowym. Odczyt wielu cyfr z urządzenia nie dowodzi równie dużej dokładności. W danych kinematycznych znaczenie mogą mieć też wybrany układ odniesienia, niepewność położenia osi i zmiana sposobu pomiaru. W tej pracowni analizujemy tylko abstrakcyjne liczby, bez pomiarów stawów lub testów osób.

### Stacja H1. Granica wynikająca z samego zaokrąglenia

Załóżmy idealny model zapisujący kąt do pełnego stopnia przez zaokrąglenie do najbliższej liczby całkowitej, bez innych błędów. Odczyt 30° odpowiada przedziałowi od 29,5° do 30,5° (dokładne włączenie końców zależy od reguły rozstrzygania połówek). Odczyt 32° analogicznie odpowiada granicom 31,5° i 32,5°. Różnica zapisów wynosi 2°, ale z samych granic zaokrąglania wynika zakres od 1° do 3°. To deterministyczne granice w sztucznym modelu, nie przedział ufności.

Jeśli dodatkowo uzasadnimy w modelu rozkład jednostajny błędu zaokrąglenia o półszerokości 0,5°, standardowa niepewność jednego odczytu wynosi 0,5/√3 ≈ 0,289°. Przy założeniu niezależności dwóch składowych standardowa niepewność różnicy jest równa √(2·0,5²/3) ≈ 0,408°. Niezależność nie jest automatyczna: przy wspólnym błędzie odniesienia trzeba uwzględnić korelację lub inny model. Ani granice, ani odchylenie standardowe nie określają klinicznie ważnej zmiany.

### Stacja H2. Sześć kart decyzyjnych

| Karta | Modelowy problem | Kierunek rozwiązania |
|---|---|---|
| K37 | Dwa odczyty 30 i 32° opisano jako dokładną prawdziwą różnicę. | Rozróżnij zapis i model niepewności. |
| K38 | Zaokrąglenie do 1° uznano za pełną charakterystykę urządzenia. | Jest to jedynie element metryki, możliwe są inne składowe. |
| K39 | Przedział 1–3° nazwano 95% przedziałem ufności. | To granice z założonego modelu zaokrąglenia, nie oszacowana ufność. |
| K40 | Dwa odczyty z jednego układu odniesienia potraktowano jako niezależne bez dowodu. | Rozpoznać możliwość korelacji i zachować założenie jawne. |
| K41 | Zmianę kąta użyto jako dowodu poprawy funkcji osoby. | Rozdzielić formalny model, wynik kliniczny i znaczenie dla osoby. |
| K42 | Brak daty i opisu metody uznano za identyczność warunków. | Wskazać nieznane pole; nie przesądzać powtarzalności. |

### Stacja H3. Weryfikacja rachunkowa

Wykonaj niezależnie cztery działania: 31,5−30,5 = 1; 32,5−29,5 = 3; 0,5/√3 ≈ 0,289; √(2·0,5²/3) ≈ 0,408. Oceniający sprawdza poprawność obliczeń oraz wyjaśnienie ich warunków. To wyłącznie model matematyczny bez danych klinicznych. Dotychczasowy H5P pozostaje powiązany.

## Źródła

1. OpenStax. Anatomy and Physiology 2e. [9.5 Types of Body Movements](https://openstax.org/books/anatomy-and-physiology-2e/pages/9-5-types-of-body-movements), EN, odsyłacz do ilustracji wydawcy.
2. OpenStax. University Physics Volume 1. [10.1 Rotational Variables](https://openstax.org/books/university-physics-volume-1/pages/10-1-rotational-variables), EN, odsyłacz do opisu kinematyki.

3. OpenStax. [Fizyka dla szkół wyższych, tom 1, §2.2 Układy współrzędnych i składowe wektora](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-1/pages/2-2-uklady-wspolrzednych-i-skladowe-wektora), PL, oraz [Calculus Volume 3, §2.3 The Dot Product](https://openstax.org/books/calculus-volume-3/pages/2-3-the-dot-product), EN. Odsyłacze do matematycznych podstaw, przykłady własne.
4. International Society of Biomechanics. [ISB recommendation on definitions of joint coordinate systems, Part II](https://media.isbweb.org/images/documents/standards/isb_jcs_part_ii.pdf), EN. Odczyt 28.12.2026, odsyłacz do standardu bez reprodukcji dokumentu.

5. OpenStax. [University Physics Volume 1, §10.2 Rotation with Constant Angular Acceleration](https://openstax.org/books/university-physics-volume-1/pages/10-2-rotation-with-constant-angular-acceleration), EN, odczyt 28.12.2026; odsyłacz do źródła, przykłady własne.
[5]: https://openstax.org/books/university-physics-volume-1/pages/10-2-rotation-with-constant-angular-acceleration

6. OpenStax. [Algebra and Trigonometry 2e, §7.1 Angles](https://openstax.org/books/algebra-and-trigonometry-2e/pages/7-1-angles), EN; matematyczne znaczenie pełnego obrotu i kątów współkońcowych.
7. NumPy. [Dokumentacja funkcji unwrap](https://numpy.org/doc/stable/reference/generated/numpy.unwrap.html?highlight=integer), EN; przykład opisu okresu i założeń przekształcenia. Oba źródła odczytano 28.12.2026; odsyłacze bez reprodukcji dokumentów, własne rachunki.

8. OpenStax. [Algebra and Trigonometry 2e, §11.5 Matrices and Matrix Operations](https://openstax.org/books/algebra-and-trigonometry-2e/pages/11-5-matrices-and-matrix-operations), EN; matematyczne podstawy mnożenia macierzy, odczyt 28.12.2026. Autorski przykład i diagram, bez reprodukcji dokumentu.

9. NIST. [TN 1297, §2 Classification of Components of Uncertainty](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-2-classification-components-uncertainty), [§4 Type B Evaluation](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-4-type-b-evaluation-standard-uncertainty), [Appendix A](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty), EN.
10. JCGM. [VIM3 2.20, warunki powtarzalności](https://jcgm.bipm.org/vim/en/2.20.html), EN. Odczyt 28.12.2026; odsyłacze i własne obliczenia bez reprodukcji dokumentów.

Odczyt 28.12.2026. Nie reprodukowano grafik źródłowych. Cel rozbudowy 2500–3500 słów, niezależna recenzja i test Moodle otwarte.

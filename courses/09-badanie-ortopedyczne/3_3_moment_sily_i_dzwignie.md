# 3.3. Moment siły i dźwignie

[Spis treści](course.md) · [H5P: cztery pola momentu](h5p/03_03_cztery_pola_momentu_sily.h5p) · [Rejestr multimediów](media/03_03_rejestr.md)

> Projekt do niezależnego przeglądu ortopedy, fizjoterapeuty i nauczyciela biomechaniki. Ćwiczenia na abstrakcyjnych rysunkach i danych matematycznych; nie obciążamy ludzi, nie wykonujemy prób siłowych ani manipulacji stawami. Wyniki nie wyznaczają dopuszczalnych obciążeń klinicznych.

## 3.3.1. Podstawy teoretyczne i anatomia kliniczna

Moment siły opisuje wpływ siły na tendencję do obrotu względem wybranej osi. W płaskim modelu z ustaloną osią wartość bezwzględna wynosi M = r F sin α = d F, gdzie r jest odległością od osi do punktu przyłożenia siły, α kątem między kierunkiem wektora położenia a kierunkiem siły, a d odległością prostopadłą od osi do linii działania siły. Jednostką jest N·m. W modelu z przyjętym dodatnim zwrotem obrotu przeciwnym do ruchu wskazówek zegara moment zgodny z ruchem wskazówek zegara ma znak ujemny. Nie utożsamiamy momentu siły z pracą mechaniczną, mimo zgodności wymiarów jednostek [1].

W układzie narządu ruchu kości, stawy i mięśnie mogą być modelowane jako dźwignie. OpenStax Anatomy and Physiology 2e, sekcja 11.1 [2], wykorzystuje tę analogię do wyjaśnienia zależności między organizacją mięśni, siłą i ruchem. Jest to uproszczenie. Rzeczywiste stawy nie zawsze mają stałą oś, ich geometria zmienia się w trakcie ruchu, a momenty wielu struktur mogą się sumować lub znosić. Obserwacja samej pozycji nie pozwala obliczyć rzeczywistej siły mięśnia, nacisku powierzchni stawowej ani ryzyka uszkodzenia.

| Klasa modelowego układu | Element pomiędzy pozostałymi | Co należy rozróżnić |
|---|---|---|
| I | Oś obrotu | Kierunek i momenty sił po obu stronach osi. |
| II | Obciążenie | Odległości linii działania sił do osi. |
| III | Siła napędowa | Relacja momentu napędowego do przeciwdziałającego. |

Dźwignia nie wytwarza energii. W idealnym modelu zmiana mechanicznej przewagi siłowej wiąże się z relacją przemieszczeń. Biologiczny ruch jest bardziej złożony niż pojedyncza sztywna belka. Nie przypisujemy człowiekowi jednego typu dźwigni niezależnie od czynności.

![Dwie abstrakcyjne belki z osią i strzałką siły; punkty przyłożenia w różnych odległościach, prostopadła linia działania](media/03_03_model_dzwigni.svg)

Rycina autorska: model pojęciowy, nie anatomiczny. Pokazuje, dlaczego identyczna siła może wywoływać odmienne momenty.

## 3.3.2. Procedura praktyczna, bezpieczeństwo i interpretacja

### Stacja A. Rozpoznanie geometrii

Na dwóch rysunkach zapisz punkt O, kierunek wektora r, kierunek F oraz prostopadłą odległość d. Nie używamy przyrządów obciążających ani nie wykonujemy prób na osobach. Zanim obliczysz moment, sprawdź jednostki i konwencję znaku. Przyjmij wyłącznie wartości z fikcyjnego arkusza.

| Przykład matematyczny | Obliczenie w modelu | Wynik |
|---|---|---:|
| F = 10 N, r = 0,20 m, α = 90° | 10 × 0,20 × 1 | 2 N·m |
| F = 10 N, r = 0,10 m, α = 90° | 10 × 0,10 × 1 | 1 N·m |
| F = 10 N, r = 0,20 m, α = 30° | 10 × 0,20 × 0,5 | 1 N·m |
| F = 10 N, r = 0,20 m, α = 0° | 10 × 0,20 × 0 | 0 N·m |

Wartości nie pochodzą z pomiaru człowieka i nie służą wyborowi terapii. Dwa różne zestawy parametrów mogą dawać ten sam moment, nie oznacza to identycznego działania wszystkich sił i reakcji podporowych.

### Stacja B. Równowaga

W statycznym modelu belki z ustaloną osią przyjmij moment dodatni +2 N·m i ujemny −2 N·m. Ich suma wynosi zero. To warunek równowagi obrotowej; dla pełnej równowagi trzeba również uwzględniać sumę sił [3]. Nie wynika z tego brak sił w układzie, brak reakcji podpory ani brak naprężeń wewnętrznych. Dwa zera: moment danej siły i suma momentów wielu sił, opisują inne sytuacje.

~~~mermaid
flowchart TD
 A[Model i os odniesienia] --> B[Linia dzialania i jednostki]
 B --> C[Moment z przyjetym znakiem]
 C --> D[Suma momentow]
 D --> E[Sprawdz warunki i ograniczenia]
~~~

Opis alternatywny: wybór osi, identyfikacja geometrii i jednostek poprzedzają rachunek. Na końcu sprawdzamy ograniczenia modelu.

## 3.3.3. Przypadek kliniczny, dokumentacja i samoocena

Fikcyjna karta ortopedyczna wskazuje, że osoba zgłasza trudność w codziennej czynności. Prowadzący przedstawia dwie abstrakcyjne belki, ale nie proponuje żadnej zmiany dźwigni w rzeczywistym ciele. Uczestnik odróżnia problem funkcjonalny od dydaktycznego rachunku. Pozostawia przyczynę trudności do właściwej oceny.

| Karta | Modelowy problem | Kierunek rozwiązania |
|---|---|---|
| DS1 | Ramię 20 cm wpisano do wzoru jako 20 m. | Przelicz na 0,20 m. |
| DS2 | Odległość do punktu przyłożenia utożsamiono z prostopadłym ramieniem przy dowolnym kącie. | Ustal d = r sin α. |
| DS3 | Zerowy wypadkowy moment uznano za brak wszystkich sił. | Rozróżnij momenty i siły. |
| DS4 | Dwa obliczenia wykonano względem innych osi bez oznaczenia. | Zachowaj układ odniesienia. |
| DS5 | Wynik abstrakcyjnej belki przedstawiono jako rzeczywiste obciążenie stawu. | Odróżnij model od danych klinicznych. |
| DS6 | Fikcyjna karta dotyczy nagłego ciężkiego pogorszenia po urazie. | W sytuacji faktycznego zagrożenia natychmiast wezwać 112/999, nie wykonywać prób siłowych. |

Ocena obejmuje 12 punktów za karty, cztery za poprawny rachunek, cztery za uzasadnienie granic modelu. Żaden wynik nie stanowi potwierdzenia kwalifikacji do badania. Nie wyznaczamy zaleceń treningowych ani obciążeń dla ludzi.

## 3.3.4. Pracownia C. Para sił i dwa warunki równowagi

W płaskim modelu sztywnego ciała dwie równoległe siły o tej samej wartości i przeciwnych zwrotach mogą tworzyć parę sił, jeśli ich linie działania są różne. Wypadkowa siła wynosi wtedy zero, ale wypadkowy moment nie musi wynosić zera. Wartość momentu takiej pary to iloczyn wartości jednej siły i prostopadłej odległości między ich liniami działania. Dla pary idealnej wypadkowy moment nie zależy od wybranego punktu odniesienia; dla pojedynczej siły zwykle zależy [4]. Nie należy przypisywać tej właściwości układowi dowolnych dwóch sił. NIST [5] rozróżnia zapis jednostek momentu i energii: oba mają te same wymiary, ale dla momentu właściwym zapisem jest N·m, a nie J.

### Stacja C1. Rachunek na osiach

Użyj abstrakcyjnego płaskiego układu współrzędnych. Siła A ma składową pionową +4 N i położenie x = +0,3 m, siła B ma pionową składową −4 N i x = −0,2 m. Nie ma innych składowych. Przy dodatnim momencie przeciwnym do ruchu wskazówek zegara:

| Wielkość | Rachunek | Wynik |
|---|---|---:|
| Suma sił pionowych | 4 − 4 | 0 N |
| Moment A względem O | 0,3 × 4 | +1,2 N·m |
| Moment B względem O | (−0,2) × (−4) | +0,8 N·m |
| Suma momentów | 1,2 + 0,8 | +2,0 N·m |

Względem punktu o współrzędnej x = 0,1 m ramiona ze znakiem wynoszą odpowiednio +0,2 m i −0,3 m; suma momentów nadal wynosi 0,8 + 1,2 = 2,0 N·m. To przykład wyłącznie matematyczny bez modelowania narządu ruchu konkretnego człowieka.

| Karta | Modelowy problem | Kierunek rozwiązania |
|---|---|---|
| DS7 | Przy zerowej sumie sił wpisano zerowy moment bez sprawdzenia. | Obliczyć oba warunki oddzielnie. |
| DS8 | Przeciwne siły tworzą parę, ale odjęto ich momenty bez przyjęcia znaku. | Ustalić znak z geometrii każdej siły. |
| DS9 | Zmieniono punkt odniesienia dla jednej siły i zachowano poprzedni moment. | Przeliczyć zgodnie z nowym odniesieniem. |
| DS10 | Moment 2 N·m zapisano jako zużycie 2 J energii. | Rozróżnić wielkości mimo zgodności wymiarów jednostek. |
| DS11 | Model idealny uznano za pomiar rzeczywistej stawowej reakcji podporowej. | Nie przenosić wyniku na ciało ani decyzję kliniczną. |
| DS12 | Nieznaną drugą siłę w raporcie uznano za zerową. | Jawnie odnotować brak danych. |

### Stacja C2. Samoocena ograniczeń

Zapisz w dwóch zdaniach, dlaczego oba warunki równowagi trzeba sprawdzić, oraz wskaż odmienny skutek zmiany osi dla pojedynczej siły i idealnej pary. Oceń wyłącznie poprawność rachunku, oznaczenie jednostek i granice modelu. Nie budujemy układu fizycznego ani nie wykonujemy prób. Dotychczasowy H5P pozostaje powiązany.

## 3.3.5. Pracownia D. Moment, praca i moc

Moment i energia mają zgodne wymiary, ale różnią się znaczeniem. W obrocie sztywnego ciała wokół ustalonej osi praca wykonana przez stały moment jest iloczynem tego momentu i przemieszczenia kątowego w radianach. Dla momentu zmiennego zależnego od kąta konieczne jest uwzględnienie całej zależności, nie pojedynczej wartości. W ujęciu jednowymiarowym moc chwilowa odpowiada iloczynowi momentu i prędkości kątowej; moc średnia to praca podzielona przez czas [6]. W obu iloczynach przyjmujemy spójne zwroty, a wynik ujemny opisuje przekaz energii w przeciwnym kierunku względem przyjętej konwencji. NIST [5] zaleca jednostki N·m dla momentu, J dla pracy oraz W dla mocy. Praca mechaniczna wybranego momentu nie jest tożsama z wydatkiem metabolicznym organizmu.

### Stacja D1. Rachunek na abstrakcyjnych danych

| Model matematyczny | Rachunek | Wynik |
|---|---|---:|
| Stały moment 2 N·m, obrót o 0,5 rad w zgodnym zwrocie | 2 × 0,5 | 1 J |
| Ten sam moment, brak przemieszczenia kątowego | 2 × 0 | 0 J |
| Praca 1 J w ciągu 2 s | 1 / 2 | 0,5 W (średnia) |
| Stały moment −2 N·m, przemieszczenie +0,5 rad | −2 × 0,5 | −1 J |

Wszystkie liczby odnoszą się do abstrakcyjnych zmiennych, nie do człowieka, sprzętu medycznego ani dopuszczalnych obciążeń. Gdy w modelu pozycja nie zmienia się, praca tego momentu wynosi zero, lecz nie należy z tego wnioskować o braku aktywności mięśni, wydatku metabolicznego czy ryzyka.

| Karta | Modelowy problem | Kierunek rozwiązania |
|---|---|---|
| DS13 | Wartość momentu przepisano jako pracę, choć nie podano przemieszczenia. | Oznaczyć brak danych, rozdzielić wielkości. |
| DS14 | Kąt w stopniach użyto bez przeliczenia w rachunku pracy. | Sprawdzić jednostkę kąta; dla 90° jest π/2 rad. |
| DS15 | Ujemną pracę uznano za błąd zapisu. | Sprawdzić przyjętą konwencję i kierunki. |
| DS16 | Średnią moc nazwano mocą chwilową w całym przedziale. | Rozróżnić czasowy zakres wielkości. |
| DS17 | Wypadkowy moment użyto jako moment wybranej struktury. | Zachować rozróżnienie pojedynczego i wypadkowego momentu. |
| DS18 | Zerową pracę modelu nazwano dowodem braku kosztu fizjologicznego. | Nie utożsamiać mechaniki modelu z metabolizmem ani stanem klinicznym. |

### Stacja D2. Metryka rachunku

Dla każdego wiersza tabeli uczestnik zapisuje, jaka wielkość została dana, co obliczono i jaką konwencję przyjęto. Porównuje zmianę położenia z samym momentem, nie przypisuje wyniku stawowi. Ocena: dwa punkty za kartę, cztery za jednostki oraz obliczenia, cztery za granice modelu. Żadna czynność nie wymaga obciążania osoby lub opracowania urządzenia. Dotychczasowy H5P pozostaje powiązany.

## 3.3.6. Pracownia E. Moment bezwładności a moment siły

Moment bezwładności I opisuje rozkład masy względem określonej osi. W idealnym modelu punktów materialnych obliczamy sumę iloczynów mas poszczególnych punktów i kwadratów ich prostopadłych odległości od osi. Ma jednostkę kg·m², a nie N·m. W modelu sztywnego ciała o ustalonej osi energia kinetyczna obrotu wynosi Iω²/2. Obie zależności omawia OpenStax [7]. Masa całkowita nie wystarcza do ustalenia momentu bezwładności, ponieważ nie opisuje rozmieszczenia masy. Nie należy też traktować momentu bezwładności jako siły ani utożsamiać go z aktualną energią ruchu.

### Stacja E1 — arkusz matematyczny bez pomiarów człowieka

| Model abstrakcyjny | Rachunek | Wynik |
|---|---|---:|
| Punkt A: 1 kg, odległość 0,1 m | 1 × 0,1² | 0,01 kg·m² |
| Punkt B: 1 kg, odległość 0,2 m | 1 × 0,2² | 0,04 kg·m² |
| Suma dla dwóch punktów względem tej samej osi | 0,01 + 0,04 | 0,05 kg·m² |
| Energia idealnego modelu o I = 0,05 kg·m² i ω = 2 rad/s | 0,5 × 0,05 × 2² | 0,10 J |

W pierwszych dwóch wierszach porównano równą masę przy różnych odległościach. Nie pochodzą one z danych anatomicznych. Jeśli nie określono osi albo rozkładu masy, nie można wnioskować o indywidualnym momencie bezwładności. W ostatnim wierszu znamy prędkość kątową modelu; przy innym ruchu wynik byłby odmienny. Żaden wynik nie oznacza bezpiecznego zakresu ruchu lub energii oddziałującej na tkanki.

### Stacja E2 — sześć kart interpretacji

| Karta | Materiał fikcyjny | Rozwiązanie modelowe |
|---|---|---|
| DS19 | W tabeli moment I zapisano w N·m. | Poprawić jednostkę na kg·m² i nazwać wielkość. |
| DS20 | Dwukrotny wzrost odległości punktu nazwano dwukrotnym wzrostem I. | Przy stałej masie sprawdzić kwadrat odległości: czterokrotny wzrost w modelu. |
| DS21 | Dwie wartości I porównano bez określenia osi. | Oznaczyć brak wspólnego odniesienia. |
| DS22 | Model ma niezerowy I, ale ω = 0. | Energia kinetyczna obrotu wynosi zero; I pozostaje opisem rozkładu masy. |
| DS23 | Z tabeli zniknęła masa jednego punktu. | Nie zastępować nieznanej wartości zerem. |
| DS24 | Wynik matematyczny nazwano wskaźnikiem uszkodzenia chrząstki. | Odrzucić nieuprawnioną interpretację kliniczną. |

Ocena obejmuje poprawność jednostek i rachunku, oznaczenie osi oraz jedno zdanie o ograniczeniach zastosowania do narządu ruchu. Nie budujemy urządzeń, nie wyznaczamy obciążeń ani nie prowadzimy prób na osobach. Dotychczasowy H5P i rycina pozostają bez zmian.

## 3.3.7. Pracownia F. Jednostki i niepewność wyniku modelowego

W obliczeniach biomechanicznych nie wystarcza otrzymanie liczby matematycznie zgodnej ze wzorem. Należy wskazać, jaka wielkość została wyznaczona, w jakich jednostkach i przy jakich założeniach. NIST TN 1297 [8] odróżnia niepewność oszacowania od samego błędu pomiaru: wartość może być zbliżona do nieznanej wartości wielkości mimo istotnej niepewności. Liczba wyświetlanych miejsc po przecinku nie jest dowodem dokładności. NIST [9] wskazuje także na konieczność zachowania zasad przeliczania jednostek i zaokrąglania. Jeśli otrzymujemy dane z modelu, a nie z rzeczywistego pomiaru, nie przypisujemy im metryki pomiarowej, której nie ma.

### Stacja F1. Kontrola zapisów bez przyrządów

Wszystkie liczby w poniższej tabeli są umownymi danymi odczytanymi z papierowego arkusza, a nie siłami zmierzonymi na osobie lub sprzęcie. Przeliczenia jednostek nie zmieniają wartości fizycznej. Zapis z większą liczbą cyfr nie poprawia informacji źródłowej.

| Zapis modelowy | Równoważny zapis | Uwagi |
|---|---|---|
| 0,25 m | 25 cm | Zmiana jednostki, nie długości. |
| 0,05 kg | 50 g | Zachować rodzaj wielkości. |
| 0,80 N·m | 80 N·cm | Nie jest to praca opisana w dżulach. |
| 1,2 s | 1200 ms | Liczba cyfr po konwersji nie zwiększa precyzji. |

### Stacja F2. Sześć kart wiarygodnego raportu

| Karta | Materiał fikcyjny | Rozwiązanie modelowe |
|---|---|---|
| DS25 | W raporcie tę samą odległość w centymetrach uznano za większą od zapisanej w metrach. | Najpierw sprowadzić oba wpisy do tej samej jednostki. |
| DS26 | Wartość obliczoną podano z sześcioma miejscami po przecinku, bez źródła danych. | Nazwać nieznaną niepewność i nie sugerować dokładności. |
| DS27 | Dwie wartości w różnych układach odniesienia porównano po samym przeliczeniu jednostek. | Porównanie wymaga zgodności osi i modelu, nie tylko jednostki. |
| DS28 | Brak wskazania urządzenia uznano za zerową niepewność. | Nie zastępować niewiadomego parametru zerem. |
| DS29 | Umowny wynik matematyczny z tabeli nazwano pomiarem klinicznym. | Zachować oznaczenie danych syntetycznych. |
| DS30 | Zmianę zaokrąglenia nazwano poprawą funkcji ciała. | Rozróżnić zapis liczby i rzeczywiste zjawisko. |

Zadanie końcowe: napisz metrykę dwóch fikcyjnych rekordów obejmującą jednostkę, źródło, punkt odniesienia oraz niewiadomą. Oceniaj poprawność i granice rozumowania bez przeprowadzania pomiaru ani projektowania urządzeń. H5P i rycina pozostają bez zmian.

## 3.3.8. Pracownia G. Założenia modelu i zakres możliwego wyniku

Model matematyczny obejmuje przyjętą zależność między wielkościami wejściowymi i wielkością obliczaną. W przypadku momentu siły takie informacje jak położenie osi, kierunek siły i ramię prostopadłe mają odrębne znaczenie. Nie wystarczy dopisać do wyniku jednostki: potrzebna jest również metryka modelu. W przewodniku JCGM GUM-1 z 2023 r. [10] wskazano, że model pomiaru powinien uwzględniać istotne wielkości wpływające na wynik. NIST TN 1297 [11] opisuje propagację niepewności, czyli uwzględnienie wpływu niepewności zmiennych wejściowych na wynik. W zależności od danych należy również uwzględniać ich wzajemne zależności. Nie jest to zezwolenie na przypisywanie fikcyjnym liczbom statusu rzeczywistych pomiarów.

Rozróżniamy trzy typy liczbowych informacji: wartość przyjętą dokładnie w zadaniu, zakres rozważanych wartości i oszacowanie niepewności na podstawie rzeczywistych danych. Przykład zakresowy nie dostarcza automatycznie rozkładu prawdopodobieństwa ani przedziału ufności. Nie wiadomo, czy wszystkie kombinacje zmiennych są równie prawdopodobne. W kursie nie wyznaczamy parametrów rzeczywistych obciążeń i nie przeprowadzamy żadnych pomiarów.

### Stacja G1 — zakres abstrakcyjnej zmiennej

W modelu czysto matematycznym przyjmij dodatnie zmienne x i y, a wielkość z określ jako ich iloczyn. Wariant A: x od 2 do 3, y = 4. Wariant B: x od 2 do 3, y od 4 do 5, przy umownym dopuszczeniu wszystkich kombinacji. Wynik:

| Wariant | Minimum z | Maksimum z |
|---|---:|---:|
| A | 2 × 4 = 8 | 3 × 4 = 12 |
| B | 2 × 4 = 8 | 3 × 5 = 15 |

Nie są to wartości sił, momentów ani parametrów człowieka. Otrzymane granice są wynikiem zadanego zakresu, nie oszacowaniem 95-procentowego przedziału ufności. Jeżeli zmienne mogą przyjmować wyłącznie określone pary wartości, granice także mogą się zmienić.

### Stacja G2 — sześć kart założeń

| Karta | Materiał fikcyjny | Rozwiązanie modelowe |
|---|---|---|
| DS31 | Zmieniono założenia, ale zachowano poprzednią metrykę wyniku. | Oznaczyć wersję modelu i powtórzyć rachunek w nowych założeniach. |
| DS32 | Z dowolnego przedziału wartości wyprowadzono prawdopodobieństwo 95%. | Brak rozkładu i odpowiedniej podstawy statystycznej. |
| DS33 | Dwa wejścia uznano za niezależne bez danych. | Zapisać nieznaną zależność i jej znaczenie. |
| DS34 | Jedna liczba ma być wynikiem dla wszystkich możliwych konfiguracji. | Rozróżnić konkretny wariant i zakres modeli. |
| DS35 | Brak wartości wejściowej zastąpiono jej środkiem bez uzasadnienia. | Nie tworzyć wartości pomiarowej na podstawie domysłu. |
| DS36 | Założenia modelu uznano za potwierdzenie bezpieczeństwa klinicznego. | Odrzucić taki wniosek; model matematyczny nie określa tolerancji tkanek. |

Uczestnik podaje dla dwóch kart rodzaj wielkości, założenia, źródło i jedno ograniczenie. Oceniana jest poprawność matematyczna i jawność założeń; żadnych prób obciążeniowych, pomiarów osób ani projektowania sprzętu. H5P i rycina pozostają bez zmian.

## Źródła

1. OpenStax. [University Physics Volume 1, 10.6 Torque](https://openstax.org/books/university-physics-volume-1/pages/10-6-torque), EN.
2. OpenStax. [Anatomy and Physiology 2e, 11.1 Lever systems](https://openstax.org/books/anatomy-and-physiology-2e/pages/11-1-interactions-of-skeletal-muscles-their-fascicle-arrangement-and-their-lever-systems), EN, podręcznik CC BY-NC-SA 4.0, odsyłacz bez reprodukcji.
3. OpenStax. [University Physics Volume 1, 12.1 Conditions for Static Equilibrium](https://openstax.org/books/university-physics-volume-1/pages/12-1-conditions-for-static-equilibrium), EN.

4. [Engineering Statics, Couples](https://engineeringstatics.org/Chapter_04-couples.html), EN, wyjaśnienie idealnej pary sił; odsyłacz bez reprodukcji.
5. NIST. [The International System of Units, SP 330, Section 2](https://www.nist.gov/pml/special-publication-330/sp-330-section-2), EN, jednostka momentu i energii. Odczyt 28.12.2026.

6. OpenStax. [University Physics Volume 1, 10.8 Work and Power for Rotational Motion](https://openstax.org/books/university-physics-volume-1/pages/10-8-work-and-power-for-rotational-motion), EN, odczyt 28.12.2026; odsyłacz bez reprodukcji rycin lub ćwiczeń.

7. OpenStax. [University Physics Volume 1, 10.4 Moment of Inertia and Rotational Kinetic Energy](https://openstax.org/books/university-physics-volume-1/pages/10-4-moment-of-inertia-and-rotational-kinetic-energy), EN, odczyt 28.12.2026; odsyłacz bez reprodukcji rycin i ćwiczeń.

8. NIST. [TN 1297, 2. Classification of Components of Uncertainty](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-2-classification-components-uncertainty), EN, odczyt 28.12.2026.
9. NIST. [Unit Conversion](https://www.nist.gov/pml/owm/metric-si/unit-conversion), EN, odczyt 28.12.2026; odsyłacze bez reprodukcji dokumentów.

10. JCGM. [Guide to the expression of uncertainty in measurement, Part 1: Introduction, 2023, 5.3](https://www.bipm.org/documents/20126/2071204/JCGM_GUM-1.pdf/74e7aa56-2403-7037-f975-cd6b555b80e6?version=2.1#page=13), EN.
11. NIST. [TN 1297, Appendix A: Law of Propagation of Uncertainty](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty), EN. Odczyt 28.12.2026, odsyłacze bez reprodukcji dokumentów.

Odczyt 28.12.2026. Źródła jako odsyłacze, rycina i przykłady własne. Cel 2500–3500 słów, niezależna recenzja i renderowanie Moodle otwarte.

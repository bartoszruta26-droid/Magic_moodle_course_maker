# 83.1 — Budżet czasu: czynności równoległe, przypisania i czas pokryty

🧩 **Samodzielna praktyka formująca bez oceny.** Semestr VII czteroletniego kursu naturopaty, temat medycyny człowieka dorosłego i medycyny pracy, wyłącznie czytanie fikcyjnych danych o organizacji zajęć. Nie badamy człowieka, nie mierzymy jego obciążenia, nie oceniamy zdrowia ani zdolności do pracy. Żadna z liczb nie ma jednostki rzeczywistego czasu pracy ani znaczenia prawnego. Jednostką jest wymyślona kratka papierowa. Materiał do recenzji dydaktycznej; nie jest instrukcją zawodową.

## Co właściwie liczymy?

W badaniach wykorzystania czasu można opisać zajęcie główne oraz czynność występującą równocześnie. Metodologiczny przewodnik ONZ po statystyce budżetu czasu rozróżnia czas trwania, moment, częstość i następstwo (rozdział II); w rozdziale IX omawia też sposoby przedstawiania czynności jednoczesnych. To ważne, ponieważ wykres procentowy z jednym zajęciem przypisanym do każdej chwili reprezentuje coś innego niż tabela licząca wszystkie zajęcia zgłoszone jako wykonywane równolegle. Nie należy traktować żadnego z tych sposobów jako uniwersalnej oceny aktywności czy wysiłku. Polska publikacja GUS o budżecie czasu ludności 2013, część druga, zawiera odrębne omówienie czynności towarzyszących. Nasza umowna siatka jest prostym modelem dydaktycznym, nie reprodukuje ankiety GUS.

Wyobraź sobie katalog kartoteki wystawy edukacyjnej. W rubryce A zaznaczamy sortowanie kartek; w rubryce B porządkowanie etykiet. Puste pole zapisane jako 0 oznacza potwierdzony brak danej etykiety, zaś znak ? brak informacji. Nie próbujemy ustalić, czy można albo należy wykonywać te czynności jednocześnie, tylko czy zostały współzapisane według konwencji naszego modelu.

Rozróżniamy cztery wielkości: T to liczba kratek w całym zadeklarowanym oknie, A i B to liczba kratek z odpowiednią etykietą, I to liczba kratek mających obie etykiety, a U to liczba kratek pokrytych przynajmniej jedną. Na kompletnym zapisie zachodzi U=A+B−I. Jeżeli obie etykiety pojawiły się w jednej kratce, suma ich liczebności liczy tę kratkę dwa razy, ale U tylko raz. Różnicą T−U jest liczba kratek bez obu etykiet, niekoniecznie czas bezczynności. Mogły tam występować inne zadania nienależące do naszego katalogu. Zapis C sygnalizuje inną kategorię, nie zaś zero całej aktywności.

W modelu pomocniczym można również wybrać konwencję przypisania głównego: jedna kratka ma najwyżej jedną główną etykietę. Gdy A i B są odnotowane równocześnie, przypisanie A jako głównego nie usuwa B z rejestru obecności. Jest to wybór sposobu agregacji. Gdy podzielimy kratkę po połowie między A i B, otrzymamy jeszcze inny wskaźnik. Taka połowa jest wynikiem umowy obliczeniowej, a nie zmierzonym udziałem uwagi albo wysiłku. Ustalenie konwencji z góry umożliwia porównywanie tabel z tego samego modelu. Różnych konwencji nie wolno mieszać w jednym ilorazie albo stosować zamiennie w interpretacji.

## 📝 Przykład rozwiązany P

Papierowa karta P ma sześć kratek: (A), (A+B), (B), (C), (A+B), (0). Przerysuj sześć kolumn. Pod nimi napisz odpowiednio A i B wraz z jedynkami. W wierszu A otrzymasz 1,1,0,0,1,0; w wierszu B: 0,1,1,0,1,0. A=3, B=3, I=2. Zsumowanie A i B daje 6 wystąpień etykiet. Pokryte są jednak tylko kratki 1,2,3,5, czyli U=4. Dwie pozostałe kratki nie mają etykiet A ani B; kratka 4 ma C, kratka 6 nie ma zapisu żadnego zadania z umownego katalogu. Liczba kratek z jakąkolwiek etykietą A/B/C wynosi zatem 5. Nie przypisujemy kratce 6 odpoczynku, celowo zaniechanej czynności czy jakiegokolwiek innego znaczenia.

Jeżeli w nakładających się kratkach przyjmiemy A jako główne, główne A=3, główne B=1. Jeżeli umowny podział każdej wspólnej kratki wynosi po 1/2, A przypiszemy 1+2×1/2=2, B również 2. Oba wyniki sumują się do U, ale podział na etykiety jest różny. Osobna trzecia tabela mówiąca o samej obecności zachowuje A=3 i B=3. Nie poprawiamy jednej tabeli liczbami z drugiej.

Dla porównania karta Q ma (A), (A), (A), (B), (B), (B). W niej A=B=3, I=0, U=6, brak kratek bez obu etykiet. Karty P i Q mają identyczne marginesy A, B i T, ale odmienną współobecność oraz pokrycie. Z samych marginesów nie można odtworzyć ułożenia kratek. Nawet przy znajomości U nie wiemy, które konkretne kratki zawierały obie czynności. To kolejny poziom informacji, który zachowuje pierwotna tabela.

| Karta | T | A | B | I | U | T−U |
|---|---:|---:|---:|---:|---:|---:|
| P | 6 | 3 | 3 | 2 | 4 | 2 |
| Q | 6 | 3 | 3 | 0 | 6 | 0 |

```mermaid
flowchart TD
 K["🗂️ Kratki i znaczniki"] --> A["A: obecność"]
 K --> B["B: obecność"]
 K --> I["I: współobecność"]
 A --> U["U: A+B−I"]
 B --> U
 I --> U
 U --> R["T−U: brak obu znaczników"]
 I --> G["Osobno: reguła przypisania"]
```

Alternatywa: najpierw zachowujemy źródłowy zapis kratek, następnie liczymy obecność i współobecność, potem pokrycie. Reguła przypisania głównego albo częściowego jest odrębnym etapem opisu.

## 🔎 Stacje do samodzielnego przejścia

We wszystkich zadaniach liczysz symbole i odtwarzasz znaczenia pól. Pracujesz na tych kartach, nie gromadzisz własnych danych. Przy każdej stacji przygotuj dwa zdania: co dokładnie obliczyłeś oraz czego nie można wywnioskować z wyniku. Nie używaj określenia „wydajność” jako zamiennika liczby etykiet.

### A. Dwie rzeczywiste reprezentacje jednego arkusza

| Kratka | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| R | A+B | A | B | C | A+B | 0 | B | A |

Narysuj dwa wiersze znaczników oraz osobny wiersz wspólny. Policz A, B, I, U, T−U. Podaj położenia wszystkich wspólnych kratek. Następnie zapisz sześć liczb w jednym zdaniu z wyraźnie wskazaną jednostką. Dopisz, czym różnią się kratki 4 i 6, nawet jeśli w obliczeniu T−U obie traktujemy tak samo. Dlaczego nie można opisać ich obu słowem „przerwa”? Jak zmieniłoby się pokrycie, gdybyśmy rozszerzyli katalog o C? Nie zmieniaj danych wejściowych. Określ jedynie inną kategorię wyniku. Zastanów się, jak doszłoby do nieporozumienia w przypadku tabeli wyeksportowanej bez nagłówka katalogu.

### B. Różny rozkład tych samych etykiet

Arkusz S ma osiem kratek: A, A, A, A, B, B, B, B. Porównaj go z R. Zbuduj tabelę obu arkuszy oraz osobny tekst o współobecności. Następnie skonstruuj na papierze jeszcze jeden kompletny arkusz z T=8, A=4, B=4, I=4. Masz swobodę rozmieszczania etykiet, ale wszystkie cztery liczby muszą być prawdziwe. Podkreśl trzy różne wartości U. Narysuj je jako trzy poziome paski jednakowej długości całkowitej, pozostawiając pola niepokryte jasno opisane. Wyjaśnij, dlaczego na podstawie A+B nie można rozstrzygnąć, który arkusz obejmuje największą liczbę kratek. Wskaż jedną możliwą permutację własnego arkusza, zachowującą wszystkie liczby, lecz zmieniającą ułożenie.

### C. Trzy konwencje bez zmiany faktów

Wróć do R. Dla każdej kratki wspólnej sporządź dwa przypisania: pierwsze według umowy „A jako główne”, drugie „po połowie”. Dla samotnych A i B przypisanie nie zmienia się. Zapisz osobno (a) obecność A/B, (b) główne A/B, (c) podział częściowy A/B. Policz sumy każdej pary. Zaznacz, która suma ma być równa U, a która może być większa. Wyobraź sobie, że autor plakatu pozostawił same wartości 4 i 4 i podpisał je „podział kratek”. Przygotuj krótką korektę tego podpisu w bezosobowym języku, bez przypisywania autorowi intencji. Opisz, czego wymaga porównanie jego plakatu z innym plakatem przedstawiającym 3 i 3. Wyjaśnij różnicę między umownymi połówkami a faktycznie zapisanymi pojedynczymi kratkami.

### D. Nieznana kolumna

Arkusz V zawiera A+B, A, B, ?, 0, A. W czwartej kratce wiersze A i B są nieznane, nie zaś zerowe. Na pozostałych znamy oba wiersze. Policz na udokumentowanej części A, B, I i U. Wymień cztery możliwe uzupełnienia czwartej kratki w odniesieniu do A/B: żadne, tylko A, tylko B, oba. Dla każdego z nich utwórz kompletny wiersz wyników. Podaj zbiór możliwych wartości U, a następnie zbiór możliwych wartości I. Czy samo U pozwala rozpoznać, czy dopisano A czy B? Czy potwierdzenie, że czwarta kratka ma jakąś etykietę spoza A/B, rozstrzyga U? Uzasadnij odpowiedź. Nie przeliczaj braków na zero bez zaznaczenia jawnego założenia.

### E. Dwie osie, nie jeden zegar

Na plakacie X zapisano arkusz P i drugi, niezależny arkusz Q. Oba mają sześć kratek i wspólną numerację kolumn, lecz dotyczą dwóch różnych fikcyjnych plansz wystawy. Oblicz sumę pokryć U(P)+U(Q). Następnie policz osobno liczbę kolumn, w których przynajmniej jedna plansza ma etykietę A albo B. Na osobnej kartce pokaż, dlaczego „10 kratek-plansz” i „6 kolumn” nie są sprzecznymi wynikami. Jeżeli druga plansza nie ma potwierdzonego wspólnego początku numeracji z pierwszą, czy można nadal wiarygodnie podać sumę kratek-plansz? Czy można podać dokładną liczbę wspólnych pozycji kolumnowych? Uzasadnij, jakie metadane musiałyby pojawić się na plakacie, aby opis pozycji był możliwy bez zgadywania. Nie wyciągaj wniosków o organizacji rzeczywistej pracy.

### F. Redakcja dwóch raportów

Karta W ma osiem kolumn: A+B, B, C, A, A+B, C, B, 0. Redaktor 1 zapisał „A i B zajmują siedem kratek”. Redaktor 2 zapisał „w pięciu kratkach pojawia się przynajmniej jedna z etykiet A albo B”. Sprawdź każdy zapis, nie zakładając od razu, że pierwszy jest błędny. Oblicz marginesy, I, U, liczbę kratek C i liczby w konwencji „B jako główne” oraz połówkowej. Następnie zredaguj krótką legendę, dzięki której obie prawidłowe liczby znajdą się obok siebie. Zwróć uwagę, czy pierwsze sformułowanie wymaga doprecyzowania jednostki, mimo że jego arytmetyka może być właściwa. Napisz też jedno zdanie o ograniczeniu interpretacji: arkusz nie pozwala obliczyć nakładu uwagi ani ocenić jakości wykonania. Porównaj swoją legendę z kluczem.

## 🎨 Wizualizacja i źródła

[Autorska infografika SVG](83_1_praktyka_czynnosci_rownolegle.svg) pokazuje cztery etapy: zapis P, obecność, współobecność i pokrycie, osobne przypisania. [Pakiet H5P](../h5p/83_1_praktyka_czynnosci_rownolegle.h5p) zawiera mapę z punktami informacyjnymi, cztery fazy do przeglądania, krótki pojedynczy przebieg GIF oraz dwa pytania z feedbackiem. Dostępny zamiennik: czytaj przykład P i podpisy czterech faz w kolejności; rozwiąż stacje A–F. Nie trzeba oglądać animacji ani słyszeć dźwięku. [Klucz](83_1_praktyka_czynnosci_rownolegle_klucz.md) i [samosprawdzenie](83_1_praktyka_czynnosci_rownolegle_samosprawdzenie.gift) stanowią odrębne zasoby, bez oceny. Pakiet sprawdzony statycznie, nie zaimportowano do Moodle.

- ONZ, [Guide to Producing Statistics on Time Use, II](https://unstats.un.org/UNSDWebsite/demographic-social/time-use/guidelines/II/), [IX](https://unstats.un.org/UNSDWebsite/demographic-social/time-use/guidelines/IX/): metodologia opisu czasu i rozłącznych albo nakładających się kategorii.
- GUS, [Budżet czasu ludności 2013, część II](https://stat.gov.pl/download/gfx/portalinformacyjny/en/defaultaktualnosci/3305/6/3/1/budzet_czasu_ludnosci_2013r_cz2.pdf), omówienie czynności towarzyszących, źródło polskie.

Publiczne multimedia (sprawdzona metryka/opis 27.12.2026, nie pełne odtworzenie ani licencja; wyłącznie odsyłacze, nie pobierano dźwięku/grafiki):
1. UNStats, [United Nations Expert Group on Innovative and Effective Ways to Collect Time-Use Statistics, DAY 1](https://www.youtube.com/watch?v=YDI2lOcWxa4), 01.02.2024, tytuł i opis EN, międzynarodowe. Pytanie: czemu służy ujednolicenie metodologii?
2. UNStats, [DAY 2](https://www.youtube.com/watch?v=VDTSlm9lceY), 01.02.2024, EN, międzynarodowe. Pytanie: jaka jest różnica między posiedzeniem ekspertów a pojedynczym badaniem?
3. UNStats, [2024 Intl Workshop on Time-Use Statistics, Xi’an, China – Session 5: Eurostat](https://www.youtube.com/watch?v=XGpGlk8RNK4), 11.07.2024, opis EN, warsztat w Chinach, Eurostat. Pytanie: co należy zachować przy porównaniach różnych instrumentów?
4. UN DESA DISD, [Webinar on MTUS+: A New Generation of Data for Understanding Unpaid Care Work](https://www.youtube.com/watch?v=qeCCpIiyngc), opublikowany ok. 8 miesięcy przed sprawdzeniem, dokładna data i język audio niepotwierdzone, tytuł/opis EN. Pytanie: dlaczego opisy czynności równoczesnych mogą dodawać informację, której nie ma w głównej kategorii?

Nie zweryfikowano odpowiednich materiałów RU/CZ/SK/ZH/JA z licencją do powielania, więc nie dodajemy przypadkowych linków ani przypisanych zmyślonych tłumaczeń. Wszystkie grafiki pakietu są oryginalnymi materiałami papierowymi.

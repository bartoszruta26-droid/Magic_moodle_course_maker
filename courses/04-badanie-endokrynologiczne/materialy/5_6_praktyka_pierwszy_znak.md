# 5.6. Pierwszy znak i pozostałe oczekiwanie — ćwiczenie formujące

**Jednostka:** M5, odrębna praktyka matematycznego rozumowania o niepewności w odniesieniu do celu edukacyjnego 5.6. Nieoceniana, w pełni papierowa. W tym ćwiczeniu nie występują rzeczywiste zdarzenia medyczne, izotopy, sygnały, aparatura, badania, dane osób ani jakiekolwiek czynności diagnostyczne. Nie przeprowadzamy losowań w świecie rzeczywistym. Wszystkie ciągi i opisane modele są z góry wymyślonymi ścieżkami w fikcyjnym katalogu liter. Liczby są arbitralnymi wagami matematycznymi, nigdy wartościami klinicznymi.

## 🎯 Umiejętności

Umiem odróżnić numer pozycji pierwszego znaku od liczby wystąpień znaku w całym ustalonym ciągu. Umiem zapisać prawdopodobieństwo oczekiwania dłużej niż określona liczba pozycji w modelu niezależnych, jednakowo rozłożonych symboli. Umiem obliczyć prawdopodobieństwo warunkowe pozostawania bez pierwszego znaku przy określonej historii, odróżnić pozostałe oczekiwanie od całkowitego oraz wskazać kontrprzykłady dla własności braku pamięci. Nie przenoszę własności modelowego ciągu na fizyczne zjawiska ani na ludzi.

## Teoria: pierwsze wystąpienie i zakres rozkładu

Przyjmijmy dwa symbole: A to wyróżniony znak, B to pozostały znak. Fikcyjny model zawiera nieskończone hipotetyczne ciągi liter tworzone według jednej reguły matematycznej. Na każdej pozycji prawdopodobieństwo A jest ustalone i wynosi p, prawdopodobieństwo B wynosi q, czyli jeden minus p. Pozycje są niezależne, co oznacza, że w tej konstrukcji wcześniejsze symbole nie zmieniają prawdopodobieństwa następnego. Przyjmujemy p większe od zera i mniejsze od jedności. To są **założenia modelu**, a nie wnioski z jednej skończonej ścieżki.

Niech T oznacza numer pozycji pierwszego A, liczony od jedynki, razem z pozycją zawierającą A. W literaturze nazywa się to rozkładem geometrycznym w jednej z konwencji. Inna konwencja liczy same B przed pierwszym A, czyli T minus jeden. Przy porównywaniu opisów trzeba jawnie rozróżniać obie konwencje. 

W modelu niezależnych pozycji prawdopodobieństwo pierwszego A dokładnie na pozycji t wynosi iloczyn q podniesionego do potęgi t minus jeden oraz p. Natomiast zdarzenie T większe od m oznacza, że wszystkie m pierwszych pozycji zawierają B. Jego prawdopodobieństwo wynosi q do potęgi m. Prawdopodobieństwo wystąpienia przynajmniej jednego A w pierwszych m pozycjach to jeden minus ta wartość. Wniosek opiera się na porównaniu całych hipotetycznych ścieżek, nie jest prognozą faktycznej kolejnej obserwacji.

**Własność braku pamięci:** jeśli już wiadomo, że T jest większe od m, prawdopodobieństwo czekania jeszcze dłużej niż n pozycji ma w tym modelu tę samą wartość co prawdopodobieństwo T większego od n od początku. Zdarzenie T większe od m+n jest podzbiorem T większego od m, więc prawdopodobieństwo warunkowe wynosi q do potęgi m+n podzielone przez q do potęgi m. Wynik to q do potęgi n. Nie znaczy to, że upłynięte pozycje nie istnieją. Całkowity numer T pozostaje większy od m, podczas gdy pozostałe oczekiwanie to różnica T minus m. Nie znaczy też, że kolejne A musi niebawem wystąpić tylko dlatego, że wcześniej było wiele B.

Zastrzeżenie: inne konstrukcje mogą nie mieć tej własności. Jeżeli hipotetyczna ścieżka jest permutacją skończonego zbioru, liczby pozostałych symboli zależą od wcześniejszych pozycji. Jeśli wszystkie ścieżki są skończone z jawnym końcem, nie wolno zakładać istnienia dalszych pozycji. Jeżeli jedna stała p jest nieznana lub reguły zmieniają się po kolejnych pozycjach, należy zachować założenia warunkowe. Same wyniki obserwowane w pierwszych kilku pozycjach nie dowodzą niezależności lub stałości p.

```mermaid
flowchart TD
 A["📄 Hipotetyczny ciąg A i B"] --> B["T: pierwsza pozycja A"]
 B --> C["T większe od m: pierwsze m znaków B"]
 C --> D{"Czy model zakłada stałe p i niezależność?"}
 D -->|tak| E["Pozostałe oczekiwanie ma ten sam rozkład"]
 D -->|nie lub nie wiadomo| F["📝 Wniosek zależny od dalszych założeń"]
 E --> G["Całkowity numer nadal obejmuje m pozycji"]
```

Alternatywa tekstowa: najpierw ustal definicję T i liczbę dotychczasowych B. Własność braku pamięci wynika z niezależności i stałej wartości p, nie z dowolnej historii. Rozkład pozostałej liczby pozycji nie zmienia już upłyniętej liczby m. Przy braku założeń należy zapisać ograniczenie.

![Cztery fazy: pozycje B przed pierwszym A, warunek pozostawania, dalsze pozycje oraz granica modelu](5_6_praktyka_pierwszy_znak.svg)

[Mapa H5P](../h5p/5_6_praktyka_pierwszy_znak.h5p) przedstawia cztery fazy na autorskiej infografice. Tekstowy odpowiednik znajduje się w przykładzie, zadaniach i kluczu. Nie trzeba oglądać animacji. Pakiet sprawdzono statycznie, nie na działającym Moodle.

## Rozwiązany przykład

W umownym modelu p wynosi jedną trzecią, a q dwie trzecie. Pierwsze trzy pozycje są rozpatrywane w nieskończonym hipotetycznym ciągu. T równe trzy oznacza BB A: iloczyn dwóch wartości dwie trzecie oraz jednej wartości jedna trzecia. Wynik to cztery dwudzieste siódme. Z kolei T większe od trzech oznacza BBB, ma prawdopodobieństwo osiem dwudziestych siódmych. Pierwsze A w obrębie trzech pozycji ma prawdopodobieństwo dziewiętnaście dwudziestych siódmych. Jest to suma prawdopodobieństw trzech rozłącznych zdarzeń T równe jeden, dwa i trzy.

Załóż teraz, że wiadomo o dokładnie pierwszych trzech B, a dalsza ścieżka nie jest odsłonięta. Wciąż przyjmujemy regułę niezależności oraz p równe jedną trzecią. Prawdopodobieństwo, że T będzie większe od pięciu pod warunkiem T większego od trzech, to cztery dziewiąte. Inaczej: dwa dalsze B mają w tej konstrukcji takie samo prawdopodobieństwo jak dwa B od początku. Prawdopodobieństwo, że następna pozycja zawiera A, wynosi nadal jedną trzecią. Nie piszemy jednak, że łączny numer pierwszego A ma rozkład taki jak od jedynki: wiadomo już, że T przekroczyło trzy.

## 🧩 Sześć stacji papierowych

Przygotuj sześć oddzielnych kartek. Na każdej wpisz model, zdarzenie, obliczenie i warunek ważności. Nie używaj rzeczywistych danych, a zamiast wykonywać losowanie odczytuj gotowe opisy hipotetycznych ścieżek. Wszystkie obliczenia są rachunkiem na arbitralnych wartościach modelowych. Klucz służy wyłącznie samoocenie.

### 1. Numer pierwszego A czy liczność A?

| Ścieżka | Zapis pierwszych pięciu pozycji |
|---|---|
| K | BBABA |
| L | ABAAB |
| M | BBBBB |
| N | BBAAA |
| O | ABBAA |

Dla każdej ścieżki podaj numer pierwszego A, jeśli ten jest widoczny, liczbę wcześniejszych B oraz liczbę wszystkich A w widocznej piątce. Przy M nie przypisuj T równego zero lub sześć. Zapisz poprawną nierówność dla T, jeśli ciąg jest hipotetycznie nieskończony. Porównaj K i N oraz L i O. Czy dwie ścieżki mogą mieć ten sam numer pierwszego A, ale różną liczbę wszystkich A? Czy ta sama liczba A w pięciu pozycjach dowodzi tego samego T? Zaproponuj dodatkową papierową parę pięcioznakowych ścieżek ilustrującą drugą różnicę. 

### 2. Rozkład pierwszego A

Niech umowna reguła I ma p równe jednej czwartej i q równe trzem czwartym. Pozycje są niezależne. Oblicz prawdopodobieństwa T równego jeden, dwa i trzy; T większego od trzech oraz T co najwyżej trzy. Zapisz zdarzenie T równe trzy jako konkretny początek ścieżki. Następnie dla tej samej reguły podaj prawdopodobieństwo, że liczba B przed pierwszym A wynosi trzy. Wyjaśnij różnicę między tym ostatnim zdarzeniem a T równym trzy. Zsumuj trzy pierwsze masy i sprawdź, czy wynik jest równy prawdopodobieństwu zdarzenia T co najwyżej trzy. 

### 3. Całkowite i pozostałe oczekiwanie

Dla reguły I wiadomo, że pierwsze cztery pozycje zawierały B. Wyznacz:

- prawdopodobieństwo następnego A w piątej pozycji;
- prawdopodobieństwo, że przed pierwszym A pojawią się co najmniej trzy dalsze B;
- prawdopodobieństwo, że pierwsze A jest dokładnie na szóstej pozycji;
- prawdopodobieństwo co najmniej jednego A w następnych trzech pozycjach.

Zapisz odpowiednie warunki i obliczenia. Następnie porównaj prawdopodobieństwo zdarzenia T większego od siedmiu bez informacji o pierwszych czterech pozycjach z prawdopodobieństwem tego samego zdarzenia pod warunkiem T większego od czterech. Wyjaśnij, dlaczego te wartości nie są równe, mimo własności braku pamięci. Wskaż, której wielkości dotyczy ta własność: całkowitego numeru czy liczby dalszych pozycji.

### 4. Skończony katalog bez zwrotu

Na papierze podano wszystkie jednakowo ważone ustawienia czterech rozróżnialnych kart, z których jedna zawiera symbol A, trzy pozostałe B. Każda karta pojawia się w całym hipotetycznym ustawieniu dokładnie raz. Nie ma dalszych pozycji po czwartej. Wyróżniony znak A może znajdować się na każdym z czterech miejsc z taką samą wagą. 

Ustal prawdopodobieństwo, że T wynosi jeden, dwa, trzy lub cztery. Jeżeli wiadomo już o dwóch pierwszych B, wyznacz prawdopodobieństwo, że trzecia pozycja zawiera A. Wyznacz także prawdopodobieństwo T większego od trzech pod warunkiem T większego od dwóch. Porównaj z regułą I, która początkowo także daje p równe jednej czwartej. Dlaczego jednakowy początkowy rozkład pojedynczego symbolu nie wystarcza do ustalenia rozkładu pozostałego oczekiwania? Czy przy modelu skończonym istnieje zdarzenie T większe od czterech?

### 5. Niejednakowe reguły

Fikcyjna konstrukcja II ma niezależne pozycje, ale różne wagi A: jedna druga dla pozycji pierwszej, jedna czwarta dla drugiej, trzy czwarte dla trzeciej. Dalszych pozycji nie określono. Oblicz prawdopodobieństwo T równego jeden, dwa, trzy oraz braku A na całym określonym odcinku. Następnie oblicz prawdopodobieństwo, że trzecia pozycja zawiera A, jeżeli wiadomo o pierwszych dwóch B. Czy w konstrukcji II można stosować wzór q do potęgi m z jednym stałym q? Czy niezależność sama wystarcza do własności braku pamięci w sensie jednego wspólnego rozkładu? Napisz raport, który nie wymyśla reguły dla czwartej pozycji.

### 6. Ta sama widoczna historia, różne opisy modelowe

Na karcie archiwum widnieje BBB, a reszta wiersza jest zakryta. Wersja A opisu mówi o nieskończonym modelu niezależnych pozycji z p równym jednej czwartej. Wersja B mówi o skończonym katalogu ze stacji 4. Wersja C nie zawiera żadnych założeń o dalszym ciągu. 

Dla A i B wyznacz prawdopodobieństwo następnego A, pod warunkiem zaobserwowania początku BBB. Czy obie wersje mają tę samą możliwość wystąpienia dalszego B? Czy w wersji C trzy B wystarczają do przypisania wartości p? Jakiego rodzaju twierdzenie można zapisać bez rozstrzygania reguły? Przedstaw trzy osobne notatki i jedno zdanie ogólne o granicy wnioskowania. Nie wybieraj wersji na podstawie rzekomego prawdopodobieństwa jej prawdziwości; nie ma w zadaniu rozkładu modelu ani powtarzanych danych.

## Źródła i materiały uzupełniające

* [MIT OpenCourseWare, Geometric PMF Memorylessness & Expectation](https://www.ocw.mit.edu/courses/res-6-012-introduction-to-probability-spring-2018/resources/geometric-pmf-memorylessness-expectation/) — matematyczny kontekst własności.
* [UNAM, Introducción a la estadística – distribución geométrica](https://cc.sisal.unam.mx/Guias/GuiaEstadisticaR.html) — hiszpańskojęzyczne wyjaśnienie rozkładu (wyłącznie pojęcia, bez wykonywania przykładów technicznych).
* [MIT OCW – L06.6 Geometric PMF Memorylessness & Expectation](https://www.youtube.com/watch?v=MuqLI4otMIQ), USA, angielski, kurs 2018; data publikacji 2018 według metadanych.
* [UPV — Distribución Geométrica](https://www.youtube.com/watch?v=cDVkFBg4mKs), Hiszpania, hiszpański, rok 2021/22 według opisów publikacji uczelnianej i metadanych.
* [NPTEL — Memoryless property of Geometric Distribution](https://www.nptel.ac.in/courses/111106150/lesson/128046?semester=jan2027), Indie, angielskojęzyczny tytuł, materiał kursu Probability I; data nagrania niepotwierdzona. Nie uruchamiamy kodu ani symulacji.

Sprawdzono publiczne tytuły i opisy, nie pełne odtwarzanie ani prawa do dalszego kopiowania. Wszystkie linki są opcjonalne. Żadnego cudzego nagrania ani grafiki nie wbudowano. Autorska animacja i infografika są nieme; tekstowy odpowiednik zawiera klucz.

[Klucz i samoocena](5_6_praktyka_pierwszy_znak_klucz.md) • [12 pytań samosprawdzenia bez oceniania](5_6_praktyka_pierwszy_znak_samosprawdzenie.gift).

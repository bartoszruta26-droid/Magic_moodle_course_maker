# 4.1 | Dwa kierunki warunkowania w papierowej klasyfikacji 🎴

**Samodzielne ćwiczenie formujące, bez oceniania**, uzupełniające słownictwo modułu 4.1. Wyłącznie fikcyjne karty katalogowe z symbolem gwiazdy albo koła, arbitralnie przypisane etykiety, papierowe tabele. Żadna liczba ani reguła w tym materiale nie opisuje ludzi, biologicznych próbek, rzeczywistych badań, urządzeń, progów klinicznych, ryzyka choroby, procedury diagnostycznej, leczenia ani dopuszczalności metody do użycia. Nie stosuj tych obliczeń do interpretacji wyników medycznych. 

## 🎯 Cel dydaktyczny

W słownictwie 4.1 pojawiają się czułość, swoistość, wartości predykcyjne i niepewność. Celem tutaj jest zrozumienie, dlaczego dwie proporcje korzystające z tego samego pola tabeli mogą odpowiadać na odmienne pytania. Nie jest to ćwiczenie kliniczne ani wybór rzeczywistej reguły klasyfikacji. Korzystamy z elementarnej definicji macierzy pomyłek dostępnej w [Google Machine Learning Crash Course – Classification](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall?hl=pl) i przykładamy ją do umownych papierowych kart. W modelu istnieje jawnie zdefiniowana klasa odniesienia, dlatego można policzyć zgodność etykiety z legendą. W rzeczywistości sama zgodność nie dowodzi jakości źródła odniesienia i nie stanowi podstawy decyzji o człowieku.

Po ukończeniu:
- odtworzysz dwuwymiarową tabelę z jawnie opisanymi osiami, nie myląc klasy z etykietą;
- wyjaśnisz różnicę między odsetkiem oznaczonych gwiazd wśród gwiazd a odsetkiem gwiazd wśród oznaczonych kart;
- pokażesz, jak zmiana udziału gwiazd w zbiorze zmienia część odsetków bez konieczności zmiany pozostałych;
- skonstruujesz przykład, w którym duża zgodność całkowita nie wystarcza do opisu obu klas;
- zauważysz, kiedy nieokreślona proporcja wynika z pustego zbioru, a nie z braku poprawnych trafień;
- napiszesz rzetelny podpis tabeli odróżniający regułę, zakres, klasyfikację i potwierdzony punkt odniesienia.
 
## 📦 Konwencja wystawy papierowych kart

Każda karta ma rzeczywisty symbol G (gwiazda) lub K (koło). Słowo „rzeczywisty” oznacza jedynie symbol jawnie podany w katalogu eksperymentu papierowego. Z osobnej listy pochodzą etykiety A (wyróżniono) lub B (nie wyróżniono). Nie projektujemy żadnego rozpoznawania symboli; etykiety są z góry podane. Porównujemy je z umowną legendą. Cel wyróżniania to symbol G, a K jest drugą klasą. G nie jest „dobry”, K nie jest „zły”. To też nie kategorie osób.

| | Klasa G | Klasa K |
|---|---:|---:|
| Etykieta A | a: G wyróżniona | b: K wyróżnione |
| Etykieta B | c: G niewyróżniona | d: K niewyróżnione |

Cztery pola są rozłączne, ponieważ w modelu podstawowym każda karta ma dokładnie jeden symbol, jedną etykietę i znany wpis odniesienia. Pytanie R= a/(a+c) brzmi „jaka część gwiazd otrzymała etykietę A?”. Pytanie Q= a/(a+b) brzmi „jaka część kart z etykietą A była gwiazdami?”. W obu licznik to a, ale zbiorowość odniesienia jest inna. Część kół niewyróżnionych to S=d/(b+d). Część wszystkich niewyróżnionych, które rzeczywiście są kołami, to V=d/(c+d). Całkowita zgodność J=(a+d)/(a+b+c+d). W literaturze klasyfikacji R odpowiada recall, Q precision, S true negative rate, a J accuracy. W tym ćwiczeniu posługujemy się wyłącznie powyższymi pytaniami o papier, nie klinicznymi interpretacjami tych nazw.

W modelu proporcje nie istnieją, gdy ich mianownik jest zerowy. Gdy nie ma żadnych kart G, nie można ustalić części G oznaczonych A. Gdy G istnieją, ale wszystkie mają B, R=0. Rozróżnienie jest ważne: pierwsza sytuacja nie daje sposobności oceny, druga daje obserwację braku oznaczenia w określonym zbiorze.

![Autorska macierz dwóch pytań](./4_1_praktyka_dwa_kierunki_warunkowania.svg)

```mermaid
flowchart TD
 X["Karta: symbol i etykieta"] --> G["Klasa G"]
 X --> K["Klasa K"]
 G --> GA["a: etykieta A"]
 G --> GB["c: etykieta B"]
 K --> KA["b: etykieta A"]
 K --> KB["d: etykieta B"]
 GA --> R["R: a/(a+c)"]
 GB --> R
 GA --> Q["Q: a/(a+b)"]
 KA --> Q
```

Alternatywa: najpierw podziel karty według symbolu G/K, potem według etykiety A/B. R łączy pola a i c, aby odpowiedzieć na pytanie w grupie G. Q łączy a i b, aby odpowiedzieć na pytanie w grupie A. Nie czytaj schematu jako kolejności działań w rzeczywistym badaniu.

## 🔍 Przykład rozwiązany krok po kroku

Pudełko K ma 20 kart G i 80 K. Odnotowano A dla 16 kart G i 8 kart K, pozostałe otrzymały B. Zapisz a=16, b=8, c=4, d=72. Sprawdź najpierw sumy: kolumna G zawiera 20, K 80. Wiersz A zawiera 24, B 76. Wszystkie cztery pola sumują się do 100.

Teraz pytanie R daje 16/20=80%. Q daje 16/24=2/3, około 66,7%. S=72/80=90%. V=72/76, około 94,7%. J=(16+72)/100=88%. Te liczby nie są oceną urządzenia ani pacjenta. Oznaczają różne opisy jednej umownej tabeli. Czytelnik, który zobaczy tylko „80%”, nie ma informacji, jakiego pytania dotyczy ta wartość.

Porównaj z pudełkiem L, w którym jest 40 kart G, 60 K. Umowa zadania utrzymuje takie same R i S: 80% G otrzymuje A, 90% K otrzymuje B. To daje a=32, b=6, c=8, d=54. Q=32/38, około 84,2%, V=54/62, około 87,1%, J=86%. R i S nie zmieniły się zgodnie z narzuconą konwencją. Q jednak jest większe, ponieważ w wierszu A proporcja G i K zmieniła się. Co więcej, J jest mniejsze. Nie ma sprzeczności: różne pytania mają różny rozkład składowych.

Nie zakładaj jednak, że R i S pozostają stałe w dowolnych nowych zbiorach. W przykładzie narzucono to algebraicznie. Nie jest to wynik badania ani twierdzenie o praktyce. Aby zestawić dwa zakresy o nieznanym sposobie tworzenia etykiet, trzeba jawnie ustalić ich rejestry, wersje i porównywalność. 

## 🧩 Pięć niezależnych stacji

### 1. Od kart do tabeli i odwrotnie
Dwanaście kartek ma ID 01–12. 
| ID | symbol | etykieta |
|---|---|---|
| 01 | G | A |
| 02 | K | A |
| 03 | G | B |
| 04 | G | A |
| 05 | K | B |
| 06 | G | A |
| 07 | K | B |
| 08 | K | A |
| 09 | K | B |
| 10 | G | B |
| 11 | G | A |
| 12 | K | B |

A. Ułóż cztery listy ID i macierz a,b,c,d wraz z sumami wierszy i kolumn. Upewnij się, że żadna karta nie została policzona dwukrotnie. 
B. Policz R, Q, S, V i J. Zapisz każdą jako ułamek i proporcję. Czy w tym konkretnym pudełku niektóre liczby są równe? Wymień, które pytania pozostają różne mimo przypadkowej równości.
C. Edytor przestawia wiersze A i B, lecz nie zmienia ich nazw. Przepisz tabelę z B na górze. Wyjaśnij, dlaczego odczyt R nie może zależeć od położenia komórki z liczbą a, gdy nadal ma ten sam sens. 
D. Zamień etykietę karty 10 z B na A, pozostawiając symbol i wszystkie inne wpisy. Zapisz nową wersję tabeli, porównaj R i Q z poprzednią. Czy zmiana etykiety jednej karty zwiększa każdy odsetek? Przedstaw również J i V.

### 2. Ta sama frakcja gwiazd odzyskana, różne skupienia w wyróżnieniu
W pudełkach P i U przyjmij tylko matematyczne reguły: R wynosi 3/4, S wynosi 4/5. W P jest 20 kart G i 80 K, w U jest 60 G i 40 K. Nie są to dane empiryczne.
 
A. Rozpisz a,b,c,d obu tabel. Sprawdź spójność z podanymi R i S. Wyróżnij zbiory odniesienia: liczby kart G, K i A.
B. Wyprowadź Q, V i J w obu pudełkach. Porównaj obliczone Q, a następnie wytłumacz różnicę bez przypisywania zmiany regule tworzenia etykiet. Pamiętaj, że w zadaniu R i S są narzucone.
C. Wyobraź sobie katalog opisujący tylko „P oraz U mają R=75%”. Zapisz krótki dopisek, który wyjaśnia, dlaczego czytelnik nie może skopiować Q z P na U. Podaj oba Q jako ułamki, aby uniknąć różnic wynikających z zaokrąglenia.
D. Zbuduj nowe pudełko 40 G i 60 K, zachowując obie reguły. Oblicz Q. Sprawdź, czy leży pomiędzy Q dla P oraz U. Wyjaśnij, dlaczego jest to przykład zmiany składu zbioru przy zadanym opisie, nie prawo dla każdej rzeczywistej klasyfikacji.

### 3. Zgodność całkowita bez zrozumienia drugiej klasy
Skrzynka Z ma 10 kart G i 90 K. Wszystkie karty oznaczono B. Skrzynka W ma te same liczby G i K; pięć G ma A i pięć K ma A. Archiwista chce porównać obie tylko po J.

A. Zbuduj dwie macierze. Oblicz J oraz R, S, Q i V, uwzględniając pusty zbiór w Z. Wymień te proporcje, których w Z nie można określić.
B. Zastanów się, jak odpowiedzieć archiwiście: jeżeli J jest takie samo, czy oba opisy są jednakowe? Przedstaw dwa szczegółowe pytania, na które Z i W udzielają innych odpowiedzi. Nie wybieraj „lepszego” systemu bez jawnego celu.
C. Utwórz trzeci wariant W2, w którym dodajesz jedną etykietę A nowej karcie G dotychczas B i usuwasz jedną A z karty K. Zapisz zmiany pól. Jak zmienia się J? Jak zmieniają się R i S? Czy Q także się zmienia?
D. Przygotuj krótki podpis dla Z, w którym nie zamienisz „Q nieokreślone” na „Q zero”. Pokaż, jakie dane ujawniłaby informacja, że istnieje dokładnie jedna wyróżniona karta G. Czy nadal można zachować stwierdzenie „wszystkie mają B”?

### 4. Katalog bez potwierdzenia symbolu
Raport obejmuje 30 kart. Dla 24 symbol jest znany i etykieta zapisana: a=6, b=3, c=2, d=13. Sześć pozostałych kart otrzymało A, ale brak zarejestrowanego symbolu odniesienia.
 
A. Oblicz R,Q,S,V,J wyłącznie dla 24 kart o obu znanych polach. Wyraźnie oznacz zakres. Ile kart A jest w całym raporcie, a ile w części z poznanym symbolem?
B. Utwórz dwa skrajne, hipotetyczne uzupełnienia: wszystkie sześć to G albo wszystkie to K. Oblicz dla każdego pełne a,b,c,d oraz Q. Nie nazywaj takich uzupełnień wynikiem odniesienia.
C. Czy Q dla pełnego raportu jest jedną ustaloną liczbą? Pokaż, jakie są najmniejsze i największe możliwe Q przy założeniu dokładnie dwóch wzajemnie wykluczających się symboli i bez innych braków. Czy można wtedy napisać „Q=6/9 dla wszystkich kart”?
D. Wpisz krótkie zdanie pod raportem, które pozwoli następnemu redaktorowi sprawdzić, czy brakujące wpisy później uzupełniono. Jak zachować odrębne podsumowanie pierwotnego zakresu i nowej wersji, bez utraty pierwotnej niepewności?

### 5. Zmiana legendy i kierunku porównania
Wystawa używa trzech plakatów z macierzami:
| tablica | a | b | c | d |
|---|---:|---:|---:|---:|
| F | 12 | 4 | 8 | 16 |
| H | 8 | 12 | 4 | 16 |
| I | 16 | 8 | 4 | 12 |

A. Sprawdź, czy którakolwiek para plakatów zawiera identyczną tablicę po transpozycji wierszy i kolumn (z uwzględnieniem nazw osi). Oblicz dla F R i Q. Następnie zamień kolejność kolumn G/K wyłącznie na rysunku, lecz zachowaj ich nazwy. Czy wartości powinny się zmienić? 
B. W nowej umowie F2 główną interesującą klasą jest K, a odpowiadającą etykietą B. Odwrócono więc zarówno nazwę celu, jak i oznaczenie klasyfikacji. Wyznacz odpowiedniki R i Q. Wyjaśnij, dlaczego nie wolno podać tych liczb jako poprawionej wersji starego R i Q dla G.
C. Oblicz J dla F, H i I. Czy zgodność całkowita rozróżnia F i I? Wybierz jedno inne pytanie, które je odróżnia, i podaj obie odpowiedzi. Sprawdź, jakie marginesy tabeli są różne.
D. Przygotuj podpis dwóch plakatów dla kursanta: nazwa celu, oznaczenie klasyfikacji, zbiór odniesienia, konkretne pola, wartość i ograniczenie interpretacji. Wskaż jawnie, że są to karty papierowe. Nie utożsamiaj zmiany legendy z obserwacją sprawności człowieka.

## 📝 Praca końcowa i dostępność
Porównaj z [osobnym kluczem](./4_1_praktyka_dwa_kierunki_warunkowania_klucz.md), a następnie wykonaj [12 pytań samosprawdzenia](./4_1_praktyka_dwa_kierunki_warunkowania_samosprawdzenie.md). W [H5P](../h5p/4_1_praktyka_dwa_kierunki_warunkowania.h5p) cztery hotspoty wyjaśniają a,b,c,d, cztery fazy odsłaniają rozkład K, a krótkie pytania porównują kierunki warunkowania. Każda faza ma opis tekstowy; nie trzeba odtwarzać animacji. Pakiet sprawdzono statycznie, nie zaimportowano do Moodle i nie zweryfikowano renderu.
 
## 🔗 Źródła i materiały
Metadane sprawdzono 27.12.2026. Wszystkie źródła odnoszą się do abstrakcyjnej klasyfikacji, nie do diagnostyki pacjentów.
- Google for Developers, [Klasyfikacja: dokładność, czułość, precyzja i powiązane wskaźniki](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall?hl=pl), PL/EN, publiczny podręcznik internetowy.
- Google for Developers, [Thresholds and the confusion matrix](https://developers.google.com/machine-learning/crash-course/classification/thresholding), EN, rozróżnienie osi tabeli; tutaj nie korzystamy z projektowania progów.
- Universitat Politècnica de València, Ignacio Despujol Zabala, [Aprendizaje automático. Ejemplo de Matriz de Confusión Binaria](https://www.youtube.com/watch?v=bhavJu2a34E), ES, 03.12.2018, wykład z klasyfikacji niemedycznej.
- Universitat Politècnica de València, José Hernández Orallo, [Video2C2](https://www.youtube.com/watch?v=quDBqQ1shi0), ES, 22.11.2018, wykład o dwóch kierunkach proporcji.
- UPV, [Evaluation of a classification model](https://www.youtube.com/watch?v=IFtuPO4EisQ), EN według indeksu, około 2024, wykład o macierzy, data dzienna niepotwierdzona.
- Shahid Sir, MUSA, [Confusion Matrix Numerical](https://www.youtube.com/watch?v=4hiuEcKpuzc), EN według indeksu, 2026, pomocniczy wykład liczbowy dla studentów inżynierii; afiliacja instytucjonalna niepotwierdzona, traktować wyłącznie jako materiał pomocniczy, nie źródło rozstrzygające.

Sprawdzono publiczne metadane i opisy, nie całe odtwarzanie. Nie stwierdzono licencji konkretnych filmów do ponownego rozpowszechniania; pozostawiono linki, bez kopiowania. Nie potwierdzono adekwatnego filmu CZ/SK/RU/ZH/JA o identycznym celu; nie dodano niesprawdzonych pozycji. Grafika i animacja są autorskie. Materiał wymaga recenzji dydaktycznej i nie służy działaniom medycznym.

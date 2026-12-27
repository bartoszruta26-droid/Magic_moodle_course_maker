# 9.6. Dwie wartości i granica niezdominowanych wariantów — praktyka formująca

**Jednostka:** M9, opis i interpretacja informacji wielowymiarowej; samodzielny dodatek do celu 9.6. Nieoceniany materiał do nauki rozumowania. Nie stanowi skali klinicznej ani instrukcji badania, oceny funkcjonowania, rozpoznawania, leczenia czy podejmowania rzeczywistych decyzji. Nie wykorzystuje danych lub historii żadnej osoby. Wszystkie liczby odnoszą się wyłącznie do umownych papierowych katalogów opraw wystawy szkolnej. Nie przenosimy ich na ludzi, ciała, aparaturę ani wyniki badań. 

## 🎯 Umiejętności

Po zajęciach potrafię odróżnić przewagę we wszystkich zapisanych wymiarach od przewagi w pojedynczym wymiarze, wskazać zbiór niezdominowanych wariantów, zachować osobne identyfikatory przy identycznym profilu oraz ujawnić, że wynik ważony zależy od arbitralnego wyboru wag. Potrafię także zapisać granicę wniosku przy zmianie katalogu lub braku pola. Nie chodzi o wybór jednej najlepszej oprawy, lecz o precyzyjne przedstawienie informacji: kiedy relacja jest udowodniona, a kiedy pozostaje konflikt wartości.

## Teoria: kierunek i relacja

Komisja fikcyjnej wystawy opatruje teczki dwoma liczbami. Pierwsza to liczba umownych miejsc na znaki kwadratu, druga liczba miejsc na znaki koła. W tym wyłącznie papierowym modelu obie cechy są rozumiane jako korzyści: większa liczba miejsc danego rodzaju jest zapisana jako przewaga w tej cesze. Nie zakładamy, że jeden kwadrat jest równoważny jednemu kołu. Liczby są arbitralne, nie są jednostkami pomiarowymi, normą ani punktacją realnej pracy.

Niech zapis A ma profil (a,b), a zapis B profil (c,d). Powiemy, że A dominuje B w przyjętym ścisłym sensie Pareto, jeśli a jest nie mniejsze od c oraz b nie mniejsze od d i przynajmniej jedna z tych nierówności jest ostra. Gdy oba profile są identyczne, ani A, ani B nie dominuje drugiego w tym ścisłym sensie. Gdy A jest lepsze pod względem kwadratów, a B pod względem kół, warianty są nieporównywalne w tej relacji. Nie znaczy to, że są równe, pozbawione znaczenia albo że nie można opisać różnicy.

**Zbiór niezdominowanych:** warianty, dla których w konkretnym skończonym katalogu nie istnieje inny wariant dominujący. To pojęcie zależy od zakresu katalogu, od przyjętych cech i kierunków porównania. Granica nie jest fizyczną linią, nie zakładamy ciągłości pomiędzy wariantami ani istnienia dowolnych pośrednich opraw. W niniejszym materiale rozróżniamy zbiór identyfikatorów niezdominowanych oraz zbiór ich odmiennych profili. Dwa identyczne zapisy mogą odpowiadać dwóm wyraźnie różnym kartom katalogowym.

Dominacja nie określa automatycznego rankingu wszystkich opcji. Suma liczb dokonuje wymiany między miejscami dwóch rodzajów zgodnie z konwencją przeliczenia. Zapis wyniku w rodzaju dwa razy liczba kwadratów plus liczba kół oznacza dodatkowy wybór opisowy. Nie jest trzecią obserwowaną cechą. Jeżeli oba współczynniki są dodatnie, wariant dominujący ma wyższą sumę ważoną od zdominowanego. Odwrotne zdanie nie zachodzi: wyższa suma może wynikać z przewagi tylko w jednej cesze.

```mermaid
flowchart TD
 A["📄 Dwa profile"] --> B{"Znane te same pola i kierunki?"}
 B -->|nie| C["🗂️ Wniosek warunkowy"]
 B -->|tak| D{"Nie gorzej w obu i lepiej w jednym?"}
 D -->|tak| E["✅ Dominacja w katalogu"]
 D -->|nie| F["🔍 Sprawdź równość lub konflikt"]
 F --> G["📝 Opisz bez automatycznego rankingu"]
```

Alternatywa tekstowa: sprawdź, czy pola są porównywalne i znane. Dominację stwierdź wtedy, gdy jeden profil jest nie gorszy w obu cechach i lepszy w co najmniej jednej. Jeśli to nie zachodzi w żadnym kierunku, sprawdź, czy profile są identyczne czy krzyżują się ich przewagi. Przy braku pola nie rozstrzygaj bez dodatkowej informacji.

![Cztery etapy: dwa pola, dominacja, niezdominowane profile, konwencja wag](9_6_praktyka_granica_niezdominowanych.svg)

[Interaktywna mapa i tekstowo opisane fazy H5P](../h5p/9_6_praktyka_granica_niezdominowanych.h5p). Cztery etapy: odczyt dwóch korzyści; porównanie pól bez sumowania; ujawnienie kilku niezdominowanych profili; zmiana umownych wag. Można wykonać każdy etap korzystając tylko z poniższych tabel i odpowiedzi. Pakiet sprawdzony statycznie, nie na działającym Moodle.

## Rozwiązany przykład

| Oprawa | Kwadraty | Koła |
|---|---:|---:|
| A | 2 | 6 |
| B | 4 | 4 |
| C | 6 | 2 |
| D | 3 | 3 |
| E | 2 | 6 |

Najpierw porównuję B z D. B ma więcej kwadratów i więcej kół, zatem dominuje D. Nie potrzebuję obliczać sumy. A ma mniej kwadratów od B, lecz więcej kół: brak dominacji w obie strony. Podobnie C wobec B. A i E mają identyczne profile, lecz dwa identyfikatory. Żaden nie jest ściśle lepszy od drugiego. A i C nie dominują D, bo każdy traci w jednym polu, mimo że ich sumy są większe.

W całym katalogu warianty A, B, C i E pozostają niezdominowane. Są trzy różne profile: (2,6), (4,4), (6,2). Wybierając równą sumę miejsc, otrzymuję dla każdego z tych profili liczbę osiem. Ten remis nie dowodzi identyczności cech. Jeśli umownie przyznam podwójne znaczenie kwadratom, wyniki A i E to dziesięć, B dwanaście, C czternaście. Odwrócenie znaczenia obu pól daje odwrotną kolejność A i C. Relacje dominacji pozostają niezmienione. 

Mój raport brzmi: w przedstawionym kompletnym katalogu D jest zdominowane przez B; cztery identyfikatory reprezentują trzy niezdominowane profile. Wagi nie są uzgodnioną trzecią cechą, więc nie podaję bezwarunkowego zwycięzcy. Zachowuję wszystkie oryginalne pola i nie wygładzam niezgodności przez dopisywanie dodatkowych kart.

## Stacje praktyczne 🧩

Przygotuj sześć oddzielnych kartek. Na każdej dokumentuj najpierw porównania pól, następnie wniosek i warunek jego ważności. Nie twórz żadnej ankiety dotyczącej ludzi. Wszystkie katalogi są od siebie niezależne, nawet gdy używają takich samych liter. Przy braku informacji zapisuj znak zapytania, a nie zero. W kluczu znajdziesz alternatywne prawidłowe uzasadnienia.

### 1. Katalog z remisem sumy

| Karta | Kwadraty | Koła |
|---|---:|---:|
| F | 7 | 1 |
| G | 4 | 4 |
| H | 1 | 7 |
| I | 4 | 3 |
| J | 3 | 3 |
| K | 4 | 4 |

Narysuj listę porównań I z G, J z I, F z H oraz G z K. Podaj dla każdej pary relację w obu kierunkach lub jej brak. Zapisz osobno zbiór niezdominowanych identyfikatorów i zbiór różnych profili. Wyjaśnij dlaczego K nie można usunąć tylko dlatego, że ma taki sam zapis jak G, jeśli raport dotyczy identyfikatorów.

Następnie wyobraź sobie skrócony plakat zawierający jedynie sumy współrzędnych. Napisz, jakiej informacji potrzebowałby czytelnik, aby odzyskać prawdziwe porównanie F z G. Zaproponuj krótkie zdanie zastępujące błędne hasło: wszystkie oprawy o sumie osiem są jednakowe.

### 2. Zmiana katalogu bez zmiany kart

Pierwsze wydanie zawiera L (2,8), M (5,5) i N (8,2). Drugie wydanie dodaje O (6,6), P (1,9) i Q (6,6), nie zmieniając pozostałych pól. Trzecie wydanie wycofuje obie karty O i Q. Wszystkie pozostałe karty są nadal dostępne w katalogu.

W każdym wydaniu podaj zbiór niezdominowanych identyfikatorów. Udowodnij zmianę statusu M w drugim wydaniu, wskaż co się dzieje po wycofaniu kart i rozróżnij zmianę cechy M od zmiany jej relacji względem otoczenia katalogowego. Zapisz wyjaśnienie dla czytelnika mającego dwa różne wydania. Nie zakładaj, że zmiana statusu wynika z korekty liczb na konkretnej karcie. Czy P dominuje L? Wskaż dokładnie oba pola.

### 3. Jedna liczba i zależność od wag

| Karta | Kwadraty | Koła |
|---|---:|---:|
| R | 8 | 2 |
| S | 5 | 5 |
| T | 2 | 8 |
| U | 4 | 4 |

Wykonaj trzy odrębne podsumowania: przy równych wagach, przy dwóch jednostkach konwencji na kwadrat i jednej na koło, a następnie przy jednej na kwadrat i dwóch na koło. Zapisz wszystkie liczby w tabeli i wskaż najwyższe wyniki każdej konwencji. Następnie odłóż tę tabelę i na podstawie cech pierwotnych ustal zbiór niezdominowanych. Czy zmiana współczynników zmienia relacje dominacji? Czy stosunek wyników ważonych dowodzi, że kwadraty i koła są faktycznie wymienne? Sformułuj krótką notatkę rozróżniającą informację źródłową i umowną regułę.

### 4. Niezdominowana karta nigdy nie wygrywa sumy

Nowy katalog zawiera V (0,10), W (4,4) i X (10,0). Zera są jawnie wpisanymi liczbami, nie brakami. Udowodnij, że W nie jest zdominowana. Następnie sprawdź trzy konwencje z poprzedniej stacji. Czy W osiągnie najwyższą sumę dla jakichkolwiek dwóch ściśle dodatnich wag? Zamiast próbować wszystkich wartości, wykorzystaj większą z dwóch wag: porównaj dziesięciokrotność tej wagi z czterokrotnością sumy obu wag. Wyjaśnij, dlaczego samo przeglądanie wyników ważonych nie wykrywa wszystkich niezdominowanych profili. Nie rysuj ciągłej linii, której punktów nie ma w katalogu.

### 5. Niepełna karta i uczciwy zapis

| Karta | Kwadraty | Koła |
|---|---:|---:|
| Y | 6 | 4 |
| Z | 5 | ? |
| AA | 3 | 8 |
| AB | 5 | 2 |

W katalogu wiadomo jedynie, że pole kół Z jest nieujemną liczbą całkowitą. Rozpatrz osobno trzy papierowe uzupełnienia: 2, 4 i 9. Dla każdego ustal relacje Z wobec Y oraz AA, a także zbiór niezdominowanych. Napisz, której informacji brakuje do jednoznacznego wniosku o Z. Wskaż relację między Y a AB, która nie zależy od brakującego pola. Nie traktuj zakresu rozpatrywanych przykładów jako pełnego zbioru możliwych uzupełnień. Zapisz jeszcze warunek, przy którym Y dominuje Z, bez odgadywania rzeczywistego wpisu.

### 6. Wybór cech i kierunków

Katalog końcowy ma trzy pola: miejsca na kwadraty, miejsca na koła i liczbę umownych kartek potrzebnych do opisania oprawy. W modelu dwie pierwsze cechy traktujemy jako korzyści, trzecia ma kierunek przeciwny: mniej kartek jest korzystniejsze wyłącznie według tej papierowej konwencji.

| Karta | Kwadraty | Koła | Kartki |
|---|---:|---:|---:|
| AC | 6 | 4 | 7 |
| AD | 5 | 4 | 3 |
| AE | 6 | 4 | 3 |
| AF | 4 | 6 | 2 |
| AG | 6 | 4 | 3 |

Zapisz zbiór niezdominowanych w katalogu trzycechowym. Następnie przeanalizuj fragment katalogu AC, AD i AF bez trzeciego pola, a potem z nim. Opisz różnicę między rzeczywistą zmianą zapisu i zmianą dziedziny porównania. Czy z identycznego profilu AE i AG wynika identyczność opraw? Przedstaw raport pięciu zdań: zakres, kierunki, udowodniona dominacja, pozostałe konflikty, ograniczenie. Nie proponuj wag służących faktycznej ocenie człowieka.

## Materiały poszerzające i prawa

Definicje: [ČVUT Praha – wykład o wielu celach i dominacji](https://eoa-course.pages.fel.cvut.cz/eoa-lectures-interactive/lectures/07-moeas/index.html) (angielski, Czechy; zawiera interaktywny przykład). [Stanford – Convex Optimization, dział o pareto optymalności](https://web.stanford.edu/~boyd/cvxbook/bv_cvxslides.pdf#page=145) (angielski, USA; definicja, nie założenia wypukłości w naszym skończonym katalogu). 

* [UPV – Introducción a la optimización multiobjetivo basada en la dominancia de Pareto](https://www.upv.es/visor/media/cb1bd2e0-d042-11ec-bdc9-7574a137d5bb/v), Hiszpania, język hiszpański wg opisu, instytucjonalne wideo 2022 wg metadanych.
* [MIT OpenCourseWare – Lecture 7: Pareto Optimality](https://www.youtube.com/watch?v=EK1pgrHeqpQ), USA, Robert Townsend, angielski, nagranie kursu 2020, publikacja 2022 wg metadanych; kontekst ekonomiczny nie utożsamia efektywności ze sprawiedliwością.
* [NPTEL – Lecture 26: Concept of domination](https://nptel.ac.in/courses/106105173/lesson/32701), Indie, angielskojęzyczny opis, data nagrania niepotwierdzona; instytucjonalne multimedia.

Zweryfikowano publiczne tytuły i opisy, nie pełne odtwarzanie ani prawa do kopiowania poszczególnych nagrań. Oglądanie opcjonalne, pełne rozwiązanie znajduje się w kluczu. Żadnego obrazu lub nagrania z tych źródeł nie umieszczono w pakiecie. Autorska grafika i animacja mają formę papierowych schematów bez dźwięku. Wykłady kontekstowe nie są źródłem żadnych wskazówek klinicznych. 

[Klucz i samoocena](9_6_praktyka_granica_niezdominowanych_klucz.md) • [12 pytań samosprawdzenia bez oceniania](9_6_praktyka_granica_niezdominowanych_samosprawdzenie.gift).

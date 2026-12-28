# 3.5. Stabilność i kontrola motoryczna — odczyt papierowych modeli równowagi

🧭 **Moduł 3. Biomechanika i kinezjologia | bezpieczna pracownia pojęć**

Ten rozdział rozwija podstawową znajomość języka fizyki: punkt równowagi, lokalne minimum i lokalne maksimum energii potencjalnej oraz przypadek obojętny. Uczy czytania rysunku i porównywania zapisanych założeń, nie oceny stabilności organizmu człowieka. Kontrola motoryczna jest złożonym zagadnieniem biologicznym; przedstawiony model nie odtwarza układu nerwowego, mięśni, stawów ani ich współdziałania. Nie służy do projektowania mechanizmu, urządzenia, programu sterowania czy planu ćwiczeń. Nie zawiera danych pacjentów, instrukcji badania, terapii ani zaleceń klinicznych. Przed zastosowaniem w rzeczywistym nauczaniu wymagana jest recenzja specjalisty.

## 3.5.1. Teoria w czterech polach

Pojęcie równowagi ma w mechanice określony sens. W idealnym modelu jednowymiarowym w polu zachowawczym siła jest przeciwna do nachylenia wykresu energii potencjalnej: F = −dU/dx. Wykres opisuje energię U w zależności od współrzędnej x, a nie wysokość przedmiotu w przestrzeni. Dla gładkiej funkcji punkt stacjonarny ma pochodną równą zero. Oznacza to równowagę dla obiektu pozostającego w tym miejscu w spoczynku, przy jawnych założeniach modelu. Nie mówi jednak, jak wygląda otoczenie punktu.

Związek między kształtem wykresu i typem równowagi opisuje [OpenStax, rozdział 8.4](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-1/pages/8-4-wykresy-energii-potencjalnej). Dla przykładowego jednowymiarowego profilu z wyraźnym lokalnym minimum niewielkie przemieszczenie od minimum wiąże się z kierunkiem siły ku niemu. Lokalny wierzchołek zwykłej górki przedstawia przeciwny przypadek. Gdy U jest stała w całym otoczeniu, model nie wyróżnia żadnego położenia pod względem energii potencjalnej. To równowaga obojętna dla położeń spoczynkowych w tym obszarze. Nie należy jednak obiecywać powrotu do poprzedniego położenia, zwłaszcza gdy nie opisano prędkości początkowej ani rozpraszania energii.

Na potrzeby ćwiczenia przyjmujemy cztery pytania:

- **P (punkt):** czy w rozpatrywanym środku schematu nachylenie wynosi zero?
- **O (otoczenie):** czy po obu stronach wartości są lokalnie wyższe, niższe, identyczne, czy różne?
- **T (typ):** jak klasyfikujemy idealny punkt na podstawie całej zapisanej informacji?
- **G (granica):** czego model nie ustala?

Nie są to kategorie diagnostyczne. Nie można stosować tych liter do opisu stanu konkretnej osoby. Celem jest odtworzenie warunków rozumowania, gdy na kartach widzimy wykresy opisujące różne relacje.

| Profil w sąsiedztwie x = 0 | Wartość w środku | Wartości tuż obok | Interpretacja w idealnym modelu |
|---|---:|---|---|
| U = x² | 0 | większe od 0 | lokalne minimum; równowaga stabilna |
| U = −x² | 0 | mniejsze od 0 | lokalne maksimum; równowaga niestabilna |
| U = 0 | 0 | identyczne | obojętność położenia w płaskim obszarze |
| U = x³ | 0 | z jednej strony niższe, z drugiej wyższe | punkt stacjonarny bez lokalnego minimum czy maksimum |

Ostatni wiersz pokazuje, że nie wolno automatycznie zaklasyfikować każdego poziomego styku jako stabilnego lub obojętnego. W punkcie 0 funkcja sześcienna ma pochodną równą zero, ale nie jest stała w żadnym otwartym otoczeniu tego punktu. Jej profil jest asymetryczny. W klasycznym zachowawczym modelu z tego punktu istnieje kierunek spadku potencjału. Punkt nie ma własności ścisłego minimum. W ćwiczeniach wystarczy uzasadnić brak minimum oraz brak podstaw do nazywania go obojętnym; nie modelujemy dynamiki.

W wielu podręcznikach do klasyfikacji ekstremum używa się drugiej pochodnej. Gdy pierwsza pochodna w punkcie znika, dodatnia druga pochodna w zwykłym przypadku oznacza minimum lokalne, ujemna maksimum. Gdy druga pochodna jest zerowa, test ten sam w sobie nie rozstrzyga. Funkcje x⁴ i −x⁴ mają w x = 0 taką samą zerową drugą pochodną, ale różnią się znakiem i rodzajem ekstremum. Funkcja stała również ma zerową drugą pochodną, lecz inną relację sąsiedztwa. Nie wystarczy zatem patrzeć na pojedynczą wartość krzywizny. Należy zachować jawne założenie o otoczeniu.

![Autorska mapa: minimum, maksimum, obszar płaski i asymetryczny styk](media/03_05_mapa_rownowagi.svg)

**Rysunek 1.** Cztery fikcyjne profile U względem x. Minimum: obie strony punktu 0 są wyższe. Maksimum: obie niższe. Stała funkcja: obie równe. Funkcja sześcienna: lewa niższa, prawa wyższa. Każdy punkt środkowy ma nachylenie równe zero. Tekst i pozycja rozpoznawalnych krzywych zastępują konieczność rozpoznawania kolorów.

```mermaid
flowchart TD
 P["📍 P: nachylenie w punkcie"] --> O["🔍 O: otoczenie po obu stronach"]
 O --> T["🗂️ T: typ profilu"]
 T --> G["🛑 G: czego model nie rozstrzyga"]
```

Alternatywa: najpierw sprawdź informację w punkcie. Następnie przeczytaj relacje w jego otoczeniu, sklasyfikuj profil na podstawie danych i zachowaj granicę wniosku. Nie stosuj tych kroków do badania ruchu osoby.

### 3.5.2. Praktyka — przykład rozwiązany

W fikcyjnym katalogu są cztery karty. Nie mają jednostek fizycznych, ponieważ liczby są tu jedynie umownymi wartościami wykresu. Wszystkie opisują podane gładkie funkcje, nie rzeczywiste wykresy.

| Karta | U(x) | U(−1) | U(0) | U(1) | U(−0,5) | U(0,5) |
|---|---|---:|---:|---:|---:|---:|
| A | x² | 1 | 0 | 1 | 0,25 | 0,25 |
| B | −x² | −1 | 0 | −1 | −0,25 | −0,25 |
| C | 0 | 0 | 0 | 0 | 0 | 0 |
| D | x³ | −1 | 0 | 1 | −0,125 | 0,125 |

Wszystkie mają U(0) = 0 i nachylenie w środku równe zero. Powód jest inny niż samo U(0): wartość funkcji nie jest jej nachyleniem. Dla A i B zależność kwadratowa wskazuje poziomy styk w środku; dla D wynika to z postaci funkcji sześciennej, a dla C cała funkcja jest stała. Jeżeli podano tylko pięć punktów, bez funkcji lub pełnego wykresu, wnioski o dowolnie bliskich punktach wymagałyby dodatkowych informacji. Tutaj funkcje są jawne, a tabelę traktujemy jako ilustrację.

A ma ścisłe minimum w 0: dla dowolnego niezerowego x wartość kwadratu jest dodatnia. B ma ścisłe maksimum: po obu stronach minus kwadrat oznacza wartość ujemną. C pozostaje stała. D ma ujemne wartości po lewej i dodatnie po prawej. Wszystkie cztery karty mają więc ten sam zapis P, ale nie ten sam typ T. Punkt stacjonarny nie wystarcza do pełnej klasyfikacji.

Rozwiązany zapis: „W karcie A punkt 0 jest stacjonarny i ma ścisłe lokalne minimum. W karcie B jest stacjonarny, ale ma ścisłe lokalne maksimum. Karta C opisuje płaski obszar, zaś D nie ma w 0 ekstremum. Nie ustalono czasu ani sposobu ruchu. Wartości nie opisują ludzkiego ciała ani rzeczywistych obiektów”.

Jeśli do każdego miejsca w A dodamy tę samą stałą, na przykład 7, otrzymujemy nową funkcję x² + 7. Środek będzie miał wartość 7, ale nadal to samo nachylenie i tę samą relację lokalnego minimum. Zatem położenie zera skali U nie ustala rodzaju równowagi. Wysokość wykresu zależy również od przyjętego poziomu odniesienia; interesuje nas kształt i względne położenie wartości.

## 3.5.3. Pracownia papierowa — sześć stacji

Podczas zajęć używaj tylko wydrukowanych kart. Nie wykonuj rzeczywistych ruchów ani prób na przedmiotach. Nie trzeba liczyć czasu, sił ani prędkości. Możesz odpowiedzieć pisemnie, ustnie lub tabelą. Nie oceniamy szybkości ani sprawności manualnej. Po ukończeniu samodzielnych zadań porównaj swoje odpowiedzi z kluczem.

### Stacja A. Ta sama wartość w środku

Układ P ma U(x)=x²+4, Q ma U(x)=4−x², R ma U(x)=4, S ma U(x)=4+x³. Oblicz wartości w punktach −1, 0, 1, używając tylko prostych działań. Wszystkie mają w środku tę samą wartość. Narysuj cztery uproszczone profile na osobnych kartkach i zaznacz punkt środkowy. Odpowiedz, które mają minimum, które maksimum, które stały obszar, a które nie mają ekstremum. Wyjaśnij, dlaczego samo porównanie czterech liczb U(0) nie pozwala wybrać typu równowagi.

Zamień w swoich obliczeniach stałą 4 na −2. Wystarczy zapisać nowe wartości środkowe i sprawdzić, czy zmieniła się relacja między środkiem a bokami. Zapisz w jednym zdaniu, co zmiana wspólnego poziomu odniesienia zmienia, a co pozostawia bez zmian.

### Stacja B. Płasko w jednym miejscu czy w otoczeniu?

Rozważ karty K1: U=x⁴, K2: U=−x⁴, K3: U=0. Na wszystkich kartach wpisano „pierwsza i druga pochodna w 0: zero”. Uczestnik katalogowania stwierdził: „wszystkie trzy są obojętne”. Sprawdź wartości U przy ±1 oraz ±0,5 i popraw ten zapis. Nie używaj przybliżonych pomiarów, ponieważ funkcje są dokładnie zadane.

Po poprawieniu zapisu dodaj czwartą kartę K4: U=x⁵. Wskaż podobieństwo wszystkich czterech w punkcie 0 i zasadniczą różnicę w otoczeniu. Który ze znaków lokalnych jest rozstrzygający dla minimum? Podaj kontrprzykład do zdania „zerowa druga pochodna oznacza równowagę obojętną”.

### Stacja C. Granica lokalnego opisu

W karcie A wartość funkcji U(x) wynosi x² dla wszystkich x. W karcie B podano wyłącznie warunek „dla −1 < x < 1 wykres jest identyczny z kartą A”; fragmenty poza tym obszarem pozostawiono nieopisane. Obie karty pozwalają odczytać lokalne zachowanie w środku. Wypisz dokładnie, które zdania można uzasadnić dla obu kart oraz które wyłącznie dla A.

Czy na B można dopisać brak innych ekstremów poza oznaczonym obszarem? Czy można z lokalnego minimum odczytać globalną własność całego wykresu? Spróbuj podać dwa możliwe uzupełnienia B, różniące się zachowaniem poza zaznaczonym obszarem, bez zmieniania opisanego wnętrza. Nie trzeba rysować funkcji dokładnie, wystarczy opisać możliwość. To ćwiczenie o niepełnej informacji, nie projektowanie mechanizmu.

### Stacja D. Tabela to nie cały wykres

Dwie karty mają identyczny wydruk: U(−1)=1, U(0)=0, U(1)=1. Karta A określa funkcję U=x², karta B określa U=2x⁴−x². Wyznacz U w punktach ±0,5. Wyjaśnij, jak oba profile mogą różnić się przy identycznych trzech punktach. W szczególności sprawdź, czy blisko 0 karta B ma wartości mniejsze czy większe niż 0.

Narysuj jedynie opisane punkty, nie próbuj odtwarzać rzeczywistego toru. Następnie wyjaśnij, dlaczego przy trzech punktach bez podanej funkcji nie można potwierdzić typu ekstremum. Dopisz zastrzeżenie do raportu, który mylnie klasyfikował B na podstawie identyczności krańców tabeli.

### Stacja E. Punkt stacjonarny a globalny wybór

Na kolejnej karcie zapisano U=(x²−1)². Wartości dla x=−1 i x=1 wynoszą 0, a w x=0 wartość wynosi 1. Dla ±0,5 jest to 0,5625. W tej funkcji mamy dwa minima oraz środkowe lokalne maksimum. Wskaż, na których punktach zachodzi każdy typ relacji; możesz skorzystać z rozpisanej formuły. Nie opisuj rzeczywistych trajektorii i nie przewiduj, gdzie znajdzie się jakikolwiek przedmiot.

Wyobraź sobie błędny opis „cała karta jest stabilna” oraz drugi „cała karta jest niestabilna”. Wyjaśnij, dlaczego oba są zbyt ogólne. Zaproponuj właściwe zdanie określające typ dla każdego punktu. Porównaj je z kartą C ze stacji A, gdzie istnieje cały obszar stałej wartości, a nie tylko dwa odrębne minima.

### Stacja F. Zapis jawnej niewiadomej

W ostatniej teczce są cztery odczyty:

| Karta | Informacja w środku | Informacja o otoczeniu |
|---|---|---|
| M1 | nachylenie 0 | wartości po obu stronach lokalnie większe |
| M2 | nachylenie 0 | obie lokalnie mniejsze |
| M3 | nachylenie 0 | brak informacji o sąsiedztwie |
| M4 | nachylenie 0 | identyczne w całym opisanym otoczeniu |

Napisz cztery zdania P/O/T/G. Ostatnie pole ma mówić o ograniczeniu, np. braku informacji o dynamice, większym otoczeniu lub całym wykresie. W M3 nie wstawiaj wyniku na podstawie sąsiadujących kart. W raporcie wyjaśnij, która karta w ogóle nie umożliwia rozstrzygnięcia typu.

Wymyśl dwie funkcje pasujące do M3, ale mające różne typy lokalnej równowagi. Pomocą mogą być funkcje z wcześniejszych ćwiczeń, lecz wybór uzasadnij własnymi słowami. Zakończ raport stwierdzeniem, które zabrania przenoszenia papierowych wyników na jakiekolwiek cechy organizmu człowieka.

## 4. Klucz i informacja zwrotna

### A

Dla P wartości wynoszą 5,4,5; Q 3,4,3; R 4,4,4; S 3,4,5. Klasyfikacja P minimum, Q maksimum, R stały profil, S nie ma ekstremum w środku. Zmiana stałej na −2 daje w środku −2, a wszystkie wartości przesuwają się o −6. Relacje względem środka nie zmieniają się. Nie odczytujemy nachylenia z wysokości punktu.

### B

K1 ma dla ±1 wartość 1, a dla ±0,5 wartość 0,0625. K2 odpowiednio −1 i −0,0625; K3 wszędzie zero. K4 po lewej ma wartości ujemne, po prawej dodatnie. K1 ma ścisłe minimum mimo zerowej drugiej pochodnej; K2 ścisłe maksimum; K3 stały profil, K4 brak ekstremum. Sam wynik testu drugiej pochodnej nie klasyfikuje punktu. Zapis obojętności wymaga informacji o całym lokalnym plateau, nie jedynie o styku.

### C

Obie karty mają lokalne minimum w 0 na podstawie opisanego otoczenia. A ma globalne ścisłe minimum w 0 i nie ma innych punktów o takiej samej wartości. Na B nie wiadomo, co zachodzi poza opisanym przedziałem. Uzupełnienie może zachowywać wszystkie dalsze wartości większe od zera albo mieć poza opisem jeszcze niższą wartość. Nie wymagamy od ucznia określenia szczegółowej postaci funkcji poza znanym zakresem. Kluczowe jest odróżnienie lokalnego warunku od twierdzenia o całości.

### D

A przy ±0,5 daje 0,25. B daje 2×0,0625−0,25=−0,125. W pobliżu 0, dla 0<|x|<1/√2, B ma ujemne wartości, a w 0 zero: środek jest lokalnym maksimum. Nie jest ono globalnym maksimum. Trzy identyczne punkty nie wyznaczają typu. Zapis powinien zachować informację o identycznych odczytach i różnicy funkcji; przy nieznanej funkcji wynik lokalny pozostaje nierozstrzygnięty.

### E

Dwa globalne minima w −1 i 1 są ścisłe lokalnie. W 0 funkcja ma lokalne maksimum, co wynika z niższych wartości przy drobnych niezerowych x: dla niewielkiego x kwadrat (x²−1)² jest mniejszy od 1. Nie nazywamy całego wykresu stabilnym lub niestabilnym. W karcie stałej nie zachodzi odrębność dwóch lokalnych minimów, lecz cały obszar ma tę samą wartość.

### F

M1 ma lokalne minimum, M2 maksimum, M3 nierozstrzygnięty typ, M4 obojętny profil położeń w opisanym otoczeniu. Przykładowe funkcje M3 to x² i −x². Obie mają w środku to samo zerowe nachylenie i przeciwne typy. Sam zapis U nie podaje pełnych warunków ruchu ani zachowania obiektów poza opisem. Model nie odnosi się do żadnych cech klinicznych.

### Rubryka samooceny

| Stacja | 2 pkt | 1 pkt | 0 pkt |
|---|---|---|---|
| A | cztery profile, wpływ stałej | częściowe | wniosek tylko z U(0) |
| B | rozróżniono wszystkie funkcje | niepełne | zero krzywizny uznano za plateau |
| C | lokalne vs globalne i niewiadoma | częściowe | dopisano nieznaną własność |
| D | poprawne liczby i kontrprzykład | liczby lub uzasadnienie | utożsamiono profile |
| E | trzy punkty i typy | częściowe | typ przypisany całej karcie |
| F | cztery zdania, M3 zostaje nierozstrzygnięta | niepełne | brak uznano za określony typ |

Maksymalnie 12 pkt. Wynik służy wyłącznie informacji zwrotnej w pracowni. Nie stanowi potwierdzenia kompetencji do badania, oceny lub leczenia ludzi.

## 5. Materiał interaktywny

[Mapa H5P](h5p/03_05_mapa_rownowagi.h5p) zawiera cztery punkty do odkrywania, cztery slajdy, jednorazową animację i trzy pytania z feedbackiem. Pełna alternatywa tekstowa jest w tabeli z sekcji 3.5.1. Oryginalna grafika i animacja bez dźwięku; nie wykorzystują cudzych ilustracji. Pakiet sprawdzony statycznie, bez importu i testu renderowania Moodle.

## 6. Słownik

**Punkt stacjonarny** — miejsce zerowej pochodnej gładkiej funkcji. **Minimum lokalne** — wartość nie większa od wartości w pewnym otoczeniu. Minimum ścisłe jest mniejsze od wszystkich pozostałych wartości w tym otoczeniu. **Maksimum lokalne** — własność odwrotna. **Plateau** — obszar stałych wartości, nie sam punkt o zerowym nachyleniu. **Globalne ekstremum** — porównanie z całą dziedziną. **Ograniczenie modelu** — informacja o tym, czego nie ustalono. W tym rozdziale stabilność odnosi się wyłącznie do jawnego modelu zachowawczego w jednym wymiarze, a nie do kontroli motorycznej człowieka.

## 7. Źródła i materiały uzupełniające

- [OpenStax, Fizyka dla szkół wyższych. Tom 1, 8.4 Wykresy energii potencjalnej](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-1/pages/8-4-wykresy-energii-potencjalnej), PL, otwarty podręcznik; związek kształtu z typem równowagi; sprawdzono 28.12.2026.
- [OpenStax, University Physics Vol. 1, 8.4](https://openstax.org/books/university-physics-volume-1/pages/8-4-potential-energy-diagrams-and-stability), EN, 2016, odpowiednik angielski, link bez kopiowania grafik.
- [MIT OpenCourseWare, Classical Mechanics 8.01SC, 25.2 Stable and Unstable Equilibrium Points](https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-8-potential-energy-and-energy-conservation/25-2-stable-and-unstable-equilibrium-points/), EN, jesień 2016, wykład, publiczny link do materiału edukacyjnego; nie powielamy wideo.
- [Khan Academy, Potential energy and conservative forces (part 5)](https://www.youtube.com/watch?v=gY8sqnmju-0), EN, 2026 według metadanych, wyjaśnienie profili; odtwarzanie i licencja powielania niepotwierdzone.
- [Flipping Physics, Stable, Unstable, and Neutral Equilibrium](https://www.flippingphysics.com/stable-unstable-neutral-equilibrium.html), EN, ~2020, krótki film ilustrujący trzy typy; w naszej pracowni oglądamy wyłącznie pojęcie, nie odtwarzamy doświadczeń, licencja powielania niepotwierdzona.

Wnioski dotyczą wyłącznie idealnych modeli papierowych; nie są podstawą żadnego postępowania medycznego.

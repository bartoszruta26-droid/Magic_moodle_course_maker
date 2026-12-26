# 5.4 | 🎨 Dwie palety, jedna mozaika: papierowy warsztat wartości, znaku i utraty informacji

Ćwiczenie formujące, bez oceniania. Powiązane z tematem [5.4](../5_4_diagnostyka_obrazowa_rtg_klatki_piersiowej.md). Przedmiotem pracy są wyłącznie fikcyjne, geometryczne kartoniki. Nie są to obrazy narządów, dane pacjentów, parametry akwizycji ani wskazówki do interpretacji jakiegokolwiek obrazu klinicznego. Ćwiczenie nie wymaga dostępu do aparatu, programu ani nagrania: ma nauczyć oddzielania zawartości danych od ich przedstawienia.

## Cel i sposób pracy

Po wykonaniu czterech stacji potrafisz opisać trzy warstwy informacji: wartość pierwotnego pola, regułę przyporządkowania wartości do palety oraz wynikowy wygląd. Potrafisz odwrócić prostą jednoznaczną zamianę symboli, rozpoznać nieodwracalną redukcję kategorii i zbudować kontrprzykład, w którym identyczne przedstawienia ukrywają różne dane. Potrafisz także wyjaśnić, dlaczego histogram liczy pola, lecz nie zachowuje ich sąsiedztwa. 

Przygotuj papier w kratkę, ołówek i gumkę. Jeśli masz kolorowe kredki, możesz używać kolorów, ale wszystkie oznaczenia zapisuj dodatkowo cyfrą lub literą, by zadanie dało się wykonać bez rozpoznawania barw. Każda kratka ma swój identyfikator, np. A1, A2. Nie przestawiaj jej położenia dla ułatwienia rachunku. Na oddzielnej kartce zachowaj oryginalną tabelę, a na drugiej zapisuj tylko wynik przekształcenia. [Klucz](5_4_praktyka_paleta_i_informacja_klucz.md) otwórz po rozwiązaniu. [Zestaw samosprawdzenia](5_4_praktyka_paleta_i_informacja_samosprawdzenie.gift) stanowi odrębne nieoceniane pytania.

## Dlaczego wygląd nie jest tym samym co zapis?

W matematycznym modelu obrazu pole jest parą: współrzędne i wartość. Można je zapisać jako tablicę. Przedstawienie tej tablicy jest kolejnym obiektem, powstającym na podstawie reguły przyporządkowania. Na przykład wartości od 0 do 3 mogą odpowiadać czterem odcieniom szarości. Nie ma obowiązku, by umowna wartość 0 oznaczała ciemny kolor, a 3 jasny. Możemy równie dobrze odwrócić ich kolejność, nie zmieniając samej tabeli. Dlatego jasność w abstrakcyjnym rysunku jest właściwością razem zastosowanej palety i danej wartości. 

W pojęciach technicznych standard DICOM rozróżnia zapis pikseli i sekwencje przekształceń prezentacji. Dokumentacja wskazuje, że jeden zapis może otrzymać różne reprezentacje. Nasze kartoniki nie odwzorowują dokładnego formatu DICOM; stanowią bezpieczny model informacji, bez jednostek fizycznych i bez zaleceń konfiguracji urządzeń. Posługujemy się symbolem P jako jedną fikcyjną paletą, Q jako inną. Nie próbujemy wyciągać z nich wniosków o cechach badania lub stanie człowieka.

Wskażmy ważne rozróżnienie: przekształcenie może zachowywać wszystkie rozróżnienia między wartościami mimo zmiany ich etykiet. Wtedy, jeżeli znamy legendę, odzyskamy pierwotne wartości. Na przykład 0 → D, 1 → C, 2 → B, 3 → A jest odwracalne na tym konkretnym zbiorze. Brak legendy oznacza problem informacyjny, ale nie dowód, że zamiana matematycznie utraciła rozróżnienia. 

Może być jednak inaczej. Jeżeli 0 i 1 oznaczymy tym samym symbolem X, a 2 i 3 symbolem Y, przekształcenie jest wieloznaczne w kierunku odwrotnym. Z symbolu X nie możemy odzyskać, czy wartość była 0, czy 1. Znana legenda umożliwia wtedy ustalenie zbioru możliwości, nie pojedynczej wartości. To model kwantyzacji lub grupowania. W zadaniach nie rozważamy sposobu ustawiania parametrów; wszystkie tabele przyporządkowania są jawne i sztuczne.

Jeszcze inny typ pytania dotyczy porządku oraz różnic liczbowych. Odwrócenie czterostopniowej palety zmienia kierunek porządku na osi jasności, natomiast geometria pól pozostaje niezmieniona. Dwie wartości, które były różne, nadal mogą być różne. Po grupowaniu ich odmienność może zniknąć w przedstawieniu. Gdy ponownie widzimy różne odcienie, nie znamy wielkości różnicy źródłowej bez reguły mapowania. Nawet przy znajomości wszystkich wartości liczbowych nie należy przypisywać im innych jednostek niż zdefiniowane w modelu.

Histogram to tabela liczebności wartości lub kategorii. Dwa kartoniki mogą mieć po tyle samo zer, jedynek, dwójek i trójek, choć w jednym pola tworzą pasy, a w drugim kratkę. Histogram nie przechowuje ich współrzędnych. Ale liczy, ile pól należy do danej wartości. Jest więc użyteczny dla pytania o rozkład, nie dla każdej informacji o układzie.

| Warstwa | Przykładowe pytanie | Co pozostaje nieznane |
|---|---|---|
| Dane | Czy A1 ma wartość 2? | Bez tabeli pierwotnej nie musi być wiadomo |
| Legenda | Czy symbol C odpowiada 1 czy 2? | Bez nazwy reguły nie da się ustalić przyporządkowania |
| Wygląd | Czy A1 i A2 wyglądają jednakowo? | Równość wyglądu może ukrywać różnicę danych |
| Histogram | Ile jest pól z wartością 1? | Nie mówi, w których wierszach leżą |
| Geometria | Czy dwa pola sąsiadują bokiem? | Sama liczebność nie rozstrzyga |

![Mozaika o czterech wartościach przedstawiana dwoma odwróconymi paletami oraz paletą redukującą cztery wartości do dwóch symboli](5_4_praktyka_paleta_i_informacja.svg)

```mermaid
flowchart LR
 A["Ta sama tablica"] --> B["Legenda P: zamiana odwracalna"]
 A --> C["Legenda Q: połączenie kategorii"]
 B --> D["Odzyskanie po znanej legendzie"]
 C --> E["Zbiór możliwości zamiast jednej wartości"]
```

Alternatywa tekstowa: odwracalna zamiana zachowuje różnice danych i wymaga znanej legendy do odzyskania wartości. Połączenie kategorii może zamienić różne wartości w jeden symbol. Wtedy znana legenda daje kilka możliwych oryginałów.

## ✅ Rozwiązany przykład

Tablica U ma dwa wiersze:

| | 1 | 2 | 3 |
|---|---:|---:|---:|
| A | 0 | 1 | 2 |
| B | 3 | 2 | 1 |

Przy palecie P: 0→A, 1→B, 2→C, 3→D, wynik to A B C / D C B. Przy odwróconej palecie R: 0→D, 1→C, 2→B, 3→A, wynik to D C B / A B C. Oba przedstawienia pochodzą z identycznego źródła, ale używają innych etykiet. Współrzędne A1 i B1 pozostają tam, gdzie były. Z P lub R odzyskamy tabelę, pod warunkiem że nazwę reguły znamy.

Przy redukcji Q: 0,1→X oraz 2,3→Y, wynik to X X Y / Y Y X. Dwa pierwsze pola w wierszu A wyglądały odmiennie w P, a w Q są jednakowe. Nie oznacza to, że 0 zmieniło się w 1 lub że pierwotne pola przestały istnieć. Oznacza tylko, że Q nie przedstawia ich różnicy. Jeżeli nie zachowano oryginału, Q dopuszcza dwa możliwe źródłowe poziomy w każdej z sześciu kratek. Niezależnie wybierając wartość z odpowiedniej pary, otrzymujemy 2⁶ możliwych tabel, czyli 64, bez dodatkowych ograniczeń. Jednocześnie histogram Q to trzy X i trzy Y; liczebności 0,1,2,3 nie są już wyznaczone przez ten histogram.

## Stacja A — odwrócenie legendy

Na kartce M znajdują się dwa rzędy po cztery pola.

| | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| A | 0 | 2 | 1 | 3 |
| B | 1 | 3 | 0 | 2 |

1. Narysuj M oraz dwa obok siebie położone przedstawienia. Stosuj P: 0→A, 1→B, 2→C, 3→D oraz R: 0→D, 1→C, 2→B, 3→A. Każdą kratkę oznacz jej współrzędną na marginesie. Nie przesuwaj wartości.
2. Przyjmij, że A jest symbolem najciemniejszym, D najjaśniejszym. Wypisz w P najjaśniejsze współrzędne, następnie w R. Jak zmienia się symbol pola A1? Czy zmieniła się jego wartość w M?
3. Otrzymujesz sam wynik R z podpisem „P”. Odtwórz tablicę według tej błędnej legendy. Porównaj ją z M, zaznacz wszystkie rozbieżności. Podaj opis tego błędu bez domysłów o zamiarze osoby, która podpisała tabelę.
4. Oblicz liczbę par sąsiednich pól o identycznej wartości, dla sąsiedztwa wspólnym bokiem. Powtórz dla przedstawień P i R. Wyjaśnij dlaczego sama odwracalna zamiana symboli zachowuje równości, choć zmienia porządek wyglądu.
5. Opracuj kontrprzykład dla zdania „gdy kratka staje się jaśniejsza, jej źródłowa wartość musiała wzrosnąć”. Użyj jednego pola M i obu palet. Zapisz oddzielnie obserwację i wyjaśnienie.
6. Przygotuj etykietę archiwalną dla dwóch przedstawień: wspólny identyfikator M, osobne nazwy P i R, współrzędne bez zmian. Wskaż, o jaką informację poprosisz, jeśli brakuje legendy.

## Stacja B — kiedy nie istnieje jednoznaczne odwrócenie

Nowa tablica N zawiera dwanaście pól:

| | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| A | 0 | 1 | 3 | 2 |
| B | 1 | 0 | 2 | 3 |
| C | 3 | 2 | 0 | 1 |

1. Stwórz przedstawienie Q, w którym 0 i 1 przechodzą w X, a 2 i 3 przechodzą w Y. Podaj osobno liczebności X i Y. Ile różnych wartości źródłowych rzeczywiście występuje w N?
2. Utwórz inną tabelę N2 o tych samych współrzędnych, zaczynając od zamiany wszystkich 0↔1 i 2↔3. Zastosuj Q. Zweryfikuj zgodność wszystkich dwunastu symboli. Rozróżnij równość przedstawień od równości wartości.
3. Dla A1 podaj możliwe wartości zgodne z Q. Oblicz liczbę zgodnych tabel, jeśli nie ma żadnych dodatkowych warunków. Nie ograniczaj się do N i N2: na każdym polu rozważ możliwości niezależnie.
4. Autor dołącza informację, że trzy pola oznaczone X mają wartość 0, a pozostałe X mają wartość 1. Ile możliwych obsadzeń pól X teraz istnieje? Wybierz trzy z sześciu współrzędnych. Czy ta dodatkowa informacja pozwala odzyskać konkretną mapę położeń?
5. Zaproponuj trzecią paletę T: 0→L, 1→M, 2→M, 3→H. Porównaj Q i T dla tabeli N. Które różnice zachowuje jedna, a traci druga? Pokaż konkretną parę dla każdego kierunku.
6. Zapisz komunikat dla czytelnika, który widzi wyłącznie Q. Podaj zakres informacji, której brakuje, i źródłową tabelę jako element pożądanej dokumentacji; nie proponuj odzyskiwania brakujących wartości przez zgadywanie.

## Stacja C — rozkład nie jest mapą

Dwie tablice mają wspólny histogram:

| Wiersz | W | Z |
|---|---|---|
| A | 0 0 1 1 | 0 1 0 1 |
| B | 0 0 1 1 | 1 0 1 0 |
| C | 2 2 3 3 | 2 3 2 3 |
| D | 2 2 3 3 | 3 2 3 2 |

1. Policz dla obu tablic liczebności 0,1,2,3 oraz średnią wszystkich 16 pól. Narysuj histogram z czterech słupków, podpisując ich liczebności, nie współrzędne.
2. Policz pary jednakowych sąsiadów połączonych wspólnym bokiem. Osobno rozpisz pary poziome i pionowe, każdą dokładnie raz. Nie licz sąsiedztwa po przekątnej ani zawijania krawędzi.
3. Zastosuj Q z poprzedniej stacji w obu tablicach. Porównaj całe przedstawienia pole po polu, a nie tylko histogramy. Co stało się z różnicą między oryginałami?
4. Policz liczbę jednakowych sąsiadów dla Q w obu przypadkach. Wyjaśnij, czemu wzrost liczby jednakowych par nie jest zmianą zapisanych wartości źródłowych.
5. Utwórz trzecią tablicę J, zachowując po cztery pola każdego poziomu, ale rozmieszczając wartości w inny sposób. Podaj parę współrzędnych odmienną niż w W. Zaznacz, że powodzenie wymaga zgodności histogramu, nie konkretnego wzoru.
6. Zredaguj odpowiedź na stwierdzenie „te dwa obrazy są takie same, ponieważ mają ten sam histogram”. Wymień dodatkowy rodzaj danych, który pozwala porównać rozmieszczenie.

## Stacja D — dwie palety nie zawsze składają się w jednoznaczną rekonstrukcję

W archiwum papierowym jeden zalaminowany arkusz K ma cztery pola: (A1,A2,B1,B2). Zachowano dwie pochodne, Q i T. Q: 0,1→X; 2,3→Y. T: 0→L, 1,2→M, 3→H.

| Pole | Q | T |
|---|---|---|
| A1 | X | M |
| A2 | Y | M |
| B1 | Y | H |
| B2 | X | L |

1. Dla każdego pola zapisz zbiór wartości dopuszczanych przez Q i T oddzielnie. Wyznacz część wspólną.
2. Odtwórz K w zakresie, który wynika z jawnych reguł. Sprawdź obie pochodne przez ponowne przyporządkowanie. To rekonstrukcja wyłącznie pod warunkiem poprawnej tożsamości pól i reguł.
3. Druga karta T' jest taka sama jak T, lecz A1 ma H. Czy nadal istnieje wartość zgodna dla A1 z obiema regułami? Co oznacza pusty zbiór części wspólnej?
4. Wyobraź sobie, że brakuje w ogóle pola A2 w karcie T. Jak zmienia się zbiór możliwości A2? Odróżnij brak informacji od istniejącej, ale sprzecznej informacji.
5. Dla dwóch kart istnieje ten sam identyfikator źródłowy, lecz na drugiej nie zachowano współrzędnych. Czy nadal możesz przeprowadzić przecięcie dla A1? Jakiego rodzaju metadanych potrzebujesz? Nie zakładaj automatycznej zgodności położenia.
6. Przygotuj czterozdaniową adnotację dostępną bez grafiki: opisz dwie reguły, warunki wspólnego odczytu, wynik dla A1 i odmienny status braku lub sprzeczności. Nie opisuj rzeczywistych badań.

## 🎬 Materiały i interaktywna infografika

[H5P: cztery etapy przedstawienia](../h5p/5_4_praktyka_paleta_i_informacja.h5p) — cztery hotspoty, cztery plansze, oryginalna czteroklatkowa animacja, trzy pytania i alternatywa tekstowa. To pakiet treści w repozytorium, walidacja statyczna nie oznacza potwierdzonego renderu w Moodle. 

* DICOM, [Grayscale Softcopy Presentation State](https://dicom.nema.org/medical/dicom/2023d/output/chtml/part03/sect_A.33.html), 2023d, angielski: źródło pierwotne rozróżnienia zapisu i prezentacji.
* DICOM, [Pixel Transformation Sequence](https://dicom.nema.org/medical/Dicom/2024d/output/chtml/part04/sect_N.2.html), 2024d, angielski. Standard techniczny, nie poradnik kliniczny.
* MIT OpenCourseWare, [Lecture 22: Sampling and Quantization](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/lecture-22-sampling-and-quantization/), 2011, USA, angielski. Wprowadzenie akademickie.
* NPTEL, [Digital Image Processing](https://www.nptel.ac.in/courses/117105079), Indie, angielski, data niepotwierdzona; wykłady o reprezentacji obrazu.
* UPV, [Histogramas](https://www.youtube.com/watch?v=FxzSmyN7_jg), Hiszpania, 2019, hiszpański; wprowadzenie do odczytu rozkładu.

Zweryfikowano publiczne opisy i metadane, nie odtwarzano materiałów. Linki nie są zgodą na kopiowanie; licencję materiału należy sprawdzić u wydawcy przed ponownym użyciem. Ilustracja i animacja w pakiecie są własne, bez chronionych nagrań lub obrazów.

Po rozwiązaniu napisz samodzielnie jedno zdanie, które zachowuje różnicę między wartością, wyglądem i legendą. 

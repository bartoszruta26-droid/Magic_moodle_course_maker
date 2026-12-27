# 12.1 — Ćwiczenie formujące: układ mozaiki a wykres liczności pól

**Powiązanie z tematem 12.1: neuroobrazowanie, ograniczenia reprezentacji informacji.** Cele są matematyczne i informacyjne: odróżnienie układu przestrzennego od rozkładu liczności, rozumienie różnicy między wartością zapisaną i jej legendą oraz formułowanie wniosku, którego zakres nie przekracza posiadanych danych. Wszystkie mozaiki w ćwiczeniu są wymyślonymi planszami z cyframi na papierze. Nie przedstawiają ludzi, narządów, obrazów klinicznych, pomiarów, wyników ani chorób. Nie wykonujemy badań lub analizy rzeczywistych zdjęć, nie dobieramy ustawień urządzeń ani progów, nie podejmujemy diagnoz czy decyzji terapeutycznych. Zapisane liczby są wyłącznie symbolami w grze edukacyjnej.

## 🎯 Przygotowanie

Przygotuj zeszyt, ołówek i tabelę z trzema kolumnami. Nie potrzeba żadnego urządzenia ani programu; wszystkie pola znajdują się w tekście. Przeznacz 60–80 minut. Wykonaj rozwiązany przykład, potwierdzając położenia znaków, następnie sześć stacji. W [osobnym kluczu](12_1_praktyka_mozaika_i_histogram_klucz.md) znajdziesz obliczenia oraz uzasadnienia. [Dwanaście pytań samosprawdzenia](12_1_praktyka_mozaika_i_histogram_samosprawdzenie.md) pozostaje nieoceniane. Nie musisz rozpoznawać kolorów: wystarczy odczyt cyfr i opisów.

## 🧠 Dwie reprezentacje tej samej tablicy

W objaśnieniu [Intensity Histogram](https://homepages.inf.ed.ac.uk/rbf/HIPR2/histgram.htm), przygotowanym w ramach edukacyjnego projektu HIPR na University of Edinburgh, histogram obrazu odnosi się do rozkładu liczności wartości poszczególnych pól, a nie do zachowania układu tych pól. W naszym warsztacie stosujemy uproszczony odpowiednik: mozaika jest siatką oznaczeń 0, 1 i 2, a histogram zawiera trzy liczby — ile razy każde oznaczenie występuje. Tak skonstruowany histogram nie zawiera współrzędnych. Jest inną reprezentacją informacji niż tabela przestrzenna. Źródło omawia również techniki przetwarzania obrazów, ale nie wykonujemy żadnej z nich; uczymy się tylko różnicy między rozkładem i układem.

Przypuśćmy, że w ozdobnym wzorze papierowym znajduje się dziewięć pól, po trzy dla każdego znaku. Znając tę informację, można wskazać łączną liczbę znaków 1 albo udział pól 2. Nie można jednak powiedzieć, czy wszystkie pola 2 są w jednym rogu, w jednym wierszu, czy rozproszone. To konsekwencja utraty położenia. Jeśli istnieje dodatkowy zapis współrzędnych, jego wartość informacyjna jest inna niż wartość histogramu. Nie trzeba utożsamiać większej liczby danych z automatycznie lepszą odpowiedzią: do pytania o udział może wystarczyć zliczenie, do pytania o położenie potrzebna jest inna informacja.

Zwróć także uwagę na legendę. Jeśli plansza A używa cyfry 0 dla symbolu kwadratu, a plansza B dla symbolu kółka, ten sam histogram cyfr nie opisuje automatycznie tego samego zestawu symboli. Definicję reprezentacji trzeba podać wraz z podsumowaniem. W końcowym raporcie rozróżniamy trzy rzeczy: zawartość siatki, regułę odczytania i wybrany rodzaj podsumowania.

![Cztery pola: plansza, liczności, położenie, zakres podsumowania](12_1_praktyka_mozaika_i_histogram.svg)

[GIF czterech faz](12_1_praktyka_mozaika_i_histogram.gif), bez dźwięku; alternatywa to powyższa infografika i tekst poniżej. Są to oryginalne rysunki geometryczne, nie obrazy kliniczne.

~~~mermaid
flowchart LR
 A["Plansza z legendą"] --> B["Zliczenie symboli"]
 A --> C["Zapis położenia"]
 B --> D["Raport o licznościach"]
 C --> E["Raport o układzie"]
~~~

Opis tekstowy: jedna plansza umożliwia zliczenie symboli oraz zapis ich położenia. Pierwsze podsumowanie odpowiada na pytania o liczbę, drugie na pytania o rozmieszczenie. Nie zastępują się wzajemnie.

## 📐 Przykład rozwiązany

Rozważ planszę P i Q, które przedstawiono jako dziewięć znaków w trzech wierszach.

| Wiersz | P | Q |
|---|---|---|
| 1 | 2 2 2 | 2 0 1 |
| 2 | 0 0 0 | 1 2 0 |
| 3 | 1 1 1 | 0 1 2 |

Obie mają po trzy pola 0, trzy pola 1 i trzy pola 2. Histogram w kolejności 0,1,2 wynosi (3,3,3). Jeśli obliczymy średnią cyfr, dostaniemy (0 razy 3 + 1 razy 3 + 2 razy 3)/9 = 1 dla obu plansz. Rozmieszczenie jest jednak inne. P ma trzy dwójki w pierwszym wierszu, natomiast Q po jednej w każdym wierszu. P ma środkowy wiersz składający się z zer, Q nie. Histogram i średnia dają zgodne podsumowania ilościowe, ale nie zachowują geometrii.

Zdefiniujmy, że sąsiadami są tylko pola mające wspólną krawędź, a nie narożnik. W P każda para dwójek przy wspólnej krawędzi tworzy dwie pary: pozycje wiersz 1, kolumny 1–2 oraz 2–3. W Q dwójki są położone po przekątnej i żadna para nie ma wspólnej krawędzi. To inny rodzaj informacji. Nie jest to zasada rozpoznawania jakichkolwiek struktur biologicznych, lecz gra matematyczna z zadanym kryterium.

## 📝 Stacje praktyczne

### A. Równy histogram, różna lokalna zawartość

| Wiersz | R | S |
|---|---|---|
| 1 | 0 2 2 2 | 2 0 1 2 |
| 2 | 0 0 1 1 | 0 1 2 0 |
| 3 | 2 2 1 0 | 1 2 0 2 |

Oblicz histogram R i S. Wypisz liczbę dwójek w każdym wierszu. Porównaj liczbę par dwójek ze wspólną krawędzią poziomą lub pionową. Nie licz tej samej pary w obu kierunkach. Zapisz dwa zdania: co jest zgodne i co jest odmienne. Jeśli histogramy okażą się równe, czy można na tej podstawie uznać, że lokalne rozmieszczenie jest równe?

W dodatkowym pytaniu wyobraź sobie, że do wzorów dopisano numery wierszy A, B, C zamiast 1–3. Czy samo przemianowanie wierszy zmienia zawartość histogramu? Odpowiedz, wskazując dokładnie, na czym polega podsumowanie.

### B. Równa średnia, różny rozkład

| Wiersz | T | U |
|---|---|---|
| 1 | 1 1 1 | 0 0 2 |
| 2 | 1 1 1 | 2 0 2 |
| 3 | 1 1 1 | 0 2 1 |

Oblicz histogram obu plansz oraz średnią. Sprawdź, czy takie same średnie oznaczają te same liczności oznaczeń. Napisz, jakiej informacji potrzebuje osoba pytająca o udział pól o oznaczeniu 2. Jakiego typu podsumowanie odpowiada na pytanie o przeciętną wartość cyfr? W którym pytaniu znajomość średniej nie wystarcza?

Przygotuj dwie krótkie notatki dla archiwum: pierwsza opisuje wyłącznie średnią, druga zachowuje histogram. Nie przedstawiaj drugiej jako pełnego odtworzenia ułożenia mozaiki.

### C. Zmiana legendy bez zmiany położenia

Plansza V:

| Wiersz | Znaki |
|---|---|
| 1 | 0 0 1 |
| 2 | 2 1 0 |
| 3 | 2 2 0 |

Legenda L1 oznacza 0 jako kwadrat, 1 jako trójkąt, 2 jako koło. Legenda L2 zamienia wyłącznie znaczenia 0 i 2, pozostawiając 1 bez zmian. Ustal liczności figur przy każdej legendzie. Czy histogram zapisanych cyfr ulega zmianie? Czy histogram figur pozostaje taki sam? Zapisz lokalizację kół przy obydwu legendach.

Porównaj różnicę między zmianą sposobu odczytu a zmianą fizycznego układu cyfr. Nie utożsamiaj kształtu z abstrakcyjnym oznaczeniem liczbowym bez znajomości legendy. Wskaż, która informacja jest konieczna w raporcie dla osoby znajdującej jedynie kartę z trzema licznikami.

### D. Inny wykadrowany obszar

Plansza W ma cztery wiersze:

| Wiersz | Znaki |
|---|---|
| 1 | 2 2 0 0 |
| 2 | 2 2 0 0 |
| 3 | 1 1 1 1 |
| 4 | 1 1 1 1 |

Archiwista Z zachował tylko górne dwa wiersze, archiwista Y dolne dwa. Oblicz histogram pełnej planszy i obu zachowanych części. Wskaż, co znaczy udział dwójek w całej planszy, a co oznacza udział dwójek w górnym fragmencie. Jeśli porównasz raporty Z i Y bez informacji o obszarze, jaką omyłkę można popełnić przy opisie oryginału? Zaproponuj etykiety, które jawnie zaznaczą zakres.

Dodatkowe pytanie: gdyby Z i Y zachowali fragmenty częściowo pokrywające się, czy proste zsumowanie ich histogramów musiałoby odtwarzać pełną planszę? Uzasadnij odpowiedź na wymyślonym przykładzie jednego wspólnego pola, nie na rzeczywistych obrazach.

### E. Nierozróżnialność po zmianie symboli

Archiwista H otrzymał dwie tabele:

| Wiersz | A | B |
|---|---|---|
| 1 | 0 1 2 | 1 0 2 |
| 2 | 1 0 2 | 0 1 2 |

Nowy uproszczony zapis zastępuje 0 i 1 znakiem K, a 2 znakiem O. Przepisz obie tabele według tej reguły. Czy uproszczone plansze pozwalają rozpoznać, która z nich była źródłem? Oblicz osobno histogram oryginalny i uproszczony. Jeśli zachowano jedynie K/O, czy da się odzyskać każdą cyfrę? Zapisz, co można odzyskać jednoznacznie, a czego nie.

Rozważ pytanie, dla którego uproszczenie byłoby dostateczne, i takie, dla którego niszczy istotną informację. To fikcyjny alfabet, nie obróbka obrazów medycznych ani próg.

### F. Raport z brakującym położeniem

Pracownia ma trzy karty opisowe:

| Karta | Zachowana informacja |
|---|---|
| J | pełna plansza P z przykładu |
| K | histogram 3,3,3 bez współrzędnych, legenda zgodna z P |
| L | histogram 3,3,3, brak legendy i rozmiaru siatki |

Dla każdej wskaż, czy można odczytać całkowitą liczność cyfr, udział cyfry 2, położenie dwójek oraz liczbę ich par ze wspólną krawędzią. Zaznacz różnicę między zapisem nieustalonym i wartością zero. Na końcu napisz po jednym zdaniu informującym o tym, czego nie wolno wnioskować z K oraz L. Jeśli histogram z L naprawdę oznacza trzy określone liczniki, można zsumować je jako dziewięć zachowanych pozycji w raporcie; nie wiemy jednak, jakie figury oznaczają i jak były ułożone. Użyj takiego sformułowania, które wyraźnie wskazuje tę granicę.

## 🌍 Źródła i materiały

- University of Edinburgh, [HIPR: Intensity Histogram](https://homepages.inf.ed.ac.uk/rbf/HIPR2/histgram.htm), EN, edukacyjny opis rozkładu wartości; [Image Analysis](https://homepages.inf.ed.ac.uk/rbf/HIPR2/analops.htm), EN, rozróżnienie rodzajów informacji. Jedynie część pojęciowa, nie instrukcje techniczne lub obrazy.
- [DIP Lecture 4: Histograms and point operations](https://www.youtube.com/watch?v=qKWPBzRD-U0), Rich Radke, Rensselaer Polytechnic Institute, USA, EN, 9.02.2015. Pojęcie histogramu na początku wykładu.
- [Histogram Of Digital Image](https://www.youtube.com/watch?v=i_Vn7uszmew), Ekeeda, prof. Vaibhav Pandit, Indie, EN według tytułu, 22.08.2019; materiały inżynierskie, nie medyczne.
- [Procesamiento de Imágenes 1.8 — Histograma NG 2D](https://www.youtube.com/watch?v=_2xzqR0Gl7M), EL PF, Universidad del Cauca, Kolumbia, ES, 4.03.2015, kurs fizyki. Porównanie słownictwa hiszpańskiego dotyczącego histogramu.

Zweryfikowano publiczne metadane odsyłaczy 27.12.2026, nie potwierdzono odtworzenia ani otwartych licencji. Podajemy tylko linki; wszystkie wizualizacje w tym materiale są autorskie. [NIEOPERACYJNA specyfikacja bogatego H5P](12_1_praktyka_mozaika_i_histogram_storyboard.md) określa pełną ścieżkę interakcji. Nie jest to gotowy pakiet.

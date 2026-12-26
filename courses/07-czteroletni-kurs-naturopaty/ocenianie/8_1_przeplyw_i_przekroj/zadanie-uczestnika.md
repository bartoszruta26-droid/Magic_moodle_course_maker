# 8.1. Przepływ objętościowy, pole przekroju i sieć — zadanie oceniane z fizjologii

🧭 Powiązanie programowe: [8.1. Fizjologia człowieka – warsztat homeostazy i integracji układów](../../8_1_fizjologia_czlowieka.md). Materiał ma charakter wyłącznie dydaktycznego ćwiczenia na zmyślonych kartach. Nie zawiera danych biologicznych ani pomiarów człowieka, nie wykonujemy doświadczeń z płynami, aparaturą czy organizmem. Symbole przedstawiają model prostych abstrakcyjnych kanałów. Żadna liczba ani reguła zadania nie jest progiem medycznym, instrukcją diagnostyczną lub zaleceniem dotyczącym niektórych parametrów zdrowotnych. Wynik zaliczenia dotyczy rozumienia modelu.

**Organizacja:** 90 minut, cztery stacje papierowe, każda po sześć punktów. Przed sprawdzeniem klucza wykonaj samodzielny rachunek. Przy każdym równaniu zapisz jednostkę i powód zastosowania danej zależności. Jeśli karta zawiera brak, oznacz go wyraźnie. Zamiast rysunku grafu dopuszczalny jest kompletny opis tekstowy.

### Wprowadzenie

Przepływ objętościowy Q to ilość objętości przechodząca przez określony przekrój w jednostce czasu. Prędkość liniowa v natomiast opisuje przemieszczanie się wzdłuż drogi na jednostkę czasu. Różnią się także jednostkami: jeżeli umowna jednostka długości to L, a czasu τ, Q wyrażamy w L³/τ, pole przekroju A w L², prędkość w L/τ. Dla średniej prędkości normalnej do przekroju prostego modelu zachodzi Q=A·v. Umowna oznaka pola A nie jest liczbą kanałów. Suma pól kilku równoległych kanałów nie jest polem przeciętnego kanału. Gdy dwa przekroje należą do tej samej kolejnej drogi, ich przepływy mogą być równe, mimo że prędkości są różne. Gdy kilka kanałów tworzy równoległe drogi, trzeba sprawdzić, czy uwzględniono wszystkie ścieżki przed zsumowaniem przepływów.

Równanie ciągłości w uproszczonym modelu nieściśliwego płynu bez źródeł, ubytków i gromadzenia objętości pozwala porównać przekrój wejściowy z wyjściowym. W kartach przedstawiamy je jako zasady rachunkowe: w układzie szeregowym ten sam żeton objętości przechodzi kolejno przez dwa przekroje, natomiast w układzie rozgałęzionym żeton jest przydzielany do jednej z dróg. Nie należy liczyć go jako dwóch niezależnych przepływów przez granicę tylko dlatego, że widnieje w dwóch kolejnych punktach odczytu. Żaden papierowy model nie odtwarza całej złożoności funkcji krążenia człowieka. Rzeczywiste przepływy mają zależności czasowe, różną geometrię, właściwości płynu i otaczających struktur, których nie mierzymy w tej pracowni.

Warto odróżnić warunek równych objętości w długim przedziale od równości objętości w każdej chwili. Jeśli wejście i wyjście nie są chwilowo zgodne, różnica może odpowiadać zmianie zawartości wewnętrznego przedziału. Kiedy w tabeli brakuje jednego z ujść, nie można automatycznie przypisać różnicy gromadzeniu. Należy ustalić granicę, czas i kompletność. Przepływ objętościowy w jednym okresie oraz zawartość przedziału w konkretnym momencie są różnymi typami danych. W czterech stacjach ćwiczymy te różnice za pomocą umownych żetonów objętości zamiast danych biologicznych.

Ważone uśrednianie prędkości stanowi odrębny problem. Jeżeli przekrój składa się z nierównych części, średnia prędkość dla całego przekroju jest wyznaczona przez sumę iloczynów pola i średniej prędkości odpowiednich podobszarów podzieloną przez sumę ich pól. Prosta średnia dwóch wartości z dwóch obszarów odpowiada każdemu obszarowi z tą samą wagą, niezależnie od jego wielkości. Może być właściwą odpowiedzią na inne pytanie, lecz nie zawsze na pytanie o średnią w całym przekroju. To rozróżnienie jest przydatne w nauce fizjologii: z samej prędkości lub pojedynczej wielkości przepływu nie można odtworzyć pełnej architektury sieci.

![Cztery pola: A szerokość i prędkość, B szeregowo i równolegle, C dopływ odpływ i zawartość, D pola ważone.](../../materialy/8_1_przeplyw_i_przekroj.svg)

[H5P — Przepływ i przekrój](../../h5p/8_1_przeplyw_i_przekroj.h5p): cztery pola z objaśnieniami, cztery przełączane plansze, oryginalna czteroklatkowa animacja, trzy pytania z informacją zwrotną oraz alternatywa tekstowa. Materiał do recenzji. Zasoby sprawdzono statycznie, nie wykonywano importu ani testu działania w Moodle.

```mermaid
flowchart TD
 A["📐 Nazwij Q, A i v"] --> B["🔗 Ustal połączenia i granicę"]
 B --> C["📦 Czy wewnątrz zachodzi akumulacja?"]
 C --> D["⚖️ Dodawaj właściwe wielkości i wagi"]
 D --> E["📝 Zapisz warunki oraz niewiadome"]
```

Alternatywa: najpierw ustalamy wielkość i jednostkę, następnie strukturę połączeń oraz granicę układu. Sprawdzamy, czy zachodzi zmiana zasobu. Dodajemy tylko właściwe wielkości w porównywalnym oknie, a na końcu wskazujemy ograniczenia modelu.

### Przykład rozwiązany (niepunktowany)

Papierowy kanał P ma pole A=4L² i średnią prędkość v=3L/τ. Q wynosi 12L³/τ. Drugi przekrój na tej samej nierozgałęzionej drodze ma pole 6L². Gdy przepływ objętościowy jest stały, v=12/6=2L/τ. Większy przekrój i mniejsza średnia prędkość nie oznaczają w tym przypadku mniejszej objętości przechodzącej przez przekrój w jednym okresie. Nie dodajemy dwóch wartości Q=12, aby stwierdzić, że przez układ przepływa 24. Ten sam przepływ odnotowano w dwóch kolejnych miejscach. Jeśli jednak kanał rozgałęzia się na dwie rozłączne drogi o Q=8 i Q=4, ich suma odpowiada wejściowym 12, przy braku zmian zasobu w granicy. Jeżeli oba kanały mają pole 4L², ich średnie prędkości to odpowiednio 2 i 1L/τ. Każda liczba opisuje inne miejsce lub inną wielkość i wymaga podpisu.

---

## Stacja A — dwa przekroje i jedna objętość (6 pkt)

Każdy wiersz opisuje inny fikcyjny przekrój; pola i prędkości odnoszą się do całego przekroju i do tego samego okresu. Karty P i Q połączono kolejno na jednym nierozgałęzionym kanale bez wewnętrznego gromadzenia płynu. R opisuje niezależny układ, S zawiera niewypełnione pole.

| Karta | A (L²) | v (L/τ) | Q (L³/τ) |
|---|---:|---:|---:|
| P | 3 | 8 | do obliczenia |
| Q | 8 | do obliczenia | jak P |
| R | 6 | 4 | do obliczenia |
| S | brak | 3 | 18 |

1. Oblicz przepływy P i R, a dla Q wyznacz średnią prędkość. Zapisz wszystkie liczby wraz z odpowiednimi jednostkami. Wyjaśnij dlaczego P i R mogą mieć taki sam przepływ mimo różnych parametrów.
2. Przy S wyznacz pole przekroju formalnie z dwóch pozostałych liczb. Zaznacz, że wynik jest wyprowadzony z modelu, nie odczytany. W oryginalnym wierszu nadal pozostaw „brak”, a obliczoną wartość dopisz w sąsiedniej kolumnie.
3. Porównaj P i Q na dwóch osiach: większa średnia prędkość oraz większe natężenie przepływu. Czy określenie „szybszy przepływ” jest tutaj jednoznaczne? Zaproponuj dwa precyzyjne podpisy z liczbami.
4. Redaktor sumuje Q z P i Q, bo oba mają oddzielne wiersze. Wyjaśnij, czemu suma 24+24 nie opisuje przepływu przez cały nierozgałęziony kanał. Wskaż, kiedy sumowanie byłoby właściwe, gdyby zmienić topologię na dwie drogi w tej samej granicy.
5. Przy nowej karcie T podano jedynie średnią prędkość 4L/τ. Podaj dwie różne hipotetyczne pary A i Q zgodne z tym v. Wytłumacz, czemu nie da się ustalić przepływu T z samej prędkości.
6. Zapisz własny wniosek: kiedy dane są porównywalne i jakie dwa założenia potwierdzają równość Q w przekrojach P i Q? Nie przypisuj modelowi żadnej funkcji diagnostycznej.

## Stacja B — rozdzielenie i złączenie strumieni (6 pkt)

Dwa papierowe węzły W i Z zostały połączone trzema rozłącznymi ścieżkami B,C,D. Między nimi nie ma akumulacji objętości. Na wejściu do W Q=30, na wyjściu z Z Q=30, ale w gałęzi D podano brak przepływu. W każdej gałęzi znajdują się dwa kolejne przekroje o różnych polach. Tabelka opisuje pierwszy przekrój każdej gałęzi.

| Gałąź | Pole pierwsze | Q |
|---|---:|---:|
| B | 4 | 12 |
| C | 6 | 12 |
| D | 3 | brak |

1. Przy założeniu kompletnego opisu granicy wyprowadź Q gałęzi D. Wymień, co sprawia, że wynik jest warunkowy. Odróżnij nieznaną pozycję źródłową od wartości możliwej do obliczenia w modelu.
2. Oblicz prędkości w pierwszych przekrojach wszystkich trzech gałęzi. Ułóż dwa oddzielne rankingi: według Q i według v. Wskaż remisy. Dlaczego kolejność może być różna?
3. Drugi przekrój B ma pole 2, C ma pole 12, D ma pole 6. Przy stałym przepływie przez każdą gałąź oblicz v w drugich przekrojach. Czy większa prędkość w jednym punkcie B oznacza automatycznie, że sama gałąź dostarcza więcej objętości do Z niż C?
4. Opracuj listę przekrojów odpowiednią do sprawdzenia sumarycznego Q. Wybierz po jednym przekroju z każdego kanału i podaj sumę. Następnie oblicz, jaki wynik uzyskałby ktoś, kto błędnie zsumowałby obie warstwy wszystkich trzech kanałów. Wytłumacz nadliczanie.
5. W innym wariancie W ma Q=36, a B=12,C=12,D=6. Nie znamy czwartej ewentualnej drogi ani stanu wewnętrznego. Nie określaj różnicy jako pewnego braku. Podaj trzy klasy wyjaśnień i opisz oddzielnie, jakie informacje mogłyby je rozróżnić.
6. Zaproponuj dwa krótkie opisy: pierwszy dotyczy pełnego strumienia na granicy, drugi rozdzielenia na kanały. Zachowaj warunkowość wartości D i nie nazywaj karty „kompletnym odczytem”, gdy wartość pochodzi z równania.

## Stacja C — zasób a różnica pomiędzy przepływami (6 pkt)

W modelowym przedziale R znajduje się początkowo 20 żetonów objętości. W każdym okresie całkowita liczba żetonów wchodzących i wychodzących jest udokumentowana. Wszystkie liczby odnoszą się do jednakowego okna. Zakładamy brak innych dróg; dane nie dotyczą płynów ustrojowych.

| Okres | Wejście | Wyjście |
|---|---:|---:|
| 1 | 12 | 8 |
| 2 | 10 | 10 |
| 3 | 6 | 9 |
| 4 | 5 | 6 |

1. Oblicz zmianę zasobu w każdym okresie oraz zawartość na końcu każdego z czterech okresów. Zapisz oddzielnie różnicę netto i liczbę pozostającą w przedziale.
2. Oblicz sumę wejść i wyjść w czterech okresach. Porównaj stan początkowy z końcowym. Czy równość sum całkowitych dowodzi, że w każdym okresie wejście równało się wyjściu?
3. Wybierz dwa okresy, w których zawartość się zmieniała w przeciwnych kierunkach. Podpisz, jak różnice przedstawiono w tabeli. Wyjaśnij, dlaczego samo wejście w okresie 1 nie opisuje zmiany zawartości.
4. W wariancie z brakiem odczytu wyjścia w okresie 3 wciąż podano zasób na początku i końcu tego okresu, równy odpowiednio 24 i 21. Wyprowadź warunkową brakującą wartość odpływu. Jak zmieniłaby się możliwość rekonstrukcji, gdyby końcowy zasób również był nieodczytany?
5. Skopiowany raport R' zawiera dodatkową pozycję „wejście okresu 1: 12”, ale autor wyraźnie zaznaczył, że to kopia tego samego zdarzenia. Wskaż, jak zmieni się błędna suma, gdy policzymy ją podwójnie. Zaproponuj sposób zachowania śladu kopii bez podwójnego liczenia.
6. Ułóż krótką kontrolę zgodności dla nowej tabeli: granica, okresy obserwacji, ujścia, zmiana zasobu i status braków. Podaj, które elementy byłyby potrzebne do porównania dwóch różnych kart R bez automatycznego zakładania, że opisują ten sam przedział.

## Stacja D — prędkość ważona polem, a zwykła średnia (6 pkt)

Trzy rozłączne obszary papierowego przekroju mają różne pola i prędkości. Wartości są średnimi dla całego podobszaru, nie prędkościami w pojedynczym punkcie. Wszystkie kierunki są zgodne, obserwacja dotyczy jednego okresu.

| Obszar | A | v |
|---|---:|---:|
| U | 1 | 10 |
| V | 3 | 6 |
| W | 6 | 2 |

1. Oblicz Q każdego obszaru, łączne pole oraz całkowity Q. Nie obliczaj sumy samych prędkości jako przepływu.
2. Wyznacz średnią ważoną polem dla całego przekroju. Porównaj ją z prostą średnią trzech podobszarów. Obie liczby mają jednostkę prędkości, lecz odpowiadają na różne pytania. Wskaż te pytania.
3. Jeżeli do przekroju dodano obszar X o A=2 oraz v=0, jaki będzie całkowity Q, pole i średnia ważona? Wyjaśnij, dlaczego zero prędkości to znana wartość, którą można uwzględnić, a nie brak odczytu.
4. W innej wersji X ma A=2, ale v nieznane. Jakie wielkości pozostają obliczalne dla starych trzech obszarów, a jakie nie są określone dla całego przekroju? Podaj dwie hipotetyczne wartości v X wraz z odpowiadającymi im całkowitymi Q, bez wybierania jednej jako prawdziwej.
5. Recenzent porównuje dwa katalogi: pierwszy podaje zwykłą średnią 6, drugi wartość ważoną 4 przy tym samym zestawie U,V,W. Czy jest to sprzeczność? Wyjaśnij, jak zmiana metody agregacji wpływa na wartość, i zaproponuj właściwe oznaczenie obu miar.
6. Napisz notę podsumowującą z wartościami, mianownikami, warunkami i jednym zdaniem o granicach przenoszenia wniosków z papierowego modelu do rzeczywistej fizjologii.

### Źródła i materiały multimedialne

- [OpenStax, Fizyka dla szkół wyższych, tom 1, 14.5 Dynamika płynów](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-1/pages/14-5-dynamika-plynow), PL; podręcznik akademicki, równanie ciągłości i jednostki.
- [OpenStax, College Physics 2e, 12.1 Flow Rate and Its Relation to Velocity](https://openstax.org/books/college-physics-2e/pages/12-1-flow-rate-and-its-relation-to-velocity), EN; podstawy rozróżnienia prędkości i przepływu.
- [OpenStax, Anatomy and Physiology 2e, 20.5 Circulatory Pathways](https://openstax.org/books/anatomy-and-physiology-2e/pages/20-5-circulatory-pathways), EN; kontekst organizacji sieci naczyniowej, bez zastosowań klinicznych w zadaniu.
- 📺 [Kirchhoff's Laws: Series and Parallel](https://www.youtube.com/watch?v=-_NZDeMwEJY), José Marín-Roig Ramón, Universitat Politècnica de València, Hiszpania, 19.10.2017, EN; analogia topologii sieci elektrycznej, nie model kliniczny.
- 📺 [Fluid flow – AP Physics](https://www.youtube.com/watch?v=ZBvQfi3P0l4), Khan Academy, USA, EN, publikacja ok. 2025 według metadanych.
- 📺 [Lecture 1: Fluid Dynamics](https://ocw.mit.edu/courses/res-12-003-fluid-motions-sediment-transport-and-current-generated-sedimentary-structures-fall-2025/resources/mitres_12-003f25_lec1_1080p_mp4/), John Southard, MIT OpenCourseWare, USA, kurs 2025, EN; kontekst granic modelu przepływu.

Sprawdzono publiczne strony i opisy. Nie odtwarzano materiałów, nie potwierdzono indywidualnych licencji i napisów, nie kopiowano grafik, nagrań ani muzyki. Odsyłacze mają charakter uzupełniający, nie są niezbędne do rozwiązania zadań.

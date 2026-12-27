# 🧭 12.6 — Warsztat: odległość końcowa, długość drogi i czas na fikcyjnej planszy

**Ćwiczenie formujące, bez oceniania**, materiał samodzielny do tematu 12.6 Technologie oceny ruchu i funkcji. Cel całego pakietu: 3500 słów. Zakres: uczeń odróżnia cztery wielkości wyprowadzone z papierowego modelu ścieżki i wyjaśnia, kiedy niepełny zapis nie pozwala obliczyć rzeczywistej długości drogi.

To jest warsztat matematyczny z interpretacji umownych zapisów, nie próba ruchowa, instrukcja urządzenia, badanie, rehabilitacja ani diagnoza. Wszystkie znaki, liczby i jednostki dotyczą wyłącznie papierowego znacznika na wydrukowanej osi. Nie opisują ruchu człowieka, żadnej części ciała ani rzeczywistych danych. Nie wykonuj pomiarów, nie nagrywaj ludzi i nie stosuj wyniku do decyzji zdrowotnych. Wyprowadzamy konsekwencje z jawnych reguł ilustracji, nie zalecamy metod rejestracji.

## 🎯 Cztery odrębne pytania

Pomyśl o kartach opisujących figurę A umieszczoną na prostej linii. Kolejne pozycje znacznika zapisano w umownym czasie t. Każda liczba x wskazuje pole o znanym kierunku dodatnim w prawo. Na początku znamy x₀, na końcu xₖ. Różnica xₖ−x₀ to przemieszczenie podpisane wzdłuż osi. Może być dodatnie, ujemne lub zerowe. Moduł tej różnicy to odległość końca od początku, nigdy ujemna. Żadna z tych wielkości nie musi wskazywać całej przebytej drogi, jeśli znacznik zmieniał kierunek po drodze.

Przy jawnej umowie, że między kolejnymi podanymi pozycjami znacznik idzie po odcinku prostym i nie zawraca, sumujemy moduły różnic kolejnych położeń. To długość drogi w modelu. Jeśli umowy nie ma, suma modułów różnic podanych punktów jest dolnym ograniczeniem długości rzeczywistej, nie automatycznie jej dokładnym wynikiem. Na osi możliwe jest przesunięcie w prawo i powrót pomiędzy zapisami. Im mniej rozstrzygamy o drodze w lukach, tym mniej wiemy o łącznej zmianie. Więcej punktów może wyjaśnić przebieg, lecz samo dodawanie wpisów nie gwarantuje znajomości wszystkich pośrednich położeń.

Czas całego modelu to różnica między ostatnim i pierwszym podpisem czasu. Jeśli zapis obejmuje także okres nieruchomego znacznika, wliczamy go do całkowitego czasu. Średnia szybkość to długość drogi podzielona przez czas, a średnia prędkość wzdłuż osi to przemieszczenie podpisane podzielone przez ten sam czas. Wyrażamy je wyłącznie w umownych polach na umowny takt. Współrzędne oraz czasy nie mają interpretacji fizjologicznej.

| Symbol | Definicja w modelu | Czego nie rozstrzyga |
|---|---|---|
| Δx | x końcowe − x początkowe | długość drogi |
| D | suma modułów kolejnych różnic, przy znanej ścieżce bez zwrotów wewnątrz odcinków | przebieg szybkości |
| T | ostatni takt − pierwszy takt | czas ruchu bez przerw |
| D/T | średnia szybkość po znanej drodze | kierunek, zmienność chwilowa |
| Δx/T | średnia prędkość podpisana | liczba nawrotów |

Jeżeli T>0, D≥|Δx|. Równość występuje w modelu liniowym bez przeciwstawnych kroków; krok zerowy nie przeszkadza w równości. Dla T=0 nie dzielimy. Dla nieznanych położeń wewnętrznych możemy podać dolne ograniczenie, pod warunkiem że to ten sam znacznik i zakres. Nie wstawiamy zera do nieczytelnej kolumny. Kiedy dwa kolejne x są identyczne, wiemy wyłącznie, że przemieszczenie między nimi wynosi zero. W podanej regule prostej ścieżki oznacza to odpoczynek modelu; przy braku reguły może być powrót.

![Cztery karty: pozycje, podpisane różnice, moduły i dwie średnie](12_6_praktyka_droga_i_przemieszczenie.svg)

~~~mermaid
flowchart TD
 A["Papierowe pozycje x i takty t"] --> B["Sprawdź zakres i umowę ścieżki"]
 B --> C["Różnica końcowa Δx"]
 B --> D["Suma modułów kolejnych różnic"]
 C --> E["Średnia podpisana Δx/T"]
 D --> F["Dokładna długość lub ograniczenie"]
 F --> G["Średnia szybkość albo ograniczenie"]
~~~

Alternatywa: najpierw ustal, czy zapis przedstawia pełną umowną drogę, czy tylko wybrane punkty. Policz odrębnie różnicę położeń końcowych i sumę modułów zmian. Dziel obie przez ten sam całkowity czas, wyłącznie jeśli jest dodatni. Udokumentuj, co jest wynikiem dokładnym, a co tylko ograniczeniem.

## 📝 Przykład rozwiązany

Pozycje K na papierowej osi: w takcie 0: 0; w takcie 1: 4; w takcie 3: 1; w takcie 4: 1. Umowa: wszystkie odcinki są proste bez zwrotu wewnątrz przedziału, a w ostatnim przedziale znacznik nie porusza się. Najpierw różnice podpisane: +4, −3, 0. Sumujemy: Δx=1. Moduły kolejnych różnic: 4,3,0. D=7 pól. Czas wynosi 4 takty. Średnia szybkość po całej drodze wynosi 7/4=1,75 pola na takt. Średnia prędkość podpisana wynosi +1/4=+0,25 pola na takt. Nie pomijamy ostatniego przedziału, choć jego lokalna szybkość wynosi zero. Gdybyśmy chcieli policzyć średnią wyłącznie dla dwóch pierwszych przedziałów, byłoby to odrębne pytanie o innym zakresie.

Porównanie drugiego modelu K2: te same pozycje początkowe i końcowe, ale bez nawrotu: 0,1,1,1 w tych samych taktach. D=1, Δx=1, T=4. Średnia szybkość 0,25 i prędkość podpisana +0,25 są wtedy liczbowo równe. Pierwszy i drugi model mają identyczne końce i czasy, ale inne drogi. Obliczenie różnicy końcowej nie jest błędne; błędna byłaby zamiana jej na długość drogi bez znajomości ścieżki. Rozpoznanie tego ograniczenia stanowi istotę warsztatu o czytaniu wielkości pochodnych.

## 🧩 Stacje samodzielnej pracy

Pracuj na wydruku lub wpisuj liczby w tabeli. Nie używaj urządzeń ani zapisów osób. Przy każdym zadaniu podaj obliczenie, nazwę wielkości i zakres, a następnie krótko objaśnij ograniczenie. Nie otwieraj klucza przed własnym rozwiązaniem. Gdy rysunek jest niedostępny, wszystkie informacje są opisane tekstem.

### Stacja A — droga powrotna

Papierowa karta A ma takty 0,1,2,4 i pozycje −2,3,1,−2. Każdy odcinek jest prosty, bez zwrotu wewnątrz niego. Dodatni kierunek jest w prawo. W drugim zapisie B w tych samych taktach pozycje wynoszą −2,−2,−2,−2 i obowiązuje ta sama umowa.

1. Dla A wypisz w tabeli różnice podpisane, ich wartości bezwzględne, długości poszczególnych przedziałów. Oblicz całkowite D, Δx i T. Nie dopisuj dodatkowych pozycji między podanymi punktami.
2. Oblicz obie średnie dla A i B. Podaj, które liczby są identyczne, które różne, oraz z jakiej informacji wynika różnica. Zauważ, że średnia podpisana zero nie jest dowodem braku zmiany położenia w trakcie.
3. Na osi zaznacz kolejne odcinki A strzałkami, przy każdej dopisz numer taktu. W wersji tekstowej wypisz kierunki, długości oraz powrót do początku. Dla B opisz osobno, dlaczego możesz mówić o braku drogi tylko dzięki podanej umowie.
4. Redaktor pokazuje obie karty jako „prędkość średnia 0”. Przygotuj zdanie, które nie oskarża go o błąd rachunkowy, lecz wskazuje brak rozróżnienia w opisie. Zaproponuj dwa podpisane wiersze z jednostkami i informację o jawnej umowie.

### Stacja B — wspólna droga, inny rozkład czasu

Model C: takty 0,1,4, pozycje 0,3,6. Model D: takty 0,3,4, pozycje 0,3,6. Każdy odcinek jest prosty bez zwrotów, na potrzeby osobnego pytania przyjmujemy równomierne przejście w obrębie odcinka. Nie są to dane rzeczywistych urządzeń ani ustawienia akwizycji.

1. Policz długości dróg, przemieszczenia i całkowite czasy obu modeli. Czy wspólna sekwencja położeń i wspólny czas gwarantują równość obu całkowitych średnich przy tej umowie?
2. Oblicz średnią szybkość poszczególnych odcinków w obu kartach. Następnie dla każdej oblicz zwykłą średnią arytmetyczną dwóch liczb. Porównaj ją z ilorazem całkowitej drogi i czasu.
3. Niech długości przedziałów będą wagami. Pokazując mnożenie przez czas, odtwórz średnią całkowitą obu modeli. Wyjaśnij, dlaczego wagi muszą odnosić się do czasu, gdy łączysz wartości szybkości odcinkowych, a nie do samych numerów wierszy.
4. Zapisz krótki wniosek: dwie drogi i średnie całkowite mogą się zgadzać, ale lokalna kolejność szybkiego i powolnego odcinka się różni. Wskaż, czego nie wolno wnioskować o przebiegu wewnątrz odcinka, gdy warunek równomierności zostanie usunięty.

### Stacja C — mniej punktów, mniej rozstrzygnięć

Model E ma tylko pozycje t=0: 0 i t=4: 2. Żadnego założenia o prostocie ścieżki między nimi. Model F opisuje tę samą wymyśloną kartę z dodatkowym punktem t=2: 5; nadal brak założenia o ścieżce. W obu przypadkach znacznik ten sam, oś i zakres ten sam.

1. Oblicz Δx i T z E oraz F. Co wiadomo dokładnie dzięki końcowym podpisom? Co nadal nie wiadomo o całkowitej drodze?
2. Oblicz sumy modułów kolejnych różnic z E i F. Czy nowy punkt zwiększył dolne ograniczenie? Wytłumacz to bez określania jakiegokolwiek realnego urządzenia: porównaj tylko dwa papierowe zestawienia.
3. Zaproponuj dwa możliwe przebiegi zgodne z F. Jeden niech składa się z dwóch prostych odcinków, drugi niech ma dodatkowy zwrot w pierwszym przedziale. Wykaż tabelą, że oba dają ten sam Δx, a różne D. Użyj wyłącznie małych całkowitych pozycji.
4. Przygotuj podpis pod liczbą 8/4 w F. Wskaż, czy to dokładna szybkość, ograniczenie, czy wartość nieobliczalna. Następnie napisz, przy jak dodatkowym warunku o ścieżce byłaby dokładna. Nie zastępuj nieznanych danych fikcyjnym przebiegiem jako obserwowanym faktem.

### Stacja D — przerwy i definicja zakresu

Model G: takty 0,2,5,6, pozycje 0,4,4,2. Umowa prostych odcinków bez zwrotów oraz nieruchomy środek. Model H: identyczne pozycje i takty, lecz brak jakiejkolwiek umowy o drodze wewnętrznej.

1. W G oblicz całkowitą długość, przemieszczenie, T oraz dwie średnie całkowite. Oddziel ostatni powrót od kierunku dodatniego. Wypisz, która część czasu odpowiada jawnie nieruchomemu znaczniki.
2. Oblicz w G średnią szybkość po wyłączeniu wyłącznie środkowego przedziału z mianownika. Wpisz odrębny podpis „średnia w czasie dwóch odcinków ruchu modelu”. Porównaj z całkowitą średnią i wyjaśnij, dlaczego obie odpowiadają na różne pytania.
3. W H dwie kolejne pozycje są równe. Podaj dwa matematycznie możliwe przebiegi w środkowym przedziale, jeden bez drogi, drugi z powrotem. Czy można wtedy wykluczyć środkowy przedział jako nieruchomy bez podania dodatkowej reguły?
4. Otrzymujesz odpis „szybkość = 2 pola/takt”. Własnymi słowami zestaw możliwe znaczenie w G i ograniczenie w H. Napisz, jakie informacje zawrzesz obok liczby, aby odbiorca rozróżnił czas całkowity od wybranego. Nie zmieniaj danych źródłowych.

### Stacja E — samodzielna interpretacja raportów

Dwa fikcyjne raporty P i Q dotyczą znacznika w tej samej wersji planszy. P ma takty 0,1,3,4 i pozycje 1,4,−1,3. Q zawiera wyłącznie takty 0 i 4 i pozycje 1,3. W P podano konwencję prostej ścieżki w każdym odcinku; Q jest skrótem bez tej konwencji.

1. Policz w P D, Δx, T, D/T oraz Δx/T. Przy każdej liczbie podaj jednostkę i konkretną definicję. Sprawdź nierówność D≥|Δx|.
2. W Q policz różnicę końcową i czas. Jaka jest suma modułów dostępnych różnic? Wskaż, które wielkości w Q są dokładne, a które dolnym ograniczeniem. Jeśli Q okazuje się skrótem P, czy wolno przypisać mu pełną konwencję automatycznie?
3. Redaktor przygotowuje zestawienie „P 3, Q 0,5”. Obie wartości mają jednostkę pola na takt. Wyjaśnij dwie pomyłki, które mogą wyniknąć z takiego porównania. Stwórz nową tabelę z osobnymi kolumnami dla wielkości, zakresu i statusu dokładności.
4. Zaprojektuj własny papierowy model czterech punktów o tym samym czasie i przemieszczeniu co P, ale o najmniejszej możliwej długości drogi. Podaj legalną w modelu ścieżkę bez nawrotów, sprawdź rachunki i opisz, dlaczego to przykład matematyczny, a nie obserwacja rzeczywistego przebiegu.

## 📚 Źródła pojęć i multimedia

- [OpenStax Physics 2.2 Speed and Velocity](https://openstax.org/books/physics/pages/2-2-speed-and-velocity), EN, podręcznik otwarty; podstawy rozróżnień matematycznych.
- [OpenStax Fizyka dla szkół wyższych, kluczowe pojęcia](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-1/pages/3-kluczowe-pojecia), PL.
- [ZPE, Prędkość i jej jednostki. Odczytywanie prędkości i drogi z wykresów](https://zpe.gov.pl/a/predkosc-i-jej-jednostki-odczytywanie-predkosci-i-drogi-z-wykresow/D8jHIw9P4), PL, otwarty materiał edukacyjny.
- [Khan Academy Physics, Position vs. time graphs](https://www.youtube.com/watch?v=GtoamALPOP0), EN, 29.07.2016, wykład o różnicy końcowej i drodze.
- [ただよび, 物理基礎 力学 第8講 速度、変位](https://www.youtube.com/watch?v=L0xwyTUAB7Q), JA, ok. 2021, definicje przemieszczenia i prędkości.
- [Try IT, 高校物理基礎 速さと速度](https://www.try-it.jp/chapters-7691/sections-7692/lessons-7693/point-2/), JA, materiał wideo i tekstowy, data publikacji nieustalona.

Weryfikacja stron/metadanych 27.12.2026, bez odtwarzania i bez potwierdzania pełnych praw do multimediów. Niczego nie osadzano ani nie kopiowano; grafika i animacja własne. Brak zweryfikowanego zgodnego lokalnego wzorca H5P w kursie neurologii: osobny storyboard jest wyłącznie specyfikacją nieoperacyjną, zaś GIF jest rzeczywistym plikiem wizualnym. Recenzja przed użyciem; brak importu Moodle.

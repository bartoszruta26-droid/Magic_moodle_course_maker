# 15.4 — Praktyka formująca: warunek wszystkich podzbiorów

**Samodzielna lekcja pomocnicza do [tematu 15.4](../15_4_neurologia_w_warunkach_ograniczonych_zasobow.md).** Cel ograniczony: rozumieć konieczność i wystarczalność warunku Halla w skończonym grafie papierowych liter. Nie jest to wskazówka dotycząca realnego przydzielania świadczeń, ludzi, personelu, miejsc ani rzeczy. Nie modeluje priorytetów, praw, potrzeb zdrowotnych, skuteczności klinicznej ani decyzji o leczeniu. Wszystkie relacje są wymyślonymi znakami przypisanymi do kartonowych elementów abstrakcyjnej ilustracji. Praca nieoceniana.

## 🧩 Teoria: warunek dla całości nie wystarcza

W modelu mamy dwie rozłączne klasy, L oraz R. Elementy L noszą litery A, B, C, D, a elementy R liczby 1, 2, 3, 4. Są to etykiety, nie pomiary i nie wartości. Krawędź między literą a liczbą jest wyłącznie zapisanym na papierze związkiem dopuszczonym przez legendę. Nie ma krawędzi między dwiema literami ani między dwiema liczbami. Graf jest dwudzielny. Relacja może zawierać wiele krawędzi wychodzących z każdej litery i dochodzących do każdej liczby. Skojarzeniem nazywamy natomiast podzbiór krawędzi bez wspólnych końców. Skojarzenie pokrywające L zawiera dokładnie jedną krawędź z każdej litery, przy czym żadna liczba nie jest użyta dwukrotnie. Nie zakładamy, że musi pokryć R, jeśli R zawiera więcej elementów.

Philip Hall sformułował twierdzenie o możliwości istnienia takiego skojarzenia. W naszej notacji dla każdego zbioru liter S zawartego w L definiujemy N(S) jako sumę mnogościową, czyli unię wszystkich liczb połączonych z przynajmniej jedną literą z S. Skojarzenie pokrywające L istnieje wtedy i tylko wtedy, gdy dla każdego S zawartego w L zachodzi

**|N(S)| ≥ |S|.**

Znaki pionowe określają liczność zbioru, nie liczbę kresek. Jedna liczba może być połączona z wieloma literami, ale w N(S) jest liczona tylko raz. Warunek musi dotyczyć wszystkich podzbiorów L, włącznie z pustym, pojedynczymi literami, parami, trójkami i pełnym L. Dla pustego zbioru nierówność jest trywialna: obie strony mają liczność zero. Dla jednej litery oznacza ona obecność przynajmniej jednego sąsiada. Dla wszystkich liter mówi tylko, że całkowita unia sąsiadów nie jest mniejsza od ich liczby. Żaden z tych dwóch testów z osobna, ani nawet razem, nie wystarcza dla większego grafu.

Konieczność łatwo prześledzić: jeśli istnieje skojarzenie pokrywające L, to dla dowolnego wybranego S każda jego litera ma innego sąsiada. Wszystkie te odrębne liczby należą do N(S). Zatem ich liczba nie może przekraczać liczności N(S). Jeśli znajdziemy choć jeden S o |N(S)| mniejszym od |S|, wykluczamy pełne skojarzenie na tej planszy. Ten konkretny zbiór jest świadectwem naruszenia warunku, a nie opinią o pojedynczej literze.

Wystarczalność jest mocniejsza. Gdy warunek zachodzi dla wszystkich podzbiorów, twierdzenie gwarantuje istnienie skojarzenia pokrywającego L. Nie podaje jednej wyróżnionej odpowiedzi, nie zapewnia unikalności ani nie dowodzi, że dowolny wybór pojedynczej krawędzi da się uzupełnić. Gdy znajdujemy jawne skojarzenie, ono samo jest świadectwem istnienia i jednocześnie pozwala wnioskować o wszystkich nierównościach. Z kolei stwierdzenie „te trzy próby nie wyszły” nie dowodzi braku skojarzenia. Nie zastępujemy twierdzenia procedurą wyboru ani nie wykorzystujemy go do planowania rzeczywistych usług.

Ważne jest rozróżnienie między relacją dopuszczalną, jednym wybranym skojarzeniem i zbiorem relacji o nieznanym statusie. Krawędź nienarysowana może oznaczać brak relacji, jeśli legenda deklaruje kompletny spis. Gdy spis jest niepełny, nieobecny wpis oznacza brak informacji, nie negację. Rozpatrujemy wówczas jawne warianty tego samego papierowego grafu. Możliwość skojarzenia w jednym wariancie nie gwarantuje istnienia we wszystkich. Jeśli znamy już skojarzenie złożone wyłącznie z potwierdzonych krawędzi, to dodanie innych nie może odebrać mu poprawności. Dodanie krawędzi nie usuwa istniejącego skojarzenia, choć może tworzyć nowe. Usunięcie może natomiast utrzymać możliwość lub ją zniszczyć.

## Rozwiązany przykład W

Dwie plansze X i Y zawierają te same cztery litery i te same cztery liczby. Każda litera posiada przynajmniej dwóch sąsiadów. W obu pełna unia sąsiadów to cztery liczby.

| Litera | N w X | N w Y |
|---|---|---|
| A | 1,2 | 1,2 |
| B | 1,2 | 1,2 |
| C | 1,2 | 1,3 |
| D | 3,4 | 3,4 |

W X wszystkie testy pojedynczych liter przeszły poprawnie. Każda para spośród A,B,C ma dwóch sąsiadów, czyli także spełnia nierówność. Jednak trójka S={A,B,C} ma N(S)={1,2}; trzy litery nie mogą mieć wśród dwóch liczb trzech różnych partnerów. Pełny zbiór L ma sąsiadów {1,2,3,4} i spełnia nierówność. Ten ostatni fakt nie zmienia lokalnego świadectwa braku: węższy zbiór ujawnia niemożność niewidoczną w sumarycznym katalogu. Zaznaczamy w tabeli „naruszenie dla S={A,B,C}”.

Y różni się tylko sąsiedztwem C, któremu zamiast liczby 2 zapisano 3. Możemy wskazać konkretne skojarzenie A–1, B–2, C–3, D–4. Każda z tych krawędzi istnieje w Y i wszystkie liczby są różne. To świadectwo istnienia: dla dowolnego S jego litery mają w tym skojarzeniu różne końce w N(S). Nie musimy z osobna obliczać piętnastu nierówności, choć warto zrobić to w ćwiczeniu, aby zrozumieć pojęcie podzbioru. Można również zamienić A–1 i B–2 na A–2 i B–1, uzyskując inne skojarzenie. Dlatego możliwość nie oznacza unikalności.

Jeśli ktoś w Y wybierze C–1 na początku, A i B pozostałaby tylko liczba 2, bo obie mają listę {1,2}. Pozostałe skojarzenie nie istnieje w ramach tego wyboru, chociaż dla całego Y istnieje skojarzenie bez tego ograniczenia. Nietrafiona próba nie jest kontrprzykładem do twierdzenia. Dotyczy innego grafu z narzuconą parą. Można wskazać nowy zbiór S={A,B} po jej zablokowaniu, dla którego unia pozostałych liczb ma tylko jeden element.

![Cztery plansze: relacja X, trójka z unią 1 i 2, relacja Y, jawne skojarzenie](15_4_praktyka_warunek_halla.svg)

**Alternatywa tekstowa:** panel A przedstawia X: A, B, C połączone z 1 i 2, D z 3 i 4. Panel B wyróżnia trójkę A,B,C i jej dwuelementową unię. Panel C zmienia sąsiedztwo C z {1,2} na {1,3}; pozostałe krawędzie zachowano. Panel D pokazuje świadectwo istnienia A–1, B–2, C–3, D–4. Diagram nie przedstawia żadnego rzeczywistego przydziału.

```mermaid
flowchart TD
    A["📝 Pełna relacja papierowa"] --> B["Wybierz S z L"]
    B --> C["Oblicz unię N(S), bez duplikatów"]
    C --> D{"Czy istnieje S o mniejszej unii?"}
    D -->|Tak| E["Zapisz świadectwo naruszenia"]
    D -->|Nie, sprawdzono wszystkie| F["Twierdzenie Halla: istnieje skojarzenie"]
    D -->|Część S nieznana| G["Brak rozstrzygnięcia na tej podstawie"]
```

Alternatywa tekstowa: wyznaczamy sąsiadów zbioru S, zliczamy różne elementy, rozpatrujemy każdy podzbiór; jeden naruszający wystarcza do wykluczenia skojarzenia, wszystkie spełnione gwarantują istnienie, niepełna informacja bez innego świadectwa nie wystarcza.

## ✍️ Praktyka: cztery stacje papierowe

Na każdej stacji wykonaj obliczenia zbiorów, przygotuj krótkie uzasadnienie i rozróżnij stwierdzenie o jednej próbie od twierdzenia o całym grafie. Nie dokonujemy jakichkolwiek realnych ustaleń ani wyborów ludzi. Nie przypisujemy etykietom znaczenia medycznego.

### Stacja A — test singletonów, par, trójek i całości

| Litera | Liczby w P |
|---|---|
| A | 1,2 |
| B | 1,2 |
| C | 1,2 |
| D | 3,4,5 |
| E | 3,4,5 |

A.1. Wylicz N dla wszystkich pięciu singletonów i N(L). Zapisz ich liczności i sprawdź warunek dla każdego. Czy komplet tych sześciu wyników wystarcza, aby stwierdzić istnienie skojarzenia?

A.2. Sprawdź dowolną parę pochodzącą wyłącznie z A,B,C, parę D,E oraz jedną parę mieszaną. Wyjaśnij, dlaczego wystarczy odróżnić te trzy typy przy sprawdzaniu wszystkich par. Podaj jeden wynik dla każdego typu, nie sumuj liczności sąsiedztw wspólnych.

A.3. Znajdź najmniejszy podzbiór w P naruszający nierówność. Uzasadnij nie tylko, że nie spełnia warunku, lecz także dlaczego żaden mniejszy zbiór nie może go naruszyć. Napisz, czy naruszenie jest niezbędnie widoczne w pełnym L.

A.4. Przedrukowano dodatkową liczbę 6 bez żadnej krawędzi. Porównaj liczbę elementów R, liczność N(L) i liczność N(S) dla najmniejszego naruszającego zbioru. Czy zmiana katalogu zmieniła warunek w obrębie tego S?

A.5. Porównaj cztery zaburzone wersje P: usunięto literę C, usunięto liczbę 5, dodano krawędź C–3, dodano krawędź D–6 wraz z liczbą 6. Każdą wersję badaj niezależnie od oryginału. Dla każdej wskaż istniejące skojarzenie lub świadectwo naruszenia, a nie tylko zmianę sumarycznej liczności.

A.6. Sformułuj krótkie wyjaśnienie różnicy między krawędziami, sąsiadami i wybranymi parami. Wskaż przykładowy zbiór S, dla którego liczba zapisanych krawędzi jest większa niż liczność N(S), i podaj obie wartości.

### Stacja B — konieczność nie oznacza, że wybrana para jest bezpieczna

| Litera | Liczby w Q |
|---|---|
| A | 1,2 |
| B | 2,3 |
| C | 3,4 |
| D | 4 |

B.1. Wskaż pełne skojarzenie Q i uzasadnij, dlaczego z tego faktu wynikają wszystkie nierówności Halla. Nie wyliczaj ich pojedynczo, tylko użyj argumentu odmiennych końców krawędzi.

B.2. Pokaż, że to skojarzenie jest jedyne. Zacznij od D, a następnie opisz, jakie krawędzie pozostałe litery muszą wybrać. Odróżnij konieczność wynikającą z konkretnej tablicy od ogólnego twierdzenia o istnieniu.

B.3. Utrwalono A–2. Z papierowego grafu usuń literę A oraz liczbę 2, wyłącznie w celu zdefiniowania wariantu Q'. Znajdź podzbiór pozostałych liter, który nie spełnia warunku. Czy ten wynik przeczy B.1? Wyjaśnij różnicę w zakresie.

B.4. Dodano D–1 do oryginału Q, bez utrwalania A–2. Wskaż dwa odrębne pełne skojarzenia nowego grafu. Co stało się z unikalnością? Czy twierdzenie Halla nakazuje wybrać jedno z nich?

B.5. W oryginalnym Q skreśl w tabeli A–1, zachowując pozostałe krawędzie. Znajdź świadectwo niemożności i wskaż, dlaczego obecność liczby 1 w R nadal nie wystarcza do skojarzenia.

B.6. Dla pełnej relacji Q z dopisanym D–1 oblicz N({A,C}) i N({B,D}). Porównaj te unie ze świadectwem B.4. Czy równość lub nadwyżka liczności podzbioru informuje o unikalności całego skojarzenia? Podaj kontrprzykład.

### Stacja C — różnica między „wszystkie podzbiory” a wybranymi testami

| Litera | Liczby w U |
|---|---|
| A | 1,2,3 |
| B | 1,2,3 |
| C | 1,2,3 |
| D | 1,2,3 |
| E | 4,5 |
| F | 4,5,6 |

C.1. Sprawdź, czy wszystkie singletony i pary spełniają warunek. Podaj typy par, które występują w U, i pokaż liczności ich unii. Nie musisz rozpisywać tych samych typów wielokrotnie, ale uzasadnij pełne pokrycie.

C.2. Sprawdź wszystkie typy trójek: tylko A–D, dwie z A–D i jedna z E,F, jedna z A–D oraz obie E,F. Wskaż najmniejszą liczność N dla trójki. Czy analiza trójek rozstrzyga U?

C.3. Znajdź podzbiór czterech liter, który narusza nierówność, i porównaj go z pełną unią N(L). Wytłumacz, co ginie w badaniu samych podzbiorów o maksymalnej wielkości trzy oraz pełnego zbioru.

C.4. Dodaj D–4 do U. Wykaż możliwość skojarzenia wszystkich liter przez jawne świadectwo i porównaj N({A,B,C,D}) przed i po dodaniu. Czy wystarczy stwierdzić, że ten jeden zbiór stał się poprawny, bez dalszej kontroli?

C.5. Zaproponuj odmienną poprawkę w U: dodatkowa krawędź jednej z liter A–D do liczby należącej do grupy 4,5,6. Pokaż pełne skojarzenie. Następnie zaproponuj poprawkę, która zwiększa liczbę krawędzi, ale nie rozwiązuje naruszenia dla A–D. Uzasadnij różnicę.

C.6. Napisz własny wniosek: kiedy powiększenie grafu o jedną krawędź gwarantuje zachowanie wcześniejszego skojarzenia, a kiedy nie gwarantuje usunięcia wszystkich naruszeń? Zbuduj kontrprzykład oparty na oryginalnym U.

### Stacja D — częściowa wiedza i dwie kompletacje

| Litera | Potwierdzone liczby | Możliwy dodatkowy wpis |
|---|---|---|
| A | 1 | brak |
| B | 1 | 2? |
| C | 2,3 | brak |
| D | 4 | 3? |

D.1. Wyznacz N({A,B}) tylko z potwierdzonych krawędzi. Wskaż, czy można na podstawie tego grafu stwierdzić brak pełnego skojarzenia w rzeczywistym, ale nadal wyłącznie papierowym modelu o nieznanej kompletacji. Uzasadnij obie warstwy twierdzenia.

D.2. Ustal wariant D0 bez żadnych dodatkowych wpisów i D1 z B–2. Dla D0 wskaż naruszenie, dla D1 jawne skojarzenie. Co wiemy bez wybrania wariantu?

D.3. Ustal wariant D2 tylko z D–3 i D3 z oboma możliwymi wpisami. Dla obu podaj świadectwo. Czy dopisanie krawędzi poza naruszającym zbiorem zmienia jego unię?

D.4. Dopisano B–2 jako potwierdzone, a D–3 nadal jest nieznane. Wyjaśnij, dlaczego istniejące świadectwo skojarzenia złożone z potwierdzonych krawędzi wystarcza dla każdej kompletacji. Odróżnij możliwość w jednej kompletacji od gwarancji we wszystkich.

D.5. Gdy B–2 jest potwierdzone, odtwórz dwa warianty w dokumentacji: kopia wpisu B–2 oraz jego rzeczywiste wycofanie z jawnie kompletnej relacji. Oblicz liczność N({A,B}) w obu. Wyjaśnij, dlaczego duplikat wpisu nie jest dodatkowym elementem R.

D.6. Przygotuj krótkie podsumowanie, w którym jasno określisz poziom twierdzenia: „graf potwierdzonych krawędzi”, „graf wszystkich dopuszczalnych kompletacji” albo „konkretna kompletacja”. Zapisz, która nieznana krawędź jest decydująca dla warunku i dlaczego druga nie jest. Nie zgaduj wartości znaków.

## 📱 Materiał interaktywny

[Pakiet treści H5P](../h5p/15_4_praktyka_warunek_halla.h5p): cztery hotspoty, cztery fazy odsłaniania diagramu, oryginalny czteroklatkowy GIF (1,8 sekundy na klatkę, bez pętli), trzy pytania z feedbackiem oraz odpowiednik tekstowy. Można pominąć animację. Sprawdzono strukturę pliku i odczyt, nie render w Moodle. Diagramy nie zawierają danych zewnętrznych. Zakończ samodzielnym kontrprzykładem warunku opartego jedynie na pełnej unii.

## 📚 Źródła

- MIT, [Hall's Theorem, 6.042J](https://courses.csail.mit.edu/6.042/spring18/hall-proof.pdf), EN, 2018, materiał akademicki.
- Asratian, Denley, Häggkvist, [Expanding properties, Bipartite Graphs and their Applications](https://doi.org/10.1017/CBO9780511984068.008), 1998, Cambridge University Press, abstrakt rozdziału z twierdzeniem (EN).
- MIT OpenCourseWare, [Lecture 7: Matching Problems](https://mitocw.ups.edu.ec/courses/electrical-engineering-and-computer-science/6-042j-mathematics-for-computer-science-fall-2010/video-lectures/lecture-7-matching-problems/), EN, USA, kurs 2010 (publiczne metadane i tekst).
- Dr Momoko Hayamizu, Waseda University, [Discrete Math 10: Matching (1)](https://www.youtube.com/watch?v=0y8lcIWtqqo), kurs akademicki w Japonii, EN wg tytułu/opisu, publiczna metadana 2021, konkretna data niepotwierdzona.
- Universitat Politècnica de València, [Results on Pairings in Graph Theory | 17/42](https://www.youtube.com/watch?v=mSNzPWQwY0E), Hiszpania, 2011 wg metadanych, język odtwarzania niepotwierdzony (opis angielski).

Sprawdzono publiczne metadane 27.12.2026, nie odtwarzano nagrań, nie pobierano ani nie kopiowano grafik, dźwięku lub chronionych fragmentów; licencje i regionalna dostępność odtwarzania niepotwierdzone. Własne diagramy i zadania nie są materiałami z tych filmów.

Po własnej próbie przejdź do [klucza](15_4_praktyka_warunek_halla_klucz.md) i [samosprawdzenia](15_4_praktyka_warunek_halla_samosprawdzenie.gift).

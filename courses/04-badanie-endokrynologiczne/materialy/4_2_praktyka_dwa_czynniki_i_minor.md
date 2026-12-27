# 4.2 — Praktyka formująca: dwa czynniki i minor papierowej tablicy

**Powiązanie:** [4.2 temat kursu](../4_2_badania_hormonalne_z_krwi.md). Samodzielna praktyka nieoceniana. Cel jest wyłącznie matematyczny: sprawdzić, kiedy fikcyjna tablica liczb może mieć postać iloczynu dwóch niezależnie opisanych list czynników, rozróżnić warunek dla pełnej tablicy od niepełnej oraz niejednoznaczność skalowania czynników. Nie przedstawiamy próbek, oznaczeń laboratoryjnych, wyników medycznych, materiałów rzeczywistych, procedur badania, kalibracji, progów klinicznych ani zaleceń. Wszystkie liczby są punktami przypisanymi kartom umownej papierowej tablicy. Żaden czynnik nie ma znaczenia fizycznego ani biologicznego.

## 🔍 Gdy prostokąt jest iloczynem dwóch list

Na papierowej planszy mamy wiersze A, B, C i kolumny 1, 2, 3. Każde pole ma liczbę M(i,j). W modelu rozdzielnym zakładamy, że istnieją dwie listy a oraz b, takie że M(i,j)=a(i)·b(j). Pierwsza lista ma po jednej liczbie na wiersz, druga po jednej na kolumnę. Przy liczbach rzeczywistych iloczyn zewnętrzny dwóch niezerowych wektorów jest macierzą rzędu jeden. Nie zamieniamy etykiet wierszy i kolumn w żadne rzeczywiste czynniki przyczynowe. Właściwość tablicy jest algebraiczna, nie jest dowodem istnienia dwóch fizycznych mechanizmów.

Konsekwencja rozdzielności jest bardzo użyteczna: dla dwóch wierszy i,k i dwóch kolumn j,l zachodzi

**M(i,j)·M(k,l) = M(i,l)·M(k,j).**

Dwie strony mają te same czynniki a(i), a(k), b(j), b(l) — tylko w innej kolejności mnożenia. Różnica iloczynów krzyżowych jest wyznacznikiem podtablicy 2×2, zwanym minorem drugiego rzędu. Jest równa zero dla każdej takiej podtablicy, jeśli macierz ma rząd co najwyżej jeden. Dla pełnej, niezerowej macierzy, jeśli wszystkie minory 2×2 są zerowe, rząd wynosi dokładnie jeden. W przypadku całkowicie zerowej macierzy rząd wynosi zero. W tej lekcji pracujemy głównie z dodatnimi liczbami, dzięki czemu dzielenie przez kotwicę jest dozwolone. Przy zerach osobno kontrolujemy warunki.

Dlaczego wystarczy odpowiedni zestaw prostokątów obejmujących jedno niezerowe pole kotwicy? Jeśli M(A,1)≠0, równość krzyżowa dla wierszy A,i i kolumn 1,j daje M(i,j)=M(i,1)·M(A,j)/M(A,1). Możemy więc przyjąć a(i)=M(i,1)/M(A,1) i b(j)=M(A,j). Wtedy iloczyn a(i)b(j) odtwarza każdą komórkę tablicy wtedy, gdy wszystkie te równości zachodzą. Jedno niezerowe pole kotwicy pozwala uzyskać całe rozdzielenie, ale nie wystarczy kontrola pojedynczego prostokąta. Zgodność pierwszych dwóch wierszy nie mówi nic automatycznie o trzecim, jeśli nie sprawdziliśmy żadnej komórki z trzeciego wiersza poza kotwicą.

Rozdzielenie nie jest unikalne, nawet gdy tablica jest kompletna i dodatnia. Dla dowolnej dodatniej liczby t możemy pomnożyć wszystkie a przez t i podzielić wszystkie b przez t. Każdy iloczyn pozostanie taki sam. Normalizacja a(A)=1 usuwa tę swobodę jako umowę zapisu, ale nie dowodzi, że takie było rzeczywiste pochodzenie składników. Można również wybrać b(1)=1 i wtedy uzyskać inne liczby. Każda lista czynników ma wówczas jasną legendę. Nie ma podstawy do interpretowania ich wartości jako samodzielnych, bezpośrednio obserwowanych wielkości.

W modelu addytywnym M(i,j)=u(i)+v(j), zamiast równości iloczynów obowiązuje równość sum krzyżowych. To całkowicie inna rodzina tablic. Nasz cel nie polega na analizowaniu efektów lub interakcji rzeczywistych czynników, tylko na rozpoznaniu postaci algebraicznej. Przykład tablicy o wierszach (2,4) i (3,6) ma zerowy minor 12−12, lecz sumy krzyżowe 8 i 7 nie są równe. Nie można nazwać rozdzielenia iloczynowego i addytywnego tą samą własnością. W tej pracy głównym narzędziem jest minor i konstrukcja czynników, a model addytywny pojawia się wyłącznie jako kontrast.

Niepełna tablica wymaga ostrożności. Znak zapytania oznacza brak zapisu, nie zero. Jeśli trzy rogi dodatniego prostokąta są znane, założenie o rozdzielności narzuca wartość czwartego pola, ale nie potwierdza, że taka wartość naprawdę była w fikcyjnym źródle. Gdy obserwowane prostokąty są rozłączne, ich względne skale mogą pozostawać nieznane. Ponadto sam brak pełnego prostokąta nie dowodzi, że istnieje rozdzielenie. W stacji D pokażemy sześciopolową pętlę zależności: nie widać żadnego pełnego kwadratu 2×2, a mimo to iloczynowe ograniczenia mogą być sprzeczne. Nie podamy żadnej metody wypełniania rzeczywistych danych; rozpatrujemy wyłącznie warunkowe rozwiązania zadania o symbolach.

## 🧩 Przykład rozwiązany W

| Wiersz | Kol. 1 | Kol. 2 | Kol. 3 |
|---|---:|---:|---:|
| A | 2 | 4 | 6 |
| B | 3 | 6 | 9 |
| C | 5 | 10 | 15 |

Kotwica A1=2. Wybieramy b=(2,4,6), a=(1,3/2,5/2). W każdym polu obliczamy a(i)·b(j). Na przykład dla C3 otrzymujemy (5/2)·6=15. Dla prostokąta B,C oraz 2,3 iloczyny krzyżowe to 6·15=90 i 9·10=90. Wszystkie potrzebne prostokąty z kotwicą są zgodne, zatem istnieje pełne rozdzielenie iloczynowe. Możemy przyjąć inną normalizację: t=2, nowe a=(2,3,5) i nowe b=(1,2,3). Wtedy b(1)=1 i wszystkie komórki są identyczne; odmienny zapis czynników nie jest zmianą samej tablicy.

Jeśli w W zamienimy tylko C3 z 15 na 16, prostokąt A,C oraz 1,3 ma iloczyny 2·16=32 i 6·5=30. Minor wynosi 2, więc nie istnieje jedno iloczynowe rozdzielenie tej zmienionej tablicy. Nie wynika stąd, że pole C3 jest błędne: jeśli nie znamy poprzedniej wersji, równość wskazuje konflikt, ale dopuszcza wiele hipotez. Mogę przyjąć, że cała tablica ma inną postać, że co najmniej jedna z pozostałych liczb jest inna albo że przepis iloczynowy nie obowiązuje. To arytmetyczny kontrprzykład, nie diagnoza przyczyny.

Jeżeli natomiast zamiast 16 zapiszemy w C3 znak ?, z warunku iloczynowego wyniknie 15. Oznaczymy tę liczbę jako „hipotetyczna wartość przy modelu”, nie jako przywrócony zapis źródłowy. Bez przyjęcia tego modelu pole pozostaje nieznane. Nie wolno uznać hipotezy o rozdzielności za potwierdzoną tylko dlatego, że pozwala dopisać brakujący wynik zgodny z tą hipotezą. Potrzeba niezależnie podanego pola do sprawdzenia.

![Cztery karty: tablica W, dwa równoważne rozdzielenia, sprzeczny minor po zmianie pola i warunkowo odtworzone pole](4_2_praktyka_dwa_czynniki_i_minor.svg)

Alternatywa: A tablica W z wierszami 2,4,6; 3,6,9; 5,10,15. B czynniki a 2,3,5 i b 1,2,3. C zmiana C3 na 16 daje iloczyny 32 i 30. D przy C3=? model przewiduje 15, ale nie jest to obserwacja.

```mermaid
flowchart TD
    A["📝 Pełna lub niepełna tablica"] --> B["Niezerowa kotwica i model iloczynowy"]
    B --> C["Oblicz iloczyny krzyżowe"]
    C --> D{"Czy rozstrzygnięte wszystkie warunki?"}
    D -->|Zgodne w pełnej tablicy| E["Rząd jeden, różne normalizacje czynników"]
    D -->|Istnieje sprzeczny minor| F["Model niemożliwy dla tych wpisów"]
    D -->|Niepełne dane| G["Warunkowe uzupełnienia, nie obserwacje"]
```

Alternatywa diagramu: odróżnij pełną od niepełnej tablicy, sprawdź warunki modelu, zaznacz konflikt lub warunkowo wyliczone brakujące pola; rząd jeden pełnego niezerowego zbioru nie oznacza unikalności samych czynników.

## ✍️ Cztery stacje papierowe

Na każdej stacji przygotuj tabelę, rachunki i uzasadnienie. W żadnym zadaniu nie działamy na rzeczywistych danych ani nie uczymy procedur laboratoryjnych. Używaj dokładnych ułamków.

### A — kotwica i kompletna tablica

| Wiersz | 1 | 2 | 3 |
|---|---:|---:|---:|
| A | 4 | 6 | 10 |
| B | 6 | 9 | 15 |
| C | 8 | 12 | 20 |

A.1. Przyjmij a(A)=1 i b równe pierwszemu wierszowi. Wyznacz a(B), a(C) na podstawie kolumny 1. Sprawdź każdy pozostały iloczyn.

A.2. Oblicz cztery minory z kotwicą A1 (wiersze A,B i A,C; kolumny 1,2 oraz 1,3). Wyjaśnij, dlaczego te cztery wystarczą do potwierdzenia rozdzielności tej pełnej tablicy.

A.3. Oblicz niezależnie minor B,C i 2,3. Czy sprawdzanie pojedynczego takiego minora bez sprawdzania kotwicy i pozostałych pól wystarcza do wniosku o pełnej tablicy?

A.4. Przeskaluj czynniki tak, aby b(1)=1. Przepisz nowe listy a i b. Porównaj wszystkie iloczyny z A.1. Czy zmiana czynników oznacza zmianę obserwowanych wartości tablicy?

A.5. Zmień tylko C3 na 21 i oblicz jeden niezerowy minor wskazujący konflikt. Podaj także prostokąt w zmienionej tablicy, którego minor nadal wynosi zero. Uzasadnij, czemu jeden poprawny prostokąt nie wystarcza.

A.6. Dla małej podtablicy A,B i 1,2 porównaj iloczyny i sumy krzyżowe. Czy postać iloczynowa implikuje w tym przypadku postać addytywną? Uzasadnij konkretną liczbą, nie nazwą efektu.

### B — zera i kotwice

| Wiersz | 1 | 2 | 3 |
|---|---:|---:|---:|
| A | 0 | 0 | 0 |
| B | 2 | 4 | 6 |
| C | 3 | 6 | 9 |

B.1. Czy można użyć A1 jako kotwicy we wzorze z teorii? Wskaż dopuszczalną inną kotwicę, wyznacz a i b przy normalizacji a(B)=1. Sprawdź, co dzieje się z wierszem A.

B.2. Wskaż, czy B ma rząd jeden czy zero. Uzasadnij przez niezerową komórkę oraz iloczyn z list czynników. Co by było, gdyby wszystkie pola tablicy wynosiły zero?

B.3. Zamień w B wyłącznie A2 na 1. Oblicz minor A,B i 1,2. Wyjaśnij, dlaczego zero w A1 nie oznacza automatycznie, że każdy obejmujący je minor jest zerowy.

B.4. Rozważ tablicę z wierszami (0,2,4), (0,3,6), (0,5,10). Znajdź niezerową kotwicę, wyznacz listy czynników i wskaż, który czynnik kolumnowy jest równy zero.

B.5. Porównaj B.4 z tablicą, w której ostatnie pole pierwszej kolumny przyjmuje wartość 1, a pozostałe nie zmieniają się. Podaj prostokąt ujawniający konflikt. Opisz, dlaczego pojedyncza zero-kolumna w modelu iloczynowym nie może bez zmian pozostałych pól uzyskać dowolnego jednego dodatniego wpisu.

B.6. Zapisz dwa poprawne rozdzielenia całkowicie zerowej tablicy 2×2 o nieidentycznych listach. Uzasadnij, dlaczego rząd zero nie daje tego samego warunku identyfikacji czynników co niezerowa macierz.

### C — niepełne bloki i skala lokalna

| Wiersz | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| A | 4 | 6 | ? | ? |
| B | 6 | 9 | ? | ? |
| C | ? | ? | 10 | 15 |
| D | ? | ? | 20 | 30 |

C.1. Oblicz minor każdego widocznego bloku 2×2. Ustal, czy są zgodne z iloczynową postacią lokalnie. Podaj po jednym lokalnym rozdzieleniu przy a(A)=1 i a(C)=1.

C.2. Zaproponuj dwie pełne dodatnie iloczynowe tablice, które zachowują wszystkie widoczne wpisy. Pierwszą utwórz z a=(1; 1,5; 1; 2), oraz b=(4,6,10,15). Drugą uzyskaj zwiększając a(C),a(D) dwukrotnie i zmniejszając b(3),b(4) dwukrotnie, pozostałe czynniki bez zmiany. Porównaj wszystkie nowe pola między blokami.

C.3. Wyjaśnij, dlaczego to nie tylko globalna zmiana normalizacji całej tablicy. Wskaż element widoczny, który pozostał taki sam, oraz dwa pola nieznane, które zmieniły wartość w modelu.

C.4. Potwierdzono dodatkowo A3=5. Przy założeniu dokładnej rozdzielności wybierz między dwiema tablicami C.2 i wyznacz wszystkie pozostałe pola. Wskaż, co się stało ze względną skalą drugiego bloku.

C.5. Gdyby dodatkowy wpis brzmiał A3=8, czy obie tablice C.2 byłyby zgodne? Czy istnieje jeszcze inne dodatnie rozdzielenie iloczynowe? Podaj jego listy czynników przy a(A)=1. Nie myl odrzucenia dwóch przykładów z odrzuceniem całego modelu.

C.6. Napisz podsumowanie statusów: potwierdzone pola, pola przewidywane warunkowo, względna skala i globalna normalizacja. Wskaż, jaką informację stracilibyśmy, gdyby wszystkie znaki ? zastąpiono przewidywanymi iloczynami bez oznaczenia.

### D — pętla bez pełnego prostokąta

| Wiersz | 1 | 2 | 3 |
|---|---:|---:|---:|
| A | 2 | 4 | ? |
| B | ? | 6 | 9 |
| C | 4 | ? | 12 |

D.1. Wskaż, czy w tablicy istnieje choć jeden w pełni znany prostokąt 2×2. Czy z braku sprzecznego pełnego minora wynika automatycznie zgodność z rozdzielnością?

D.2. Przyjmij a(A)=1. Z A1,A2 wyznacz b(1),b(2); z B2 wyznacz a(B), a z B3 b(3). Następnie z C3 oblicz a(C). Sprawdź C1 i wyznacz wszystkie pozostałe pola warunkowo.

D.3. Zmień tylko C1 z 4 na 5. Powtórz odtwarzanie czynników z pozostałych pięciu znanych pól. Wyjaśnij, dlaczego mimo braku w pełni znanego prostokąta nie istnieje rozdzielenie zgodne z nowym wpisem.

D.4. Utwórz warunek iloczynów dla sześciu znanych wpisów: porównaj A1·B2·C3 z A2·B3·C1. Oblicz obie strony przed i po zmianie. Uzasadnij, że przy rozdzieleniu oba iloczyny zawierają te same trzy czynniki wierszowe i trzy kolumnowe.

D.5. Po zmianie C1=5 usuń jednocześnie wpis C3 (zapis ?). Wyznacz dodatkowe pola warunkowo przy a(A)=1. Czy można na podstawie tak okrojonej tablicy potwierdzić, że pierwotna C3 była zgodna z wybranym modelem? Odróżnij uzupełnienie warunkowe od sprawdzenia.

D.6. Zredaguj krótką notatkę o niepełnej tablicy: „brak pełnego prostokąta nie jest dowodem”, „pętla iloczynów może ujawnić konflikt” i „warunkowo przewidywane pole nie jest odczytem”. Każde zdanie powiąż z jednym wynikiem z D.

## 📱 Materiał interaktywny

[Pakiet H5P](../h5p/4_2_praktyka_dwa_czynniki_i_minor.h5p) przewiduje cztery hotspoty, cztery fazy odkrywania plansz, własny czteroklatkowy GIF (po 1,8 sekundy, bez pętli), trzy pytania z feedbackiem oraz pełny odpowiednik tekstowy. Można pominąć animację. Potwierdzono strukturę pliku i odczyt, nie testowano renderu w Moodle.

## 📚 Źródła

- Gilbert Strang, MIT OpenCourseWare, [Lecture 2: Multiplying and Factoring Matrices](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/resources/lecture-2-multiplying-and-factoring-matrices/), EN, kurs 2018; iloczyny zewnętrzne.
- MIT OpenCourseWare, [Lecture 30: Completing a Rank-One Matrix, Circulants!](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/resources/lecture-30-completing-a-rank-one-matrix-circulants/), EN, kurs 2018; warunkowe uzupełnienie rank-one.
- NIST, [Basic material from linear algebra](https://nvlpubs.nist.gov/nistpubs/Legacy/RPT/nbsreport1644.pdf#page=107), EN, materiał matematyczny, data oryginalnego wydania niepotwierdzona; definicja rzędu przez minory.
- MIT / Gilbert Strang, [11. Matrix Spaces; Rank 1; Small World Graphs](https://www.youtube.com/watch?v=2IdtqGM6KWU), EN, wykład kursu z 2005, data publikacji wideo niepotwierdzona.
- UTokyo Online Education, Gilbert Strang, [Multiplying and Factoring Matrices](https://ocw.u-tokyo.ac.jp/lecture_files/11484/sp1/notes/ja/Multiplying%20and%20Factoring%20Matrices.pdf), Japonia, wykład 2017, materiał EN, CC BY-NC-ND wg noty; tylko link, żadnych reprodukcji.
- [05 Minor Macierzy (Algebra Liniowa)](https://www.youtube.com/watch?v=R15lQBc2a_A), PL, 2014 wg metadanych, autor kanału i dokładna data niepotwierdzone.

Metadane sprawdzono 27.12.2026. Nie odtwarzano nagrań, nie pobierano chronionych fragmentów; licencje i regionalna dostępność odtwarzania niepotwierdzone poza wskazaną notą materiału UTokyo. Wszystkie diagramy są oryginalne.

Po własnej próbie przejdź do [klucza](4_2_praktyka_dwa_czynniki_i_minor_klucz.md) i [samosprawdzenia](4_2_praktyka_dwa_czynniki_i_minor_samosprawdzenie.gift).

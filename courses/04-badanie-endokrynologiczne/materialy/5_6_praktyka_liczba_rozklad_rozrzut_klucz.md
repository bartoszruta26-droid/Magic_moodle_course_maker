# 5.6 — Klucz i samoocena: liczba znaków, rozkład, rozrzut

Informacja zwrotna do samodzielnych, nieocenianych pracowni. Nie ma progu zaliczenia. Wszystkie wartości dotyczą hipotetycznej zabawy papierowej. Jeżeli własne rozwiązanie różni się zapisem lub kolejnością, lecz zachowuje wszystkie możliwości, wagi i założenia, jest równoważne. Nie zamieniaj wzorów matematycznych na reguły dotyczące urządzeń, pomiarów, narządów lub badań.

## 1. Cztery pozycje

| Liczba A | Uporządkowane ciągi | Liczba | Prawdopodobieństwo |
|---:|---|---:|---:|
| 0 | BBBB | 1 | 1/16 |
| 1 | ABBB, BABB, BBAB, BBBA | 4 | 4/16 |
| 2 | AABB, ABAB, ABBA, BAAB, BABA, BBAA | 6 | 6/16 |
| 3 | AAAB, AABA, ABAA, BAAA | 4 | 4/16 |
| 4 | AAAA | 1 | 1/16 |

Liczba możliwości 1+4+6+4+1=16. Suma prawdopodobieństw równa 16/16=1. Obliczenie oczekiwania: (0+4+12+12+4)/16=32/16=2. Wzór np: 4×1/2=2. Kwadraty odchylenia od dwóch wynoszą odpowiednio 4,1,0,1,4. Średnia ważona (4×1+1×4+0×6+1×4+4×1)/16=16/16=1. Wzór modelowy: 4×1/2×1/2=1. Odchylenie standardowe wynosi pierwiastek z jeden, czyli jeden.

Brak A ma jedną możliwość BBBB, prawdopodobieństwo 1/16. Nie narusza reguły, która nie wymaga minimalnej liczby konkretnego znaku. Maksymalna liczba A również jest możliwa i odpowiada ciągowi AAAA. Dla X=2 możliwych jest sześć ciągów. AABB zaczyna się A, BBAA zaczyna się B. W obu liczba A wynosi dwa; nie da się ustalić pierwszego znaku na podstawie liczby A bez dodatkowej informacji. Jeżeli ktoś wymienia tylko AABB, oznacza to, że policzył jedną kombinację położeń, a nie wszystkie uporządkowane możliwości. Warto narysować cztery pola i wybierać kolejno różne pary położeń A. W ten sposób odtworzymy sześć kombinacji.

## 2. Zmienione wagi

| Ciąg | Liczba A | Waga |
|---|---:|---:|
| BBB | 0 | 27/64 |
| ABB | 1 | 9/64 |
| BAB | 1 | 9/64 |
| BBA | 1 | 9/64 |
| AAB | 2 | 3/64 |
| ABA | 2 | 3/64 |
| BAA | 2 | 3/64 |
| AAA | 3 | 1/64 |

Po agregacji wagi liczby A od zera do trzech wynoszą kolejno 27/64,27/64,9/64,1/64. Suma jest równa 64/64. P(AAB)=3/64, podczas gdy P(X=2)=9/64. Różnica wynika z dodania trzech rozłącznych możliwości, a nie z powtórnego policzenia tego samego ciągu. W tym modelu konkretna kolejność liter jest innym zdarzeniem niż liczba A w dowolnym położeniu.

Oczekiwanie to (0×27+1×27+2×9+3×1)/64=48/64=3/4. Wartość oczekiwana kwadratu X to (0+27+4×9+9×1)/64=72/64=9/8. Wariancja jest różnicą E(X²)−E(X)² = 9/8−9/16=9/16; odchylenie standardowe 3/4. Z wzoru dwumianowego 3×1/4×3/4=9/16. Można także bezpośrednio wykonać średnią ważoną kwadratów odchyleń od 3/4; wynik musi być ten sam.

Prawdopodobieństwo BBB jest 27/64, a AAA 1/64, różnica 26/64. Jeden ciąg z każdej grupy nie oznacza równej wagi. Błąd równomiernego przypisania 1/8 polega na pominięciu zmienionego p. W modelu 1/2 wszystkie ciągi były jednakowo ważone tylko dlatego, że przyjęto ten sam iloczyn czterech czy trzech czynników 1/2. Po zmianie p liczba ciągów pozostała, lecz ich masy prawdopodobieństwa są inne.

## 3. Bezwzględny i względny rozrzut

| n | E(X) | Var(X) | Odch. X | E(X/n) | Var(X/n) | Odch. udziału |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 2 | 1 | 1 | 1/2 | 1/16 | 1/4 |
| 16 | 8 | 4 | 2 | 1/2 | 1/64 | 1/8 |
| 36 | 18 | 9 | 3 | 1/2 | 1/144 | 1/12 |

Wzór  np(1−p) daje n/4 dla liczby; po podzieleniu zmiennej przez n dzielimy wariancję przez n² i otrzymujemy 1/(4n). Bezwzględne odchylenie zwiększa się od jednego do trzech, względne maleje od 1/4 do 1/12. Nie ma sprzeczności: porównujemy zmienną całkowitą z jej przeskalowaną proporcją, a skala zależy od n. Można zaznaczyć oba rezultaty na osobnych diagramach, nie wprowadzać wspólnej skali dla wielkości różnych jednostek. 

Udział 3/4 odpowiada odpowiednio trzem, dwunastu i dwudziestu siedmiu A. Wszystkie te wyniki mieszczą się w możliwym zakresie od zera do n. Oczekiwane liczby 2 i 8 dla pierwszych dwóch modeli są możliwe, nie są jednak gwarantowane. Na przykład same B w każdym z n pozycji tworzą ciąg o dodatnim prawdopodobieństwie (1/2) do potęgi n i innej liczbie A. Do wykazania braku pewności nie musimy obliczać rozkładu wszystkich możliwości. Nie utożsamiamy odchylenia standardowego z granicą zbioru możliwych wartości; także skrajne 0 lub n są możliwe w tym modelu. 

## 4. Zależne pozycje

| Model | Rozkład X | E(X) | Var(X) |
|---|---|---:|---:|
| W | 0 i 4 po 1/2 | 2 | 4 |
| R | 2 z prawdopodobieństwem 1 | 2 | 0 |
| Niezależny | 0–4: 1,4,6,4,1 podzielone przez 16 | 2 | 1 |

W modelu W średnia (0+4)/2=2, wariancja ((0−2)²+(4−2)²)/2=4. W R liczba X zawsze wynosi dwa, jej kwadrat odchylenia od dwóch jest zawsze zero. W obu modelach każdy znak pojedynczej pozycji ma marginalne p=1/2, ale rozkłady X są różne. W W gdy pierwsza pozycja jest A, wszystkie następne są A. W R przy pierwszym A trzecia oraz czwarta są B. Pierwsze dwie pozycje są jednocześnie A w połowie możliwości zarówno W jak i R, a iloczyn prawdopodobieństw brzegowych wynosi 1/4. Zatem pierwsza i druga pozycja nie są niezależne w żadnym z tych modeli. 

Wszystkie trzy oczekiwania są równe dwa, zgodnie z dodawaniem oczekiwanych liczebności każdej pozycji. Wariancje różnią się, ponieważ zależności wpływają na rozrzut łącznej liczby. Nie ma tu podstaw do użycia modelowej wariancji dwumianowej W ani R. To nie jest wniosek o jakimkolwiek rzeczywistym procesie. Poprawne uzasadnienie powinno wskazywać konkretny wspólny wynik AA i porównanie jego prawdopodobieństwa z iloczynem, nie samo stwierdzenie „te modele są inne”.

## 5. Zapis hipotetyczny

Suma 0+2+1+4+3=10. Średnia liczby 10/5=2, średni udział (10/5)/4=1/2. Każda liczba od zera do czterech wystąpiła dokładnie raz w pięciu kartach, więc obserwowane udziały wynoszą po 1/5. Nie są identyczne z rozkładem modelu dwumianowego, który daje wagi 1/16,4/16,6/16,4/16,1/16. Średnia jest identyczna, ale nie oznacza zgodności rozkładów i nie dowodzi niezależności. 

Przykładowy model deterministyczny: pięć kart ma z góry kolejno ciągi BBBB, AABB, ABBB, AAAA i AAAB. Taka reguła daje wszystkie zadane wyniki niezależnie od czegokolwiek innego. Drugi model: każdy z pięciu arkuszy jest niezależnie określony według reguły czterech niezależnych pozycji z p=1/2, a zaobserwowany zestaw jest jedną z możliwych realizacji. Wiemy, że każdy z tych wyników ma dodatnie prawdopodobieństwo modelowe. Nie ustalamy, która reguła jest prawdziwa w pracowni, ponieważ arkusze są hipotetyczne i nie podano źródła reguły.

Notatka ze wszystkimi X=2 jest zgodna z R, ale zgodna także z niektórymi możliwymi realizacjami modelu niezależnego. W pierwszym X=2 jest pewne, w drugim tylko możliwe. Przykładowy podpis: „Pięć opisanych kartek ma średnią dwa A na cztery pozycje. Zapis nie zawiera informacji o sposobie wytwarzania ciągów. To opis tych pięciu kartek, nie dowód niezależności ani stałej wagi”. Nie interpretuj modelu jako testu statystycznego ani nie proponuj liczby powtórzeń potrzebnej do decyzji w rzeczywistych badaniach.

## Rubryka samooceny (12 punktów informacyjnych, bez zaliczenia)

- **2 pkt:** komplet szesnastu ciągów, rozkład i poprawne E oraz Var w pracowni 1.
- **2 pkt:** osiem nierównych wag, agregacja według liczby, oczekiwanie i wariancja.
- **2 pkt:** poprawna tabela n=4,16,36 i różnica rozrzutu bezwzględnego oraz względnego.
- **2 pkt:** rozkłady W/R i konkretny dowód braku niezależności.
- **2 pkt:** rozróżnienie opisu pięciu wyników od rozkładu modelowego, dwie odrębne możliwe reguły.
- **2 pkt:** jasny tekst, nazwanie założeń, brak klinicznych wniosków, poprawne jednostki i mianowniki.

Możesz przyznać sobie 0–2 w każdym obszarze wyłącznie w celu wyboru kolejnego ćwiczenia. Jeżeli pomyliłeś prawdopodobieństwo pojedynczego ciągu z prawdopodobieństwem liczby, wróć do liczenia możliwych położeń A. Jeżeli pomyliłeś oczekiwanie i realizację, sprawdź przykład z oczekiwaniem ułamkowym. Model zliczeń nie jest przeznaczony do wykonywania ani interpretacji rzeczywistych pomiarów.

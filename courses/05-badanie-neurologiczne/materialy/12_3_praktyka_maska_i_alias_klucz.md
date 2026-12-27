# 12.3 – Klucz do praktyki „Maska i alias”

Ćwiczenia dotyczą wyłącznie fikcyjnych, skończonych papierowych rzędów. Nie są opisem EEG, pomiaru sygnału biologicznego, analizy danych badania, sposobu doboru parametrów aparatury ani diagnozowania. Nie przypisujemy punktów, nie testujemy ludzi. Przy porównywaniu rozwiązania kieruj się tym, czy zachowano oryginalne indeksy i oddzielono odczyt od hipotezy o wartościach brakujących.

## A. Ujawnione i zasłonięte pozycje

W pierwszym kroku zaznaczamy w obu pełnych wierszach te same indeksy maski M, czyli 0, 3 i 6. W P każdy z nich przypada na A. W Q wszystkie wartości są A, dlatego otrzymamy identyczny odczyt. W masce N są indeksy 1, 4 i 7. Każdy z nich w P zawiera B, natomiast w Q ponownie A.

| Maska | Indeksy | P | Q |
|---|---|---|---|
| M | 0,3,6 | A A A | A A A |
| N | 1,4,7 | B B B | A A A |

Dla M nie możemy odróżnić obu pełnych rzędów. Dla N możemy, ponieważ różnica istnieje w każdej z trzech jawnych pozycji. Żadna z tych masek nie ujawnia 2, 5 i 8; przykładowo indeks 2 w P zawiera C, ale nie występuje w odczycie M ani N. Z tej przyczyny nawet gdy połączymy obie maski na jednej planszy, nie dowiemy się, które wartości wystąpiły na tych trzech zasłoniętych indeksach bez dodatkowego założenia.

Można skonstruować rząd R: A B B A B C A B C. Pod indeksem 2 jest teraz B zamiast C. M oraz N dają dla R takie same odczyty jak dla P. Zatem za pomocą obu masek można odróżnić P od Q, lecz nie P od R. Stwierdzenie „te dwa konkretne rzędy są różne na ujawnionym fragmencie” ma węższy zakres niż „pełny rząd został jednoznacznie odtworzony”. Pierwsze jest możliwe, mimo że drugie pozostaje nieuzasadnione. 

Jeżeli uczestnik zbuduje inny R zgodny z P na sześciu jawnych indeksach, a różny na jednym z trzech ukrytych, rozwiązanie również jest poprawne. Nie oczekujemy jedynego właściwego wymyślonego szeregu.

## B. Identyczny odstęp, inne położenie maski

Pełny T ma powtarzalny blok 1, 2, 3, 4. Dla każdej maski w obrębie odczytu przejścia między indeksami wynoszą 4, ale pierwsze indeksy są inne.

| Maska | Indeksy | Odczyt |
|---|---|---|
| I0 | 0,4,8 | 1 1 1 |
| I1 | 1,5,9 | 2 2 2 |
| I2 | 2,6,10 | 3 3 3 |

Każdy z odczytów składa się wewnętrznie z identycznych symboli, lecz odczyty między sobą różnią się. Nie jest to dowód, że pełny rząd zmienił się pomiędzy nałożeniem masek. Zgodnie z treścią zadania wszystkie maski porównujemy na T. Przyczyna różnicy jest tu znana z samego zdefiniowanego modelu: inny początek zbioru ujawnionych indeksów. Nie przypisujemy temu znaczenia zewnętrznego ani fizycznego.

W połączeniu trzech masek nie ma indeksów 3, 7 i 11. Równie dobrze możemy wyobrazić sobie pełny rząd T2: 1 2 3 8 1 2 3 8 1 2 3 8, przy założeniu, że alfabet modelu dopuszcza 8. Jeżeli chcemy pozostać przy znakach 1–4, wybieramy zamiast 8 symbol 1, uzyskując T3. Oba zmienione rzędy zgadzają się na ujawnionych pozycjach z T. Z samej informacji, że każda z masek dała stały odczyt, nie wyprowadzamy stałości pełnej planszy. 

Jest to przykład, w którym równość odległości indeksów nie oznacza równości samych indeksów. W dokumentacji zawsze zachowujemy położenie maski i nie sprowadzamy jej do jednego odstępu. Jeżeli w archiwum pozostawiono jedynie zapis 4 jako różnicę między indeksami, nie rozstrzyga on, czy odczyt zaczynał się od 0, 1, 2 albo innego położenia.

## C. Listy i etykiety indeksów

| Indeks | Pierwsze archiwum | Drugie archiwum |
|---:|---|---|
| 0 | A | brak |
| 1 | brak | A |
| 2 | B | B |
| 3 | brak | A |
| 4 | A | B |
| 5 | brak | brak |
| 6 | B | brak |

Jeżeli zignorujemy etykiety indeksów, obie listy to A B A B, więc w tym wąskim sensie są identyczne. Nie opisują jednak tej samej sekwencji położenia na pełnym szeregu. Pierwsze archiwum ma indeksy 0,2,4,6, a drugie 1,2,3,4. Ich część wspólna to 2 i 4. Na 2 oba przypisują B; na 4 pierwsze ma A, a drugie B. 

Jeżeli oba zapisy miały pochodzić z tej samej niezmiennej planszy i zachowywać jej dokładne wartości, indeks 4 przedstawia sprzeczność. Nie można stworzyć jednego pełnego rzędu, który zachowałby obie wartości na tym samym indeksie. Dopuszczalny raport: „Obie listy mają te same znaki i długość, lecz inne indeksy. Przy założeniu wspólnego niezmiennego źródła istnieje rozbieżność na 4”. Gdy nie potwierdzono pochodzenia obu archiwów, nie wolno mówić, że jedna plansza zmieniła się na pozycji 4, ani że błąd popełnił określony autor. Przedstawione fragmenty mogą pochodzić z dwóch różnych rzędów. 

Brak w indeksie 5 występuje w obu listach. Nie jest wartością A lub B, a jedynie informacją, że jej nie ujawniono. Oznaczenie braku powinno zatem być odrębne od alfabetu symboli.

## D. Powtórzenie nie tworzy odczytu

W V każda znana wartość jest narysowana trzykrotnie. To opis sposobu przedstawienia trzech znanych symboli, a nie dziewięciu nowych obserwacji. W szczególności nie wiadomo, czy środkowe narysowane litery rzeczywiście odpowiadają pełnym indeksom 1, 2, 4 albo 5. W W etykiety 0,3,6 pozostają jawne, a brakujące pozycje są wyraźnie oznaczone jako nierozstrzygnięte. 

Dwa przykładowe pełne rzędy o indeksach od 0 do 6:

| Indeks | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| R1 | A | A | A | B | B | B | A |
| R2 | A | C | C | B | A | C | A |

Oba są zgodne z ujawnieniem indeksów 0→A, 3→B i 6→A. Z tego względu wizualne powielenie nie rozstrzyga, który pełny rząd występował. Nawet jeśli wygląd V przypomina pewien prosty wzór, wynika on z zastosowanej konwencji rysowania, nie z dodatkowo poznanych indeksów. 

Dostępna tekstowo wersja może brzmieć „0 A, 3 B, 6 A; 1, 2, 4 i 5 nieodczytane. Widok V powtarza każdy widoczny znak trzy razy w celu ilustracji”. Dzięki temu czytelnik nie uznaje powiększenia prezentacji za poszerzenie zebranej informacji. Jeżeli chcemy pokazać hipotetyczną rekonstrukcję R1, wystarczy podpisać ją „jeden możliwy pełny rząd według założenia powtórzenia”. Nie zastępujemy oryginalnego odczytu tym nowym zapisem.

## E. Odrzucenie hipotezy nie oznacza dowodu innej

Maska M zgodna jest zarówno z hipotezą H1, jak i H2. Druga maska J ujawnia wartości B na 1 oraz 4. Hipoteza H1 wymaga A na każdym indeksie, więc nie jest zgodna z J. H2 zawiera B na tych pozycjach i pozostaje zgodna z całością odczytu. Jeżeli z góry ograniczono dopuszczalne pełne rzędy dokładnie do H1 i H2, pozostałą jedyną możliwością jest H2. To warunkowe rozstrzygnięcie ma jednak sens wyłącznie w tym określonym zbiorze dwóch kandydatów.

Bez tego ograniczenia można zaproponować na przykład pełny rząd R: A B A A B A A C C. Sprawdźmy: 0→A, 3→A, 6→A oraz 1→B i 4→B. Są to wszystkie pięć ujawnionych pozycji. R różni się od H2 na pozycjach 2,5,7, a mimo to odczyt M i J jest taki sam. Można stworzyć wiele różnych wariantów. Informacja „H1 odrzucono” nie jest sama w sobie dowodem H2, chyba że podano pełny wykluczający się zestaw rozważanych możliwości. 

Dobre zdanie w raporcie: „Wśród dwóch wskazanych kandydatów po dodaniu J pozostaje H2. Przy braku ograniczenia do tych dwóch kandydatów istnieją również inne pełne rzędy zgodne z odczytem”. Takie zdanie zachowuje zarówno użyteczny wynik porównania, jak i jego granicę.

## F. Tożsamość planszy i zgodność indeksów

| Indeks | A | B | Warunkowe połączenie |
|---:|---|---|---|
| 0 | X | brak | X |
| 1 | brak | O | O |
| 2 | O | brak | O |
| 3 | brak | X | X |
| 4 | X | brak | X |
| 5 | brak | O | O |
| 6 | O | brak | O |
| 7 | brak | X | X |

Pod założeniem wspólnego, niezmiennego rzędu obie maski uzupełniają się do pełnych ośmiu pozycji. Warunkowo połączona lista to X O O X X O O X. Ponieważ indeksy A i B są rozłączne, brak jest powtórzonych miejsc pozwalających sprawdzić zgodność wartości na tej samej pozycji. Pełne pokrycie indeksów nie jest dowodem wspólnego pochodzenia. 

Bez informacji o tożsamości planszy należy przygotować oddzielne zapisy: karta A zawiera cztery wskazane pary indeks–wartość; karta B zawiera cztery inne pary przy nieustalonym identyfikatorze. Współ­tworzenie kompletnego układu jest jedynie możliwością warunkową. Jeżeli identyfikatory okażą się różne, konstrukcja łączyłaby fragmenty dwóch plansz zamiast opisywać jeden odczyt. Nie wprowadzamy dodatkowej hipotezy, która przypisuje zmiany rzędowi, osobie lub źródłu. 

## Samoocena bez punktów

Dla każdej stacji wybierz status „wyjaśniam samodzielnie”, „potrzebuję jeszcze przykładu” lub „pozostaje nierozstrzygnięte”. Nie zliczaj statusów jako oceny człowieka.

| Stacja | Co sprawdzić w rozwiązaniu |
|---|---|
| A | rozróżnienie dwóch kandydatów vs odtworzenie pełnej planszy |
| B | początek maski i indeksy |
| C | zgodność list i sprzeczne pozycje |
| D | widok powiększony i rzeczywisty zapis |
| E | zakres odrzucenia hipotezy |
| F | warunkowe połączenie źródeł |

Podstawa teoretyczna: [MIT OpenCourseWare, Lecture 16](https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/resources/lecture-16-sampling/), wyłącznie ogólna koncepcja reprezentacji. Pełne źródła i ograniczenia w [zadaniu](12_3_praktyka_maska_i_alias.md).

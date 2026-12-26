# 5.4. Klucz: identyczne sumy, różne układy

Poniższe rozwiązania są przykładami rozumowania o prostych fikcyjnych kratkach. Nie zawierają rzeczywistej rekonstrukcji ani instrukcji obrazowania. Nie oceniamy uczestnika, nie przypisujemy znaczenia biologicznego cyfrom i pojedynczym polom. Jeśli znajdziesz inny zgodny układ, zachowaj go i pokaż wszystkie sumy. Wiele zadań ma więcej niż jeden poprawny wariant.

## A. Trzy wiersze z jedną kropką każdy

Trzy poprawne przykłady to:

| Układ | r1 | r2 | r3 |
|---|---|---|---|
| A1 | 1 0 0 | 0 1 0 | 0 0 1 |
| A2 | 0 1 0 | 0 0 1 | 1 0 0 |
| A3 | 0 0 1 | 1 0 0 | 0 1 0 |

W A1 pozycje jedynek to r1c1, r2c2 i r3c3. W A2: r1c2, r2c3, r3c1. W A3: r1c3, r2c1, r3c2. Każdy wiersz oraz każda kolumna ma dokładnie jedną jedynkę, więc wszystkie trzy układy są zgodne z tym samym zestawem sum. Dwa zajęte pola w jednym wierszu naruszyłyby warunek sumy wiersza równej 1. Nie jest to dodatkowa kwestia wyboru geometrii — taka konfiguracja po prostu nie spełnia danych modelowych.

Ile układów istnieje? W pierwszym wierszu wybieramy jedną z trzech kolumn. W drugim możemy wybrać jedną z dwóch niewykorzystanych kolumn. Trzeci wiersz ma już tylko pozostałą kolumnę. Liczba możliwości wynosi 3 × 2 × 1 = 6. Nie trzeba przyjmować żadnej reguły dotyczącej symetrii, sąsiedztwa czy przekątnej. Jeśli wypiszemy dodatkowe trzy układy, okaże się, że nie wszystkie mają jedynki tylko w tej samej kolejności kolumn. 

Zdanie prawdziwe dla wszystkich: „każdy wiersz i każda kolumna zawierają jedną kropkę”. Zdanie dotyczące A1 i niewynikające ze wspólnego podsumowania: „r1c1, r2c2 oraz r3c3 zawierają jedynki”. 

**Feedback:** jeśli podałeś jeden poprawny model, wykazałeś jego zgodność z danymi, ale nie jednoznaczność. Drugi poprawny model jest wystarczającym kontrprzykładem przeciw twierdzeniu o jedynym rozwiązaniu. Własny wybór dwóch lub trzech kandydatów nie oznacza, że pozostałe nie istnieją.

## B. Warunek konieczny i wystarczający

| Model | Suma wierszy | Suma kolumn | Interpretacja |
|---|---:|---:|---|
| B1 | 3 | 3 | możliwy |
| B2 | 4 | 3 | sprzeczne sumy |
| B3 | 3 | 3 | równe sumy, ale niemożliwy |

B1 wymaga dwóch kropek w pierwszym wierszu, jednej w drugim i żadnej w trzecim, przy jednej w każdej kolumnie. Dwa przykładowe układy to pierwszy wiersz [1,1,0] i drugi [0,0,1] albo pierwszy [1,0,1] i drugi [0,1,0]; trzeci zawsze [0,0,0]. Można więc wskazać co najmniej dwa rozwiązania. B2 jest niemożliwy, ponieważ suma wszystkich pól liczona wierszami musi być identyczna z sumą wszystkich pól liczonych kolumnami. Nie możemy osiągnąć równocześnie czterech i trzech kropek w tej samej tablicy. 

B3 jest ciekawszy. Mimo zgodności sum całkowitych w pierwszym wierszu muszą być trzy jedynki, a w pozostałych żadna. Przy trzech kolumnach każda z nich ma wtedy dokładnie jedną jedynkę; podane sumy [2,1,0] nie mogą zostać osiągnięte. Inaczej: żadna kolumna nie może mieć dwóch jedynek, skoro tylko pierwszy wiersz zawiera jedynki. To kontrprzykład dla twierdzenia, że zgodność sum całkowitych wystarcza do istnienia rozwiązania. Równość sum jest konieczna, ale nie wystarczająca. 

**Feedback:** B1 ma niejednoznaczność, a B2 i B3 sprzeczność. Nie używaj tych pojęć zamiennie. Przy niejednoznaczności istnieje kilka zgodnych możliwości, przy sprzeczności nie ma żadnej. Jeżeli nie znalazłeś rozwiązania na pierwszy rzut oka, nie jest to wystarczający dowód niemożliwości; w B2 i B3 potrafimy wskazać konkretną sprzeczność.

## C. Dodatkowa informacja ogranicza warianty

Przy r1c2 = 1 reszta pierwszego wiersza musi być zerowa. Również w pozostałych wierszach kolumna c2 nie może być zajęta, bo jej suma wynosi jeden. Pozostałe jedynki muszą przypaść kolumnom c1 i c3. Możliwe pozostają:

| Wariant | r1 | r2 | r3 |
|---|---|---|---|
| C1 | 0 1 0 | 1 0 0 | 0 0 1 |
| C2 | 0 1 0 | 0 0 1 | 1 0 0 |

Informacja, że są trzy kropki, była już zawarta w sumach i nie rozróżnia wariantów. Gdy dodatkowo znamy r2c1 = 1, pozostaje C1. Gdyby dodatkowy jawny odczyt określał r2c1 = 0, pozostałby C2. Tylko przy warunkach przedstawionych w tym konkretnym zadaniu potrafimy wymienić wyczerpującą listę dwóch możliwości; nie przenosimy tego wyniku na większe lub inaczej zdefiniowane tablice.

Przed drugim odsłonięciem: „r1c2 jest zajęte. Dwa układy pozostają zgodne z sumami; liczba całkowita kropek nie rozstrzyga wyboru”. Po drugim odsłonięciu: „Przy r2c1 = 1 spośród dwóch zgodnych kandydatów pozostaje C1”. 

**Feedback:** kiedy otrzymasz nową kartę z informacją, zapytaj, czy wyklucza któryś wcześniej możliwy wariant. Nowy numer dokumentu, inny układ graficzny lub powtórzenie wspólnej sumy nie muszą dostarczać dodatkowego ograniczenia. Nie zamieniaj warunkowej informacji o jednym polu w bezwarunkowy opis całej tablicy, jeśli lista kandydatów nie została wyczerpana.

## D. Nieznane pola i identyfikatory sum

D1:

| Wiersz | c1 | c2 | c3 | Suma |
|---|---:|---:|---:|---:|
| r1 | 1 | 0 | 1 | 2 |
| r2 | 0 | 1 | 0 | 1 |
| Suma | 1 | 1 | 1 | 3 |

D2 ma w pierwszym wierszu dwie jawne jedynki i jedno nieujawnione pole. Suma może wynosić 2 lub 3. W drugim wierszu znajduje się jedna jawna jedynka i dwa nieujawnione pola, więc suma może wynosić 1, 2 lub 3. Całkowita liczba ujawnionych jedynek to 3; maksymalnie sześć pól może być zajętych, jeśli wszystkie niewiadome otrzymają 1. Nie wiemy, jaki jest konkretny stan D2 na podstawie samego fragmentu. Jeżeli informacja dodatkowa potwierdzi, że D2 to dokładny fragment tej samej D1 bez zmian, można powiązać ukryte pola z wcześniej udostępnioną pełną kartą; zadanie wymaga jednak odróżnienia tego dodatkowego warunku od wiedzy pochodzącej wyłącznie z fragmentu. 

D3 zawiera sumy [1,2], jeśli przestawiono wiersze odwrotnie niż w D1. Porównanie odpowiadających sum wymaga oryginalnych identyfikatorów wierszy, informacji o ich permutacji i identycznej definicji zakresu. Kolumnom bez identyfikatorów nie przypisujemy domyślnej kolejności. W przypadku równych sum [1,1,1] brak kolejności może pozostać niewidoczny liczbowo, ale nie staje się przez to nieistotny, jeżeli porównujemy położenia znaków.

**Feedback:** zastąpienie ? liczbą 0 dałoby jedną możliwą wersję D2, nie uzasadniony wynik. Zachowaj przedziały możliwości i opis źródła wiedzy. Nie traktuj przestawienia etykiet jako zmiany zawartości, dopóki relacja między wersjami nie jest znana. Odczyty muszą zostać powiązane z odpowiednimi wierszami i kolumnami.

## E. Informacja przestrzenna

E1 ma sumy wierszy [2,1,0] i kolumn [1,1,1], łącznie 3. E2 ma te same sumy wierszy i kolumn oraz liczbę całkowitą. W E1 sąsiadują przez wspólną krawędź jedynki r1c1 i r1c2. Trzecia jedynka r2c3 styka się z r1c2 jedynie po przekątnej, więc nie liczymy tej pary. Nie ma innych par krawędziowych. W E2 jedynki r1c1 i r1c3 są rozdzielone pustym polem; r2c2 styka się z nimi tylko przez narożniki. Liczba par sąsiadujących wspólną krawędzią wynosi w E1 jeden, a w E2 zero. 

| Wariant | Wiersze | Kolumny | Liczba jedynek | Pary krawędziowe |
|---|---|---|---:|---:|
| E1 | 2,1,0 | 1,1,1 | 3 | 1 |
| E2 | 2,1,0 | 1,1,1 | 3 | 0 |

Sumy zachowują liczność w każdym wierszu i kolumnie, ale w tym przykładzie nie rozstrzygają liczby sąsiadujących par. Zmiana reguły sąsiedztwa na dopuszczającą narożniki zmieniłaby liczby; w zadaniu jednak reguła jest jawnie określona, więc nie wolno jej modyfikować w trakcie porównania. 

**Feedback:** pokaż konkretne pary na kratce, zamiast używać niejasnego określenia „blisko siebie”. To, że wartości zbiorcze są identyczne, nie jest dowodem zachowania wszystkich relacji przestrzennych. Z drugiej strony różnica relacji nie oznacza, że różnią się podane sumy. Nie przenosimy tego rozumowania na rozpoznawanie struktur anatomicznych; dotyczy tylko sąsiedztwa kwadratów na papierze.

## F. Korekta raportu i jawny zakres

Poprawiony tekst: „Przedstawiono jeden układ zgodny z podanymi sumami. Drugi odrębny układ posiada te same sumy, więc na podstawie dostępnych danych nie potwierdzono jednoznaczności. Pole dodatkowe nie zostało ujawnione. Jeżeli otrzymamy odczyt tego pola, możemy sprawdzić, które warianty pozostaną zgodne z pełnym zestawem danych. Prezentacja jednego zgodnego kandydata nie jest dowodem, że to jedyny kandydat”. 

Trzy warstwy: (1) potwierdzono istnienie co najmniej dwóch układów; (2) brakuje dodatkowej informacji, więc nie wykluczamy żadnego z tych dwóch na podstawie nieujawnionego pola; (3) dalsze zawężenie jest warunkowe i może pozostawić więcej niż jeden układ. Jeśli nowa informacja sprzeciwiałaby się obu dotychczasowym kandydatom, należałoby wziąć pod uwagę sprzeczność całego modelu albo istnienie innych kandydatów, których nie wymieniono. Nie wolno wybierać wcześniejszego wariantu tylko dlatego, że był już przedstawiony na kolorowej ilustracji. 

**Feedback:** precyzyjne ograniczenie ma wartość merytoryczną. Nie stosuj napisu „jedyny”, „potwierdzony” lub „zrekonstruowany” tam, gdzie model wykazuje jedynie zgodność przykładu z sumami. Nie wnioskujemy o rzeczywistym sprzęcie, jakości obrazu lub wynikach medycznych. To niezależne ćwiczenie logiczne, a nie interpretacja lekarska.

## Rubryka samodoskonalenia (bez punktów)

| Warsztat | Gotowe | Do uzupełnienia | Wróć do przykładu |
|---|---|---|---|
| A | Kilka układów i pełne sumy | Niepełna liczba możliwości | Jeden układ jako jedyny |
| B | Dwa rodzaje sprzeczności rozpoznane | Brak uzasadnienia jednego | Równe sumy jako gwarancja |
| C | Dwa warianty i niezależne ograniczenie | Brak jednego wariantu | Nowa kopia jako nowa informacja |
| D | Zakres sum i identyfikatory jawne | Brak jednej granicy | ? jako 0 |
| E | Sumy i pary krawędziowe rozdzielone | Jedna para pominięta | Sumy jako pełna geometria |
| F | Potwierdzone fakty, brak i warunek osobno | Nieprecyzyjna granica | Twierdzenie o wyłączności |

Zachowaj pierwsze rozwiązanie oraz poprawkę. Napisz jedno zdanie, które chcesz doprecyzować w przyszłym raporcie matematycznym. Nie otrzymujesz punktów ani progu zaliczenia; rezultatem jest lepsze rozróżnianie informacji zbiorczej i jednoznaczności. [Powrót do zadań](5_4_praktyka_sumy_i_niejednoznacznosc.md) · [Pytania samosprawdzenia](5_4_praktyka_sumy_i_niejednoznacznosc_samosprawdzenie.md).
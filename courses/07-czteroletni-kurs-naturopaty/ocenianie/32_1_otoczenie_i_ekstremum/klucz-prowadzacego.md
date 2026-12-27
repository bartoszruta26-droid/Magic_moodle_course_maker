# 32.1. Klucz prowadzącego — punkt stacjonarny i otoczenie

Dokument przeznaczony do sprawdzania rozumowania w modelach matematycznych z wydrukowanymi danymi. Nie służy do oceny zdrowia, mechaniki ciała, sprawności lub kompetencji klinicznych. Wszystkie wartości funkcji są umowne i nie opisują urządzeń ani pomiarów. Oceniamy wyłącznie rozwiązania przedstawionych pięciu stacji.

## 🔑 Stacja 1

| Model | V(−1) wobec V(0) | V(1) wobec V(0) | Lokalny opis |
|---|---|---|---|
| B1 | większa | większa | ścisłe minimum dyskretne |
| B2 | mniejsza | mniejsza | ścisłe maksimum dyskretne |
| B3 | równa | równa | płaski fragment w danych |
| B4 | mniejsza | większa | brak ekstremum dyskretnego |

Wartość V(0) równa 3 występuje we wszystkich czterech wierszach. W szczególności nie jest ona wyróżnikiem rodzaju otoczenia. Predykat S zachodzi w B3, bo oba sąsiednie pola wynoszą 3. W innych wierszach są różne. Gdyby utworzyć pomocnicze tabele o trzech wartościach 4,3,4 i 2,3,2, to w obu S byłoby prawdziwe, ale typy ekstremów różne. To kontrprzykład do zdania, że równa wartość dwóch sąsiadów zawsze oznacza minimum albo stały fragment.

Poprawiony opis: „Wartość centralna wynosi 3. Aby określić jej lokalną relację do innych wartości, porównujemy ją z obiema sąsiednimi kolumnami. Nie określono funkcji poza nimi ani pochodnej.” Dopuszczalne jest uzasadnienie odnoszące się do całej pięcioelementowej tablicy, pod warunkiem że jasno odróżnia jej zakres od dziedziny ciągłej. Uczestnik nie może uznać znaku liczby, jej wysokości ani symetrii dwóch kolumn za samodzielny dowód stacjonarności. To dyskretna informacja, nie kalkulacja pochodnej. Jeżeli w opisie występuje „stabilność”, należy wymagać zastrzeżenia, że odnosi się tylko do analogii definicyjnej, nie do zbadanego rzeczywistego układu.

## 🔑 Stacja 2

| Model | V(−1) | V(0) | V(1) | V(−1/2) | V(1/2) |
|---|---:|---:|---:|---:|---:|
| C1 | 1 | 0 | 1 | 1/4 | 1/4 |
| C2 | −1 | 0 | −1 | −1/4 | −1/4 |
| C3 | 0 | 0 | 0 | 0 | 0 |
| C4 | −1 | 0 | 1 | −1/8 | 1/8 |

Pochodne wynoszą odpowiednio: 2x, −2x, 0, 3x². W każdym przypadku ich wartość w 0 wynosi zero. Funkcja C1 ma ścisłe minimum lokalne, bo kwadrat każdej liczby niezerowej jest dodatni. Funkcja C2 ma ścisłe maksimum lokalne, bo ujemny kwadrat jest ujemny dla każdej liczby niezerowej. Funkcja C3 jest stała, więc posiada minimum i maksimum w sensie nieścisłym w każdym punkcie, ale nie ma ścisłego minimum ani ścisłego maksimum. Odpowiedź „płaski fragment” zgodnie z konwencją zadania jest najczytelniejsza. C4 ma wartości ujemne po lewej i dodatnie po prawej dowolnie blisko zera, dlatego nie ma tam lokalnego ekstremum.

Nie należy utożsamiać stacjonarności z płaskim odcinkiem, gdyż C1 oraz C2 są kontrprzykładami. W C4 pochodna zeruje się, mimo iż funkcja zmienia znak. Sam warunek stacjonarności jest wspólny dla różnych kształtów. W modelu fizycznym interpretowanie go wymaga dodatkowych założeń, które nie są przedmiotem zadania. Ważne jest, aby uczestnik nie dokonywał ekstrapolacji z kilku punktów, lecz powołał się na znany znak odpowiedniego wzoru w całym otoczeniu.

## 🔑 Stacja 3

| Model | V′ | V″ | V(0) | V(−1/2) | V(1/2) |
|---|---|---|---:|---:|---:|
| D1 | 4x³ | 12x² | 0 | 1/16 | 1/16 |
| D2 | −4x³ | −12x² | 0 | −1/16 | −1/16 |
| D3 | 5x⁴ | 20x³ | 0 | −1/32 | 1/32 |
| D4 | 0 | 0 | 2 | 2 | 2 |

Obie pochodne w zerze są we wszystkich wierszach zerowe. D1 osiąga ścisłe minimum lokalne w zerze, bo czwarta potęga liczby niezerowej jest dodatnia; D2 osiąga ścisłe maksimum lokalne, bo jej wartość jest ujemna. D3 nie ma ekstremum w zerze, ponieważ piąta potęga zachowuje znak argumentu. D4 jest stała na całej dziedzinie. Jej wysokość centralna wynosi 2, ale nie decyduje o stałości: wynika ona z tego, że wzór przyjmuje tę samą wartość dla wszystkich argumentów.

Gdy pierwsza pochodna w punkcie gładkiej funkcji wynosi zero i druga jest dodatnia, przy zwykłych założeniach kryterium drugiej pochodnej stwierdzamy lokalne minimum; przy ujemnej lokalne maksimum. Gdy druga jest zerowa, to kryterium nie rozstrzyga. Nie jest ono wtedy „prawie spełnione” ani nie mówi, że funkcja jest stała. Wszystkie cztery modele dostarczają odmiennych wyników przy tym samym zerowaniu pochodnych. Weryfikacji podlega uzasadnienie oparte na definicji, nie tylko wpisanie nazwy.

## 🔑 Stacja 4

Dla E1 ścisłe minima lokalne z dwustronnym sąsiedztwem to −2 (wartość 1 przy sąsiadach 4 i 5) oraz 2 (wartość 3 przy sąsiadach 6 i 7). Najmniejsza wartość całej tabeli to 1 w punkcie −2. Punkt 2 jest zatem minimum lokalnym, lecz nie globalnym w tabeli. Dla E2 minima lokalne to −2 i 2, obydwa z wartością 3. Są też minimami globalnymi dyskretnej tabeli. Maksimum lokalne obu tabel wśród punktów wewnętrznych znajduje się przy 0, wartość 8.

Nowa wersja E2 z dodaną kolumną x=4, V=0 ma najmniejszą wartość 0 w tym nowym punkcie. Dotychczasowe minima lokalne −2 i 2 pozostają lokalne zgodnie z definicją sąsiadów. Nie są już minimami globalnymi rozszerzonego katalogu. Zmiana zakresu opisu nie zmieniła wcześniejszej liczby 3 na inną liczbę. W notatce należy wymienić wersje tabeli i nie mieszać pierwszego wniosku z drugim. Nie podano pełnej funkcji w rzeczywistej dziedzinie, więc nie twierdzimy, że nowy punkt jest ścisłym minimum ciągłym lub że jest to ostatni możliwy punkt.

## 🔑 Stacja 5

F1 i F3 w obu punktach −1 oraz 1 dają wartość 1. F2 w tych punktach daje 2−1=1. Wszystkie trzy w punkcie 0 mają wartość 0. Dodatkowe wartości F1(−1/2) = F1(1/2) = 1/4. Dla F2 wynik to 2 × 1/16 − 1/4 = −1/8, dla F3 = 1/16. Wzory F1 i F3 mają wartości dodatnie dla niezerowych x, więc w zerze mają ścisłe minima lokalne. F2 można zapisać jako x²(2x²−1). Kiedy 0 < |x| < 1/2, pierwszy czynnik jest dodatni, a drugi ujemny. Otrzymujemy zatem V(x) < 0 = V(0). Wykazano ścisłe maksimum lokalne F2 w zerze mimo dyskretnego minimum przy porównaniu wyłącznie trzech pierwotnych kolumn.

Pochodne F1′=2x, F2′=8x³−2x, F3′=4x³, więc wszystkie trzy w 0 mają wartość 0. Pierwotne dane pozostają prawdziwe. Zmiana opisu wynika z dodania informacji o funkcji pomiędzy kolumnami. Warto podkreślić, że F1 i F3 różnią się wartościami w 1/2 mimo zgodności typu lokalnego kształtu: nazwa ekstremum nie identyfikuje dokładnej funkcji. Dobry raport brzmi: „Wydruk punktów −1, 0, 1 wykazuje dyskretne minimum w 0 dla wszystkich trzech modeli. Po uwzględnieniu pełnego wzoru F2 widzimy ścisłe maksimum lokalne; nie odrzucamy wcześniejszych trzech liczb, tylko zmieniamy zakres opisu.” Nie przypisujemy temu rozumowaniu wyniku medycznego.

## 🧭 Rubryka oceniania — 12 punktów

- **2 pkt:** poprawna klasyfikacja czterech wierszy B oraz kontrprzykład równości sąsiadów.
- **2 pkt:** prawidłowe wartości i pochodne C oraz typy lokalne oparte na wzorach.
- **2 pkt:** prawidłowe pochodne D oraz wyjaśnienie nierozstrzygającej zerowej drugiej pochodnej.
- **2 pkt:** wszystkie lokalne i globalne minima E1/E2.
- **2 pkt:** prawidłowa analiza rozszerzenia E2 oraz odróżnienie zakresu i wersji.
- **2 pkt:** prawidłowy kontrprzykład F2, znak otoczenia i raport rozróżniający dyskretną i ciągłą dziedzinę.

Przy każdej pozycji przyznaj jeden punkt za poprawne obliczenie lub klasyfikację i jeden za uzasadnienie. Nie ustalamy progu zaliczenia kursu. Dopuszczalne są równoważne opisy słowne, o ile nie mieszają zakresów i nie przypisują modelowi realnych znaczeń. Odpowiedź bez obliczeń lub argumentu nie otrzymuje punktu za uzasadnienie. [Bank GIFT](../../question-bank/32_1.gift) zawiera dwanaście pytań z feedbackiem, niezależnych od H5P służącego praktyce formującej.

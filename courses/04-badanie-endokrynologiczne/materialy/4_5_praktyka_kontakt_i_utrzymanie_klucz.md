# 4.5 · Klucz: kontakt i utrzymanie

Klucz do samodzielnych, nieocenianych kart papierowych. Wszystkie karty i historie fikcyjne. Nie jest to instrukcja laboratoryjna, metoda rozpoznania ani eksperyment z materiałami biologicznymi. [Karta ćwiczeń](4_5_praktyka_kontakt_i_utrzymanie.md) · [Infografika](4_5_praktyka_kontakt_i_utrzymanie.svg) · [H5P](../h5p/4_5_praktyka_kontakt_i_utrzymanie.h5p).
Źródło terminologii: [Molecular Biology of the Cell, B Cells and Antibodies](https://www.ncbi.nlm.nih.gov/books/NBK26884/) oraz [NLM MeSH, Antibody Affinity](https://www.ncbi.nlm.nih.gov/mesh/68000915). Szczegóły multimediów, licencji i granic analogii podano w karcie uczestnika.

## ✅ Rozwiązania i feedback

### 1. Możliwość i realizacja

| Karta | Dostępne pola | Bieżące połączenia | Stan |
|---|---:|---:|---|
| K1 | 1 | 1 | U |
| K2 | 2 | 1 | U |
| K3 | 2 | 2 | U |
| K4 | 3 | 0 | O |
| K5 | 3 | 2 | U |
| K6 | 3 | 1 | U |

K1 i K2 mają po jednym połączeniu, lecz różną liczbę dostępnych pól. K2 i K3 mają dwa dostępne pola, lecz odpowiednio jedno i dwa połączenia. K2 po zmianie B z 0 na X staje się kartą z jednym dostępnym polem i jednym połączeniem. Liczba bieżących połączeń oraz stan całej karty nie zmieniają się, liczba dostępnych pól maleje z dwóch do jednego. K4 ma trzy dostępne pola, lecz wszystkie są zerowe, więc jest odłączona na mocy reguły modelu. Żadne z tych oznaczeń nie opisuje siły kontaktu. W szczególności nie możemy twierdzić, że zaangażowanie dodatkowego potencjalnego pola zmieniłoby tę siłę, ponieważ nie ma żadnych informacji o właściwościach fizycznych.

### 2. Rozłączenia pól i całej karty

| Historia | Stany kart | Rozłączenia pól | Nowe połączenia | U do O |
|---|---|---:|---:|---:|
| P | U,U,O,U | 2 | 1 | 1 |
| Q | U,O,U,O | 2 | 1 | 2 |

P: przejście t1–t2 rozłącza A, t2–t3 rozłącza B, t3–t4 łączy A. Q: t1–t2 rozłącza A, t2–t3 łączy B, t3–t4 rozłącza B. Liczby pojedynczych rozłączeń i nowych połączeń są jednakowe, ale Q ma dwa przejścia całej karty do O, podczas gdy P ma jedno. P kończy w U, Q w O. Nie jest to dowód, że jedno z pól ma inną siłę ani że określony obiekt ma inną właściwość biologiczną. Podane historie opisują jedynie sekwencje gotowych kodów. Poprawny podpis: P i Q mają po dwa rozłączenia pól i po jednym nowym połączeniu. Ich historie stanów całej karty różnią się, w tym stan końcowy.

### 3. Zliczanie połączeń

R i S mają po osiem dostępnych pól i po cztery bieżące połączenia. R ma dwie utrzymane karty, obie dwupunktowe; żadnej jednopunktowej. S ma cztery utrzymane karty, wszystkie jednopunktowe, zero dwupunktowych. Trzeci katalog może zawierać 11, 10, 01, 00. Ma wtedy cztery połączenia, trzy utrzymane karty, trzy różne stany wśród utrzymanych. Katalog jednej utrzymanej karty przy czterech połączeniach jest niemożliwy: pojedyncza karta ma najwyżej dwa dostępne pola. Jest to ograniczenie umownie przyjętej liczby pól, nie wynik z fizyki. Dla trzech możliwych rozkładów stała liczba kontaktów w zbiorze nie odpowiada liczbie obiektów utrzymanych. Odpowiedź nie powinna utożsamiać sumy kontaktów z całkowitą awidnością w sensie biologicznym. Odmienny sposób grupowania tych samych czterech połączeń nie mówi nic o indywidualnych właściwościach kontaktu.

### 4. Stan końcowy i historia

T: U,U,U,U. V: U,O,U,U. T ma dwa rozłączenia: t1–t2 A, t2–t3 B; i dwa połączenia: t2–t3 A, t3–t4 B. V ma dwa rozłączenia w przejściu t1–t2 oraz dwa połączenia, pierwsze A, drugie B. Obie historie mają identyczne końce i tę samą liczbę zapisanych zmian pól. V zawiera jeden odnotowany stan całkowitego odłączenia, T żadnego. Między drugim i trzecim wierszem T może jednak zachodzić 01 → 00 → 10, co oznacza krótkie odłączenie w ramach umownej historii, albo 01 → 11 → 10, kiedy co najmniej jedno połączenie nadal istnieje. Oba uzupełnienia są zgodne z zapisanymi punktami; nie rozstrzygamy, które wystąpiło. Wolno powiedzieć, że w żadnym zapisanym wierszu T nie ma stanu 00, nie wolno twierdzić, że karta T nigdy nie była odłączona. Nie opisujemy czasu trwania zdarzeń ani dynamiki rzeczywistej cząsteczki.

### 5. Niewiadome pole

| Karta | Dostępne pola | Zakres aktywnych połączeń | Stan |
|---|---:|---:|---|
| N1 | 2 | 1–2 | U |
| N2 | 2 | 0–1 | ? |
| N3 | 3 | 0–1 | ? |
| N4 | 2 | 0–2 | ? |
| N5 | 1 | 0 | O |
| N6 | 3 | 1–2 | U |

N1 i N6 są utrzymane niezależnie od uzupełnienia, N2 może mieć (0,0,X) lub (0,1,X), a wtedy stan O lub U. Także N3 i N4 pozostają nierozstrzygnięte. Granice liczby utrzymanych kart to 2 i 5. Dolna konstrukcja: N1=(1,0,X), N2=(0,0,X), N3=(0,0,0), N4=(0,0,X), N5=(0,X,X), N6=(1,0,0). Górna konstrukcja może zachować N1 i N6 bez zmian, a w N2 wpisy (0,1,X), N3=(0,0,1), N4=(1,0,X); N5 pozostaje O. Nie trzeba uzyskiwać maksymalnej liczby wszystkich połączeń, aby osiągnąć maksymalną liczbę utrzymanych kart. X oznacza brak dostępnego pola, zero istniejące pole bez połączenia, znak zapytania brak wiedzy o polu dostępnym. X nie jest odnotowanym rozłączeniem.

### 6. Od papierowego modelu do pojęcia

K2 obala pierwsze zdanie: dwa pola i jedno połączenie. Drugie zdanie nie wynika z żadnej tablicy, ponieważ nigdzie nie zdefiniowano fizycznej siły kontaktu. Historia V obala trzecie zdanie. R i S (stacja 3) pokazują, że równa liczba kontaktów nie wyznacza nawet liczby utrzymanych obiektów. O czwartej tezie dotyczącej rzeczywistej awidności nie rozstrzygamy na podstawie modelu; podręcznik odróżnia własności pojedynczych kontaktów, ich dostępność i organizację całego układu.

Początkowa karta potrójna może mieć (1,1,0). Historia pierwsza: 110 → 010 → 000. Dwa rozłączenia, koniec O. Historia druga: 110 → 010 → 011 → 001. Dwa rozłączenia, jedno nowe połączenie, koniec U. Obie zachowują trzy dostępne pola i identyczny stan początkowy. Podpis: „Liczba potencjalnych pól nie ustala aktualnej liczby połączeń. Poszczególny kontakt nie jest stanem całej karty. Utrzymanie obiektu może przetrwać rozłączenie jednego pola, lecz stan końcowy nie ustala historii. Powinowactwo i awidność są odrębnymi pojęciami immunologicznymi, których nie obliczamy z papierowych kodów”. Nie ustalono aktywności biologicznej, jakości rzeczywistego oznaczenia, rozpoznania ani postępowania.

## 📋 Rubryka samokontroli

Nie jest skalą kliniczną, oceną Moodle ani potwierdzeniem uprawnień. Każda stacja: 2 punkty za kompletne obliczenia oraz uzasadnione rozróżnienia, 1 za częściowe rozwiązanie lub brak wyjaśnienia, 0 za pominięcie albo pomylenie pól. Łącznie 12 dobrowolnych punktów, bez progu kwalifikacyjnego.

| Stacja | Kryterium dwóch punktów |
|---|---|
| 1 | Dostępność, kontakt i stan całej karty oddzielnie |
| 2 | Pojedyncze zmiany, przejścia U/O, stan końcowy |
| 3 | Liczba połączeń i utrzymanych kart, granica modelu |
| 4 | Historia i stan końcowy, dwa możliwe uzupełnienia |
| 5 | X, zero i ?, kompletne katalogi skrajne |
| 6 | Korekta czterech twierdzeń, dwie własne historie i granica analogii |

Jeżeli pomylono liczbę pól z aktualną liczbą połączeń, wróć do K2. Gdy stan końcowy został potraktowany jako cała historia, porównaj T i V oraz dwa możliwe uzupełnienia T. Jeśli odpowiedź opisuje prawdziwość wyniku medycznego, zastąp ją wyraźnie ograniczonym wnioskiem o fikcyjnym modelu.

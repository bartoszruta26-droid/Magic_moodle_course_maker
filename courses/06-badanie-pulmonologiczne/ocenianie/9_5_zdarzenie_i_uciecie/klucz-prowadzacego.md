# 9.5 — Klucz i rubryka: zdarzenie i ucięcie

Zadanie dotyczy wyłącznie fikcyjnych papierowych opisów stanu katalogu. Nie przedstawia czasu do zdarzenia zdrowotnego ani danych osób. Oceniaj umiejętność zachowania informacji o czasie i statusie, a nie umiejętność szacowania parametrów statystycznych. Uczestnik może stosować własne równoważne oznaczenia, jeśli wyjaśni ich znaczenie.

## A. Ten sam dzień, różny status

| Karta | Indeks ostatniej informacji | Status |
|---|---:|---|
| A1 | 2 | dokładne E |
| A2 | 2 | ucięcie bez E |
| A3 | 6 | dokładne E |
| A4 | 6 | ucięcie bez E |

A1 i A2 mają ostatnią informację w dniu 2, A3 i A4 w dniu 6. W obu parach pierwsza karta zawiera moment zdarzenia, druga informację o braku zdarzenia do określonej granicy. Jeśli przepiszemy tylko liczby, nie będzie możliwe odtworzenie tego rozróżnienia. 

Wszystkie cztery karty mają znany status do dnia 2: A1 ma E, A2, A3, A4 nie mają jeszcze E. W A3 dokładny pierwszy moment E to dzień 6, więc znamy brak wcześniejszego pierwszego E. Do dnia 6 A1 i A3 mają potwierdzone E, A4 nadal nie ma E, a dalszy status A2 jest nieustalony. Nawet przy równych indeksach ostatniego zapisu nie można ustanowić jednakowych momentów zdarzenia. 

| Dzień | E potwierdzone do dnia włącznie | bez E | nieustalone |
|---|---:|---:|---:|
| 2 | 1 | 3 | 0 |
| 6 | 2 | 1 | 1 |

Punkt pierwszy za poprawne rozróżnienie obu statusów na wszystkich kartach, punkt drugi za poprawne podsumowania i wyjaśnienie utraty informacji. Jeżeli uczestnik opisał A2 jako „E w dniu 2”, pomylił granicę obserwacji z momentem pierwszego zdarzenia. Jeśli napisał „A2 nigdy nie będzie miała E”, również przekroczył dostępny zakres.

## B. Czas obserwacji a czas do E

Rachunek (1+3+4+6)/4 daje 14/4=3,5. Opisuje średnią ostatnich znanych indeksów w czterech kartach. Nie jest średnim czasem do E, gdyż dla B3 oraz B4 nie znamy momentu wystąpienia. Średnia dwóch zaobserwowanych dokładnych czasów E wynosi (1+3)/2=2, ale obejmuje tylko karty B1 i B2. Nie można automatycznie rozciągać jej na cały katalog, gdyż pozostałe karty nie są losowo brakującymi liczbami; zawierają informację, że zdarzenie nie nastąpiło do określonego końca.

Przykładowy kompletny hipotetyczny katalog B* zakłada B3=5 i B4=7. Średnia dokładnych czasów wyniosłaby (1+3+5+7)/4=4. Inny B** zakłada B3=9, B4=11, średnia (1+3+9+11)/4=6. Obie możliwości są zgodne z tym, że B3 nie miała E do dnia 4, a B4 do dnia 6. Nie są to dane rzeczywiste, więc nie należy traktować tych dwóch wartości jak granic rzeczywistego średniego czasu. Można tworzyć jeszcze inne kompatybilne uzupełnienia. Jeśli zdarzenie dla części kart nigdy nie nastąpiłoby, średnia skończonych czasów do E takich kart wymagałaby dodatkowej umowy.

Kryteria: poprawne obliczenie i rozróżnienie dwóch średnich (1 punkt); poprawne, jawnie hipotetyczne kompletne katalogi wraz z wyjaśnieniem (1 punkt). Błędem jest dopisanie jednego z katalogów do oryginalnego zapisu bez oznaczenia alternatywy.

## C. Brak zapisu i przedział

| Karta | Rodzaj informacji | Treść |
|---|---|---|
| C1 | E w przedziale | po dniu 2 do dnia 5 |
| C2 | prawostronne ucięcie | brak E do dnia 5 |
| C3 | nieustalone | brak zapisu |
| C4 | dokładny moment | E w dniu 5 |

W C1 dopuszczalne pierwsze indeksy E to 3, 4, albo 5. Zdarzenie jest zarejestrowane jako obecne w dniu 5 i w modelu nieodwracalnym wiemy, że pojawiło się w jednym z tych indeksów. Dzień, w którym odczytano obecność E, nie musi być dniem pierwszego zdarzenia. W C4 założono natomiast pełną wcześniejszą historię braku E oraz dokładny zapis pierwszego momentu, stąd ten moment jest ustalony.

C2: „brak E do 5 włącznie, dalsza obserwacja zakończona”. C3: „nie ma zapisu określającego zakres lub status, nie można ustalić końca znanej obserwacji”. W pierwszym przypadku posiadamy część informacji, w drugim nie. Nie wpisuj C3 jako ucięcia w dniu zero, chyba że podano rzeczywistą obserwację braku E w dniu zero, co nie ma miejsca w treści zadania. 

Kryteria: poprawna klasyfikacja czterech kart (1 punkt); dopuszczalne indeksy C1 i wyjaśnienie różnic między C1/C4 i C2/C3 (1 punkt). Jeżeli uczestnik wybierze jeden indeks C1 i uzna go za ustalony, wyjaśnij różnicę między możliwością i dowodem.

## D. Nierówny czas obserwacji

| Katalog i dzień | E potwierdzone | bez E potwierdzone | nieustalone |
|---|---:|---:|---:|
| D, dzień 3 | 2 | 2 | 0 |
| W, dzień 3 | 2 | 2 | 0 |
| D, dzień 6 | 2 | 2 | 0 |
| W, dzień 6 | 2 | 0 | 2 |

W obu katalogach dokładnie dwie karty miały E do dnia 3. W dniu 6 D ma potwierdzone E dla dwóch kart i potwierdzony brak E dla dwóch pozostałych. W ma dwa potwierdzone E, ale dla pozostałych kart zapisy skończyły się w dniu 3. Nie znamy ich statusu w dniu 6. W podsumowaniu zachowujemy tę różnicę, nawet jeśli liczba obserwowanych E jest jednakowa.

Możliwa dalsza historia W zawiera pierwsze E w obu wcześniej uciętych kartach w dniach 4 i 5. Po hipotetycznym rozszerzeniu rejestru wszystkie cztery karty W miałyby E do dnia 6. Inna dopuszczalna historia pozostawia obie bez E do dnia 6. Wtedy W miałby taki sam status jak D w dniu 6. Obu możliwości nie można rozstrzygnąć na podstawie dostępnych kart. Nie przypisujemy im żadnych prawdopodobieństw. Ten wniosek dotyczy zakresu informacji w konkretnym zadaniu, nie metod porównywania skuteczności czegokolwiek. 

Kryteria: poprawna tabela z rozróżnieniem statusów (1 punkt); poprawne wskazanie ograniczenia i kompatybilna alternatywa W (1 punkt). Jeżeli uczestnik zapisze cztery zdarzenia E w W jako wartość ustaloną, popraw język na „mogłyby wystąpić”.

## E. Inne zdarzenie

| Katalog | Definicja | Indeks | Status |
|---|---|---:|---|
| P | opis zakończony | 4 | pierwsze E |
| Q | opis rozpoczęty | 4 | dokładne inne zdarzenie |
| R | opis zakończony | 4 | brak E do 4, ucięcie jeśli obserwacja się kończy |

P i R dotyczą tej samej definicji, lecz P rejestruje zdarzenie, R jego brak do określonego dnia. Q przedstawia inne zdarzenie. Zbieżność indeksów nie czyni ich równoważnymi. Nie ma informacji o pierwszym momencie rozpoczęcia w P lub R. Przykład dwóch zgodnych historii P: w P* opis rozpoczęto w dniu 1, zakończono w dniu 4; w P** rozpoczęto w dniu 2, zakończono w dniu 4. Oba przykłady zachowują fakt podany w zadaniu. Dla R dopuszczalne jest rozpoczęcie w dniu 1 lub 3 i brak zakończenia do dnia 4. Nie interpretujemy początku rejestracji jako momentu rozpoczęcia opisu.

Status R jest opisany jako brak pieczątki do dnia 4. Jeśli ten moment stanowi koniec dostępnej obserwacji, można mówić o ucięciu prawostronnym. Jeśli rejestr jest dostępny dalej, potrzebny jest późniejszy zakres, dlatego etykietę ucięcia warto zapisać z tym warunkiem. 

Kryteria: poprawny opis definicji i statusu trzech kart (1 punkt); dwie zgodne alternatywy oraz ograniczenie wnioskowania o rozpoczęciu (1 punkt).

## F. Odbiorca skrótu

| Dzień | potwierdzone E | potwierdzony brak E | nieustalone |
|---|---:|---:|---:|
| 3 | 1 | 3 | 1 |
| 6 | 3 | 1 | 1 |

W dniu 3 S1 ma E, S2 i S3 nie miały jeszcze swojego pierwszego E, S5 jest obserwowana bez E do dnia 6, natomiast S4 nie ma zapisu po dniu 2. W dniu 6 trzy karty S1–S3 mają E, S5 nadal nie ma E, S4 jest nieustalona. Karta S4 nie jest potwierdzonym brakiem E w dniu 6; jest potwierdzonym brakiem E do dnia 2. 

Poprawiona notatka: „W całej dostępnej historii E odnotowano na trzech kartach. Dla wspólnego indeksu 6 są trzy potwierdzone E, jeden potwierdzony brak E oraz jeden nieustalony status. Dwie karty zakończyły obserwację bez zdarzenia, lecz nie nastąpiło to obie na wspólnym dniu, a późniejszy stan pozostaje poza zakresem informacji”. Nagłówek powinien zawierać definicję analizowanego E, zakres dat i sposób traktowania zakończeń bez zdarzenia. Nie zastępuj nieznanego wyniku słowem „nigdy”.

Kryteria: prawidłowe wspólne podsumowanie dni 3 i 6 (1 punkt); poprawiony skrót z jawnie zachowanymi granicami (1 punkt).

## Rubryka

Każde kryterium maksymalnie 1 punkt za rozpoznanie właściwej informacji i uzasadnienie. Razem maksymalnie 12 punktów. Bank GIFT stanowi odrębny element teoretyczny. Nie ustalamy progów zaliczenia ani nie oceniamy na tej podstawie kompetencji klinicznych.

| Stacja | Kryterium pierwsze | Kryterium drugie | Punkty |
|---|---|---|---:|
| A | status | wspólny czas i uzasadnienie | 2 |
| B | dwie średnie | kontrprzykłady | 2 |
| C | rozpoznanie typów | przedział i granice | 2 |
| D | wspólne dni | alternatywa i ograniczenie | 2 |
| E | definicje E | oddzielne zdarzenie i alternatywy | 2 |
| F | podsumowania | jawny zakres | 2 |

Przykład feedback: jeżeli uczestnik w D poda „W ma dwa zdarzenia do dnia 6” bez wskazania dwóch nieustalonych kart, poproś o rozdzielenie liczby potwierdzonej od całkowitej. Zapis „dwa potwierdzone” jest prawdziwy. Zapis „dokładnie dwa” jest nieuzasadniony, gdyż pozostały dwie karty poza zakresem obserwacji. Oceniaj tę różnicę, zamiast wymagać dodatkowych rzeczywistych badań lub dopisywania danych.

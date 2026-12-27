# 2.3 ✅ Klucz: ta sama karta, data przesunięta

Odpowiedzi dotyczą tylko [papierowych fikcyjnych przypadków](2_3_praktyka_data_i_rama.md), nie rzeczywistych dokumentów lub wywiadu, pamięci człowieka, zdrowia, diagnoz, leczenia ani oceny prawdomówności. W zadaniach przyjęliśmy umowne pozycje dzienne i okna wyłącznie dla katalogu. Zwróć uwagę, czy mówimy o identyfikatorze, dacie, przynależności do R, typie wpisu czy stanie wiedzy. Odpowiedzi nie stanowią ocen kursowych. 

## A. Równa liczba, wymiana identyfikatorów

| ID | s | r | s w R? | r w R? | Kierunek daty |
|---|---:|---:|---|---|---|
| A | 9 | 11 | nie | tak | później |
| B | 14 | 15 | tak | nie | później |
| C | 12 | 13 | tak | tak | później |
| D | 16 | 16 | nie | nie | bez zmiany |

Zbiór źródłowy w R to {B,C}, zbiór retrospektywny w R to {A,C}. Każdy ma dwie karty. Różnią się jednak A oraz B: A znalazło się wewnątrz okna w opisie retrospektywnym, chociaż w źródle jego data była poza oknem. B zostało wykluczone z tego opisu, choć w źródle przypisano je do okresu. Karta C pozostaje w okresie, mimo zmiany daty. D pozostaje poza nim i zachowuje datę. Źródłowy oraz retrospektywny opis mają więc zgodne liczebności, ale ich zestawy identyfikatorów nie są identyczne.

Netto w R nie nastąpiła zmiana liczby kart: jeden zapis dodano i jeden wykluczono. Nie wynika z tego, że nie było błędu datowania czy przypisania. Poprawny komunikat może brzmieć „oba opisy obejmują po dwa ID w R, lecz wspólne jest tylko C. Przypisanie A i B różni się”. Nie nazywamy tego zmianą liczby zdarzeń w pełnym katalogu, ponieważ ID nie uległy zmianie. Kluczowa jest różnica między wzrostem liczby zapisów w okresie a późniejszym przypisaniem konkretnej karty. Uczestnik powinien umieć podać dwie odrębne różnice, nie tylko wynik netto.

## B. Ten sam kierunek, odmienny skutek

| ID | s | r | s w R? | r w R? |
|---|---:|---:|---|---|
| J | 8 | 10 | nie | tak |
| K | 13 | 15 | tak | nie |
| L | 10 | 11 | tak | tak |
| M | 16 | 17 | nie | nie |

We wszystkich czterech przypadkach data r jest późniejsza. J przechodzi przez lewą granicę z zewnątrz do wnętrza. K przechodzi przez prawą granicę z wnętrza na zewnątrz. L zmienia datę bez zmiany przynależności. M również zmienia datę, lecz pozostaje poza R. Wynik według s to {K,L} — dwie karty. Według r to {J,L} — również dwie karty. Wspólne jest L; dodatkowo w r widzimy J, a K jest pominięte w opisie okresu.

Wniosek, że przesunięcie dat później zawsze zwiększa liczbę zdarzeń zaliczonych do R, jest fałszywy. W tym zestawie wszystkie daty przesunięto później, a liczebność pozostaje taka sama. Można również łatwo wskazać inny fikcyjny zestaw, w którym każde przesunięcie później wyprowadza zdarzenie przez prawą granicę, nie wprowadzając żadnego nowego. Przykładowo karty o s=14 i r=15 lub s=13 i r=16 spełniałyby taki warunek. Nie stanowi to jednak przewidywania o rzeczywistych relacjach retrospektywnych. W modelu interesuje nas kierunek przekroczenia konkretnej granicy, a nie ogólna tendencja autora wypowiedzi.

## C. Nowa granica, nie nowa data

Gamma ma identyczne daty s i r, zatem wszystkie identyfikatory zachowują datowanie. W pierwszym oknie od 10 do 14 włącznie znajdują się P oraz Q — dwie karty. W drugim oknie od 11 do 14 włącznie znajduje się tylko Q — jedna karta. W trzecim, od 10 do 15 włącznie, znajdują się P, Q oraz R — trzy karty. T o dacie 9 pozostaje poza wszystkimi oknami.

Zmiana zakresu z pierwszego na drugie okno powoduje wykluczenie P, lecz żadna źródłowa data nie została przesunięta. Trzecie okno zwiększa zakres o prawą granicę, dzięki czemu zalicza również R. Jest to zmiana definicji, nie błąd datowania. W raporcie należy jawnie wymienić granice i sposób ich włączenia. Poprawny opis: „Dla okna 10–14 włącznie zaliczono P i Q; dla 11–14 włącznie tylko Q. W 10–15 włącznie dodatkowo R. Daty poszczególnych kart pozostają niezmienione”.

Zwróć uwagę, że identyczna data może znaleźć się w innym zakresie, jeśli zmieni się definicja okresu. Na odwrót: w ramach niezmienionego okresu data może się zmienić, lecz status przynależności pozostać taki sam. Są to osobne osie rozumowania. Jeżeli w raporcie użyto nazwy „ostatnie pięć fikcyjnych dni” bez podania pozycji brzegowych, trudniej będzie ustalić, czy porównywane zbiory dotyczą tej samej definicji. Nie proponujemy jednak nowych realnych okresów ani żadnego sposobu gromadzenia danych; pokazujemy wyłącznie konsekwencję odmiennych konwencji papierowych.

## D. Nieznany wzorzec

| ID | s | r | s w R? | r w R? |
|---|---|---|---|---|
| U | nieznana | 12 | nieustalone | tak |
| V | 9 | nieznana | nie | nieustalone |
| W | 11 | 12 | tak | tak |
| X | 15 | 14 | nie | tak |

Według s mamy potwierdzone jedno zdarzenie w R (W), dwa potwierdzone poza R (V i X) oraz U nieustalone. Według r trzy zdarzenia są potwierdzone w R (U,W,X), a V jest nieustalone. W modelu możliwości dla U (s=8 lub s=12) pierwsza oznacza dodatkowe zaliczenie U w r, druga zgodne zaliczenie w obu opisach. Obie są zgodne z początkowym statusem nieustalenia. Dla V (r=9 lub r=11) pierwsza oznacza zgodne wykluczenie, druga dodatkowe zaliczenie V w opisie r.

Przy podanym zestawie możliwości liczba zdarzeń w R według s może być 1 lub 2. Według r może być 3 lub 4. Są to granice w tym całkowicie fikcyjnym modelu, nie szacowanie brakującej historii ani propozycja jakiejkolwiek normy. W szczególności nie wybieramy s=12 tylko dlatego, że wtedy proporcje wyglądają bliżej siebie. Nie mamy na to podstawy. Raport powinien zawierać potwierdzone identyfikatory oraz oddzielnie nieustalone, a nie przedstawiać jednego możliwego uzupełnienia jako fakt. W nadal wykazuje przesunięcie daty bez zmiany przynależności, X przechodzi z zewnątrz do wnętrza R mimo wcześniejszej daty r. Nie trzeba czekać na uzupełnienia U i V, żeby opisać te już potwierdzone przypadki.

## E. Brak identyfikatora a przesunięta data

Zbiór ID w źródle to {A,B,C,D}, w retrospektywnym opisie {A,B,D,E}. Wspólne są A, B i D. C nie pojawia się w drugim spisie, a E nie ma potwierdzonego odpowiednika w pierwszym. W zakresie zgodnych identyfikatorów A ma zmianę daty z 9 na 10, B zachowuje 11, D zachowuje 16. Nie możemy mówić o przesunięciu daty C do 12, bo nie wykazano, że E i C dotyczą tego samego zdarzenia.

Źródłowy zbiór ID w R to {B,C}, zatem dwie karty. Opis retrospektywny obejmuje {A,B,E}, zatem trzy karty. Wspólny ID w R to B. A dodatkowo zaliczono po przesunięciu daty. Pominięcie C w spisie i obecność E w drugim opisie są kwestiami zakresu identyfikatorów, nie potwierdzonymi rozbieżnościami daty jednego zdarzenia. To, że oba pełne spisy mają po cztery karty, nie dowodzi ich identyczności.

Poprawny raport: „Potwierdzono późniejsze przypisanie A do R. C nie występuje w drugim spisie; E nie posiada potwierdzonego odpowiednika w pierwszym”. Nie wolno łączyć C i E tylko dlatego, że ich liczba jest odpowiednia do wyrównania spisu. Gdyby dodatkowy wiarygodny dokument w modelu potwierdził tożsamość obu oznaczeń, można byłoby dopiero wtedy porównać obie daty jednego zdarzenia. Obecne informacje nie uzasadniają tego przejścia.

## F. Dwa źródła bez pierwszeństwa

Według T1 karty F i G są w R, H jest poza R. Według T2 G i H należą do R, F jest poza nim. Obie wersje mają po dwa zdarzenia w R, ale ich zbiory to odpowiednio {F,G} i {G,H}. Nie są to te same zbiory. W T2 data F jest wcześniejsza od zapisanej w T1, podobnie data H. Data G jest identyczna. Jest to relacja między liczbami zapisanymi na kartach, nie stwierdzenie o ich prawdziwości. Ponieważ nie przyjęto wzorca, nie możemy uznać T2 za błędne i T1 za prawdziwe na podstawie samego kierunku różnicy dat.

Warunek pierwszy: jeśli T1 okaże się właściwym zapisem odniesienia, T2 wyklucza F i dodaje H względem tego źródła. Warunek drugi: jeśli T2 okaże się właściwym zapisem odniesienia, T1 wyklucza H i dodaje F. W obydwu warunkach G pozostaje wspólne. Brak podstaw do wyboru źródła nie usuwa potwierdzonej rozbieżności zakresów. Możemy odnotować oba warianty bez uznawania wszystkich treści obydwu wersji za jednocześnie prawdziwe. To jest zwykłe rozróżnienie opisu warunkowego od rozstrzygnięcia.

## 🧭 Samokontrola bez oceny

| Cel | Dowód rozumienia | Wróć do |
|---|---|---|
| Kierunek i granica | Podano obie daty i status każdej względem tej samej ramy | A i B |
| Zmiana konwencji | Wskazano zmianę granicy bez zmiany dat | C |
| Brak danych | Rozdzielono potwierdzone i nieustalone statusy | D |
| Identyfikator | Nie utożsamiono dwóch zapisów bez podstawy | E |
| Źródło i warunek | Zachowano obie wersje bez narzucania pierwszeństwa | F |

Każdy wiersz możesz oznaczyć „umiem”, „potrzebuję powtórki” albo „potrzebuję wyjaśnienia”. Własne wyniki pozostaw do prywatnej nauki. Utwórz jeszcze jedną papierową tabelę z trzema ID, w której liczba zdarzeń w okresie będzie zgodna mimo wymiany dwóch identyfikatorów. Dobierz własne wymyślone pozycje w szeregu, nie kopiując liczb zadania A. Opisz różnicę w dwóch zdaniach, nie przypisując przyczyn autorom. Potem wykonaj [odrębne samosprawdzenie](2_3_praktyka_data_i_rama_samosprawdzenie.gift) wyłącznie na papierowych modelach. Nie stosuj tego materiału do realnego wywiadu lub oceny pamięci.

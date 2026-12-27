# 7.8 — Klucz i informacja zwrotna do papierowej tablicy par

Wyłącznie formujący materiał do samodzielnej pracy, bez oceny i bez progu. Rozwiązania dotyczą kartek plastycznych i nie stanowią analizy stanu biologicznego ani procedury. Równoważne tekstowe opisy są równie poprawne jak rysunki.

## 1. Wszystkie konfiguracje

Dolne ograniczenie dla K/A to max(0,8+7−12)=3, górne min(8,7)=7. Każda liczba całkowita od trzech do siedmiu jest dopuszczalna. Pozostałe wartości zależą od x.

| x | K/A | K/B | T/A | T/B |
|---:|---:|---:|---:|---:|
| 3 | 3 | 5 | 4 | 0 |
| 4 | 4 | 4 | 3 | 1 |
| 5 | 5 | 3 | 2 | 2 |
| 6 | 6 | 2 | 1 | 3 |
| 7 | 7 | 1 | 0 | 4 |

W każdym wierszu powyższej tabeli sumy K/A+K/B=8, T/A+T/B=4, K/A+T/A=7, K/B+T/B=5. Skrajny układ 3 daje trzy kartki K/A, pięć K/B, cztery T/A i zero T/B. Skrajny układ 7 daje siedem K/A, jedną K/B, zero T/A i cztery T/B. Udziały A w K w tych wariantach to 3/8 oraz 7/8; A w T to 4/4 oraz 0/4; K w A to 3/7 oraz 7/7. 

Zdanie prawdziwe we wszystkich tablicach: „Osiem kartek jest K, a siedem A; co najmniej trzy mają obie cechy”. Zdanie zależne od wariantu: „Wszystkie T mają A”. Jest ono prawdziwe tylko przy x=3. Nie należy mówić, że każdy dopuszczalny układ jest jednakowo prawdopodobny. Naszym przedmiotem jest logiczna zgodność liczebności, nie sposób losowania kartek. W celu ustalenia prawdopodobieństwa potrzeba byłoby dodatkowych założeń, których nie podano.

## 2. Zamiana etykiet

| Konfiguracja | K/A | K/B | T/A | T/B |
|---|---:|---:|---:|---:|
| Początek | 3 | 2 | 2 | 3 |
| Po zamianie 2 i 8 | 2 | 3 | 3 | 2 |
| Różnica | −1 | +1 | +1 | −1 |

Karta 2 zmienia A na B przy kształcie K. Karta 8 zmienia B na A przy kształcie T. Wiersz K zmienia się o −1 i +1, wiersz T o +1 i −1; sumy obu wierszy różnic wynoszą zero. Kolumna A zmienia się o −1 i +1, B o +1 i −1; sumy kolumn także są zerowe. Marginesy: pięć K i pięć T, pięć A i pięć B pozostają niezmienione. Jednak rozkład par się zmienił, w szczególności liczba K/A wynosi teraz dwa, a nie trzy.

Zamiana 4 i 5 w pierwotnym katalogu niczego nie zmienia, bo obie mają K i B. Zamiana 1 i 4 zmienia kody konkretnych identyfikatorów, ale obie kartki należą do K, a w tej kategorii wymieniono A na B i B na A. Tablica pozostaje identyczna. Jest to przykład utraty informacji o tożsamości przy agregowaniu. W opisie należy rozróżnić trzy poziomy: lista indywidualnych kartek, tablica par oraz dwa marginesy. Każdy późniejszy poziom może mieć mniej informacji, niż lista pierwotna. Odwrócenie operacji w odniesieniu do tabeli nie pozwala wskazać konkretnych kartek bez zachowanej listy identyfikatorów.

## 3. Mianowniki i kierunek

Dla pierwszej tablicy A wśród K to 5/8; A w T to 1/4; K w A to 5/6; K w B to 3/6; A w całości to 6/12; para K/A w całym zbiorze to 5/12. Oba zdania o większości są prawdziwe, lecz liczbowo mają wartości 5/6 oraz 5/8. Różnią się mianownikiem. Dobrym sposobem kontroli jest narysowanie osobnego nawiasu obejmującego tylko wiersz K, a potem tylko kolumnę A. Nawiasy mają różne rozmiary.

Nowa tablica z K/A=4, K/B=4, T/A=2, T/B=2 zachowuje marginesy. A wśród K wynosi 4/8, dokładnie połowę, zaś K wśród A ma 4/6, nie połowę. Nie próbujemy uśredniać tych ułamków. Każdy odpowiada odrębnemu pytaniu.

Dla drugiego katalogu z czterema K, ośmioma T i sześcioma A wartość x=K/A może być od zera do czterech. Większość K z A wymaga x>2, a większość A poza K wymaga 6−x>3, czyli x<3. Nie istnieje całkowita wartość jednocześnie większa od dwóch i mniejsza od trzech. Jeżeli x=3, wśród K jest większość A, ale poza K jest dokładnie połowa wszystkich A. Jeżeli x=2, większość A nie jest K, lecz połowa K ma A, nie większość. Po zastąpieniu „większość” przez „co najmniej połowę” otrzymujemy x≥2 oraz x≤3. Dwa dopuszczalne układy to K/A=2, K/B=2, T/A=4,T/B=4 oraz K/A=3,K/B=1,T/A=3,T/B=5. Rozpoznanie niemożliwości jest równie wartościowym rozwiązaniem jak podanie przykładu. Nie zaokrąglamy całkowitych obiektów.

## 4. Nieznane i odtwarzanie warunkowe

| Kształt / kod | A | B | U | Razem |
|---|---:|---:|---:|---:|
| K | 3 | 1 | 2 | 6 |
| T | 1 | 1 | 1 | 3 |
| Razem | 4 | 2 | 3 | 9 |

Potwierdzone cztery A, dwa B, trzy nieustalone. Możliwa liczba A w całości wynosi od czterech do siedmiu. Jeśli dodatkowy zapis sześć A jest poprawny, dokładnie dwie spośród trzech U muszą być A. Lista możliwości:

| K5 | K6 | T3 | K/A | T/A | K w A |
|---|---|---|---:|---:|---|
| A | A | B | 5 | 1 | 5/6 |
| A | B | A | 4 | 2 | 4/6 |
| B | A | A | 4 | 2 | 4/6 |

Bez dodatkowej informacji żaden konkretny identyfikator nie ma jednoznacznego kodu. Jeśli wiadomo, że T3 ma B, pozostaje wyłącznie pierwszy wiersz. K5 i K6 wynikowo muszą mieć A pod warunkiem prawdziwości dodatkowego komunikatu o całkowitej szóstce A. T3/B ustalono osobnym źródłem wewnątrz gry; K5/A i K6/A ustalono przez logiczne wykluczenie alternatyw. Jeżeli później ktoś skoryguje całkowitą liczbę A, ponownie sprawdzamy warunkowe wnioski. 

Osiem A byłoby niezgodne z dostępnymi danymi. Potwierdzone B są dwa, a całkowita liczba kartek dziewięć, więc najwyżej siedem może mieć A. Nie zmieniaj jednej z potwierdzonych B na A, aby wymusić zgodność; nie ma takiego upoważnienia w zadaniu. Wskaż sprzeczność dodatkowego komunikatu z przyjętymi informacjami. Nie utożsamiaj jej z brakiem jakiejkolwiek wartości.

## 5. Równe udziały, różna liczebność

W P A/K=2/4, A/T=3/6, oba wynoszą połowę. W Q A/K=6/12, A/T=3/6, także połowę. K wśród A: w P 2/5, w Q 6/9. Liczby K/A to odpowiednio dwa i sześć, choć udział A w K ten sam. Przemnożenie wszystkich pól P przez dwa daje R: K/A=4,K/B=4,T/A=6,T/B=6, razem 20. Wszystkie proporcje wspólne, brzegowe i warunkowe pozostają identyczne z P, lecz liczby podwajają się. Różni się to od Q, gdzie zmieniono tylko wiersz K, więc udział K w całości oraz udział K wśród A zmieniły się mimo zachowania proporcji wewnątrz wiersza K.

Przykładowa notatka: „W tabeli par jedna liczba informuje, ile kartek ma określone połączenie cech. Udział wymaga wskazania odpowiedniej całości: wszystkich kartek, tylko wybranego kształtu albo tylko jednego kodu. Dwa katalogi mogą mieć równe udziały w wierszach, lecz odmienne liczby i proporcje w kolumnach. Same sumy brzegowe nie ustalają połączeń konkretnych kartek. Obserwacja połączeń cech nie dowodzi ich mechanizmu przyczynowego ani nie daje podstaw do klinicznej oceny żadnej osoby”.

## Rubryka samooceny (12 punktów informacyjnych, bez zaliczenia)

- **2 pkt:** poprawny zakres i pięć możliwych tabel, zachowane wszystkie marginesy.
- **2 pkt:** zamiany kodów, identyfikatory oraz różnica między tablicą a listą.
- **2 pkt:** poprawne mianowniki i odróżnienie kierunków warunków.
- **2 pkt:** wykazanie niemożliwości w przykładzie ścisłej większości bez zaokrąglania.
- **2 pkt:** poprawne kombinacje U oraz rozróżnienie potwierdzenia i wniosku warunkowego.
- **2 pkt:** równe i zmienne udziały po przemnożeniu pól, zrozumiała notatka, granice modelu.

W każdym obszarze możesz zaznaczyć 0–2 punkty jako wskazówkę, do czego powrócić. Nie jest to ocena ani próg. Przy pomyłce narysuj obie cechy osobno i spróbuj zachować tę samą listę identyfikatorów. Nie używaj modelu do jakichkolwiek wniosków medycznych.

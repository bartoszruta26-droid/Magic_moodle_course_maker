# 5.2. Klucz formujący — interferencja, amplituda i jasność modelowego obrazu

🔑 Porównaj swoje rozwiązania z poniższym kluczem. Dokument ma wspierać indywidualne rozumowanie, nie służy punktacji egzaminacyjnej. Wszystkie dane to umowne liczby na kartach; nie są wartościami zmierzonymi w USG, nie określają parametrów aparatury ani postępowania klinicznego. Rzeczywista ocena obrazu należy do wykwalifikowanego zespołu. 

## A. Cztery pary

| Pole | S=a+b | J=S² | P=a²+b² | 2ab |
|---|---:|---:|---:|---:|
| A1 | 6 | 36 | 18 | 18 |
| A2 | 0 | 0 | 18 | −18 |
| A3 | −6 | 36 | 18 | 18 |
| A4 | 5 | 25 | 17 | 8 |

A1, A3 i A4 mają J większe niż P. A2 ma J mniejsze od P. A1 i A3 mają tę samą J=36, mimo S o przeciwnych znakach. W szczególności nie można odzyskać znaku S z J=36, a tym bardziej nie można odtworzyć pełnej pary a,b z tej jednej liczby. A2 zawiera dwa niezerowe wkłady, które w modelu algebraicznym wzajemnie się znoszą. A2 nie jest „brakiem danych”: a i b zostały jawnie podane i można przeprowadzić obliczenie. Brak danych wystąpiłby wtedy, gdyby nie podano przynajmniej jednej wartości i nie było możliwości ustalenia sumy, lub gdyby karta J była niedostępna. 

Prowadzący powinien przyjąć odpowiedź, w której uczestnik wyjaśnia związek bez symbolu 2ab, np. „dwie liczby ujemne po dodaniu dają liczbę ujemną o dużej wartości bezwzględnej, której kwadrat jest duży”. Nie jest wymagany rachunek na prawdziwych jednostkach. Ważne, żeby odróżnić znaki wkładów, znak sumy oraz dodatnią lub zerową wartość jej kwadratu. W modelu nazwa „jasność” jest umowna, nie oznacza bezpośrednio wartości fizycznej. 

Można rozważyć dodatkową parę a=0, b=3. Wówczas J=P=9, bo składnik mieszany wynosi zero. To pokazuje również przypadek równości, którego nie ma w głównej tabeli. Nie oznacza, że w rzeczywistym obrazie równość dwóch miar identyfikuje konkretny rodzaj tkanki.

## B. Dwie mapy

| M1 | wiersz 1 | wiersz 2 |
|---|---|---|
| S | 4,0 | −4,0 |
| J | 16,0 | 16,0 |
| P | 8,8 | 8,8 |

| M2 | wiersz 1 | wiersz 2 |
|---|---|---|
| S | 0,4 | 0,−4 |
| J | 0,16 | 0,16 |
| P | 8,8 | 8,8 |

W obu mapach suma J wynosi 32, więc średnia J na cztery kratki wynosi 8. P w każdej pozycji ma wartość 8, zatem mapa P jest identyczna dla M1 i M2. Zmienia się rozmieszczenie J: w pierwszym modelu wysokie wartości znajdują się w lewej kolumnie, w drugim w prawej. Sama średnia nie zawiera informacji o położeniu wartości. Jeśli zostawimy wyłącznie średnią, nie odróżnimy tych map, mimo że ich wzory przestrzenne są różne.

Ważne jest rozróżnienie sumy przestrzennej od sumy wkładów w jednej kratce. Najpierw w każdej pozycji obliczamy S, następnie J, dopiero potem średnią po pozycjach. Jeżeli ktoś zsumowałby najpierw wszystkie S z czterech kratek i podniósł sumę do kwadratu, uzyskałby zero, zarówno dla M1, jak i dla M2. To inna operacja: łączenie różnych pozycji w modelu przed obliczeniem J. Nie odpowiada pytaniu o średnią J w osobnych kratkach. 

Nie należy wyciągać z tego analogu wniosku, że określony wzór rzeczywistego USG ma tylko jedną przyczynę fizyczną. W zadaniu zamiana znaków jest jawnie zadana; w realnym obrazie samego wzoru nie możemy utożsamiać z taką prostą manipulacją. Artykuł Kremkau i Taylora [1] pomaga zrozumieć ogólną rolę interferencji, ale nie jest kluczem do klasyfikacji naszej planszy jako obrazu medycznego.

## C. Rozwiązanie odwrotne

Dla J=0 jedynym całkowitym S jest 0. Dla J=1 są dwie możliwości: 1 i −1. Dla J=4: 2 i −2. Dla J=9: 3 i −3. W wersji z J=9 trzy przykładowe pary a,b to (1,2), (4,−1), (−2,−1). Pierwsza i druga mają S=3, trzecia S=−3. Wszystkie mają J=9. Dla J=0 możemy podać (0,0) albo (5,−5). W pierwszej parze oba wkłady są zerowe, w drugiej dwa niezerowe wkłady się znoszą. 

Prawdziwe są też inne pary, np. (100,−97), choć nie są wymagane. W tym modelu bez ograniczeń liczbowych jest nieskończenie wiele par, które dają jedną wartość kwadratu sumy. W szczególności odtworzenie znaku S z J nie jest możliwe, o ile J jest dodatnie i brak dodatkowej informacji. Nawet przy znajomości S nadal nie potrafimy odzyskać obu wkładów bez założenia, które je łączy.

Odpowiedź na wypowiedź „J=9 dowodzi trzech wkładów”: „W modelu są dwa wkłady z definicji zadania, a liczba 9 dotyczy kwadratu ich sumy. Gdybyśmy znali jedynie liczbę 9 bez instrukcji modelu, liczba składników nie byłaby określona”. Przykładowo trzy wkłady 1,1,1 dają sumę 3 i kwadrat 9, lecz to nowy model, nie trzecia składowa w oryginalnym zadaniu. 

## D. Średnia i kwadrat

| Zbiór S | średnia S | kwadrat średniej S | średnia J | średnia wartości bezwzględnej S |
|---|---:|---:|---:|---:|
| 2,−2,4,−4 | 0 | 0 | 10 | 3 |
| 3,3,3,3 | 3 | 9 | 9 | 3 |

Pierwszy zbiór zawiera sumę 0, a suma kwadratów wynosi 4+4+16+16=40. Średnia J wynosi 10. Średnia wartości bezwzględnej wynosi (2+2+4+4)/4=3. Drugi zbiór daje średnią S=3, średnią J=9 i średnią wartości bezwzględnej 3. Oba zbiory mają tę samą średnią wartości bezwzględnej, choć pozostałe miary różnią się. 

Kwadrat średniej S jest miarą innej konstrukcji niż średnia kwadratów. To nie jest błąd zaokrąglenia ani sprzeczność. Uczestnik może wykazać różnicę w pierwszym zbiorze, zapisując dwie kolejności czynności: najpierw dodaj i uśrednij, potem podnieś do kwadratu; osobno podnieś każdą wartość do kwadratu, potem uśrednij. W pierwszej kolejności znaki mogą się znieść, w drugiej wartości nieujemne nie znoszą się w ten sam sposób. 

Dwa jednoznaczne tytuły: „średnia algebraicznych sum w kratkach, przed przekształceniem” i „średnia kwadratów sum w kratkach, po przekształceniu”. Gdyby raport podawał wyłącznie słowo „średnia”, czytelnik nie wiedziałby, którą miarę otrzymał. W praktyce dydaktycznej należy dopytać o nazwę operacji, nie zamieniać jej na domyślną. Ta uwaga nie ustanawia zasad przetwarzania medycznych obrazów.

## E. Dwie prezentacje

| Pozycja | J | E2: K | E3 |
|---|---:|---:|---:|
| 1 | 1 | 7 | 1 |
| 2 | 4 | 13 | 4 |
| 3 | 9 | 23 | 4 |

Mapa E2 zachowuje porządek ścisły 7<13<23, podobnie jak 1<4<9, ale różnice wartości wynoszą 6 i 10 zamiast 3 i 5. Zmieniła się funkcja prezentacji, a nie liczby a,b według danych zadania. Znając dokładnie regułę, można odtworzyć J=(K−5)/2. Dla K=23 odzyskamy J=9. E3 nie zachowuje ścisłego uporządkowania drugiego i trzeciego pola, ponieważ oba przyjmują 4. Zachowuje jedynie porządek niemalejący. Znając regułę i wartość E3=4, nie odróżnimy pierwotnego 4 od 9 ani od innej większej liczby. 

Warto zwrócić uwagę, że zmiana zakresu wyświetlanych wartości nie oznacza zmiany modelu. Również odwracalność funkcji E2 nie oznacza, że można odzyskać a i b. Możemy powrócić do J, lecz ten już był przekształceniem S, którego znak oraz pochodzenie pozostają nieznane. To dwa kolejne poziomy informacji. Każdy z nich ma własne ograniczenia, dlatego nawet idealne odtworzenie J nie oznacza odtworzenia całej historii. 

## F. Wyłącznie opis widocznych wartości

W M1 cztery wartości to 4, cztery to 0; suma wynosi 16, średnia 2, minimum 0, maksimum 4. W M2 osiem wartości jest równych 1, więc średnia, minimum i maksimum to 1. Rozstęp wynosi 4 w M1 i 0 w M2. M2 jest zatem jednorodna w zakresie wyświetlanych liczb; nie wiemy jednak, jak ją otrzymano. Z danych nie wynika jednorodność samego źródła. 

Dwie przykładowe matematyczne historie M2: wszystkie osiem pól posiada parę (1,0) i wszędzie S=1; albo kolejne pola mają naprzemiennie (1,0) i (−1,0), a S odpowiednio 1 i −1. Obie historie prowadzą do identycznej J=1 w każdej kratce, ale różnią się wartościami S. Można także rozważyć układ (4,−3) dający ten sam wynik w każdym polu. Są to hipotezy o grze z liczbami, nie mechanizmy kliniczne. 

Zwięzłe zdanie: „Na pierwszej mapie rozstęp wartości prezentowanych wynosi 4, na drugiej 0. Średnie wynoszą odpowiednio 2 i 1. Nie udostępniono składowych ani reguły tworzenia drugiej mapy, dlatego nie rozstrzygamy stanu źródła”. Taki opis zachowuje prawidłowe obserwacje bez obietnicy, że jednorodna karta jest dokładniejsza lub odzwierciedla konkretną cechę biologiczną.

## 📋 Rubryka samodoskonalenia

| Obszar | Jeszcze ćwiczę | Potrafię samodzielnie |
|---|---|---|
| A | mylę S i J | obliczam również P i interpretuję zero |
| B | porównuję tylko średnią | rozpoznaję różnice rozmieszczenia |
| C | odtwarzam jedną domniemaną parę | podaję kontrprzykłady |
| D | mieszam kolejność operacji | opisuję obie miary |
| E | utożsamiam widok ze źródłem | rozróżniam odwracalność i utratę |
| F | rozstrzygam przyczynę | ograniczam opis do widoku |

Nie sumuj do oceny kursowej. Wybierz najsłabszą umiejętność, powtórz przykład i sprawdź, czy umiesz wskazać jedno założenie, które byłoby konieczne do mocniejszego wniosku. Materiał do niezależnej recenzji dydaktycznej. Podstawy: [Kremkau i Taylor](https://pubmed.ncbi.nlm.nih.gov/3514956/), [Cardoso i in.](https://pubmed.ncbi.nlm.nih.gov/22698511/), [OpenStax](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-1/pages/16-5-interferencja-fal). Odsyłacze do dwóch filmów i interaktywnej symulacji w instrukcji. Bez odtwarzania lub kopiowania cudzych mediów; model i wizualizacja autorskie.
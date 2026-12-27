# 4.2 – Klucz do praktyki „Kod i przeciwobraz”

Poniższe odpowiedzi dotyczą wyłącznie wymyślonych kart, bez rzeczywistych wielkości, badań i jednostek biologicznych. Nie są instrukcją kalibracji, odczytu aparatury ani interpretacji wyniku medycznego. Nie przyznajemy ocen. Celem jest samodzielna kontrola, czy opis matematyczny zachowuje regułę, dziedzinę i zakres wniosku.

## A. Obraz i przeciwobraz

Wszystkie cztery wiersze F mają odmienne kody, więc F jest różnowartościowa w określonym czteroelementowym zbiorze. Obraz F to {4,6,8,10}. W G dwie odrębne karty 2 i 3 mają wspólny kod 7. Obraz G to {4,7,9}, a nie multizbiór {4,7,7,9}, ponieważ obraz zbioru uwzględnia występujące wartości, nie liczbę ich powtórzeń. Informacja o powtórzeniu nadal pozostaje ważna przy odczycie przeciwobrazu 7.

| Kod | Przeciwobraz F | Przeciwobraz G |
|---:|---|---|
| 4 | {1} | {1} |
| 7 | pusty | {2,3} |
| 8 | {3} | pusty |

Przeciwobraz 7 w F jest pusty. W ramach dostarczonej pełnej tabeli żadne wejście nie ma takiego kodu. Nie da się wybrać rozwiązania przez interpolowanie wartości w niepodanych wierszach: dziedzina jest skończona i jawna. W G dla tego samego kodu istnieją dwa prawidłowe wejścia, nie zero. Brzmienie raportu może być następujące: „F: kod 7 nie należy do obrazu zdefiniowanej tabeli” oraz „G: kod 7 należy do obrazu, lecz identyfikuje zbiór {2,3}”. Obie wypowiedzi informują o innych stanach. Nie nazywamy tego uszkodzeniem urządzenia ani błędnym rzeczywistym wynikiem.

Istnieje odwrotność F określona na jej obrazie, gdy zamienimy role wejścia i wyjścia. W G można utworzyć relację przeciwną, ale na całym obrazie nie jest funkcją o jednej wartości dla każdego kodu. Gdyby ktoś wpisał dla kodu 7 tylko wejście 2, musiałby odrębnie uzasadnić, dlaczego wejście 3 jest wykluczone. Bez takiej podstawy rozwiązanie byłoby niekompletne.

## B. Kwadrat i ograniczona dziedzina

Najpierw wypisujemy pełną tabelę, pamiętając że mnożenie liczby ujemnej przez nią samą daje liczbę nieujemną. 

| x | x² |
|---:|---:|
| -3 | 9 |
| -2 | 4 |
| -1 | 1 |
| 0 | 0 |
| 1 | 1 |
| 2 | 4 |
| 3 | 9 |

Teraz grupujemy wejścia według kodu i nakładamy dokładnie deklarowane ograniczenia T oraz U. W T dopuszcza się zero i liczby dodatnie, w U zero i liczby ujemne. Zero występuje w obu wersjach: nie jest ani wartością dodatnią ani ujemną, lecz spełnia obydwa warunki nieujemności i niedodat­niości.

| Kod | S | T | U |
|---:|---|---|---|
| 0 | {0} | {0} | {0} |
| 1 | {-1,1} | {1} | {-1} |
| 4 | {-2,2} | {2} | {-2} |
| 9 | {-3,3} | {3} | {-3} |
| 5 | pusty | pusty | pusty |

Wersje T i U są różnowartościowe na tych jawnie podanych dziedzinach. Odwrotność każdej ma dziedzinę {0, 1, 4, 9}. Nie rozszerzamy dziedziny na wszystkie liczby rzeczywiste, bo zadanie określa tylko skończoną grę. Bez identyfikatora wersji kod 4 może dotyczyć wejścia -2 albo 2. Nawet przy znajomości wzoru nie ma odpowiedzi, która z tych wartości została użyta. Ograniczenie pozwala rozważać określoną wersję, jednak nie dowodzi, że nieoznaczona karta z niej pochodzi. Dla kodu 5 wszystkie trzy pozostają puste; nie dopisujemy przybliżonej wartości, ponieważ taka karta nie należy do podanej dziedziny.

## C. Dwie operacje i utrata szczegółu

Reguła R jest funkcją różnowartościową na określonych sześciu wejściach. Q przypisuje natomiast wspólną kategorię parom kodów R. 

| x | R(x) | Q(R(x)) |
|---:|---:|---|
| 10 | 21 | A |
| 11 | 22 | A |
| 12 | 23 | B |
| 13 | 24 | B |
| 14 | 25 | C |
| 15 | 26 | C |

Karty kategorii A, B i C identyfikują odpowiednio pary {10,11}, {12,13}, {14,15}. Znając obie reguły oraz jedną kategorię, jesteśmy w stanie odtworzyć wszystkie pasujące wejścia. Nie potrafimy wybrać konkretnego wejścia, ponieważ informacja rozróżniająca dwa elementy pary nie znajduje się w finalnym zapisie. Przykładowo oryginalny kod 23 i 24 mają po jednym przeciwobrazie według R, ale po przejściu przez Q reprezentowane są identycznym B.

Zachowanie pierwotnego kodu R w dodatkowym polu zmienia dostępne dane. Jeśli na tej samej karcie widnieje B i 24, przeciwobraz R(24) to {13}, a kategoria jest z nim zgodna. Jeżeli widnieje B i 21, istnieje rozbieżność między polami; 21 powinno być w kategorii A. Nie wybieramy jednego zapisu na podstawie domniemania ważności kolumny. W takim przypadku można wykazać niezgodność, a nie odtworzyć pewną historię karty. 

W modelu klasyfikacja nie jest automatycznie wadą. Może odpowiadać innemu celowi niż zachowywanie indywidualnych liczb. Trzeba jednak odróżniać pytanie o kategorię od pytania o precyzyjny wpis pierwotny. Odpowiadając na drugie wyłącznie pierwszą informacją, przypisujemy zapisowi większą zdolność rozróżniania, niż naprawdę ma.

## D. Reguła V i W

Obliczenia mają następujący wynik:

| x | V: 3x+1 | W: 2x+1 |
|---:|---:|---:|
| 0 | 1 | 1 |
| 1 | 4 | 3 |
| 2 | 7 | 5 |
| 3 | 10 | 7 |
| 4 | 13 | 9 |

Obydwie funkcje są różnowartościowe w swoim zakresie. Kod 7 powstaje w V z wejścia 2, a w W z wejścia 3. Nie jest więc możliwe odtworzenie jednej liczby bez wiedzy, której reguły użyto. Kod 9 znajduje się wyłącznie w W, z wejścia 4. Kod 10 występuje jedynie w V, z wejścia 3. 

| Kod | V | W |
|---:|---|---|
| 7 | {2} | {3} |
| 9 | pusty | {4} |
| 10 | {3} | pusty |

Przykładowy raport dla 7: „Według V przeciwobraz wynosi {2}; według W wynosi {3}. Bez identyfikatora modelu wejście nie jest jednoznaczne”. Dla 9: „Wśród dwóch rozważanych reguł zgodność istnieje tylko z W i wejściem 4. Nie wyklucza to niewskazanych innych modeli”. Analogicznie dla 10 pozostaje V. To ostatnie zastrzeżenie jest ważne, ponieważ autor gry ograniczył pytanie do dwóch wersji. Przypisanie wejścia na podstawie wykluczenia jednej z nich jest poprawne tylko w tak określonym zbiorze hipotez. Nie stanowi potwierdzenia pochodzenia codziennego dokumentu lub liczby.

Można zaproponować dodatkowy identyfikator V/W na papierze, lecz jego istnienie i zgodność z danym wpisem muszą być jawnie podane. Nie wolno dopisywać go w sposób, który sam przesądzałby odpowiedź. 

## E. Pełność informacji

W części zachowanej wszystkie trzy kody są różne. W uzupełnieniu P cała funkcja ma sześć różnych wyników, podczas gdy uzupełnienie Q doda kolejne wystąpienia kodów już istniejących. Obydwa uzupełnienia zgadzają się z zachowanymi wierszami.

| x | P | Q |
|---:|---:|---:|
| 1 | 2 | 2 |
| 2 | 4 | 4 |
| 3 | 6 | 6 |
| 4 | 8 | 6 |
| 5 | 10 | 4 |
| 6 | 12 | 2 |

Kod 4 ma w P jedyny przeciwobraz {2}, w Q dwa {2,5}. Kod 8 w P występuje przy 4, w Q nie należy do obrazu. W zachowanym fragmencie nie ma kodu 8, lecz nie wolno opisywać tego jako potwierdzenia jego nieobecności w pełnym zbiorze. Poprawne zdanie: „W dostępnych wierszach 1–3 nie występuje kod 8; brak informacji o wierszach 4–6”. Nie wybieramy P dlatego, że regularny ciąg wydaje się naturalny. Byłoby to dodatkowe założenie o regule, którego materiał faktycznie nie wskazuje. Wprowadzanie jawnych hipotez jest dozwolone, ale ich wnioski muszą być opisane warunkowo.

## F. Przed podaniem sumy

Kod 5 dla A ma przeciwobraz {2,3,4}; dla B ma {2}. M może pochodzić z A albo B, zatem łącznie dopuszcza {2,3,4}. Nie można wpisać jednoznacznie po 2 dla wszystkich trzech.

| Karta | Wersja | Przeciwobraz |
|---|---|---|
| K | A | {2,3,4} |
| L | B | {2} |
| M | A lub B | {2,3,4} |

Przy podanym warunku niezależności oraz wspólnej interpretacji liczb papierowych najmniejsza suma wynosi 2+2+2=6, największa 4+2+4=10. Możliwe są wszystkie wartości całkowite od 6 do 10. Aby pokazać, że nie występują luki, ułóż pary K i M: (2,2), (2,3), (2,4), (3,4), (4,4). Po dodaniu L=2 otrzymujemy kolejno 6, 7, 8, 9, 10. Nie są to jednak względne częstości ani wartości oczekiwane; model nie podaje prawdopodobieństw. 

Gdyby reguła zadania wiązała wartości K i M, zbiór możliwych sum wymagałby znajomości tej zależności. Jeśli wartości dwóch wersji mają różne znaczenie lub jednostki umowne i nie zdefiniowano relacji pozwalającej je porównać, nie ma podstawy do zsumowania ich zgodnie z tą interpretacją. Liczba pozbawiona etykiety nie daje jeszcze wspólnej skali. 

Raport: „W fikcyjnej grze oraz przy jawnych założeniach o zgodnych liczbach i niezależności suma należy do {6,7,8,9,10}. Wartość faktyczna nie została odtworzona z kodów”. W rzeczywistej diagnostyce nie korzystamy z tej konstrukcji do interpretowania wyników ani nie traktujemy jej jako procedury.

## Samoocena bez punktów

Dla każdej stacji wybierz: wyjaśniam samodzielnie, potrzebuję kolejnego przykładu lub pozostaje nierozstrzygnięte. Nie sumuj statusów jako oceny osoby.

| Stacja | Co sprawdzić |
|---|---|
| A | pusty przeciwobraz vs kilka wejść |
| B | zależność od dziedziny |
| C | utrata informacji w kategorii |
| D | wspólny kod w odrębnych regułach |
| E | ograniczenie przez fragment materiału |
| F | zakres warunkowego obliczenia |

Podstawa matematyczna: [OpenStax Inverse Functions](https://openstax.org/books/calculus-volume-1/pages/1-4-inverse-functions). Zobacz pełną bibliografię w [zadaniu](4_2_praktyka_kod_i_przeciwobraz.md).

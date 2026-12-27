# ✅ 1.1. Klucz: przemieszczanie się znacznika i rozproszenie

Rozwiązania odnoszą się wyłącznie do pionków na abstrakcyjnej planszy. Nie opisują ruchu hormonów w rzeczywistym organizmie ani nie pozwalają wyznaczać fizjologicznych parametrów. Możesz skorzystać z wersji tekstowej bez rysunków. Nie ma formalnej punktacji.

## A. Trzy kroki

A1. Prawidłowa lista:

| Ciąg | Pozycja końcowa | Droga |
|---|---:|---:|
| LLL | −3 | 3 |
| LLP | −1 | 3 |
| LPL | −1 | 3 |
| LPP | +1 | 3 |
| PLL | −1 | 3 |
| PLP | +1 | 3 |
| PPL | +1 | 3 |
| PPP | +3 | 3 |

Jeżeli ułożyłeś ciągi w innej kolejności, wynik jest równoważny, o ile nie ma duplikatu ani braku. Sprawdź każdy za pomocą dodawania trzech znaków ze znakiem. Droga wynosi trzy, ponieważ w tym modelu wykonano dokładnie trzy kroki o długości jednostkowej, niezależnie od kierunku.

A2. Pozycja −3 występuje raz, −1 trzy razy, +1 trzy razy, +3 raz. Sumuje się do ośmiu pionków. Zero nie może wystąpić po trzech krokach, ponieważ dodatnie i ujemne jedynki musiałyby pojawić się w takiej samej liczbie, a trzech kroków nie da się rozdzielić na dwie równe liczebności całkowite. Próba dopisania pionka w 0 narusza regułę zadania.

A3. Średnia ze znakiem: (−3−3+3+3)/8=0. Średnia bezwzględna odległość: (3+3+3+3)/8=12/8=1,5. Droga wszystkich pionków osobno to 3 jednostki; suma dróg ośmiu pionków wynosi 24. Wniosek o długości drogi nie jest wnioskiem o położeniu końcowym. W szczególności nie można nazwać średniego przemieszczenia równego zero brakiem przemieszczania.

A4. Łączna suma kwadratów to 9×1 + 1×3 + 1×3 + 9×1 = 24. Średni kwadrat 24/8=3. RMS √3, około 1,732. Jeśli uzyskałeś 1,5, obliczyłeś średnią bezwzględną odległość, poprawną w poprzednim podpunkcie, ale nie ten sam wskaźnik. Kwadrat zwiększa znaczenie odległych pól, dlatego w tym rozkładzie RMS jest większy od średniej bezwzględnej odległości.

A5. Dla PPP każdy kończy na +3; średnia pozycja 3, RMS od startu 3. Wariancja względem średniej jest 0, ponieważ każde odchylenie od średniej 3 wynosi zero. W pierwszej partii średnia wynosiła zero i pionki były w czterech różnych pozycjach. Jednorodne przesunięcie środka nie jest rozproszeniem. Jeżeli w innym zadaniu spotkasz RMS, zapytaj, względem jakiej pozycji jest liczony.

A6. Przykład: „W A średnia pozycja jest zerowa, bo po przeciwległych stronach występują symetryczne liczebności. Mimo to dwa pionki osiągnęły skrajne pola −3 i +3, a pozostałe są na −1 i +1”. Prawidłowy opis używa danych o rozkładzie, nie samej średniej.

## B. Powiązanie kolejnych kroków

| Zespół | −2 | 0 | +2 | Średnia | Średni kwadrat | RMS |
|---|---:|---:|---:|---:|---:|---:|
| B1 | 1 | 2 | 1 | 0 | 2 | √2 |
| B2 | 2 | 0 | 2 | 0 | 4 | 2 |
| B3 | 0 | 4 | 0 | 0 | 0 | 0 |

B1. Trzy rozkłady mają po cztery pionki. Żadna partia nie wymaga dodatkowego pionka do uzupełniania sumy. W B1 kończą w zerze LP i PL, w B2 każdy dociera do skrajnego pola, w B3 każdy wraca do zera. Średnie we wszystkich partiach wynoszą zero, ale rozkłady są bardzo różne.

B2. Średni kwadrat B1 = (4+0+0+4)/4=2; B2=(4+4+4+4)/4=4; B3=(0+0+0+0)/4=0. Zerowa średnia znaku może współistnieć ze średnim kwadratem dowolnym w granicach tego modelu. Również zerowy średni kwadrat B3 nie mówi o drodze w trakcie wcześniejszych kroków. Wszystkie pionki B3 przebyły dwie jednostki drogi.

B3. RMS kolejno √2,2,0. B1 odpowiada symetrycznym niezależnym krokom. W B2 z samego rozkładu marginalnego pierwszego i drugiego kroku moglibyśmy błędnie uznać, że istnieją cztery jednakowo częste sekwencje. Tymczasem występują tylko dwie. W B3 też są tylko dwie, ale inne. Marginesy nie określają powiązania między krokami.

B4 i B5:

| n | Idealny średni kwadrat | Idealny RMS | Kierunkowe przemieszczenie | Kierunkowy RMS od startu |
|---|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 1 |
| 4 | 4 | 2 | 4 | 4 |
| 9 | 9 | 3 | 9 | 9 |
| 16 | 16 | 4 | 16 | 16 |

Pomiędzy n=4 i n=16 liczba kroków rośnie czterokrotnie. Idealny RMS rośnie dwukrotnie, kierunkowy RMS od startu czterokrotnie. Nie jest to ogólna reguła dla wszelkich zjawisk, lecz porównanie dwóch wymyślonych zasad. Uczestniku, jeśli wpisałeś 4 oraz 16 dla obu RMS, odróżnij w drugim wierszu średni kwadrat od jego pierwiastka.

B6. B2 ma drugi krok zawsze zgodny kierunkowo z pierwszym, B3 zawsze przeciwny. W B2 odchylenia gromadzą się, w B3 wzajemnie znoszą na końcu. Reguła dla niezależnych kroków nie obejmuje tych zależności. Nie wnioskujemy na tej podstawie o sposobie przemieszczania się cząsteczek w określonym środowisku.

## C. Granica

C1. Po pierwszym kroku dwa pionki są na −1 i dwa na +1. Żaden nie przekroczył ustalonej granicy. W tym modelu bez znaczenia jest jeszcze to, jak kolejna próba przekroczenia granicy zostanie potraktowana. Różnicę w regułach ujawni drugi krok.

| Sekwencja | Swobodny | C2 zatrzymujący | C3 poza planszą |
|---|---:|---:|---|
| LL | −2 | −1 | koperta |
| LP | 0 | 0 | 0 |
| PL | 0 | 0 | 0 |
| PP | +2 | +1 | koperta |

C2. Swobodny model ma jeden pionek na −2, dwa na 0 i jeden na +2. Model C2 ma po jednym na −1 i +1 oraz dwa na 0. Średnia pozycja obydwu rozkładów wynosi zero. Ograniczony rozkład jest symetryczny, ale nie identyczny ze swobodnym.

C3. Średni kwadrat w C2 to (1+0+0+1)/4=0,5, RMS=√0,5, około 0,707. W W wartość średniego kwadratu wynosi 2, RMS √2. Jeśli użyłeś wzoru √2 dla obydwu, zapomniałeś, że w C2 zaplanowany krok na zewnątrz nie powoduje pełnego przesunięcia.

C4. W C3 na planszy pozostały dwa pionki, o pozycjach 0 oraz 0. W kopercie są dwa. RMS obecnych wynosi zero. To opis wyłącznie pozostałej części, a nie całej pierwotnej czwórki. Różnica pomiędzy zerowym RMS pozostałych i √2 dla swobodnego W jest tu skutkiem zmiany reguły oraz odmiennego zakresu obliczenia.

C5. Wiemy, które dwie sekwencje przekroczyły granicę oraz na której stronie ją przekraczały. Nie określono współrzędnej pionka przestawionego do koperty. Dlatego nie możemy policzyć średniej ani RMS położeń wszystkich czterech w modelu C3. Współrzędne −2 i +2 należą do kontrfaktycznej wersji swobodnej, nie do definicji koperty.

C6. Przykładowy raport:

| Model | Start | Obecne | Koperta | Średnia obecnych | RMS obecnych |
|---|---:|---:|---:|---:|---:|
| Swobodny (pełna linia) | 4 | 4 | 0 | 0 | √2 |
| C2 zatrzymujący | 4 | 4 | 0 | 0 | √0,5 |
| C3 koperta | 4 | 2 | 2 | 0 | 0 |

W trzech wierszach słowo „obecne” oznacza pionki w zakresie właściwym dla danego modelu (pełna linia w swobodnym, trzy pola w C2 i C3). W opisie należy zachować mianownik przy statystykach pozycji. Porównywanie samych liczb RMS z różnych zakresów bez komentarza prowadzi do utraty informacji o dwóch odłożonych pionkach.

## D. Liczba przejść i netto

| Model | L→P | P→L | Przejścia łącznie | Netto w prawo | L końcowe | P końcowe |
|---|---:|---:|---:|---:|---:|---:|
| D1 | 4 | 2 | 6 | +2 | 6 | 6 |
| D2 | 3 | 3 | 6 | 0 | 6 | 6 |
| D3 | 4 | 0 | 4 | +4 | 4 | 8 |
| Przykład D4 | 2 | 0 | 2 | +2 | 6 | 6 |

D1. Cztery pionki z L przechodzą do P, dwa z P do L. L=8−4+2=6 i P=4−2+4=6. Sześć przejść łącznie, dwa netto w prawo. Wszystkie przejścia są liczone z początkowych liczebności, nie z liczebności zmienionych po pierwszym kierunku.

D2. Trzy w każdą stronę, sześć łącznie, netto zero, liczebności pozostają 6 i 6. Zerowe saldo nie wyklucza ruchu. Jeśli odejmiesz jedną liczbę od drugiej i nazwiesz wynik liczbą przejść, pomylisz saldo z łącznym ruchem.

D3. Cztery ruchy w prawo bez zwrotnych, czyli cztery łącznie i netto cztery. Końcowo 4 oraz 8. W D1 było więcej przejść łącznie, lecz mniejsze saldo w prawo. Dwa różne mechanizmy przemieszczania nie muszą odpowiadać tej samej wielkości obu opisów.

D4. Dopuszczalny jest wariant: dwa ruchy z L do P i zero odwrotnych. Otrzymamy netto 2, łącznie 2 przejścia, końcowo 6 oraz 6. Porównaj z D1 (sześć przejść). Jeśli wybrałeś trzy w prawo i jedno w lewo, także otrzymujesz netto 2, tym razem cztery przejścia, więc jest to równie poprawny kontrprzykład.

D5. Mając tylko stany przed i po, znamy saldo +2 w prawo, ale nie znamy pełnej liczby ruchów. Oba przykłady dają te same stany i różne liczby przejść; podanie jednej liczby pełnych ruchów byłoby nadinterpretacją. Nie określono też reguły indywidualnych kroków.

D6. Przykładowy komunikat: „D1 zaczyna się od 8 i 4 pionków, kończy 6 i 6. W modelu zapisano 6 przejść, z czego saldo wynosi 2 w prawo; stan końcowy sam nie mówi o zastosowanej regule”. Do wniosków o żywej przestrzeni biologicznej brakuje właściwych jednostek, geometrii, warunków oraz danych. Pionki nie stanowią modelu klinicznego.

## 📝 Rubryka samorefleksji (bez oceny)

| Cel | Wyjaśniam samodzielnie | Potrzebuję przykładu | Wracam do teorii |
|---|---|---|---|
| Droga i pozycja | Rozróżniam je w sekwencji A | Korzystam z przykładu W | Utożsamiam zero z bezruchem |
| Rozproszenie | Liczę RMS i opisuję założenie | Korzystam z tabeli B | Myliłem średnią i średni kwadrat |
| Granice modelu | Zachowuję zakres pionków obecnych | Rysuję tabelę C | Zastępuję nieznaną współrzędną zerem |
| Ruch netto i całkowity | Podaję D1 i D4 jako kontrprzykłady | Odtwarzam klucz | Utożsamiam oba opisy |

Wybierz jeden cel do ponownego wykonania na nowych symbolach. Nie musisz porównywać wyniku z innymi uczestnikami. Źródła matematyczne i publiczne multimedia znajdziesz w zadaniu uczestnika; tutaj korzystamy tylko z abstrakcyjnych zasad gry.

# 7.2 · Skończona mozaika i wymiar graniczny — klucz

Odpowiedzi odnoszą się wyłącznie do podanych fikcyjnych figur papierowych. Rozpatrujemy klasyczne obiekty matematyczne, nie rzeczywiste obrazy, budowę organizmów ani cechy chorób. Wartości wymiarów nie są wartościami klinicznymi lub progami. Przyjęty sposób liczenia ma określone założenia.

## 1. Dwie reguły
| n | bok | A: liczba | A: pole | B: liczba | B: pole |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 1 | 1 |
| 1 | 1/2 | 2 | 1/2 | 4 | 1 |
| 2 | 1/4 | 4 | 1/4 | 16 | 1 |
| 3 | 1/8 | 8 | 1/8 | 64 | 1 |

A ma dwie jednakowo zmniejszone kopie w każdym kroku, skalę 1/2 i rozłączne wnętrza. Przy nieskończonym powtarzaniu D_A=log(2)/log(2)=1. B ma cztery kopie w tej samej skali; D_B=log(4)/log(2)=2. B zachowuje cały kwadrat. W A suma pól maleje, lecz na etapie trzecim istnieje osiem pełnych kwadratów o dodatnim łącznym polu 1/8. Jeśli pytanie dotyczy wymiaru pokryciowego tej zatrzymanej figury, po coraz drobniejszym podziale kratek nie usuwamy części. Każdy zachowany kwadrat jest wypełniony i jego wnętrze pozostaje pełne. Liczba drobniejszych kratek rośnie proporcjonalnie do kwadratu odwrotności ich boku. Stąd wymiar 2 dla skończonej mozaiki A w rozumieniu geometrycznym, a nie 1 wynikający z hipotetycznej nieskończonej kontynuacji A.

Poprawny raport może brzmieć: „A jest skończoną figurą o dodatnim polu 1/8 po trzech krokach; idealny zbiór graniczny reguły A ma wymiar podobieństwa 1 pod warunkiem ciągłego ponawiania reguły”. Nie zapisuj „wydruk ma wymiar 1” bez określenia, czy opisujesz idealny obiekt, czy jego przybliżenie. To odrębne przedmioty rachunku. Nawet przy identycznym rysunku w danym momencie nie należy zamieniać tych przedmiotów. Liczby 1 i 2 nie są oceną jakości wzoru.

## 2. Prefiks dwóch etapów
| n | C: liczba | C: pole | D: liczba | D: pole | E: liczba | E: pole |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 9 | 9/16 | 9 | 9/16 | 9 | 9/16 |
| 3 | 27 | 27/64 | 36 | 9/16 | 9 | 9/64 |
| 4 | 81 | 81/256 | 144 | 9/16 | 9 | 9/256 |

Wszystkie trzy reguły generują identyczny obraz po n=2; nie tylko tę samą liczbę kratek, ale także te same pozycje i ich boki. Nie sposób więc wybrać jednej reguły na podstawie tego rysunku. Zasada C powtarza F na wszystkich kolejnych poziomach; jej zbiór graniczny ma wymiar podobieństwa log(3)/log(2). D od etapu 3 zachowuje wszystkie części, więc jego zbiór graniczny to dokładnie dziewięć pełnych kwadratów pozostałych po dwóch etapach, niezależnie od drobniejszego podziału. Wymiar pokryciowy wynosi 2, pole pozostaje 9/16. E od etapu 3 zachowuje tylko jedną ćwiartkę z każdej zachowanej kratki. W każdym z dziewięciu kwadratów pozostaje w granicy jego jeden lewy górny punkt. Otrzymujemy skończony zbiór dziewięciu odrębnych punktów, pole 0, wymiar pokryciowy 0.

W D i E nie podstawiamy po prostu początkowej liczby m=3 jako jednolitej reguły. Różne etapy mają inne zasady. W D rysowanie dokładniejszej siatki coraz gęściej wewnątrz tych samych dziewięciu pełnych kwadratów nie zmniejsza pola; w E zawężanie każdego kwadratu do lewego górnego punktu zmniejsza jego pole do zera. Wniosek dotyczy granicy jawnie określonej kontynuacji. Kontrolne pytanie do własnego rozwiązania: czy pierwsze dwa etapy któregokolwiek z trzech opisów rozstrzygają liczbę zachowanych kratek w etapie 3? Nie rozstrzygają bez reguły. Dowodzi tego właśnie porównanie C,D,E, w którym założenie o dalszej kolejności nie jest dopowiedziane z wyglądu rysunku, lecz podane niezależnie. Nie próbujemy takiego rozumowania przenosić do obserwacji rzeczywistych materiałów lub organizmów.

## 3. Pokrycie tego samego obiektu a nowe obiekty
| bok kratki | zatrzymany Z | zmieniająca się abstrakcyjna F |
|---:|---:|---:|
| 1/4 | 9 | 9 |
| 1/8 | 36 | 27 |
| 1/16 | 144 | 81 |
| 1/32 | 576 | 243 |

W Z dziewięć kwadratów po etapie 2 pozostaje wypełnionych. W siatce o połowie boku każdy kwadrat dzieli się na cztery mniejsze, z których wszystkie należą do Z. Zatem liczba komórek potrzebnych do dokładnego przedstawienia wyrównanego do siatki Z wzrasta czterokrotnie przy każdym podziale. W abstrakcyjnym modelu F zostają trzy z czterech ćwiartek, a więc mnożnik wynosi trzy. W tej drugiej kolumnie nie przedstawiamy na nowo identycznej skończonej figury: przedstawiamy jej kolejne, malejące wersje zgodne z nowym krokiem usuwania. Wartość wykładnika związana z pierwszą regułą dalszego dzielenia to log(4)/log(2)=2, a przy drugiej log(3)/log(2). Oba obliczenia są wykonywane dla tego samego stosunku skali 1/2. Związek między liczbą pokryć a wymiarem granicznej F wynika w naszym szczególnym modelu z nieskończonego zachowania tej samej reguły i rozdzielenia wnętrz kopii.

Jeżeli dwie kolumny wyszły takie same, prawdopodobnie pomyliłeś podział pełnego pola z jego zastąpieniem trzema ćwiartkami. Dorysuj w kwadracie z pierwszej kolumny cztery mniejsze kratki i oznacz każdą jako wypełnioną. Następnie w oddzielnym szkicu zaznacz tylko trzy ćwiartki zgodnie z F. Wymiary rysunków w etapie 2 są równe, lecz następny krok oznacza co innego. Raport: „Skończony Z zawiera pole, więc przy dalszym zagęszczaniu pełnej siatki jego wykładnik jest równy 2; idealna F usuwa na każdej skali część pól, a podana stała reguła odpowiada wymiarowi podobieństwa log3/log2”. Nie mówimy, że zmiana gęstości siatki odkrywa określony wymiar w dowolnym rzeczywistym obrazie.

## 4. Liczba kopii i skala razem
| Reguła | m | r | n=2 liczba | n=2 bok | n=2 pole |
|---|---:|---:|---:|---:|---:|
| P | 4 | 1/3 | 16 | 1/9 | 16/81 |
| Q | 4 | 1/2 | 16 | 1/4 | 16/16 |

P zachowuje cztery narożne kratki z dziewięciu, o rozłącznych wnętrzach. D_P=log(4)/log(3), około 1,262. Q zachowuje wszystkie cztery ćwiartki i ma D_Q=2. W obu regułach po dwóch krokach liczba zachowanych kratek wynosi 16. To nie oznacza identycznej skali ani geometrii: bok P wynosi 1/9, bok Q 1/4. Równanie dla wymiaru P ma postać 4(1/3)^D=1, a dla Q 4(1/2)^D=1. Jeżeli otrzymałeś 4 jako wymiar, użyłeś samej liczby kopii bez uwzględnienia skali. Jeżeli otrzymałeś 1/3 jako wymiar P, pomyliłeś pojedynczy stosunek długości z wykładnikiem łączącym tę skalę z liczbą kopii. Należy jawnie zachować oba pola.

Porównanie nie oznacza, że model Q jest „złożony” w jakimkolwiek praktycznym sensie; ma on po prostu pełny dwuwymiarowy kwadrat. Nie mamy też podstaw do wnioskowania o wielkości dowolnej rzeczywistej struktury. Sumy pól po dwóch krokach dotyczą tylko opisanego etapu, a wartości D dotyczą podanego nieskończonego prawa. Dopuszczalny wniosek: dwie reguły mogą mieć identyczny ciąg liczby elementów i różne wykładniki skalowania, ponieważ brakującą informacją jest długość kolejnych kopii.

## 5. Równa zależność skali, różny kształt
G i H zachowują po dwie ćwiartki o boku 1/2 każdego pola. Po trzech krokach mają po osiem kratek boku 1/8, a pole wynosi 8/64=1/8. Przy zadanej nieskończonej regule z rozłączeniem wnętrz kopii wymiar podobieństwa wynosi w obu D=1. Umowny rysunek G po jednym kroku to dwa zajęte górne pola; H po jednym kroku ma pola zajęte na przeciwległych narożnikach. W G kolejne kopie ułożą się w górnym szeregu coraz mniejszych kwadratów. W H układ zachowanych kwadratów ułoży się na przekątnej. Położenie się różni, mimo identycznego N_n. Skończone kwadraty G i H można uzyskać przez inne reguły pozycjonowania przy identycznej liczbie kopii i tej samej skali. Wymiar podobieństwa daje tutaj informację o zależności liczby od skali, nie określa pełnej figury ani pozycji komórek.

Nie potrzebujemy dodatkowego rozstrzygnięcia liczby składowych, momentu geometrycznego, obwodu lub podobieństwa powierzchni. To nie jest takie zadanie. Zamiast tego podaj dwa rysunki (n=1 i n=2), których liczby są identyczne, lecz zajęte miejsca inne. Jeżeli wnioskowałeś o tożsamości geometrycznej z równego wykładnika, rysunki są bezpośrednim kontrprzykładem. Wyobrażone wzory nadal nie mówią nic o właściwościach płuc ani innych rzeczywistych struktur.

## 6. Rozdzielenie kopii
W S formalnie opisano trzy kopie, lecz pierwsze dwa wpisy odpowiadają dokładnie temu samemu miejscu. Faktycznie są tylko dwa odrębne zajęte pola na pierwszym poziomie. T ma trzy różne ćwiartki. Z samego napisu „trzy kopie” w S nie wynika graniczny wymiar log(3)/log(2) w przyjętym szczególnym modelu: liczba odrębnych geometrycznych części jest inna niż liczba zapisów o nich i założenie rozdzielenia nie jest spełnione dla trzech wpisów. Jeżeli dodatkowo przyjmiemy dokładne powtarzanie dwóch różnych ćwiartek zgodnie z regułą G, otrzymamy jej granicę o D=1. To wynik konkretnego uzupełnienia opisu S, nie ogólny wzór na dowolny przypadek nakładania. Trzy kopie mogą się częściowo pokrywać w wielu innych układach, dla których nie przedstawiono wymaganych przesłanek. Nie stosujemy automatycznej korekty ani nie wymyślamy uniwersalnej reguły liczenia.

Raport warunkowy: „S mówi o trzech wpisach, ale dwóch odrębnych miejscach w pierwszym etapie. Podane informacje nie uprawniają do zastosowania wzoru dla trzech rozłącznych kopii. Gdyby dalsza reguła była dokładnie G, graniczny wymiar wyniósłby 1”. Najważniejsze jest słowo warunkowe: dodatkowe założenie nie zostało wywnioskowane tylko z numeru n albo z wielkości pola.

## Samoocena bez punktów
Nazwij sześć kompetencji: granica i etap; identyczny prefiks; zmiana skali przy tym samym obiekcie; współczynnik skali i liczba kopii; jednakowy wymiar a różna geometria; jawny warunek rozdzielenia. Zapisz przy każdej „potrafię uzasadnić”, „potrzebuję ponownego rysunku”, „nie rozróżniam jeszcze”. Nie ma progu, nie jest to ocena zdolności uczestnika ani praktycznych umiejętności klinicznych. Przy niepewnej odpowiedzi wróć do właściwej tabeli. Dwanaście krótkich pytań z uzasadnieniami znajduje się w odrębnym pliku [samosprawdzenia](7_2_praktyka_mozaika_i_granica_samosprawdzenie.gift); nie jest to bank formalnego oceniania.

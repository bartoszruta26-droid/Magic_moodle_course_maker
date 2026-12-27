# 6.7 — Krawędź, pole i luka: rozwiązania oraz samokontrola

Ten klucz odpowiada [zadaniom formującym na papierowych kafelkach](6_7_praktyka_krawedz_pole_luka.md). Zapis X oznacza zajęty kwadrat o zadanym boku, kropka miejsce puste. Nie ma związku liczbowego z ciałem człowieka, żadną chorobą, obrazem medycznym, aparaturą czy badaniem. Posługujemy się wyłącznie geometrią umownej siatki. Zwróć uwagę, że pole i długość granicy mają różne jednostki, również wtedy, gdy przypadkowo są opisane tą samą liczbą.

## A. Równa powierzchnia, odmienny obwód

W R znajdują się dwa wiersze po cztery kafelki, zatem N = 8. W każdym wierszu są trzy poziome wspólne krawędzie. To łącznie 6. Między wierszami są cztery pionowe, czyli E = 6 + 4 = 10. Całkowity obwód wynosi 4 razy 8 − 2 razy 10 = 32 − 20 = 12. Sprawdza się to również poprzez zwykły prostokąt 4 na 2: 2 razy (4 + 2) = 12.

W S również jest osiem kafelków: trzy w pierwszym wierszu, trzy w drugim i dwa w trzecim. Wspólne krawędzie poziome to odpowiednio 2, 2 i 1, czyli 5. Pionowo wiersze pierwsze i drugie mają dwie wspólne pary (kolumny 2 i 3), drugie i trzecie także dwie (kolumny 2 i 3). Stąd E = 5 + 2 + 2 = 9. Obwód to 32 − 18 = 14.

| Wzór | Zajęte kafelki | Pary poziome | Pary pionowe | Obwód |
|---|---:|---:|---:|---:|
| R | 8 | 6 | 4 | 12 |
| S | 8 | 5 | 4 | 14 |

Można sprawdzić wynik S metodą odcinków brzegu, rysując na kartce krawędź wyłącznie tam, gdzie jeden X sąsiaduje z pustym polem lub z zewnętrzem. Każdy zajęty kafelek ma cztery krawędzie: od każdej sumy lokalnej odejmujemy liczbę jego zajętych sąsiadów. W sumie otrzymamy odjęcie każdej wspólnej krawędzi dwa razy. Nie chodzi o odrzucenie całego kafelka mającego sąsiada, tylko o odjęcie dwóch wcześniej liczonych odcinków.

Pole obu wzorów wynosi 8 jednostek kwadratowych. Obwód S jest większy od obwodu R o dwie jednostki długości. Przemianowanie wierszy nie zmienia tej geometrii: dopóki położenia względne i skala pozostają takie same, zmieniła się tylko etykieta współrzędnych. Nie wynika stąd jednak, że każdy układ o ośmiu kafelkach ma jeden z tych dwóch konkretnych obwodów.

## B. Ten sam obwód, inna powierzchnia

| Wzór | Wymiary | Pole | Obwód |
|---|---|---:|---:|
| T | 4 na 3 | 12 | 14 |
| U | 6 na 1 | 6 | 14 |
| Proponowany C | 5 na 2 | 10 | 14 |

Wszystkie trzy prostokąty mają sumę długości dwóch sąsiednich boków 7. Stąd obwód 2 razy 7 = 14. Ich pola obliczamy mnożąc boki i otrzymując odpowiednio 4 razy 3 = 12, 6 razy 1 = 6 oraz 5 razy 2 = 10. Jeśli narysujesz każdy prostokąt na kartce, uzyskasz potwierdzenie, że liczba zajętych kratek jest różna.

W zadaniu szukaliśmy dokładnie jednego obwodu. Można sprawdzić, że przy dodatnich całkowitych długościach boków do wyboru są pary 1/6, 2/5, 3/4 i ich zamiany; zamiana kolejności boków nie zmieni pola ani obwodu. Nie trzeba jednak traktować listy par prostokątnych jako kompletnego wykazu wszystkich możliwych figur o takim obwodzie. Figury z wcięciami, inne wielokąty i układy przestrzenne mogą stanowić kolejne przypadki. Tutaj obliczenia są wystarczające dla zadanych trzech prostokątów.

Wzorcowa odpowiedź: „Obwód 14 jednostek długości odpowiada w naszym przykładzie powierzchniom 6, 10 lub 12 jednostek kwadratowych, zależnie od wybranych wymiarów”. Nie pisz „wielkość 14 figury”, bo nie wiadomo, który wymiar opisano. Jeśli inny raport podaje pole 14, to nie jest potwierdzenie zgodności obwodu.

## C. Granica nie jest tylko zewnętrzną otoczką

W V jest osiem zajętych kafelków, a centralna kropka tworzy jedną zamkniętą lukę. Środkowa kropka ma czterech sąsiadów X. Nie można przejść od niej do brzegu planszy przez połączone wspólnymi krawędziami puste pola. To dowodzi, że jest luką w wybranym modelu. Nie wolno zmieniać sposobu sąsiedztwa podczas rozwiązywania zadania.

Zewnętrzna otoczka to kwadrat 3 na 3, zatem obwód zewnętrzny wynosi 12. Wewnętrzny brzeg pojedynczej pustej kratki to 4. Łącznie 12 + 4 = 16. Zgodnie z równaniem N/E: w górnym i dolnym wierszu są po dwie poziome pary, razem cztery. W lewej i prawej kolumnie są po dwie pionowe pary, również cztery. E = 8. Łączna granica wynosi 32 − 16 = 16. Można zauważyć, że równanie liczy zarówno brzeg zewnętrzny, jak i wewnętrzny, ponieważ obie grupy odcinków oddzielają zajęty kafelek od pustego pola.

Opis bez dopisku „obwód 12” jest zrozumiały tylko przy odpowiednio uzgodnionym znaczeniu; w naszym raporcie odbiorca chce znać całkowitą długość brzegu. Wzorcowy zapis: „V: pole 8 jednostek kwadratowych, brzeg zewnętrzny 12, brzeg wewnętrznej luki 4, razem 16 jednostek długości; jedna luka według wspólnej krawędzi”. Nie utożsamiaj obwodu prostokąta otaczającego z całkowitym brzegiem zaznaczonej figury.

## D. Zmniejszenie powierzchni bez zmniejszenia całkowitego obwodu

Wzór W jest taki sam jak V: N = 8, E = 8, pole 8, granica całkowita 16, w tym 12 zewnętrzna i 4 wewnętrzna. W Z usunięto górny środkowy kafelek. Wcześniej miał on dwóch zajętych sąsiadów: po lewej i prawej; środkowa kratka pod nim była pusta. Po usunięciu N wynosi 7, a E wynosi 6. Obliczenie całkowitej granicy to 4 razy 7 − 2 razy 6 = 28 − 12 = 16.

W Z środkowa kropka ma drogę do brzegu przez górną kropkę. Nie ma wewnętrznej, zamkniętej luki. Wszystkie 16 jednostek brzegu zajętych kafelków stanowi granicę zewnętrzną według przyjętej definicji, włącznie z odcinkami we wcięciu. Prostokąt otaczający oba wzory nadal ma wymiary 3 na 3 i jego obwód 12. W tym przypadku opis zewnętrznego brzegu figury nie jest więc opisem obwodu prostokąta otaczającego.

| Wzór | N | E | Pole | Zewnętrzny | Wewnętrzny | Łączny |
|---|---:|---:|---:|---:|---:|---:|
| W | 8 | 8 | 8 | 12 | 4 | 16 |
| Z | 7 | 6 | 7 | 16 | 0 | 16 |

Usunięcie kafelka o dwóch zajętych sąsiadach zmniejsza N o jeden i E o dwa. Zmiana całkowitej granicy wynosi −4 + 4 = 0. Usunięcie odizolowanego kafelka zmniejsza N o jeden, nie zmieniając E, zatem zmniejsza granicę o cztery jednostki. To dwa różne przypadki całkowicie określonej siatki. Wymaga się jawnej liczby wspólnych krawędzi, a nie samej informacji „usunięto jedno pole”. Nie stosujemy tego do żadnych struktur niezdefiniowanych tak jak papierowa plansza.

## E. Skala liniowa i kwadratowa

A ma 10 X, dwa sąsiadujące puste pola pośrodku tworzą jedną lukę. Jej granica jest prostokątem 2 na 1, długość 6. Granica zewnętrzna prostokąta 4 na 3 wynosi 14. Łącznie mamy 20. Można potwierdzić E: w poziomie górny wiersz trzy, środkowy zero, dolny trzy, czyli 6. Pionowo między pierwszym i drugim wierszem dwie i między drugim i trzecim dwie, czyli 4. E = 10, a 4 razy 10 − 2 razy 10 = 20.

B ma również 10 X, ale tylko jedna z kropek, w wierszu 2 kolumnie 2, znajduje się w zamkniętej luce. Kropka w górnym prawym narożniku styka się z zewnętrzem, a nie ze środkową kropką. Granica wewnętrzna to cztery krawędzie wokół centralnej kropki. W B pary poziome: 2 + 1 + 3 = 6; pionowe: 2 + 3 = 5. E = 11, granica 40 − 22 = 18. Zatem zewnętrzny brzeg ma 18 − 4 = 14.

| Wzór i skala | Liczba kafelków | Pole | Brzeg zewnętrzny | Brzeg wewnętrzny | Łączny |
|---|---:|---:|---:|---:|---:|
| A, bok 1 | 10 | 10 | 14 | 6 | 20 |
| B, bok 1 | 10 | 10 | 14 | 4 | 18 |
| A, bok 2 | 10 | 40 | 28 | 12 | 40 |
| B, bok 2 | 10 | 40 | 28 | 8 | 36 |

Podwojenie boku podwaja długość każdego odcinka, więc podwaja długość całkowitej granicy. Pole kwadratu o boku 2 wynosi 4, stąd dziesięć kafelków daje 40 jednostek kwadratowych. Liczność kafelków oraz układ ich sąsiedztwa pozostają niezmienione. Liczba zamkniętych luk w obu planszach wynosi jeden przy obu skalach, lecz ich powierzchnie różnią się: A ma dwie puste kratki wewnętrzne, B jedną. W przypadku A ze skalą drugą pole i całkowita granica mają tę samą liczbę 40; to przypadkowa zgodność liczb o różnych rodzajach jednostek. Nie znaczy to, że powierzchnia stała się długością.

## F. Znana liczność, nieznana geometria

J: z pełnego rysunku V odczytujemy pole 8, granicę zewnętrzną 12, wewnętrzną 4, liczbę luk 1. K: wiemy tylko, że osiem zajętych kafelków o boku 1 daje pole 8. Mogą być ułożone jako pełny prostokąt 4 na 2 bez żadnej luki; w takim układzie brzeg byłby 12. Mogą zostać ułożone jako V z jedną luką i całkowitym brzegiem 16. To dwa konstruktywne kontrprzykłady. Nie wolno wyciągnąć z samej liczby ośmiu kafelków wniosku o liczbie luk.

L: zachowana liczba 16 jest odnotowana jako całkowita długość granicy, lecz brak jednostki i rysunku. Z tego zapisu nie wynika skala, pole, podział granicy ani liczba luk. Nie wolno nazwać nieznanego pola zerem lub założyć boku 1. Wzorcowy raport: „J: pełna geometria w zakresie podanej planszy i skali; K: pole 8 przy podanym boku, pozostałe cechy nieustalone; L: liczba 16 opisana jako łączna granica, brak potwierdzonej jednostki i układu”. Zachowujemy w archiwum także zapisy niepełne, ale nie prezentujemy ich jako kompletnych.

## ✅ Samoocena bez zaliczenia

W każdym zadaniu wybierz „samodzielnie”, „z kluczem” lub „do powtórzenia”. Sprawdź poprawność liczb i granicę wniosku: A wspólne krawędzie, B jednostki, C zamknięcie, D zmiana po usunięciu, E skala, F braki. Nie wyliczaj wyniku zbiorczego ani nie utożsamiaj rozwiązania z kompetencją kliniczną. Przejdź do [12 pytań](6_7_praktyka_krawedz_pole_luka_samosprawdzenie.md). Recenzja dydaktyczna i render Moodle nie były wykonane.

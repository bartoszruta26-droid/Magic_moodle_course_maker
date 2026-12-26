# 36.1 • Klucz formujący: maska i niejednoznaczność wzoru

Samokontrola, nie egzamin. Rozwiązania dotyczą wyłącznie wymyślonych kart papierowych. Jeżeli odpowiedź różni się zapisem, ale zachowuje zakres danych, warunki modelu i poprawne uzasadnienie, jest równoważna. Nie przypisujemy punktów ani poziomów kwalifikacji klinicznej.

## A. Zbiór uzupełnień

W odkrytych miejscach znajdują się dwie jedynki (1 i 5) oraz dwa zera (3 i 7). Cztery pola 2,4,6,8 są nieznane. Przykładowe rozwiązania, w których różnice liczymy względem pierwszego szeregu:

| Rząd | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | Jedynki | Różnice względem pierwszego |
|---|---|---|---|---|---|---|---|---|---|---|
| A1 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 2 | 0 |
| A2 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 6 | 4 |
| A3 | 1 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 4 | 2 |
| A4 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 0 | 5 | 3 |

Każdy widok zastosowany do tych czterech szeregów daje dokładnie ten sam wynik, mimo że różnią się w zakrytej części. To konstruktywny dowód, nie twierdzenie o tym, że jedna możliwość jest bardziej prawdopodobna. Pytanie o białą pozycję 3 jest rozstrzygnięte, ponieważ symbol 0 jest jawnie widoczny. Pytanie o dokładnie cztery jedynki jest nierozstrzygnięte: A3 spełnia warunek, A1 mu przeczy, oba pasują do widoku. Pytanie o przynajmniej dwie jedynki jest rozstrzygnięte twierdząco, bo te dwie pozycje są odkryte. Dolna granica to dwa, górna sześć. Każde z czterech zakrytych pól ma dwie niezależne możliwości, zatem istnieje 2×2×2×2=16 różnych pełnych rzędów. Liczba ta nie określa ich prawdopodobieństwa: do tego potrzeba modelu losowania, którego nie zdefiniowano. Błąd „średnia odkrytych pól to połowa, więc pełny rząd ma cztery jedynki” można obalić pokazując A1 i A2. Dobrze sformułowana odpowiedź wymienia warunki niezależnego doboru symboli i nie myli braku wiedzy z równą szansą. Jeżeli zapisałeś cztery identyczne rzędy, wróć do pola 2 i zmień tylko ten zakryty symbol; porównaj z widokiem, który nadal jest identyczny.

## B. Współrzędne zachowane

| Karta | Maska | Widok w oryginalnym numerowaniu | Znaczenie w katalogu dwóch kart |
|---|---|---|---|
| A | M1 | 1=0,3=0,5=0,7=0 | A lub B |
| B | M1 | 1=0,3=0,5=0,7=0 | A lub B |
| A | M2 | 2=1,4=1,6=1,8=1 | tylko A |
| B | M2 | 2=0,4=0,6=0,8=0 | tylko B |

Maska M1 daje ten sam widok dwóch kandydatów, natomiast M2 ich rozróżnia przy założeniu, że nie istnieje trzeci kandydat. A/M1 i B/M2 mają te same cztery wartości, ale odnoszą się do innych pozycji. To nie jest ta sama informacja indeksowana. Po usunięciu numerów wartości stają się nieodróżnialne, a odbiorca nie wie, czy pierwsze zero opisuje pole 1, czy pole 2. Nowa numeracja kopii oznacza kolejność w pliku, nie położenie w oryginale. Przykład etykiety: „A/M1, porządek w kopii 1–4, oryginał 1,3,5,7; wersja źródła zgodna z kartą zadania”. Uzupełnij analogiczne oznaczenia dla pozostałych kombinacji. Jeżeli wynik opisałeś „M2 zawsze lepsza”, ogranicz zdanie do dwóch konkretnych kandydatów: istnieje trzeci papierowy wzór, który ma wszystkie wartości parzyste równe zeru, a nieparzyste równe jedynce, więc pod M2 pasowałby tak samo jak B. Właściwość widoku zależy zarówno od maski, jak od zbioru kandydatów. Nie wynika z niej instrukcja wyboru parametrów aparatury. Celem rozumowania jest nauczenie czytelnika, by nie traktował zapisu bez współrzędnych jako wystarczającego dowodu.

## C. Pokrycie i duplikaty

| Maska | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| A | ✓ | ✓ | ✓ | ✓ | – | – | – | – |
| B | – | – | ✓ | ✓ | ✓ | ✓ | – | – |
| C | ✓ | ✓ | ✓ | ✓ | – | – | – | – |
| D | – | – | – | – | – | – | ✓ | ✓ |

Suma pokazanych pól liczona z powtórzeniami to 4+4+4+2=14. A+B obejmuje sześć różnych pól, A+B+C nadal sześć, ponieważ C nie wnosi nowych pozycji. A+B+C+D obejmuje wszystkie osiem. Przy założeniu zgodności zapisów i dawnego odniesienia do niezmienionej karty pełny rząd staje się wtedy określony. Pierwsza notatka brzmi: „K, A+B, pozycje 1–6 widoczne, pozycje 7–8 zakryte, brak podstawy do pełnego odtworzenia”. Druga: „K, A+B+D, pozycje 1–8 widoczne, sprawdzenie tożsamości wersji i zgodności pól wspólnych jest odrębnym warunkiem, w modelu założonym”. Nie liczmy D jako dowodu pokrycia, dopóki rzeczywiście nie istnieje zapis D. Mapa wskazuje potencjalny zakres tego widoku, nie dowodzi, że dokument został udostępniony i poprawnie przypisany. C stanowi kopię A, a zatem nie jest niezależnym powtórzeniem. Jeżeli dwie maski wyglądają podobnie, nadal sprawdź ich zbiory numerów, bo wygląd nie identyfikuje zakresu. Gdy ktoś przedstawia 14 widocznych symboli jako „14 z 8”, oznacza to pomieszanie pokazania z pozycją. Podsumowanie powinno wyjaśnić licznik, zamiast usuwać rozbieżność przez dowolne zaokrąglenie.

## D. Wspólna część i rozbieżność

Pozycje wspólne X i Y to 3,5,7. Zgodność: 5=0 i 7=1. Rozbieżność: 3=1 w X, 3=0 w Y. Pozycja 1 występuje tylko w X; jej brak w Y nie oznacza zera. W pierwszej możliwej historii karta faktycznie zmienia zawartość pola 3 między wersjami. W drugiej jedna transkrypcja jest błędna, natomiast pełny rząd pozostaje bez zmian. Trzecia historia może dotyczyć przypisania dokumentu do innej karty o omyłkowo powtórzonym identyfikatorze. Żadna z tych historii nie jest ustalona przez same pary numer-symbol. Przykładowe pytania: „Czy istnieje wskazanie materiału źródłowego każdej wersji?”, „Kiedy została utworzona wersja i kiedy nastąpił odczyt?”, „Czy numerowanie pozycji było identyczne w obu zapisach?”. Zapisz oryginalne wartości, wersję, dokładny zakres wspólny, status rozbieżności i ewentualne późniejsze objaśnienie. Nie zastępuj starego odczytu bez zachowania jego historii, ponieważ to utrudniłoby sprawdzenie hipotez. Poprawne uzasadnienie odróżnia dowód zmiany od dowodu odmiennego zapisu. Nawet przy znajomości wszystkich pól obu wersji nie znamy automatycznie przyczyny ich różnicy. Jeżeli opis sugeruje „sprzeczność tylko na jednej pozycji, a więc pozostały pełny wzór jest identyczny”, wskaż nieobserwowane pola i zakres wspólnej części. Można potwierdzić zgodność dwóch pozycji, nie zaś ciągłość wszystkich symboli.

## E. Katalog warunkowy

Widok 1=1,3=1,5=1 pasuje do U i V, ale wyklucza W, ponieważ jego piąta pozycja jest zerem. Dla pary U,V pozycja 7 jest czarna, pozycja 8 nie jest wspólna (U=0,V=1), obecność białego pola nie jest wspólna (U ma zera, V nie). Oba mają co najmniej cztery jedynki, lecz tylko pod warunkiem rozpatrywania właśnie tych kandydatów. Dopisanie pozycji 2=0 eliminuje V. W tym katalogu zostaje U. Wniosek nie mówi, że U jest jedyny spośród wszystkich możliwych szeregów binarnych: na przykład T=1 0 1 1 1 0 0 0 pasuje do wszystkich czterech ujawnionych wartości, ale nie jest U. U i T różnią się między innymi w pozycji 4 oraz 7. Ta konstrukcja pokazuje, jak założone ograniczenia modelu prowadzą do rozstrzygnięcia warunkowego. Nie ma sprzeczności między pewnością „w katalogu jest tylko U” i niepewnością „nie znam całej karty bez katalogu”. Poprawna notatka powinna wymieniać oba zakresy: zakres widoku i zakres dopuszczonych hipotez. Jeżeli podczas eliminacji usunąłeś U z powodu niezapisanej pozycji 4, zaznacz, że brak odczytu nie jest dodatkowym ograniczeniem. Jeśli próbujesz rozszerzać listę możliwości, zbuduj kandydatów zmieniając wyłącznie zakryte pola, nie pola z dokumentu.

## F. Precyzyjny raport

Naprzemienny rząd rozpoczynający się jedynką wygląda 1 0 1 0 1 0 1 0. Ujawnione pola 1,2,8 pasują, lecz pole 4=1 przeczy wartości 0 w postulowanym rzędzie. To wystarcza do odrzucenia właśnie tego pełnego wzoru. Inny naprzemienny rząd, zaczynający się zerem, również nie pasuje, bo przeczy polu 1. Nie trzeba znać zakrytych pól, żeby obalić te dwa konkretne twierdzenia. Nadal jednak istnieją liczne wzory zgodne z czterema widocznymi pozycjami; nie można po prostu zastąpić zdania dostawcy inną pełną historią.

Wersja robocza notatki: „S v3: zapis czterech ponumerowanych pól, 1=1,2=0,4=1,8=0. Zakres: cztery z ośmiu, brak 3,5,6,7. Twierdzenie o pełnej naprzemienności jest niezgodne z zapisanym polem 4 dla wzoru zaczynającego się od 1 oraz z polem 1 dla wzoru zaczynającego się od 0. Pełny wzór pozostaje nieokreślony, nie udostępniono dodatkowego katalogu”. Zauważ, że zdanie nie formułuje opinii o jakości urządzenia, osobie ani wiarygodności całej dziedziny; dotyczy jednego konkretnego twierdzenia. Można następnie przytoczyć przykładowy zgodny pełny rząd S1=1 0 0 1 0 0 0 0 i S2=1 0 1 1 1 1 1 0. Są dwa różne, wystarczą jako kontrprzykłady do jednoznacznego odtworzenia. Nie zastępuj źródła jednym z nich w rzeczywistej dokumentacji. W ćwiczeniu oznacz je jako konstrukcje logiczne. Drugie odczytanie notatki powinno sprawdzić, czy wszystkie zdania odnoszą się do podanych pól, czy któreś mówi o rzekomej pełnej serii bez uzasadnienia.

## Samoocena bez stopni

| Umiejętność | Potrafię samodzielnie | Wymaga powrotu do ćwiczenia |
|---|---|---|
| Rozróżniam znak 0 od zakrytego pola | Uzasadniam na A | Wypełniam automatycznie |
| Zachowuję pozycje i maskę | Wskazuję różnicę w B | Porównuję same wartości |
| Liczę różne pozycje, nie kopie | W C uzasadniam 14 i 8 | Sumuję zakresy bez części wspólnej |
| Rozpoznaję konflikt informacji | Zostawiam wersje na D | Bezzasadnie nadpisuję starszy zapis |
| Ograniczam wniosek do katalogu | Pokazuję T w E | Utożsamiam katalog ze światem |
| Obalam określone twierdzenie | Wskazuję pozycję w F | Odtwarzam cały rząd bez podstaw |

Po wybraniu jednego pola wymagającego poprawy wykonaj podobne zadanie na nowych, wymyślonych ośmiu polach. Nie jest to zaliczenie ani dowód sprawności w badaniu człowieka. Odpowiedzi do dodatkowych pytań znajdują się w oddzielnym pliku samosprawdzenia.
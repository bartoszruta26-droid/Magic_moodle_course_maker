# 10.9. Klucz samodzielny — wspólna dostępność zasobów

Wszystkie wpisy odnoszą się do fikcyjnej tablicy bibliotecznego warsztatu dokumentacji. Nie opisują rehabilitacji, kolejki pacjentów, czasu zabiegów, doboru personelu, priorytetów zdrowotnych lub planowania rzeczywistej opieki. Żetony R i S są wyłącznie abstrakcyjnymi symbolami możliwości zdefiniowanych w zadaniu. Przed sprawdzeniem wyniku zapisz definicję rodzaju karty, jej wymagania oraz zakres tabeli. Jeżeli własne rozwiązanie używa symboli „1” lub „0”, koniecznie odróżnij od nich stan nieznany. 

## A. Cztery, cztery, osiem, dwa i sześć — różne wielkości

| Blok | R | S | W możliwe? |
|---|---|---|---|
| T1 | wolny | zajęty | nie |
| T2 | wolny | wolny | tak |
| T3 | wolny | zajęty | nie |
| T4 | zajęty | wolny | nie |
| T5 | zajęty | wolny | nie |
| T6 | wolny | wolny | tak |

R jest wolny w czterech pozycjach, S też w czterech. Suma wynosi osiem pozycji zasób–blok. Część wspólna ma dwa bloki T2 i T6. Co najmniej jeden zasób jest wolny we wszystkich sześciu blokach. Jeśli obliczymy 4+4−2=6, odejmujemy podwójnie policzone wspólne identyfikatory T2 i T6; jest to liczba różnych bloków z co najmniej jedną możliwością. Nie oznacza liczby wszystkich żetonów dostępnych w tabeli, gdyż niektóre bloki zawierają dwa żetony.

Zadanie P, wymagające wyłącznie R, mogłoby zostać przypisane do T1,T2,T3,T6. O ile żadne inne zadanie nie zostało przypisane, wszystkie są możliwościami. Nie oznacza to czterech potwierdzonych rezerwacji lub ukończonych prac. Jeśli ktoś pyta wyłącznie o W, należy podać dwa, nie osiem ani sześć. Każda liczba jest poprawna dla swojego pytania. Nie jest poprawne stwierdzenie „jest osiem terminów” bez definicji, ponieważ numeracja zawiera tylko sześć różnych bloków. 

**Kontrola spójności:** cztery wiersze z jednym wolnym żetonem i dwa z dwoma dają 4×1+2×2=8 pozycji. Tę samą sumę można uzyskać przez dodanie liczby wolnych pól w kolumnach. Porównanie obydwu sposobów pomaga sprawdzić, czy nie dodano któregoś bloku jeszcze raz do tabeli.

## B. Dostępność dwóch bloków nie oznacza ciągłości

W B wspólne bloki to T2,T5,T7. Każdy może być pojedynczą możliwością W1. Żadne dwa z tych trzech bloków nie są bezpośrednio kolejne, więc nie ma możliwości W2 w pierwotnym modelu, mimo że liczba wspólnych bloków przewyższa dwa. Wymóg ciągłości jest odrębnym warunkiem, nie wynika z liczby dostępnych pozycji.

Po udostępnieniu S w T4 otrzymujemy wspólne T2,T4,T5,T7. Jedyna para sąsiadujących wspólnych bloków to T4–T5. Po hipotetycznym przypisaniu jednej karty W2 do tej pary oba żetony zostają wykorzystane w obydwu blokach. Wspólne pojedyncze bloki pozostałe dla W1 to T2 i T7. Jeśli w innym hipotetycznym wariancie pojawi się długa sekwencja wolnych wspólnych bloków T4,T5,T6, istnieją dwie możliwe pary T4–T5 oraz T5–T6, lecz nie dwie niezależne, równoczesne rezerwacje W2, gdyż obie pary używałyby tych samych zasobów w T5.

W opisie tabeli zachowujemy oddzielnie „możliwy początek pary” i „pozycje zajęte po wybraniu pary”. Nie można po prostu sumować każdej możliwej pary, ponieważ mogą mieć wspólne elementy. Ta zależność jest ważna tylko w umownym modelu, gdzie zadanie W2 ma wymóg dwóch sąsiednich bloków. Nie wyznacza czasu rehabilitacji, żadnej kolejności klinicznej ani zasad organizacji rzeczywistych usług. Zależy wyłącznie od reguły zdefiniowanej w historyjce.

## C. Jedno wolne pole R potrzebne obu typom

Trzy wspólne bloki oznaczają możliwość W w każdym z T1,T2,T3. Jednocześnie w każdym z tych bloków możliwe jest P, jeśli nie ma innego przydziału. To dwa opisy możliwości alternatywnych opartych na tym samym żetonie R, a nie sześć niezależnych przydziałów.

| Blok | Przykładowe przypisanie | R wykorzystany | S wykorzystany |
|---|---|---|---|
| T1 | W | tak | tak |
| T2 | W | tak | tak |
| T3 | P | tak | nie |

W tym przykładowym przypisaniu są trzy karty. Nie da się równocześnie przypisać dodatkowego W lub P w żadnym z tych bloków, ponieważ wszystkie trzy pozycje R zostały wykorzystane. Nawet jeżeli w T3 pozostaje S, nie spełnia sam wymagania W ani P. Dodanie dwóch zbiorów możliwości bez uwzględnienia wspólnego zasobu prowadzi do podwójnego liczenia. 

Po wprowadzeniu Q, które wymaga tylko S, można w odrębnym wariancie umieścić P i Q w tym samym bloku, gdyż wykorzystują różne żetony. Nie można do nich dołożyć W, ponieważ W potrzebuje obu wykorzystanych zasobów. Możemy więc przygotować dwa alternatywne warianty opisu T3: jedna karta W albo dwie karty różnych typów P i Q. Nie oznacza to równoważności wykonanej pracy, ponieważ w modelu to różne rodzaje kart. 

W raporcie nie można przedstawiać wariantu W i wariantu P+Q jako dwóch zamkniętych przydziałów równocześnie. To możliwość wyboru pomiędzy przypisaniami. Nie ma informacji, że jeden typ karty jest lepszy, ważniejszy lub ma być realizowany wcześniej. Takie kryteria nie zostały zdefiniowane, tym bardziej nie można ich tworzyć dla rzeczywistych osób.

## D. Niewiadome i znane blokady pod tym samym pytaniem

| Blok | W możliwe w opisie D? | Powód |
|---|---|---|
| T1 | tak | oba wolne |
| T2 | nierozstrzygnięte | R wolny, S nieznany |
| T3 | nie | R zajęty niezależnie od S |
| T4 | nierozstrzygnięte | S wolny, R nieznany |
| T5 | nie | S zajęty |

T1 jest jedyną udokumentowaną możliwością. W hipotetycznym wariancie wszystkie nieopisane stany są wolne, możliwe są T1,T2,T4, czyli trzy. W wariancie wszystkie są zajęte, pozostaje T1, czyli jeden blok. W zadaniu nie można ustalić faktycznej liczby możliwości dokładniej niż przez podanie potwierdzonego jednego i dwóch nierozstrzygniętych przypadków. Nie ma informacji, które uzupełnienie jest prawdopodobne. Nie przypisujemy im prawdopodobieństwa ani nie traktujemy hipotetycznych liczb jako wyników pomiaru.

Stan S w T3 nie jest konieczny do odpowiedzi o W, bo R już jest zajęty. Jednak przy pytaniu o Q wymagające tylko S ten sam brak ma znaczenie. Nie wolno więc globalnie usuwać tej komórki z tabeli ani zamieniać jej na wartość „nie dotyczy”. Dotyczy innych pytań, mimo że nie rozstrzyga danego warunku. Wygodnym zapisem jest osobne pole źródłowe S=nieznany i pole pochodne W=nie w T3. W ten sposób zachowujemy zarówno rzeczywistą informację, jak i wniosek wyprowadzony dla konkretnej definicji zadania.

W komunikacie tekstowym odróżniamy trzy stany słowami, nie tylko kolorem. Jeśli czytelnik nie odczyta barwy, nadal zobaczy „wolny”, „zajęty” lub „nieznany”.

## E. Stan archiwum, zdarzenia rezerwacji i wykonanie

| Wersja | Karta | Zdarzenie | Blok |
|---|---|---|---|
| 1 | W1 | rezerwacja | T1 |
| 2 | W1 | odwołanie | T1 |
| 2 | W1 | rezerwacja | T3 |
| 3 | W2 | rezerwacja | T1 |

W archiwum są dwie unikalne karty. Zdarzenia rezerwacji są trzy, odwołanie jedno. Według wersji 3 aktualne rezerwacje: W1:T3, W2:T1. Nie ma równoczesnego konfliktu w T1, ponieważ późniejszy zapis rezerwacji W2 następuje po jawnie opisanym zwolnieniu wcześniejszej rezerwacji. Nie musimy usuwać z archiwum historycznego W1:T1, aby otrzymać poprawny aktualny stan. Zdarzenia i stan końcowy są odrębnymi częściami dokumentacji.

W odrębnym wariancie, bez zapisu odwołania W1:T1 i bez informacji o jego zwolnieniu, opis aktualnego bloku staje się niepełny. Nie możemy automatycznie uznać, że T3 zastąpił T1, jeżeli relacji nie zapisano. Wtedy dwa historyczne zdarzenia T1 mogą wymagać wyjaśnienia. Raport powinien zachować brak i nie stwierdzać ani pewnego konfliktu, ani pewnego zwolnienia. Nie należy arbitralnie uzupełniać zdarzenia, które nie występuje w danej wersji archiwum. 

Podsumowanie: „Dwie karty, trzy zdarzenia rezerwacji, jedno odwołanie; według ostatniej pełnej wersji dwie rezerwacje aktualne. Wykonanie obu kart nieudokumentowane”. Nie można konkludować, że nikt nie wykonał pracy, ponieważ brak potwierdzenia nie jest zapisem zaniechania. Katalog dotyczy wyłącznie fikcyjnej czynności redakcyjnej, nie jej rzeczywistej realizacji.

## F. Równa suma wolnych pozycji, różna część wspólna

| Arkusz | R wolne | S wolne | Suma pozycji | W możliwe wspólnie |
|---|---:|---:|---:|---:|
| F1 | 4 | 4 | 8 | 2 (T1,T2) |
| F2 | 4 | 4 | 8 | 4 (T1,T2,T3,T4) |

P ma cztery możliwe bloki w każdym arkuszu. Q również cztery, lecz ich identyfikatory w F1 dla Q to T1,T2,T5,T6, a w F2 T1,T2,T3,T4. Przy założeniu „wyłącznie W” maksymalna liczba kart w tej abstrakcyjnej tabeli to 2 lub 4, bo W potrzebuje wspólnej pozycji. Przy założeniu „wyłącznie równoczesne P+Q” można utworzyć odpowiednio dwa lub cztery zestawy po dwie karty. Oznacza to 4 lub 8 kart tej konkretnej definicji, jeśli liczymy karty w takich wspólnych zestawach. Nie oznacza to równoważności W z P+Q. Gdy P i Q mogą być przypisane oddzielnie, możliwe jest wykorzystanie wszystkich ośmiu pozycji zasób–blok również w F1, lecz nie są to wówczas wyłącznie wspólne zestawy P+Q. Warunek jednoczesności zmienia wynik.

Raport: „W obu sześcioblokowych arkuszach jest osiem wolnych pozycji zasób–blok. Dla fikcyjnego typu W wymagającego obu żetonów równocześnie F1 ma dwie, F2 cztery możliwe pozycje. Zapis dotyczy dostępności przed przypisaniem, nie potwierdzenia wykonania”. Nie wnioskujemy o rzeczywistych usługach, priorytetach lub sytuacji zdrowotnej.

## ✅ Samoocena bez progu

| Stacja | Wynik do przejrzenia | Rozumienie do przejrzenia |
|---|---|---|
| A | liczby 4,4,8,2,6 | znaczenie mianowników |
| B | wspólne pary i reszta | ciągłość i nakładanie |
| C | poprawne warianty | ten sam zasób nie jest podwójnie wolny |
| D | trzy kategorie stanów | brak różny od nieosiągalności |
| E | zdarzenia i stan | wykonanie nie jest rezerwacją |
| F | porównanie wymagań | równa suma nie daje tej samej jednoczesności |

Zaznacz „potrafię wyjaśnić” lub „wracam do modelu”. Nie ma progu zaliczenia. Poprawkę wpisz obok pierwotnego wyniku wraz z przyczyną. Nie wykorzystuj arkusza do planowania czyjegokolwiek leczenia. Wymagany przegląd merytoryczny przed zastosowaniem szkoleniowym.

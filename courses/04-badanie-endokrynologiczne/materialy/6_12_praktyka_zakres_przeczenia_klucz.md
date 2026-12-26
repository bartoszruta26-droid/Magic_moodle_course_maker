# 6.12 • Klucz formujący: zakres przeczenia

Materiał logiczny do samodzielnej pracy, bez oceny i realnych danych. Uzasadnienie jest ważniejsze niż samo zaznaczenie statusu. Odpowiedź może być sformułowana inaczej, jeżeli zachowuje zakres obiektów, predykatów, czas i warunki logiczne. Nie stosujemy ćwiczeń do stwierdzania czegokolwiek o stanie zdrowia.

## A. Uzasadnienie pojedynczym kontrprzykładem

| Twierdzenie | Status | Wyjaśnienie |
|---|---|---|
| a. Wszystkie mają znaczek | Zaprzeczone | K3 i K4 nie mają |
| b. Żadna nie ma znaczka | Zaprzeczone | K1 i K2 mają |
| c. Nie wszystkie mają znaczek | Potwierdzone | K3 wystarcza |
| d. Przynajmniej jedna ma | Potwierdzone | K1 wystarcza |
| e. Dokładnie trzy mają | Nierozstrzygnięte | K5 może mieć lub nie |
| f. Przynajmniej cztery mają | Zaprzeczone | Maksymalnie trzy mogą mieć |

Jeśli K5 ma znaczek, pełny wykaz obejmuje trzy koperty z czerwonym znaczkiem; jeśli nie, obejmuje dwie. Znamy zakres całego zbioru, ale nie znamy jednego statusu. Nie wolno wnioskować, że K5 jest bez znaczka, tylko dlatego, że informacja o nim nie została rozstrzygnięta. Przedział możliwości to 2–3, a nie liczba dokładna. Wszystkie twierdzenia a,b,c,d,f pozostają o tym samym statusie w obu możliwych uzupełnieniach. Jest to metoda kontrprzykładu: aby zaprzeczyć zdaniu dotyczącym każdego obiektu, wystarczy konkretny obiekt niespełniający wymagania. W drugą stronę, wykazanie właściwości u każdego elementu wymaga sprawdzenia całego ustalonego zakresu albo prawdziwej reguły wiążącej je wszystkie. „Wszyscy z pięciu znanych” może odnosić się do pełnego spisu przedmiotów, nawet jeżeli jedna właściwość nie jest ustalona. „Wszyscy z tych, których stan ustalono” dotyczy tylko K1–K4, nie całej piątki. Jedna fraza może być prawdziwa w mniejszym zakresie, a niepotwierdzona w większym. Jeżeli wstawiono status „fałsz” przy zdaniu e, zbuduj dwa pełne wykazy: oba muszą zachować K1–K4, a w K5 wpisać odpowiednio „tak” i „nie”. Pierwszy wykaz spełnia e, drugi mu przeczy. Pokazuje to nierozstrzygnięcie zamiast zaprzeczenia.

## B. Założenie kompletności

| Karta | Z | O |
|---|---|---|
| P | kwadratowa | kwadratowa |
| Q | niekwadratowa | status nieustalony |
| R | kwadratowa | kwadratowa |
| S | niekwadratowa | status nieustalony |

W Z założono, że każdy kwadratowy element z wyraźnie ograniczonego zbioru jest wymieniony, a każdy wpis jest poprawny. Q i S nie znajdują się na tak zdefiniowanej liście. W O przyjęto natomiast, że jest to fragment dokumentów, więc ich brak może oznaczać nieudostępniony zapis. Przykładowa historia O1: P,Q,R są kwadratowe, S nie. Historia O2: P,R,S są kwadratowe, Q nie. Obie są zgodne z tym, że znamy tylko dwa pozytywne wpisy P,R, ale obie przeczą pełnemu Z przypisanemu do dokładnie tej samej wersji i założeniu poprawności. Może się też okazać, że O i Z mają inne wersje i rozbieżność wynika z prawdziwej zmiany zbioru. Bez jawnego związku wersji nie wolno połączyć ich jako jednego kompletnego źródła.

Przykładowe etykiety: „Z vA, zamknięta lista kwadratowych kart z P,Q,R,S, kompletność i poprawność przyjęte w ćwiczeniu” oraz „O, fragment o nieustalonym pokryciu, kwadratowość P,R potwierdzona w zapisie, Q,S nieustalone”. Obie listy mają identyczne dwa wiersze treści, ale przypisane do nich warunki zmieniają to, co z nich wynika. Sam napis „kompletny” nie zastępuje niezależnej kontroli zakresu i poprawności rzeczywistych dokumentów. Najpierw należy wskazać, do czego odnosi się kompletność: do obiektów, pól, wersji lub określonej cechy. Na przykład wykaz wszystkich kart kwadratowych nie musi zawierać informacji, czy mają podpis. Jeżeli do O dopiszesz podobieństwo formatu albo inną cechę, nadal nie otrzymasz pewności Q,S bez nowej informacji o tej właśnie właściwości lub reguły kompletności.

## C. Przeczenie koniunkcji

| Karta | Etykieta | Podpis |
|---|---|---|
| A | tak | tak |
| B | tak | nie |
| C | nie | tak |
| D | nie | nie |
| E | nieustalone | nieustalone |

„Nie ma karty z etykietą i podpisem” jest zaprzeczone przez A. „Istnieje karta bez etykiety i bez podpisu” jest potwierdzone przez D. „Nie każda karta ma obie cechy” jest potwierdzone przez B, C lub D. „Każda karta nie ma co najmniej jednej cechy” jest zaprzeczone przez A, która ma obie cechy. Dwa ostatnie zdania nie są logicznymi równoważnikami: jedno mówi o istnieniu kontrprzykładu, drugie o własności wszystkich kart. Zauważ również, że „nie obie cechy” oznacza, iż co najmniej jednej brakuje, podczas gdy „żadna z dwóch cech” wymaga braku obu. B spełnia tylko pierwszy warunek — nie ma podpisu, lecz ma etykietę. W notatce „B: etykieta zielona potwierdzona; brak podpisu potwierdzony” dokładnie określono zakres obu twierdzeń. Nie potrzeba skrótu „B bez obu cech”, który sugeruje inną treść. Na rysunku zbiorów A należy do części wspólnej, B wyłącznie do zbioru etykiet, C wyłącznie do zbioru podpisów, D pozostaje poza sumą zbiorów. E nie trafia automatycznie do żadnej z czterech znanych części: jego położenie pozostaje nieustalone. Dobrze wykonany diagram powinien pokazać E w osobnej ramce, zamiast umieszczać go poza obydwoma zbiorami. Jeżeli używasz słowa „albo”, doprecyzuj, czy dopuszczasz jednoczesne spełnienie dwóch warunków. W tym ćwiczeniu nie ma potrzeby ustalania wartości E, aby rozstrzygnąć cztery pytania.

## D. Przestawiony kwantyfikator

| Teczka | A | B | C |
|---|---|---|---|
| T1 | ✓ | ✓ | – |
| T2 | – | ✓ | ✓ |
| T3 | ✓ | – | ✓ |

Każdy wiersz ma przynajmniej jeden znaczek, więc każda teczka ma jakąś etykietę. Żadna kolumna nie ma znaczków we wszystkich trzech wierszach: nie istnieje w pierwotnej tabeli jedna wspólna etykieta. Mimo to każda para ma własną cechę wspólną: T1,T2 mają B; T2,T3 mają C; T1,T3 mają A. Trzy przecięcia nie są jednak tym samym co część wspólna wszystkich trzech teczek. To klasyczny błąd polegający na przeniesieniu relacji z par na całą grupę. Po dodaniu kolumny D z trzema znaczkami powstaje jedna wspólna etykieta D. Własność „każda teczka ma jakąś etykietę” pozostaje prawdziwa w obu wariantach. To rozróżnienie można zapisać bez symboli matematycznych: „dla każdej teczki istnieje etykieta”, w odróżnieniu od „istnieje etykieta obecna w każdej teczce”. Odmienne położenie wyrażeń „dla każdej” i „istnieje” zmienia twierdzenie. Sprawdź własną odpowiedź dla kontrprzykładu z trzema odmiennymi etykietami. Gdy w jednej kolumnie jest nieustalony stan zamiast pewnego kreskowanego braku, odpowiedź na pytanie o wspólną etykietę może zmienić status na nierozstrzygniętą, ale tylko wtedy, gdy pozostałe wartości nie dają rozstrzygnięcia.

## E. Pusty zakres to nie dowód obecności

W deklarowanym pustym zbiorze Z nie istnieje element, który byłby nieopieczętowany, lecz także nie istnieje element z pieczątką. Prawdziwość zdania uniwersalnego w pustym zbiorze jest konsekwencją formalnej definicji, nie dowodem, że wykonano pieczętowanie albo że istniała jakakolwiek karta. W katalogu praktycznym lepsza notatka brzmi „Z: zero kart; pytanie o odsetek kart z pieczątką nie ma tu zdefiniowanej liczbowo wartości”. Nie należy podać 100 procent, ponieważ mianownik jest zerowy. W przypadku Y nawet liczebność pozostaje nieustalona, więc nie możemy wywnioskować, że brak kontrprzykładów jest prawdziwy. Możliwa historia Y1: puste pudełko. Y2: dwie karty, jedna opieczętowana, druga nie. W Y1 zdanie o braku kontrprzykładu jest prawdziwe, w Y2 fałszywe. Bez dodatkowego materiału nie wnioskujemy, która historia odpowiada Y. „Nie znaleziono kart bez pieczątki” może dotyczyć tylko przeglądniętej części katalogu. Zgłoszenie takiego wyniku nie uprawnia do określenia statusu pełnego, nieudostępnionego archiwum. Można napisać „przeglądnięto część A, w niej nie stwierdzono kart bez pieczątki; zakres pozostałych części nieustalony”. Jeżeli chcesz sformułować stwierdzenie o całości, musisz mieć wymieniony zakres i regułę, która do niego się odnosi. Warto przy tym podać liczbę obiektów, aby czytelnik nie pomylił pustego zakresu z pełnym pokryciem.

## F. Krytyczna redakcja

| Karta | Podpis | Archiwizacja |
|---|---|---|
| A | brak potwierdzony | tak |
| B | brak potwierdzony | nie |
| C | tak | nie |
| D | nieustalony | nieustalona |

B potwierdza twierdzenie v1, bo jest dokumentem bez podpisu, którego nie zarchiwizowano. A obala zdanie, że żaden obiekt bez podpisu nie został zarchiwizowany. C jest niezarchiwizowana, lecz podpisana, więc nie należy do zbioru rozważanego przez twierdzenie v1. Dla D brakuje dwóch informacji; nie można jej uznać ani za potwierdzającą, ani za wykluczającą pełny wniosek o liczbie dokumentów. Co najmniej jedna niezarchiwizowana karta bez podpisu istnieje, maksymalnie dwie w modelu czterech kart, jeżeli D ma jednocześnie oba wymagane stany. Nie da się nazwać dokładnej liczby. Przykładowa v2: „W zakresie A–D ustalono dwie karty bez podpisu: A zarchiwizowano, B nie zarchiwizowano. C ma podpis, nie została zarchiwizowana. D: oba statusy nieustalone. Potwierdzono istnienie co najmniej jednej niezarchiwizowanej karty bez podpisu, pełna liczba pozostaje nieustalona”. Taki zapis opisuje fakty bez niejednoznacznego przeczenia oraz zachowuje granice wniosku. Wersja v1 może służyć jako pierwotne sformułowanie poddane redakcji, ale sama w sobie nie stanowi niezależnego źródła danych o kartach. Jeżeli w nowej wersji napisano „B i C należą do zbioru kart bez podpisu”, popraw przynależność C. Jeżeli napisano „tylko B”, sprawdź status D. Wniosek „przynajmniej jedna” jest bezpieczniejszy logicznie w tym konkretnym modelu, ponieważ opiera się na pewnym świadku.

## Samoocena nieoceniana

| Umiejętność | Uzasadniam samodzielnie | Wrócę do |
|---|---|---|
| Potrafię podać kontrprzykład dla „wszystkie” | Wskazuję kartę i zakres | A |
| Odróżniam pozytywny wykaz od zamkniętej listy | Podaję regułę kompletności | B |
| Zapisuję przeczenie każdej cechy osobno | Rozróżniam nie obie i żadna | C |
| Nie zamieniam kolejności kwantyfikatorów | Tabela pokazuje różnicę wiersza i kolumny | D |
| Odróżniam zbiór pusty od nieznanego | Nie podaję odsetka z zera | E |
| Redaguję notatkę z zakresem i niewiadomymi | Zachowuję konkretne fakty | F |

Wybierz ćwiczenie, które nadal wymaga namysłu. Powtórz je na własnych papierowych modelach z trzema albo czterema elementami. Nie wyciągaj wniosków o kompetencjach medycznych ani o rozpoznaniu choroby.
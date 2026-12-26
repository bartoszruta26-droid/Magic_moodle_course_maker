# 5.4 | Klucz i informacja zwrotna — paleta i informacja

Materiał służy wyłącznie samodzielnemu uczeniu się z [ćwiczenia](5_4_praktyka_paleta_i_informacja.md). Nie służy wystawianiu ocen ani odczytywaniu badań. Alternatywne rozwiązania zadań konstrukcyjnych są poprawne, jeżeli spełniają podane warunki.

## A. Zachowanie danych przy zmianie symboli

| Wiersz | M | P | R |
|---|---|---|---|
| A | 0 2 1 3 | A C B D | D B C A |
| B | 1 3 0 2 | B D A C | C A D B |

**A1–A2.** Najjaśniejszy symbol D w P jest przy A4 oraz B2, ponieważ tam źródło ma 3. W R D znajduje się przy A1 oraz B3, ponieważ tam źródło ma 0. Pole A1 zmienia symbol A na D, ale jego wartość pozostaje 0. Odpowiedź powinna wymieniać oba pola; używanie tylko słowa „jasność wzrosła” bez identyfikatora oraz palety jest niepełne. W tej ćwiczeniowej tabeli symbole są umownymi etykietami odcieni, a nie fizyczną jasnością monitora.

**A3.** Jeśli podpis R błędnie mówi P, z symboli w R przy pomocy odwrotności P odzyskamy [3,1,2,0] / [2,0,3,1]. Wszystkie osiem pozycji będzie mieć inną wartość niż M: odwrócona permutacja nie ma żadnych wspólnych nieruchomych wartości na tym czteroelementowym zbiorze. Na przykład A2: w źródle 2; prawidłowy symbol R to B; B pod niewłaściwą legendą P zostaje zrozumiane jako 1. Różnica wynika z niezgodności legendy. Nie ma podstaw do wnioskowania, dlaczego wystąpiła niezgodność, czy osoba się pomyliła, czy nastąpił błąd metadanych. Wystarczy wykazać logiczną niespójność obydwu opisów.

**A4.** M ma po trzy poziome pary w każdym wierszu oraz cztery pionowe między wierszami: 10 par. Żadna nie jest parą równych wartości. W obu przedstawieniach P/R pozostaje zero jednakowych par, ponieważ dowolne dwie różne wartości otrzymują różne symbole. To rezultat jednoznacznego przyporządkowania. Nie wynika z niego, że każde przekształcenie zachowuje równości i różnice: Q w następnym zadaniu nie zachowa części rozróżnień.

Jeśli policzyłeś pary w obu kierunkach, np. A1–A2 i A2–A1, podwoiłeś liczbę porównywanych relacji. Ustal sposób wyliczania zbioru sąsiadów przed porównaniem tablic. Sama różnica wartości pozostaje symetryczna, więc wystarczy jedna z tych dwóch relacji.

**A5.** Kontrprzykład: A1 ma wartość 0. Przedstawienie P oznacza ją A, R oznacza ją D. Symbol D umownie jest jaśniejszy. Stwierdzenie „pole jest jaśniejsze w R” jest prawdziwe w odniesieniu do zadanej legendy; zdanie „wartość źródłowa wzrosła” jest fałszywe w modelu. Najważniejsze jest wskazanie jednego pola oraz niezmienionego źródła, a nie tworzenie nowych tabel różniących się wieloma rzeczami naraz.

**A6.** Dobre adnotacje: „Źródło M, prezentacja P, współrzędne A1–B4 bez zmian, legenda P” oraz „Źródło M, prezentacja R, współrzędne A1–B4 bez zmian, legenda R”. Jeżeli legenda zaginęła, nie wybieramy jej na podstawie tego, która wersja wygląda ładniej. Pytamy o zachowany dokument przyporządkowania oraz identyfikator źródła. Różne prezentacje jednego arkusza nie oznaczają dwóch pierwotnych arkuszy.

## B. Wiele wartości pod jednym symbolem

| Wiersz | N | N2 | Q obu |
|---|---|---|---|
| A | 0 1 3 2 | 1 0 2 3 | X X Y Y |
| B | 1 0 2 3 | 0 1 3 2 | X X Y Y |
| C | 3 2 0 1 | 2 3 1 0 | Y Y X X |

**B1–B2.** N zawiera wszystkie cztery wartości, po trzy każdej. Q zawiera sześć X i sześć Y. N2 również zawiera po trzy każdej wartości, lecz każde z dwunastu pól źródłowych różni się od odpowiedniego pola N. Wszystkie dwanaście symboli Q są równe między tymi przedstawieniami. To mocny kontrprzykład dla twierdzenia, że równe przedstawienia oznaczają identyczne dane. Obie tablice są również zgodne z identycznym histogramem źródłowym, dlatego znajomość samych liczebności nie usuwa problemu.

**B3.** A1 oznaczone X może pochodzić od 0 lub 1. Dla każdej kratki Q daje dwie możliwości. Bez dodatkowych ograniczeń liczba tablic zgodnych wynosi 2¹², czyli 4096. Aby uzasadnić tę liczbę, rozróżnij kolejne decyzje o obsadzeniu pól od liczby zdefiniowanych tablic w przykładzie. Wiemy, że N i N2 należą do zbioru; nie są jego jedynymi elementami. Nie przeliczamy liczby możliwości na prawdopodobieństwo, bo nie podano rozkładu ani mechanizmu wyboru.

**B4.** Dodatkowa informacja ogranicza obsadzenia sześciu pól X do wyboru dokładnie trzech pozycji, które mają 0. Kombinacji jest 6·5·4/(3·2·1), czyli 20. Pozostałe trzy pola X mają 1. Nie znamy konkretnych trzech współrzędnych. Osobno pozostają pola Y: jeśli nie narzucono liczebności 2 i 3, istnieje 2⁶ możliwych ich obsadzeń. Łącznie 20·64 = 1280 tablic zgodnych. To przykład sytuacji, w której dodatkowy histogram redukuje niepewność, ale nie odtwarza mapy. Jeżeli przyjąłbyś również znane liczebności Y, odpowiedź zmieniłaby się, lecz byłoby to inne, dodatkowo ograniczone zadanie. Zapisuj założenia.

**B5.** T dla N ma wiersze L M H M / M L M H / H M L M. Q nie rozróżnia A1 (0) od A2 (1); T rozróżnia L od M. Natomiast T nie odróżnia A2 (1) od A4 (2), a Q to odróżnia, bo daje X oraz Y. Żadna z palet Q i T nie zachowuje wszystkich rozróżnień zachowywanych przez drugą. Nie nazywamy więc jednej uniwersalnie bogatszą tylko na podstawie liczby kategorii. Zależy, które rozróżnienie jest przedmiotem zadania. Paleta T ma trzy symbole, ale utraciła rozróżnienie, które dwu-symbolowa Q zachowała.

**B6.** Przykładowy komunikat: „Q dokumentuje rozdział wartości na pary 0/1 i 2/3. Poszczególnych wartości wewnątrz par nie da się ustalić ze znanego wyniku. Do pełnego porównania potrzebna jest pierwotna tablica albo dodatkowe dane dotyczące właściwych współrzędnych”. Poprawny komunikat nie proponuje zastępowania X zerem jako wartości domyślnej.

## C. Histogram i układ

**C1.** W i Z zawierają po cztery pola z każdej wartości. Suma wynosi 4(0+1+2+3) = 24, średnia 24/16 = 1,5. Histogram ma cztery jednakowej wysokości słupki o wysokości 4. Nie można z nich wyczytać, czy zera leżą obok siebie ani ile jest granic między różnymi wartościami. W zadaniu posługujemy się pełnym zbiorem 16 pól, bez braków; ten sam mianownik jest istotnym warunkiem porównania.

| Tablica | Pary poziome jednakowe | Pionowe jednakowe | Razem jednakowych |
|---|---:|---:|---:|
| W | 8 | 8 | 16 |
| Z | 0 | 0 | 0 |
| Q(W) | 12 | 8 | 20 |
| Q(Z) | 12 | 8 | 20 |

**C2.** W każdym z czterech wierszy W występują dwie poziome jednakowe pary, zatem 8. Pionowo A–B daje cztery, B–C zero, C–D cztery, razem 8. W Z żadna para pozioma nie jest równa. Żadna para pionowa również: A–B, B–C i C–D nie zawierają równych sąsiadów. Wszystkie porównywane tablice mają 12 par poziomych i 12 pionowych, czyli 24 możliwe relacje. Uwzględnianie przekątnych rozszerzałoby definicję i zmieniało wyniki.

**C3–C4.** Q(W) oraz Q(Z) mają wiersze X X X X / X X X X / Y Y Y Y / Y Y Y Y. To identyczne przedstawienia pole po polu. W każdym wierszu trzy poziome pary są równe; razem 12. Pionowo równe są cztery między A i B, cztery między C i D. Zmiana liczby równych par dotyczy kategorii Q, które łączą różne wartości. Nie jest zmianą pierwotnych danych. Nawet przy znajomości histogramu źródłowego nie można zdecydować, czy arkusz był W, Z czy trzeci zgodny układ.

**C5.** Jedna możliwa J to 0 1 2 3 powtórzone w każdym z czterech wierszy. Każda wartość występuje cztery razy, a A2 ma 1, nie 0 jak W. Jest to wystarczający kontrprzykład. J daje jeszcze inny układ Q: w każdym wierszu X X Y Y. Zatem znajomość identycznego histogramu nie wymusza identycznego wyniku Q w ujęciu przestrzennym.

**C6.** Przykładowa odpowiedź: „W i Z mają te same liczebności i średnią, ale inne relacje położenia. Według tej samej definicji sąsiedztwa bokiem W ma 16 równych par, Z zero. Do porównania rozmieszczenia potrzebne są współrzędne pól albo inne jawnie określone przedstawienie geometrii”. Nie wystarcza użycie określenia „rozkład podobny” bez nazwania charakterystyki.

## D. Części wspólne i sprzeczność

| Pole | Q dopuszcza | T dopuszcza | Część wspólna |
|---|---|---|---|
| A1 | 0,1 | 1,2 | 1 |
| A2 | 2,3 | 1,2 | 2 |
| B1 | 2,3 | 3 | 3 |
| B2 | 0,1 | 0 | 0 |

**D1–D2.** Jedynym zgodnym K w tym konkretnym modelu jest wiersz A: 1,2; B: 3,0. Ponowne zastosowanie reguł daje Q: X,Y/Y,X oraz T: M,M/H,L. Dzięki dodatkowej informacji z innej palety odtworzenie w tym małym sztucznym modelu jest możliwe. Warunkiem jest wspólna tożsamość arkusza i wszystkich współrzędnych. Nie wynika stąd, że dwa dowolne przedstawienia umożliwiają rekonstrukcję.

**D3.** Dla A1 w T' symbol H daje wyłącznie 3, podczas gdy Q mówi 0 lub 1. Część wspólna jest pusta. Przy tych założeniach nie istnieje dopuszczalna wartość spełniająca oba warunki. To nie jest brak wartości ani zero; jest to formalna sprzeczność dwóch dostępnych informacyjnych ograniczeń. Nie rozstrzygamy, która karta jest błędna. Można wskazać potrzebę ustalenia zgodności reguł oraz tożsamości pól.

**D4–D6.** Brak T dla A2 pozostawia 2 lub 3 na podstawie Q. Nie istnieje drugi warunek do przecięcia. To inny status niż sprzeczność, gdzie obydwa warunki istnieją i wykluczają się. Bez współrzędnych nie wolno dopasować wartości w dowolnej kolejności; wspólny identyfikator arkusza nie wystarcza do identyfikacji konkretnego pola. Przykładowa dostępna adnotacja: „Q łączy 0/1 i 2/3, T łączy 1/2, pozostałe wartości rozróżnia. Przy zachowanych współrzędnych A1 należy jednocześnie do zbiorów 0/1 oraz 1/2, więc przyjmuje 1. Brak drugiej etykiety pozostawia zbiór możliwości. Niezgodne etykiety tworzą pusty zbiór możliwości, a nie umowną wartość”.

## 🧭 Samoocena bez punktów

| Umiejętność | Wyjaśniam samodzielnie | Potrzebuję przykładu | Wracam do teorii |
|---|---|---|---|
| Legenda | Odtwarzam mapowanie i wskazuję zakres | Mylę symbol z wartością | A1–A3 |
| Utrata informacji | Buduję różne źródła o jednym wyniku | Rozpoznaję, ale nie konstruuję | B2–B5 |
| Geometria | Liczę pary dokładnie raz i rozróżniam histogram | Mylę położenie z liczebnością | C1–C4 |
| Status informacji | Rozróżniam pustą część wspólną, brak i wiele możliwości | Uchodzi mi jeden warunek | D1–D6 |

Nie sumuj kategorii; zdecyduj, które zadanie wymaga powrotu. Wymyśl nową dwuwierszową tablicę o wartościach 0–3 i samodzielnie opracuj dwie legendy oraz ich tekstowe odpowiedniki. Dopiero wtedy powróć do klucza. Zachowuj ostrożność w przenoszeniu wniosków z papierowych modeli na inne dziedziny.

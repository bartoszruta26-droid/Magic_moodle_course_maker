# 5.6. Pierwszy znak i pozostałe oczekiwanie — klucz

Nieoceniana samodzielna pomoc. Wszystkie odpowiedzi odnoszą się do abstrakcyjnych ciągów znaków i arbitralnych reguł papierowych. Nie zawierają wyników eksperymentów, danych klinicznych, interpretacji zjawisk fizycznych lub jakichkolwiek procedur. Po wykonaniu każdej stacji sprawdź przede wszystkim definicję zdarzenia i warunek matematycznej własności, następnie rachunek. Jeśli pomyliłeś pierwszą pozycję z łączną liczbą symboli, wróć do samej ścieżki.

## 1. Numer pierwszego A a liczność A

| Ścieżka | T | B przed pierwszym A | Liczba A w widocznej piątce |
|---|---|---|---|
| K | 3 | 2 | 2 |
| L | 1 | 0 | 3 |
| M | większe od 5, dokładny numer nieznany | co najmniej 5 | 0 |
| N | 3 | 2 | 3 |
| O | 1 | 0 | 3 |

Ścieżki K i N mają taki sam początek BBA, więc pierwsze A jest na tej samej pozycji. Pozostałe symbole różnią się, dlatego liczba wszystkich A nie jest jednakowa. L i O mają zarówno ten sam numer pierwszego A, jak i liczbę A w piątce, lecz nie są identycznymi ciągami. N i O mają po trzy A, ale różnią się pozycją pierwszego wystąpienia. 

Własny kontrprzykład można zapisać jako ABBBB i BBBBA: każda ścieżka zawiera dokładnie jedno A, ale pozycja pierwszego A to odpowiednio jeden i pięć. Liczność nie jest pozycją. To nie jest twierdzenie o rozkładzie prawdopodobieństwa: odczytaliśmy dwie jawnie podane ścieżki. Dopiero dodatkowy model pozwalałby przypisać im odpowiednie wagi.

W M stwierdziliśmy brak A w widocznych pięciu pozycjach. Nie oznacza to, że T wynosi sześć albo zero. Jeśli istnieje dalszy nieskończony ciąg i ostateczne A wystąpi, T jest większe od pięciu. Przy skończonym odcinku bez żadnej reguły kontynuacji nie określamy dokładnego T. W modelu geometrycznym z dodatnim p A występuje ostatecznie z prawdopodobieństwem jeden, ale modelowe prawdopodobieństwo nie jest stwierdzeniem faktycznego wyniku konkretnej zasłoniętej ścieżki.

## 2. Rozkład pierwszego A

W modelu I p wynosi jedną czwartą, q wynosi trzy czwarte. Wypełnij tabelę zdarzeń:

| Zdarzenie | Rachunek | Wynik |
|---|---|---|
| T równe 1 | p | 1/4 |
| T równe 2 | qp | 3/16 |
| T równe 3 | q²p | 9/64 |
| T większe od 3 | q³ | 27/64 |
| T co najwyżej 3 | jeden minus q³ | 37/64 |

Przy T równym trzy początek ma postać BBA. Trzy pierwsze masy sumują się do szesnastu sześćdziesiątych czwartych plus dwunastu sześćdziesiątych czwartych plus dziewięć sześćdziesiątych czwartych, czyli 37/64. Razem z masą zdarzenia T większego od trzech daje to jeden. Sprawdzenie przy pomocy sumy i dopełnienia ułatwia zauważenie, czy któreś zdarzenie ujęto dwa razy. 

Jeżeli liczba B przed pierwszym A wynosi trzy, początek ścieżki jest BBBA, a T wynosi cztery. Prawdopodobieństwo wynosi q³p, czyli 27/256. Nie jest równe 9/64, które dotyczyło pierwszego A na pozycji trzy. Przejście od jednej konwencji do drugiej zmienia dolną granicę indeksu: licząc T, pierwsza możliwa wartość to jeden; licząc samą liczbę B, pierwsza możliwa wartość to zero. Nie zmieniono modelu zdarzeń, tylko sposób oznaczenia tej samej historii. 

Jeśli ktoś proponuje p³ dla T równego trzy, opisuje trzy A, a nie pierwsze A na trzeciej pozycji. Jeśli proponuje q³ dla tego zdarzenia, opisuje trzy B bez pierwszego A. Oba iloczyny mogą być prawidłowe dla innych pytań, dlatego ważne jest zapisanie początku ścieżki przed obliczeniem wartości.

## 3. Całkowite i pozostałe oczekiwanie

Warunkiem jest T większe od czterech. Wiadomo o czterech pierwszych B. W modelu stałego p i niezależności prawdopodobieństwo piątego znaku A nadal wynosi 1/4. Trzy dalsze B oznaczają T większe od siedmiu. Warunkowe prawdopodobieństwo wynosi q³, czyli 27/64. Pierwsze A dokładnie na pozycji sześć wymaga B na pozycji pięć oraz A na sześć: q razy p, czyli 3/16. Co najmniej jedno A w trzech następnych pozycjach ma prawdopodobieństwo 1 minus q³, czyli 37/64.

Bez informacji o dotychczasowych czterech pozycjach T większe od siedmiu wymaga siedmiu B, ma zatem prawdopodobieństwo q do potęgi siedem, czyli 2187/16384. Warunkowo znamy już cztery B, więc rozpatrujemy tylko pozostałe trzy; prawdopodobieństwo 27/64 jest odmienne. Rachunek warunkowy odpowiada ilorazowi (2187/16384) przez (81/256), co daje 27/64. Nie narusza to własności braku pamięci: własność porównuje warunkowe prawdopodobieństwo dalszych trzech B z bezwarunkowym prawdopodobieństwem trzech B od początku, a nie dwa prawdopodobieństwa całkowitej historii siedmiu B. 

Zapisz w raporcie dwa różne pytania. Pierwsze: ile pozycji zajmie pierwsze A od początku? Drugie: ile pozostało pozycji do pierwszego A, skoro cztery już obejmują B? Pierwsza zmienna ma teraz przesunięty zakres, druga w tym modelu ma rozkład taki jak początkowe T. Nie znaczy to, że cztery wcześniejsze B zostały usunięte z opisu. 

## 4. Skończony katalog

Wszystkie pozycje wyróżnionej karty A są w modelu jednakowo ważone, więc T równe jeden, dwa, trzy lub cztery ma każdorazowo prawdopodobieństwo 1/4. Rozkład T jest jednostajny na czterech pozycjach, nie geometryczny. Wiadomo o dwóch pierwszych B, zatem pozostają dwie możliwe pozycje A: trzecia oraz czwarta. W obrębie tego warunku mają taką samą wagę. Stąd prawdopodobieństwo A w trzeciej pozycji wynosi 1/2, a prawdopodobieństwo T większego od trzech pod warunkiem T większego od dwóch również 1/2. 

Dla modelu I, po dwóch B, następne A miałoby nadal wartość 1/4, ponieważ model postuluje niezależność pozycji. Skończona konstrukcja ma identyczną początkową wagę A, ale warunek wcześniejszych B zmienia rozkład możliwych położeń. Nie należy przenosić tej skończonej zależności na model nieskończonych niezależnych pozycji ani odwrotnie. 

T większe od czterech jest w skończonej konstrukcji niemożliwe, gdyż początkowe założenie mówi o dokładnie jednej karcie A i czterech pozycjach. W modelu I ma dodatnie prawdopodobieństwo q do potęgi cztery. Różnica wynika z dziedziny zdefiniowanego katalogu, nie z obserwacji żadnego rzeczywistego procesu. Uczestnik, który napisał q³ jako prawdopodobieństwo trzech B w skończonym katalogu, przyjął nieistniejącą niezależność; w rzeczywistości trzecia B po dwóch wcześniejszych B ma tutaj odmienną wagę warunkową.

## 5. Niejednakowe reguły

| Zdarzenie | Iloczyn wag określonych pozycji | Wynik |
|---|---|---|
| T równe 1 | 1/2 | 1/2 |
| T równe 2 | 1/2 × 1/4 | 1/8 |
| T równe 3 | 1/2 × 3/4 × 3/4 | 9/32 |
| Pierwsze trzy pozycje B | 1/2 × 3/4 × 1/4 | 3/32 |

Suma wartości wynosi 16/32 plus 4/32 plus 9/32 plus 3/32, czyli jeden. Pierwsze dwie pozycje B mają w tym modelu prawdopodobieństwo 3/8, większe od zera. Warunkowe prawdopodobieństwo A w trzeciej pozycji pozostaje 3/4 ze względu na niezależność, lecz nie jest równe wadze A w pierwszej pozycji, która wynosiła 1/2. Własność braku pamięci w sensie jednego niezmiennego rozkładu czasu oczekiwania od dowolnego miejsca nie wynika z samej niezależności, bo kolejne p są różne. 

Nie stosujemy wzoru q do potęgi m dla wszystkich pozycji, ponieważ nie ma wspólnej stałej q. Można mnożyć jawnie przypisane wartości kolejnych pozycji i tylko w zakresie określonym w zadaniu. Brak A na pierwszych trzech pozycjach jest prawidłowo opisanym zdarzeniem o wadze 3/32; nie ustalono natomiast dalszych pozycji. Nie możemy obliczyć T równego cztery, przewidzieć nieskończonej historii ani określić oczekiwanej całkowitej długości. To nie błąd w tabeli, a świadomie zadany zakres modelu. 

## 6. Ta sama widoczna historia

Wersja A: pod warunkiem BBB kolejna pozycja nadal ma wagę pierwszego wyróżnionego symbolu równą 1/4 i pozostałego B równą 3/4, jeżeli utrzymujemy regułę I. Wersja B: trzy B wyczerpały wszystkie trzy karty niewyróżnionego symbolu. Została czwarta pozycja o symbolu A, zatem warunkowe prawdopodobieństwo A wynosi jeden. Dalsza B ma prawdopodobieństwo zero w tym skończonym modelu. Wersja C: nie ustalono reguły ani możliwości dalszych pozycji, więc nie da się przypisać matematycznej wagi następnego symbolu.

W każdym przypadku odczyt początku jest identyczny. Rozbieżne wnioski wynikają z odmiennych jawnie przyjętych założeń o katalogu, nie z jakości widocznego zapisu. Nie jest dopuszczalne dodanie liczby 1/4 do wersji C jako domyślnej ani wybór wersji B z przekonania, że „już czas na A”. 

Jedno zdanie ogólne: „Pierwsze trzy pozycje zawierają B; przewidywanie lub obliczenie matematycznych wag dalszych pozycji wymaga jawnego modelu”. Nie twierdzimy, że na podstawie pojedynczej ścieżki można ustalić niezależność, stałe p, albo prawdopodobieństwo prawdziwości rozważanych reguł.

## Samoocena bez punktów

| Umiejętność | Potrafię uzasadnić | Do powtórzenia |
|---|---|---|
| Rozróżnienie pozycji i liczności | zapisuję dokładne zdarzenie | stacja 1 |
| Rozkład pierwszego A | rozróżniam masę i ogon | stacja 2 |
| Warunkowanie | podaję pozostałe oczekiwanie | stacja 3 |
| Kontrprzykład | rozpoznaję skończoność | stacja 4 |
| Stałość reguły | nie używam wspólnego p bez podstawy | stacja 5 |
| Granice modelu | opisuję warunkowo odrębne katalogi | stacja 6 |

Nie sumuj rubryk i nie ustalaj żadnego progu zaliczenia. Po sprawdzeniu odpowiedzi zaproponuj dwa odmienne hipotetyczne katalogi z tym samym początkiem BB, w których różni się dalsza waga A. Napisz, jakie założenie spowodowało różnicę. Nie konstruuj rzeczywistych eksperymentów ani symulacji.

Wersja tekstowa animacji: najpierw pokaż pierwsze B przed A, następnie zaznacz znaną część B, później rozróżnij pozostałe pozycje od całkowitego numeru, wreszcie porównaj skończony katalog i nieskończoną konstrukcję. Informacje zwrotne zawiera niniejszy klucz. GIF jest niemy, nie importowano go do Moodle.

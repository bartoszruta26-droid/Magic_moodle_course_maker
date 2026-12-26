# 11.1. Takson, nazwa i wersja — klucz i informacja zwrotna do samodzielnej pracy

Materiał wyłącznie formujący, bez punktów zaliczeniowych, do samodzielnego przećwiczenia metadanych. Wszystkie węzły i obiekty są papierowymi symbolami. Nie przeprowadzamy rzeczywistych identyfikacji i nie wykorzystujemy klasyfikacji w celu badania, hodowania lub oceny drobnoustrojów. Najważniejsze jest wyjaśnianie, jaki rodzaj informacji został zapisany i gdzie kończy się możliwość wnioskowania.

## A. Etykieta i identyfikator

| Jednostka liczenia | Wynik |
|---|---:|
| Wiersze katalogu | 6 |
| Różne ciągi znaków N | 5 |
| Różne ustalone T | 4 |
| Liczba obiektów O | niepodana |

A1. Wiersze to pozycje opisu, niekoniecznie osobne nazwy, taksony ani obiekty. Pięć ciągów znaków: N-A, N-B, N-C, N-D, N-E. Ustalone identyfikatory to T10, T20, T30, T40. Szósty wiersz nie ma identyfikatora; nie wliczamy nieznanej wartości jako osobnej ustalonej jednostki. Nie ma w ogóle pola O, więc liczba opisywanych obiektów nie jest określona. Na początku katalog może być spisem jednostek klasyfikacyjnych, bez konkretnych obserwacji.

A2. N-A w wierszu 1 i N-B w wierszu 2 mają T10. W ramach podanej wersji są dwoma etykietami jednej jednostki. Zachowanie obu nazw pomaga łączyć stare zapisy z aktualnym węzłem; nie zwiększa liczby T10. A3. N-A w wierszu 5 ma odmienny identyfikator T40 i kontekst innej rodziny. Sama zgodność ciągu znaków nie dowodzi tożsamości taksonu. W praktycznym opisie katalogowym pomocne są identyfikator T, ranga, rodzic, wersja i źródłowy status nazwy. Nie rozstrzygamy relacji w innej wersji na podstawie tych samych liter.

A4. Jeśli wiersz 2 zostanie usunięty bez śladu, stary opis z N-B może stracić możliwość jednoznacznego powiązania z T10. Lepiej zachować osobny wpis alternatywnej etykiety, jej status i odsyłacz do identyfikatora T10. Liczyć unikatowe T dla pytania o jednostki, etykiety dla pytania o zakres wyszukiwania. Nie istnieje jeden uniwersalny sposób liczenia, niezależny od pytania.

A5. N-E ma niewyjaśnioną relację taksonomiczną. Może okazać się alternatywną etykietą istniejącej jednostki lub nazwą odrębnego węzła; obecny katalog nie rozstrzyga której. Nie należy nadać jej arbitralnego T ani stwierdzić, że wartość „brak” jest osobnym taksonem. Można zachować nieuzgodniony wpis z datą wersji i źródłową treścią.

A6. Przykład metryki: „N-A (wiersz 1), T10, katalog A v1, etykieta aktualna; N-A (wiersz 5), T40, katalog A v1, etykieta alternatywna w innej rodzinie; porównanie wymaga kontekstu rodzica”. N-E: „brak T, status nieuzgodniony, A v1”. Jeżeli popełniono błąd polegający na redukcji nazw na podstawie pisowni, wróć do dwóch wpisów N-A i wskaż odrębne T.

## B. Rozdzielczość i hierarchia

Drzewo: F1 ma G1,G2; G1 ma S1,S2; G2 ma S3. F2 ma G3, którego potomkiem jest S4. Korzeń jest wspólny dla F1 i F2.

| Obiekt | Najwęższy zapis | Pewny rodzaj | Pewna rodzina |
|---|---|---|---|
| O1 | S1 | G1 | F1 |
| O2 | S2 | G1 | F1 |
| O3 | G1 | G1 | F1 |
| O4 | F1 | nieustalony | F1 |
| O5 | S4 | G3 | F2 |
| O6 | brak | nieustalony | nieustalona |

B1. Potomkowie F1: G1,G2,S1,S2,S3; F2: G3,S4. Jeżeli odpowiedź obejmuje także samą rodzinę, trzeba odróżnić węzeł nadrzędny od jego potomków. B2. Do G1 można przypisać O1,O2,O3. Do F1 można przypisać O1,O2,O3,O4. O5 należy do G3 i F2. Ranga wpisana w karcie nie musi być najogólniejszym poziomem, do którego można ją zgrupować, ponieważ znany jest graf rodziców.

B3. Trzy obiekty mają opis gatunku: O1,O2,O5. Jeden ma najwęższy opis rodzaju: O3. Jeden ma najwęższy opis rodziny: O4. Jeden, O6, nie ma węzła. Pięć z sześciu ma znaną rodzinę dzięki relacjom drzewa. Nie sumować trzech obiektów z gatunkiem, czterech z ustalonym rodzajem i pięciu z rodziną jako dwunastu obiektów.

B4. Pierwotnie sześć opisów dla sześciu obiektów. Po dopisaniu karty O1:F1 jest siedem opisów, lecz nadal sześć unikatowych O, w tym pięć z poznaną rodziną. Zapis bardziej ogólny dla O1 nie dodaje odrębnego zdarzenia. 

B5. O3 jest w G1 zgodnie z zapisem; może należeć do S1 albo S2 w granicach udokumentowanego drzewa, ale nie wiadomo którego. Wybór pierwszego wiersza jest arbitralny. O4 ma F1, co obejmuje G1 i G2; nie można automatycznie przypisać go do G2. Od węzła potomnego do rodzica grupowanie jest możliwe w tej wersji, odwrotnie istnieje rozgałęzienie. 

B6. 5/6≈83,3% ma dowolny węzeł; 3/6=50% ma węzeł gatunku; 5/6≈83,3% ma możliwą do ustalenia rodzinę. Po dodaniu ogólniejszego opisu O1 liczby te pozostają takie same. Metryki dotyczą aktualnego fikcyjnego drzewa, nie jakości biologicznej oznaczenia.

## C. Wersjonowanie

| Obiekt | Oryginał v1 | Mapowanie v2 | Status |
|---|---|---|---|
| O1 | T1 | T1 | jednoznaczne, nazwa zmieniona |
| O2 | T2 | T3 | jednoznaczne scalenie |
| O3 | T3 | T3 | jednoznaczne zachowanie |
| O4 | T4 | T6 lub T7 | wieloznaczne |
| O5 | T5 | brak udokumentowanego następcy | nieustalone |
| O6 | T4 | T6 lub T7 | wieloznaczne |

C1. O1,O2,O3 mają jawne odwzorowania. O4,O6 nie mają jednego następcy w udostępnionej informacji; O5 nie ma znanego odwzorowania. Podajemy źródłową wersję każdej karty i oddzielnie nową relację. C2. V1 zawiera w kartotece pięć różnych węzłów T1,T2,T3,T4,T5. V2 w części jednoznacznie mapowalnej zawiera dwa węzły T1,T3. Zbiór O nadal ma sześć obiektów. Nie wiemy, gdzie należą trzy pozostałe, dlatego nie ogłaszamy dwóch jako liczby wszystkich aktualnych jednostek dla kartoteki.

C3. O2 i O3 pozostają odrębnymi obiektami, choć ich aktualny węzeł T3 jest wspólny. Zmieniła się klasyfikacja lub organizacja relacji słownika, nie dowód tożsamości obiektów. C4. Możliwe konfiguracje dla (O4,O6): (T6,T6), (T6,T7), (T7,T6), (T7,T7). W pierwszej i ostatniej oba obiekty wskazują po jednym wspólnym T; w dwóch środkowych mają po dwa różne T. Sama mapa rozdzielenia nie wyznacza konfiguracji. Nie można przypisać obu do T6 tylko dlatego, że występuje jako pierwszy w wierszu mapowania.

C5. Usunięcie słownikowego węzła T5 bez udokumentowanego następcy informuje o jego statusie w słowniku v2. Nie mówi, że symboliczny obiekt O5 przestał istnieć. Poprawny zapis: „O5: historycznie T5 (v1), brak znanego aktualnego odwzorowania (v2)”. Zachowujemy O5 na liście braków, nie usuwamy z liczby obiektów. C6. Jednoznaczne 3/6, wieloznaczne 2/6, bez dowodu odwzorowania 1/6. Mianownik odnosi się do obiektów starej kartoteki, nie liczby węzłów. Gdyby liczono węzły, udział odnosiłby się do pięciu T w v1, a kategorie i licznik byłyby inne.

## D. Opis, kopia oraz bieżący stan

D1. Jest siedem wpisów, cztery unikatowe identyfikatory O, pięć par O–opis: O1-r1, O1-r2, O2-r1, O3-r1, O4-r1. Wpisy 3 i 7 są kopiami odpowiednich par. Liczba obiektów to cztery, a nie siedem ani pięć.

| Obiekt | Ostatni opis | Węzeł | Ranga |
|---|---|---|---|
| O1 | r2 | S1 | gatunek |
| O2 | r1 | S2 | gatunek |
| O3 | r1 | F1 | rodzina |
| O4 | r1 | brak | nieustalona |

D2. Różnica pomiędzy O1-r1 i O1-r2 dotyczy wersji opisu i rozdzielczości. R2 ma węzeł S1 zamiast G1. Zachowujemy obie wersje historyczne, wybierając r2 zgodnie z regułą aktualnego raportu. Kopia r1 nie staje się r2. D3. Znana rodzina 3/4=75%, poziom gatunku 2/4=50%. Różnica 25 punktów procentowych odpowiada tutaj O3 z opisem na szerszym poziomie. Nie dowodzi to błędnego opisu biologicznego, tylko różnicy rozdzielczości dokumentacji.

D4. Wiersze 2,5,7 mają gatunek, zatem 3/7≈42,9% wśród wpisów. W aktualnej kartotece O1 oraz O2 mają gatunek, 2/4=50%. Pierwszy odsetek może uwzględniać kopie i historyczne opisy, drugi ostatni opis każdego unikatowego obiektu. Nie są wymienne. 

D5. Po dopisaniu O3:r2:G2 mamy osiem wpisów, sześć par O–opis, nadal cztery O. O3 ma teraz rodzaj G2, z drzewa nadal wynika rodzina F1. Znana rodzina pozostaje 3/4, tak samo poziom gatunku 2/4. Rodzaj można ustalić dla trzech O (O1,O2,O3), 3/4, poprzednio dla dwóch. To zmiana zapisu klasyfikacji; nie jest dowodem mutacji, nowego obiektu ani zmiany biologicznej.

D6. Przykład: „Historia: siedem wpisów dla czterech O, pięć par O–opis, dwie kopie; O4 bez węzła”. „Aktualny wykaz: cztery O, trzy ze znaną rodziną, dwa ze znanym gatunkiem, O4 bez przypisania”. Ostatni raport nie unieważnia zdarzeń historycznych; dwa różne raporty służą odmiennym pytaniom.

## Rubryka samooceny (nieoceniana)

Dla każdej stacji zastosuj trzy kategorie: „wyjaśniam samodzielnie”, „potrzebuję jednego przykładu”, „wracam do teorii”. Nie sumuj jako formalnych punktów, nie zapisuj do dziennika ocen. Jeżeli odpowiedź jest poprawna rachunkowo, ale nie określiła jednostki liczenia, wybierz kategorię drugą. Jeśli domyślnie uzupełniła braki, wróć do przykładu. 

| Stacja | Co potrafię sprawdzić | Gdy popełniam błąd |
|---|---|---|
| A | etykieta i identyfikator | wskaż dwa identyczne ciągi z różnymi T |
| B | kierunek uogólnienia | opisz rodziców, nie zgaduj dzieci |
| C | wersja oraz niejednoznaczna relacja | zachowaj dawny zapis i możliwe następstwa |
| D | wpis, wersja, unikatowy O | policz raz każdy O i osobno kopie |

Na koniec wyjaśnij jedną zasadę własnymi słowami, potem rozwiąż dwanaście pytań samosprawdzenia bez patrzenia na wyjaśnienia. Przegląd odpowiedzi umożliwia powtórzenie teorii. Nie jest to egzamin ani potwierdzenie kompetencji zawodowych, a pakietu nie importowano do Moodle.

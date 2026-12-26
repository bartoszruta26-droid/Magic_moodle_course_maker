# 11.3 – Klucz prowadzącego i rubryka: porównanie maski papierowej

Dokument przeznaczony dla prowadzącego po zakończeniu indywidualnej pracy uczestnika. Wszystkie maski i siatki są abstrakcyjne, bez obrazów ludzi, narządów, danych klinicznych lub urządzeń. Rachunki mają nauczyć poprawnego definiowania wskaźnika geometrycznego, a nie oceny zdrowia, umiejętności klinicznej ani wyboru obrazowania. Nie przypisujemy żadnym wartościom progu akceptowalności medycznej. Nie oceniamy systemów rzeczywistych, nie wykonujemy segmentacji obrazów pacjentów, nie projektujemy automatycznej decyzji. Przy recenzji interesuje nas poprawność obliczenia oraz to, czy uczestnik potrafi wskazać jego przedmiot i granicę.

## A. Zgodność rozmiarów i położenia

W każdej parze maska A zawiera B2, B3, C2, C3.

| Para | Rozmiar A | Rozmiar drugiego zbioru | Część wspólna I | Suma U | Dice | Jaccard | Różnica rozmiaru |
|---|---:|---:|---:|---:|---:|---:|---:|
| A/C | 4 | 4 | 0 | 8 | 0 | 0 | 0 |
| A/D | 4 | 2 | 2 | 4 | 4/6=2/3 | 2/4=1/2 | 2 |
| A/E | 4 | 4 | 4 | 4 | 8/8=1 | 4/4=1 | 0 |

W A/C nie ma wspólnego pola, choć oba zbiory są tak samo liczne. Ich suma zawiera osiem różnych pozycji. Dwa zera w tabeli miar pokrycia wynikają z zerowego licznika i dodatnich mianowników. Różnica rozmiaru również wynosi zero, ale odpowiada innej właściwości, nie brakowi przesunięcia. To podstawowy kontrprzykład dla twierdzenia, że równa wielkość oznacza równe położenie.

W A/D część wspólna to B2 oraz C2. D jest podzbiorem A; suma zawiera cztery pola A. Dice wynosi 2×2/(4+2)=2/3, a Jaccard wynosi 2/4=1/2. Obie liczby są arytmetycznie poprawne, choć różnią się. Dice wykorzystuje sumę liczebności dwóch zbiorów, Jaccard korzysta z unikalnej sumy zbiorów. W A/E wszystkie pola są wspólne i każdy wskaźnik wynosi jeden. Nie znaczy to, że jakiekolwiek rzeczywiste oznaczenie jest poprawne klinicznie; wiemy tylko, że zapis E jest identyczny z zapisem A na tej siatce.

Przykładowe zdania: „A i C mają tę samą liczebność, nie mają jednak części wspólnej; obie miary pokrycia wynoszą zero”. „D zawiera dokładnie dwa spośród czterech pól A, jej pola są podzbiorem A; Dice wynosi 2/3, Jaccard 1/2”. „E oraz A mają cztery identyczne elementy, stąd Dice i Jaccard równe jeden dla tej pary.” Uznaj odpowiedzi wyrażone procentowo przy poprawnym przeliczeniu, np. 66,7% zamiast 2/3, ale poproś o podanie podstawowego ułamka dla celów audytu. 

Pytanie kontrolne: czy jedno z dwóch oznaczeń w A/C jest błędne? Nie wynika to z geometrii. Byłoby to pytanie o określone zadanie i odniesienie, których w modelu nie ustalono. Relacja symetryczna nie identyfikuje, kto zmienił maskę, która jest pierwotna i dlaczego doszło do różnicy. Jeśli uczestnik stosuje określenie „fałszywy wynik”, przypomnij, że wymaga ono ustalenia roli odniesienia, odrębnej od zgodności geometrycznej.

## B. Brak pliku, pusty zbiór, etykieta

| Para | Co wiadomo? | Obliczenie i status |
|---|---|---|
| P1 | Obie maski potwierdzone jako puste | I=0, U=0, oba wzory 0/0: niezdefiniowane bez konwencji |
| P2 | Jedna pusta, druga ma dwa pola | I=0, U=2, suma liczebności=2: Dice=0, Jaccard=0 |
| P3 | Brak pierwszego pliku, drugi zawiera dwa pola | Nie znamy pierwszego zbioru; nie obliczamy ani I, ani obu miar |
| P4 | Dwie etykiety i siatki S1/S2, relacja niepotwierdzona | Nie potwierdzono porównywalności, nie obliczamy pokrycia |

Dla P1 wartość 1 jest czasem używana jako umowna konwencja dla dwóch pustych masek, ale nie jest matematycznym wynikiem podanych ułamków. Jeśli w zadaniu metrykę zdefiniowano wyłącznie dla dodatniego mianownika, raportuje się niezdefiniowanie, a nie arbitralną wartość. Jeżeli projekt dopuszcza specjalną konwencję, należy zapisać ją obok rodzaju przypadku, wyraźnie odróżniając od zwykłego rachunku. Nie przenosimy tej konwencji na brak pliku. Z dwóch pustych masek nie wynika także poprawność rozpoznawania jakiegokolwiek obiektu.

W P2 oba wzory są dobrze określone, ponieważ jedna maska ma dwa pola; licznik zero nie przesądza o braku obliczalności. W P3 nie mamy danych do określenia rozmiaru pierwszej maski. Niezasadne jest wpisanie zera w I, ponieważ nie możemy wykluczyć, że nieznany zbiór pokrywa się z B. To nie jest ta sama sytuacja co jawny zbiór pusty. W P4 dwa zapisy mają identyczny tekst współrzędnych, jednak siatka i etykieta nie są te same. Bez wykazania związku współrzędnych nie ma podstawy do utożsamienia elementów. Nawet przy potencjalnie wspólnym odniesieniu etykiety dotyczą różnych kategorii, dlatego nie wiadomo, czy porównanie ma właściwy przedmiot. Ćwiczenie kończy się statusami nieporównywalności; nie przeprowadzamy dopasowywania rzeczywistych obrazów.

Korekta eksportu: przy P1 zachowaj „dwa zbiory puste, wynik niezdefiniowany w podanej formule”; przy P2 wpisz obie wartości zero; przy P3 „pierwszy zbiór niepozyskany, nie obliczono”; przy P4 „brak potwierdzenia wspólnej siatki/etykiety, nie obliczono”. Wariant B pokazuje cztery różne przyczyny, które system błędnie połączył. Nie usuwaj kart nieocenialnych ze sprawozdania; niech pozostaną widoczne jako odrębne przypadki. Nie wprowadzaj rzeczywistych danych do jakiegokolwiek systemu. 

## C. Dwa sposoby agregacji

| Para | Rozmiary A/B | I | U | Dice | Jaccard |
|---|---|---:|---:|---:|---:|
| S | 2/2 | 1 | 3 | 2/4=0,5 | 1/3 |
| L | 8/8 | 8 | 8 | 16/16=1 | 8/8=1 |

Średnia arytmetyczna per para dla Dice = (0,5+1)/2=0,75. Dla Jaccard = (1/3+1)/2=2/3≈0,667. Zbiorczy iloraz Dice to 2×(1+8)/(2+2+8+8)=18/20=0,90. Zbiorczy iloraz Jaccard to (1+8)/(3+8)=9/11≈0,818. Zwróć uwagę, że zbiorcza suma liczebności nie jest unią geometryczną dwóch lokalnych siatek: nie porównujemy współrzędnych z różnych kart. Sumujemy liczby wyliczone poprawnie w obrębie każdej pary. Zbiorczy wynik waży większe maski silniej, ponieważ wnoszą one większe liczniki i mianowniki. Zwykła średnia daje obu parom po połowie wagi. W tym przykładzie różnice są znaczne mimo identycznego zbioru kart. Nie ma podstaw do przypadkowego wybierania bardziej efektownego wyniku.

Jeżeli student napisał „Dice wynosi 90%”, dopisz warunek: „dla ilorazu sum składników S/L, nie dla średniej po dwóch parach”. Nie uznawaj wyższej liczebności L za większą ważność kliniczną: model nie dotyczy rzeczywistych obiektów. Pytanie o geometrie małych i dużych zbiorów uzasadnia opis obu sposobów agregacji; nie dostarcza uniwersalnej normy raportowania. Miary mogą służyć różnym pytaniom i powinny być nazwane przed porównaniem. 

W C2 para pustych zbiorów ma w standardowym wzorze niezdefiniowane oba ilorazy. Należy zapisać „dwie pary o zdefiniowanym wskaźniku i jedna para pusta bez określonego ilorazu”. Jeżeli definiujemy średnią po dwóch ocenialnych parach, wartości 0,75 i 2/3 pozostają takie same, ale zakres należy zapisać. Zbiorcze liczby I/U i |A|+|B| pozostają niezmienione przez dodanie pustej pary (jej jawnie potwierdzone liczebności to zera); wynik nie opisuje jednak oddzielnie tego przypadku. Nie przedstawiamy go jako średniej wszystkich trzech par. Przyjęcie konwencji 1 lub 0 w średniej zmieniłoby cel miary i wymagałoby jawnego uzgodnienia, czego w zadaniu nie przewidziano. 

## D. Korekta raportu

| Id | Błąd | Poprawa | Granica wniosku |
|---|---|---|---|
| R1 | Równe rozmiary utożsamiono z identycznym położeniem | A/C rozmiar 4/4, I=0, Dice/Jaccard=0 | Rozmiar nie wyznacza pokrycia |
| R2 | Jaccard zrównano z Dice mimo odrębnych mianowników | A/B Dice 0,5; Jaccard 1/3 | Uzasadnione tylko przy wspólnej siatce |
| R3 | Zbiorczy iloraz nazwano średnią par | S/L zbiorczy Dice 0,90; średnia 0,75 | Odmienny sposób ważenia |
| R4 | Geometrię uznano za efekt kliniczny | A/E obie miary 1 w papierowym modelu | Brak danych, ludzi, walidacji klinicznej |

Poprawiony tekst może brzmieć: „Dwie maski A i E mają te same cztery pola i pełne pokrycie na wspólnej siatce o identycznej etykiecie. Nie wynika z tego ocena działania narzędzia medycznego. W zestawie S/L zbiorczy Dice jest równy 0,90, średnia dla dwóch par 0,75”. Takie zdanie zachowuje wartość obliczenia i usuwa nadmierny wniosek. W raporcie warto odnotować, że obliczone miary są symetryczne wobec zamiany ról A/B, a jednak nie wskazują odniesienia, jakości danych ani jednostronnego rodzaju błędu. 

## Rubryka i informacja zwrotna

| Kryterium | Maksymalnie | Pełna odpowiedź |
|---|---:|---|
| A: trzy porównania | 6 | Poprawne rozmiary, I/U, Dice, Jaccard i kontrprzykład |
| B: statusy danych | 5 | Odróżnia puste, brak pliku, zerowy licznik i różne etykiety/siatki |
| C: agregacja | 6 | Cztery właściwie nazwane wartości oraz zakres po dodaniu pustej pary |
| D: audit raportu | 5 | Cztery poprawki rachunków i interpretacji |
| Granice modelu | 2 | Nie używa danych klinicznych, nie obiecuje walidacji |
| Razem | 24 | Praca geometryczno-metodologiczna |

Oceniaj spełnione elementy, nie wygląd rysunku. Uczestnik może wykonać wszystkie rachunki z tekstowej listy pól. Przy pomyłce w mianowniku zaproś do ponownego wypisania unikalnej sumy zbiorów i porównania jej z sumą rozmiarów. Jeśli uczeń wpisał Dice 1 w P3, informacja zwrotna powinna wyjaśnić różnicę między brakującym plikiem i jawnie pustym zbiorem. Jeśli przypisał geometrycznej liczbie kliniczne znaczenie, konieczna jest poprawiona wersja argumentu niezależnie od punktacji. Zaliczenie nie dokumentuje kompetencji medycznych. 

Bank 12 GIFT ma po jednym poprawnym wariancie, dwa dystraktory i indywidualne wyjaśnienia. Kontrola statyczna składni nie jest importem Moodle. Prowadzący może zweryfikować osiągnięcie celu za pomocą kart i oddzielnego banku po recenzji; nie używa tych punktów jako normy oceny rzeczywistych systemów. Źródła do dalszej recenzji: [Taha i Hanbury 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4533825/) oraz [Metrics Reloaded 2024](https://pubmed.ncbi.nlm.nih.gov/38347141/). Żadne dane lub grafiki medyczne z prac nie zostały skopiowane. Wszystkie współrzędne, tabele i ilustracje są autorskimi modelami papierowymi.

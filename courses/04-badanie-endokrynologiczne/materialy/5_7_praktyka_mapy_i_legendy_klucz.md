# 5.7 – Klucz do samodzielnych ćwiczeń map i legend

To klucz ćwiczenia formującego, nie bank oceniania ani kryterium kliniczne. Wszystkie liczby są abstrakcyjne. Wyniki służą wyłącznie do porównania reprezentacji danych na papierze.

## A. Zmiana wyglądu i zmiana danych

D: 1,3,0,2. K1: J,C,J,C. K2: S,C,J,S. Zmieniły się symbole B1 i B4. Wartość D w każdym polu pozostaje taka sama, zatem różnica D w kolejności kart to 0,0,0,0. D2: 1,3,1,2. Zmiana rzeczywista względem D występuje na B3, gdzie 0 zmienia się na 1. K1 jednak nadal daje J,C,J,C, ponieważ 0 i 1 należą do tej samej kategorii.

W pierwszym porównaniu obserwator mógłby pomylić zmianę kodowania ze zmianą D. W drugim obserwator mógłby przeoczyć zmianę liczby, jeśli zna jedynie znak J. Właściwy opis mówi o obu zjawiskach osobno. Warunek każdego wniosku obejmuje zachowanie kolejności kart oraz znajomość reguły przypisania. Nie mówimy, że kolor powoduje zmianę punktów. Kolor jest reprezentacją, a punkty określono przed kodowaniem.

## B. Kategoria nominalna i uporządkowana

W pierwszej legendzie N/Z/C są nazwami działów i ich kolejność nie ma zadanego znaczenia. Największy dział nie został określony poprzez nazwę. W drugiej legendzie odpowiadają poziomom L/M/H, które mają porządek, ale nadal nie wiemy, jaki jest dokładny odstęp między poziomami. Nie zakładamy, że przejście L→M jest dokładnie takie samo jak M→H. Nie można obliczyć różnicy liczbowej jedynie z kolejności.

Nagłówki odpowiednie dla obu wersji: „Działy katalogu – etykiety nominalne” oraz „Uporządkowane poziomy katalogu – bez skali liczbowej”. Jeśli później autor ujawni, że L obejmuje dwie wartości, M trzy, a H jedną, nie będzie to automatycznie dowód określonych odstępów między indywidualnymi wartościami. Trzeba oddzielić liczbę dopuszczalnych wartości od ich wielkości i od liczby kart należących do danej kategorii. To trzy różne własności modelu.

## C. Przyporządkowanie komórek

K1:
| | lewa | prawa |
|---|---|---|
| górny | J | J |
| dolny | C | C |

K2:
| | lewa | prawa |
|---|---|---|
| górny | J | S |
| dolny | S | C |

Po zamianie kolumn K2:
| | lewa | prawa |
|---|---|---|
| górny | S | J |
| dolny | C | S |

Przecięcia dopuszczalnych wartości przy pozornym zestawieniu dają odpowiednio 1,0,3,2. Każde pole ma jedną dopuszczalną wartość, lecz cały zapis jest lustrzanym przedstawieniem danych D, a nie ich poprawnym odtworzeniem w oryginalnym układzie. Nie wystąpiła sprzeczność zbiorów, dlatego test zgodności symboli sam nie ujawnił pomylonej relacji komórek. Potrzebne jest niezależnie ustalone przyporządkowanie odpowiadających pól. W naszym fikcyjnym modelu znamy jawnie zamianę dwóch kolumn; poza nim nie wolno wnioskować o rzeczywistych obrazach.

To przykład sytuacji, w której zgodność matematyczna nie gwarantuje prawidłowej interpretacji danych. Można mieć poprawne rachunki na błędnie przyporządkowanych elementach. Z kolei sama pomyłka w dokumentacji nie świadczy o określonej wartości liczbowej komórki. Trzeba osobno porównać wiersz, kolumnę, zapis wartości i regułę. Dopiero wtedy papierowe przedstawienie odpowiada zdefiniowanemu zadaniu.

## D. Reguła w dwóch wersjach

E1: 0, {1,2}, {1,2}, 3. E2: 3, {1,2}, {1,2}, 0. Pierwsze i ostatnie pole jednoznacznie różnią się przy obu legendach. Nie da się wybrać jednej pełnej tablicy, która miałaby identyczne dane i ten sam ciąg symboli w obu regułach, ponieważ A1 musiałaby jednocześnie wynosić 0 i 3. W środkowych polach dane mogłyby być jednakowe. Nie należy rozciągać sprzeczności na wszystkie pola.

Przykład zapisu modelowego: E1, wersja legendy K2, wersja danych V1, komórka A1, J. E2, wersja legendy K3, wersja danych V2, komórka A1, J. Jeżeli V1 i V2 nie są podane, oznaczamy je jako nieznane, nie zgadujemy. E3 bez legendy zachowuje symbole, ale ich interpretacja pozostaje nieokreślona. Samo podobieństwo wizualne nie ustala nawet tego, która reguła obowiązywała. 

## E. Tekstowa alternatywa

| Opis | Położenia symboli | Znaczenie kategorii | Dokładne liczby |
|---|---|---|---|
| T1 | nie | nie | nie |
| T2 | tak, w podanej kolejności | tak | nie |
| T3 | pośrednio, przy znanej regule K1 | przy znanej regule K1 | tak |

T1 podaje tylko agregację barw, nie układ; może opisywać J,J,C,C albo J,C,J,C. T2 daje pełną informację odpowiadającą mapie kategorii przy jawnej kolejności. T3 podaje dokładniejsze dane, lecz bez legendy nie mówi, jak skojarzyć liczby z J i C. Dla T3 można dołączyć K1, ale trzeba wyraźnie wskazać tę regułę. T4: „Komórki A1 i A2 oznaczono J, co w legendzie K1 znaczy 0 lub 1; A3 i A4 oznaczono C, co znaczy 2 lub 3. Wartości dokładnych brak”. Taki opis nie obiecuje informacji ponad źródło i nie zależy od percepcji barwy.

## F. Korekta raportu

Zdania przykładowe: (1) „Zmieniła się jasność mapy; do porównania D trzeba znać legendy i wartości źródłowe”. (2) „Identyczne symbole w tym samym K mogą odpowiadać różnym wartościom tej samej kategorii”. (3) „Rozstęp percepcyjny nie określa proporcji rozstępu danych bez jawnej skali”. (4) „Brak legendy oznacza brak podstaw do jednoznacznego odczytania symbolu”. Nie twierdzimy, że dowolny kolor ma medyczne znaczenie.

Raport A1–A4: „Przy identycznym D zastosowano K1 i K2, co zmienia oznaczenie A2 i A3. Samodzielna mapa K1 nie dostarcza dokładnych wartości dwóch elementów każdej kategorii. Do porównania potrzebne są informacje o regule, przyporządkowaniu komórek i wersji danych; pełny tekst może przekazywać więcej niż mapa”. 

## Rubryka – samoocena

| Kryterium | 0 pkt | 1 pkt | 2 pkt |
|---|---|---|---|
| A: dane i kod | utożsamienie | jedna zmiana | rozróżnienie obu |
| B: typ kategorii | pomylenie | opis jednej | obie i ograniczenie |
| C: położenie | brak kontroli | wynik | wynik i wyjaśnienie |
| D: wersja legendy | utożsamienie | częściowe | oba wyniki |
| E: dostępność | tylko kolor | częściowa | równoważny tekst |
| F: ostrożność | ogólne oceny | ograniczenia | trzy pola i warunki |

Maksymalnie 12 punktów; brak formalnego progu. Oceń wyłącznie tekst i obliczenia tego ćwiczenia. Jeśli brakuje punktów, wróć do odpowiedniej stacji. Nie wykonuj pomiarów ani nie oceniaj rzeczywistych wyników. 

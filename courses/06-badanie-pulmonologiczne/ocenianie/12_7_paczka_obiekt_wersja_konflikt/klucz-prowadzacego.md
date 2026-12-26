# 12.7 – Klucz i rubryka: kolejność, identyfikator, retransmisja i wersja

Materiał wyłącznie do edukacyjnej recenzji, bez procedur zdrowotnych, prawdziwych danych, urządzeń lub systemów. Przypisanie do lekcji 12.7 dotyczy rozumienia pochodzenia i jakości informacji w dokumentacji zdalnej. Katalog pocztówek jest fikcyjny; zasady pozostają zasadami gry, nie procedurą konfiguracji, diagnostyki lub eksploatacji systemu. Nie wolno używać rzeczywistej dokumentacji jako zamiennika. Prowadzący ocenia logikę, rachunki oraz jawne rozróżnienie niepewności.

## 1. Organizacja i kryteria

Rozdaj uczestnikom tylko zadanie, z pozostawieniem klucza prowadzącemu. Cztery stacje mogą być wykonywane w dowolnej dostępnej formie, pod warunkiem zachowania identyfikatorów i uzasadnień. Nie ocenia się sprawności obsługi urządzeń, korzystania z programów lub tempa odczytu. Tabele można przepisać jako listy. Uczestnik nie musi opowiadać o własnych doświadczeniach i nie musi używać prawdziwych kont czy nazw osób.

Każda stacja ma trzy kryteria, po jednym punkcie. Poprawny rachunek wymaga jednostki i zrozumiałej podstawy; sama liczba nie daje całego wyniku, gdy odnosi się do innej jednostki. Przy ocenie rozdziel nieznany stan od błędu rozumowania. Jeżeli uczeń prawidłowo zachowuje U, uznaj to za osiągnięcie, a nie za niekompletność pracy. W tej grze nie wszystkie pytania mają rozstrzygnięte wyniki, dlatego jawna luka stanowi prawidłową odpowiedź.

## 2. Stacja A – liczniki, kopie i konflikty

Dziewięć paczek A1–A9. Różnych kluczy obiekt+wersja jest sześć: P1/v1, P1/v2, P2/v1, P3/v1, P4/v1, P5/v2. Pięć różnych obiektów ma co najmniej jedną paczkę (P1–P5), ale katalog obejmuje sześć obiektów P1–P6, a tylko trzy mają rozstrzygnięty aktualny opis po d9. Wskaźnik obecności paczki to 5/6; wskaźnik rozstrzygniętego opisu 3/6. Liczba kluczy 6 nie jest liczbą sześciu obiektów z rozstrzygnięciem. P4/v1 ma dwa różne warianty treści, ale jeden nominalny klucz; to konflikt, nie automatycznie nowa wersja.

| Obiekt | Stan po d9 | Uzasadnienie |
|---|---|---|
| P1 | v2, Y | jawna korekta v1 po dostępności A3 |
| P2 | v1, X | A2 potwierdzony |
| P3 | v1, Z | A5 oryginał, A6 kopia |
| P4 | U | konflikt A7/A8 pod v1 |
| P5 | U | v2 bez potwierdzonego pochodzenia |
| P6 | U | brak paczki |

Kopie A4 i A6 nie wnoszą nowego klucza ani nowego obiektu. A8 nie jest kopią identyczną: ma konflikt treści A7 mimo tego samego klucza. A9 nie dowodzi istnienia dostępnego P5/v1. W modelu rozstrzygnięcie takiego łańcucha wymaga jawnego potwierdzenia, nie samego numeru.

Przed d3 P1/v2 jest dostępna w A1, ale warunek gry dotyczący dostępności pierwotnego opisu nie został spełniony. Można wskazać etykietę dostarczonej paczki Y oraz nierozstrzygnięty stan aktualnego opisu. Po d3 dostępne są v1 i jawna korekta v2, więc stan jest potwierdzony jako Y. Późniejsze dostarczenie pamiętanej v1 nie nadpisuje v2; umożliwia powiązanie łańcucha według zasad gry. Nie należy przenosić tej reguły do rzeczywistego systemu bez osobnego projektu.

Typowy błąd: uczeń dzieli liczbę paczek 9 przez sześć obiektów i opisuje 150% jako kompletność. Iloraz oznacza jedynie liczbę paczek na liczbę oczekiwanych obiektów; powtórzenia i wersje mogą doprowadzić do wartości ponad sto procent, chociaż opisy nie są rozstrzygnięte. Prowadzący prosi o rozróżnienie jednostek, a następnie o wskazanie P4, P5 i P6 w tabeli.

## 3. Stacja B – odtwarzanie migawek

| Obiekt | Po s1 | Po s2 | Po s3 |
|---|---|---|---|
| Q1 | v1 X | v2 Y | v2 Y |
| Q2 | v1 Y | v1 Y | v1 Y |
| Q3 | v1 Z | v1 Z | v2 X |
| Q4 | U | U | v1 Z |

| Moment | X | Y | Z | U |
|---|---:|---:|---:|---:|
| s1 | 1 | 1 | 1 | 1 |
| s2 | 0 | 2 | 1 | 1 |
| s3 | 1 | 2 | 1 | 0 |

Między s1 a s2 Q1 przechodzi z X do Y jako zmiana opisu, nie jako dowód zmiany rzeczywistego obiektu. Q2 pozostaje Y mimo dostarczenia kopii. Między s2 a s3 Q3 zmienia udokumentowaną etykietę z Z na X. Q4 uzyskuje pierwszy potwierdzony opis Z, lecz jego wcześniejsza etykieta nie była znana. Nie można twierdzić, że Q4 zmienił się z U na Z w sensie cechy obiektu: U opisuje stan informacji.

Późna kopia Q1/v1 w s3 nie zmienia aktualnej etykiety, ponieważ v2 była potwierdzoną korektą. Nie jest konieczne kasowanie kopii; można zachować jej historię i status. W s1 nie była dostępna wiedza o późniejszych korektach. Raport napisany po s3 może zrekonstruować s1, lecz musi oznaczać, które informacje były dostępne wcześniej, a które pojawiły się później. Odpowiedź „w s1 cztery obiekty miały opis” jest niepoprawna wobec tabeli dostępności.

Model raportu: „po s1 potwierdzono opisy trzech z czterech obiektów; po s3 dostępne są cztery. W międzyczasie potwierdzono zmiany opisów Q1 i Q3 oraz pierwszy opis Q4. Kopia Q1/v1 w s3 nie zmieniła stanu v2”. Jeżeli uczestnik wymienia tylko liczby 3 i 4, ale nie rozpoznaje zmiany Q1/Q3, jego odpowiedź jest poprawna dla zasięgu informacji, nie dla zakresu rewizji. Prowadzący prosi o oddzielenie tych dwóch pytań.

## 4. Stacja C – pełność wersji względem roli

W pierwotnej tabeli osiem pól V, dwa O bez V, po jednym U i K. Każda rola ma dokładnie dwa V, ani jedna rola nie ma trzech V. Obie informacje są prawdziwe jednocześnie, ponieważ jednostką pierwszego licznika jest pole, a jednostką drugiego rola. Potwierdzenie odbioru O nie jest V, zaś konflikt K nie jest równoznaczny z brakiem paczki. Nie wyjaśniamy jego przyczyny bez dodatkowego materiału.

Po zmianie R1 C i R4 A z O na V liczba V wzrasta z ośmiu do dziesięciu, O bez V spada do zera, U i K pozostają. Dwie role R1 i R4 osiągają pełny zestaw, R2 nadal ma nieustalone B, R3 konflikt B. Zmiana liczby pól to +2, zmiana liczby pełnych zestawów także +2 w tym konkretnym układzie. Nie jest to ogólna równość: dwa dodatkowe V mogłyby wystąpić w jednej roli i dać tylko jeden pełny zestaw, jeśli wcześniej brakowałoby jej dwóch pól. Wniosek opiera się na rozkładzie danych w wierszach, nie wyłącznie na sumach.

Jeżeli R3 potwierdza odbiór B, można zapisać ten fakt jako dodatkowe odrębne pole. Status K dotyczący zgodności treści i wersji pozostaje, ponieważ nie ma rozstrzygnięcia rozbieżności. Nie należy zastępować K statusem V na podstawie odebrania paczki. Jedna potwierdzona informacja może współistnieć z nierozstrzygniętą treścią. Poprawny zapis: „odbiór B potwierdzony; konflikt wersji B pozostaje nierozstrzygnięty”. Nie dopisujemy, że odbiorca przeczytał, zrozumiał lub zaakceptował całą treść.

## 5. Stacja D – aktualizacja po d12

A10 jest dodatkową kopią A7. Po d10 rośnie liczba paczek z dziewięciu do dziesięciu, ale liczba unikatowych kluczy, obiektów oraz rozstrzygniętych opisów pozostaje 6, 5 i 3. Treść kopii nie przekształca się w nowe niezależne źródło. Dwie identyczne kopie nie unieważniają konkurencyjnego zapisu A8. Konflikt jest nadal nierozstrzygnięty.

Po d11 pojawia się nowy klucz P4/v2, którego pochodzenie zgodnie z regułą gry jawnie rozstrzyga konflikt. Po d12 dochodzi P6/v1 jako pierwszy potwierdzony opis. Mamy dwanaście paczek, osiem różnych kluczy obiekt+wersja, sześć obiektów z paczką i pięć rozstrzygniętych opisów:

| Obiekt | Aktualny opis po d12 |
|---|---|
| P1 | v2 Y |
| P2 | v1 X |
| P3 | v1 Z |
| P4 | v2 Z |
| P5 | U |
| P6 | v1 X |

Rozstrzygnięte opisy wzrosły z 3/6 do 5/6, o dwa obiekty, przy czym P4 uzyskał nową wersję, a P6 pierwszy opis. P5 nadal ma U, ponieważ paczka v2 nie ma potwierdzonego łańcucha; dodatkowe dwa opisy innych obiektów nie wypełniają tej luki. Nie podawaj 6/6 jako rozstrzygniętych, chociaż sześć obiektów ma już co najmniej jedną paczkę. Przykład raportu: „po d9 potwierdzono opisy P1,P2,P3, pozostałe były nierozstrzygnięte. Po d12 rozstrzygnięto dodatkowo P4 i P6. P5 pozostaje nierozstrzygnięty”. Zachowujemy tabelę historyczną i nową migawkę osobno.

## 6. Rubryka – 12 pkt

Punktację stosujemy do odpowiedzi na fikcyjne zadanie, nie jako certyfikat zawodowy. Za każde spełnione kryterium przyznaje się jeden punkt i wskazuje konkretne uzasadnienie. W razie błędu można odpowiedź poprawić.

- **1 pkt:** Stacja A: prawidłowe liczniki 9 paczek, 6 kluczy, 5 obiektów i 3 rozstrzygnięte.
- **1 pkt:** Stacja A: rozróżnienie kopii i konfliktu.
- **1 pkt:** Stacja A: prawidłowy stan sześciu obiektów oraz d1/d3.
- **1 pkt:** Stacja B: trzy poprawne migawki z U.
- **1 pkt:** Stacja B: poprawna tabela liczników X/Y/Z/U.
- **1 pkt:** Stacja B: rozróżnienie korekty, kopii i pierwszego opisu.
- **1 pkt:** Stacja C: osiem V, dwa O, U i K.
- **1 pkt:** Stacja C: zero pełnych zestawów przed, dwa po, dziesięć V.
- **1 pkt:** Stacja C: odbiór nie znosi konfliktu, jawne odrębne pola.
- **1 pkt:** Stacja D: A10 zwiększa paczki, nie rozstrzyga P4.
- **1 pkt:** Stacja D: aktualna tabela po d12 i zmiana 3/6→5/6.
- **1 pkt:** Stacja D: wersjonowany raport i równoważny opis bez grafiki.

[Autorski diagram](../../assets/12_7_paczka_obiekt_wersja_konflikt.svg) i [pakiet H5P](../../h5p/12_7_cztery_warstwy_opisu.h5p) zawierają tekstową alternatywę i pytania: ile obiektów rozstrzygnięto po d9 (trzy); czy kopia rozstrzyga konflikt (nie); ile rozstrzygnięto po d12 (pięć). Prowadzący może przeprowadzić tę samą powtórkę pisemnie, bez grafiki czy animacji. Weryfikacja statyczna pakietu i GIFT, bez importu do Moodle.

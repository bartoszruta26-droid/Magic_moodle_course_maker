# ✅ 1.5 — Liczba, zaokrąglenie i znacznik granicy zapisu: klucz

Samodzielna praktyka bez punktów. Rozwiązania odnoszą się wyłącznie do zamkniętego, fikcyjnego katalogu 0…20 i trzech jawnie zdefiniowanych reguł. Nie są interpretacją badań ani wartości odniesienia. Podczas sprawdzania odpowiedzi zwróć uwagę, czy każda liczba jest opisana odpowiednią regułą. W przypadku dwóch dokumentów sprawdź ich powiązanie z konkretnym ID, zamiast zakładać, że dowolne dwa napisy dotyczą wspólnego wejścia.

## A. Dokładność a grupa i ograniczenie

**A1.**

| ID | wejście | E | Q | C |
|---|---:|---|---|---|
| A1 | 0 | 0 | 0 | <4 |
| A2 | 3 | 3 | 3 | <4 |
| A3 | 4 | 4 | 3 | 4 |
| A4 | 11 | 11 | 9 | 11 |
| A5 | 15 | 15 | 15 | >14 |
| A6 | 20 | 20 | 18 | >14 |

Nie zmieniamy znaków <4 oraz >14 w liczby 4 lub 14. A2, A3 mają ten sam Q, lecz różne dokładne kody. A1 i A2 mają ten sam znacznik C, mimo różnych Q. Nie jest to sprzeczność: każda instrukcja zachowuje inny zakres informacji.

**A2.** E jednoznacznie odtwarza wszystkie sześć kodów. C jednoznacznie odtwarza A3 i A4; dla A1, A2 oraz A5, A6 pozostaje odpowiedni zbiór znaczników. Q: A1 {0,1,2}; A2 i A3 {3,4,5}; A4 {9,10,11}; A5 {15,16,17}; A6 {18,19,20}. Żaden z tych wydruków Q sam nie jest jednoznaczny, nawet gdy rzeczywiste wejście w tabeli jest przypadkowo identyczne z wydrukowaną liczbą, jak dla A1 i A5.

**A3.** Oba znaczniki C=<4 dopuszczają {0,1,2,3}. Jeśli zakrywamy wejścia z tabeli, można zbudować przypadki A1=0/A2=3, A1=3/A2=0 albo A1=2/A2=2. Nie ma informacji pozwalającej rozstrzygnąć ich kolejność. Zestawienie wyników ma sens tylko wtedy, gdy jawnie określimy, jakie kolumny wolno wykorzystać. 

**A4.** Dopuszczalne pary dla A5/A6 to np. 15/20 albo 20/16; zarówno jedna, jak i druga spełnia >14 w C. Poprawiony tekst: „A5 i A6 mają znacznik >14, więc każdy z ich kodów należy do zbioru 15…20; nie ustalono dokładnych wartości na podstawie tych znaczników”. Jeżeli wpisy wejściowe z oryginalnej tabeli są dostępne, można je odczytać z tego źródła, ale należy jasno zaznaczyć różnicę pochodzenia informacji.

## B. Numer wersji jest częścią zapisu

**B1.** B1/E=6 dopuszcza {6}. B2/Q=6 dopuszcza {6,7,8}. B3/C=6 dopuszcza {6}, bo 6 leży w dokładnym zakresie C. Trzy dokumenty zawierają ten sam napis, lecz w dwóch typach jest to dokładny kod, a w Q początek grupy. Jeśli nie wiemy, z którego formatu pochodzi liczba, należy zachować odpowiednią niejednoznaczność.

**B2.** B4=0 daje pary (E,0), (Q,0), (Q,1), (Q,2). W C kody 0…3 są zapisane <4; kody 4…14 mają dokładne wartości, a pozostałe >14. C nie drukuje więc samodzielnego 0. Podstaw każdą parę, aby sprawdzić, czy jej wydruk wynosi 0. Sam zbiór kodów 0…2 nie zachowuje danej o regule.

**B3.** W ramach gry jedynie C ma znacznik >14. Wejścia 15…20 są zgodne; pozostaje sześć możliwych kodów. Instrukcję można wyprowadzić w tym ograniczonym zbiorze trzech reguł, ale nie można ustalić dokładnej wartości wejścia. Gdyby pojawiła się czwarta instrukcja, zakres wniosku należałoby przeliczyć.

**B4.** Q pozwala drukować jedynie 0,3,6,9,12,15,18, więc 7 nie jest dopuszczalnym wyjściem. Możliwe hipotezy: błędna etykieta wersji i faktyczne E lub C z kodem 7; albo błędnie przepisany wydruk Q, który pierwotnie miał inną wartość. Potrzeba oryginalnej księgi wersji i pierwotnej etykiety, nie kolejnej kopii tej samej sprzecznej informacji. W tabeli zachowaj B6, 7, Q i status „sprzeczność z instrukcją”, a hipotezy zapisz osobno.

## C. Przecięcie jest warunkowe

**C1.**

| ID | Q | C | część wspólna |
|---|---|---|---|
| C1 | {3,4,5} | {0,1,2,3} | {3} |
| C2 | {12,13,14} | {13} | {13} |
| C3 | {15,16,17} | {15,16,17,18,19,20} | {15,16,17} |
| C4 | {9,10,11} | {0,1,2,3} | zbiór pusty |

C1 jest szczególnie interesujące: żaden z dwóch pojedynczych wydruków nie podaje dokładnej liczby 3, ale po potwierdzeniu wspólnego wejścia ich przecięcie zawiera tylko tę wartość. Nie oznacza to, że każdy zestaw dwóch niejednoznacznych źródeł daje jednoznaczne rozwiązanie.

**C2.** C1 i C2 zawężają zbiór z Q do jednej wartości. C3 nie zawęża go w ogóle, bo wszystkie trzy elementy Q mieszczą się w C. C4 nie ma wspólnego rozwiązania. Nie wybieramy środka przedziału 9…11, bo nie pasowałby do znacznika <4.

**C3.** Dwie hipotezy: zachować Q=9, a C zmienić na przykład na C=10, co pozwala na wspólny kod 10; albo zachować C=<4, a Q zmienić na Q=0, co pozwala na kody 0,1,2. To tylko przykłady zgodnych korekt, nie ustalenia faktycznych zapisów. Bez odczytania właściwej wersji i źródłowego dokumentu nie wiadomo, które pole, jeśli którekolwiek, wymaga poprawy. Należy zachować tabelę źródłową bez zmian.

**C4.** Przecięcie ma sens wyłącznie pod warunkiem wspólnego wejścia o tym samym identyfikatorze, znanych reguł i odpowiedniego powiązania wersji. Jeśli dokumenty mają takie same nazwy, ale odmienną historię wejścia, nie wolno zakładać tej wspólności. W naszej stacji zapewnia ją jawne założenie, które trzeba wymienić przy wniosku.

## D. Częściowy porządek informacji

**D1.** D1 {9,10,11}; D2 {12,13,14}; D3 {15,16,17,18,19,20}; D4 {16}; D5 {0,1,2,3}; D6 {0,1,…,20} jako wszystkie niewykluczone możliwości. Największa wartość D1 to 11, najmniejsza D2 to 12, więc każda możliwość pierwszego jest ściśle mniejsza od każdej możliwości drugiego. Jest to silniejszy wniosek niż samo porównanie początku grupy.

**D2.** D3=15, D4=16 daje mniejszość; D3=16, D4=16 daje równość; D3=20, D4=16 daje większość. Wszystkie są zgodne ze znacznikiem >14 i dokładną E=16. Żadne z trzech porównań nie wynika samo z nagłówków obu dokumentów.

**D3.** D5=3, D6=0 pokazuje, że D5 może być większe; D5=0, D6=20 pokazuje, że D5 może być mniejsze. Brak zapisu nie jest informacją o wysokim czy niskim kodzie. Możliwa jest także równość. Nie można stosować do ? reguły >14, ponieważ w tym przypadku w ogóle nie znamy wydruku.

**D4.** „Przedział możliwych kodów opisuje zbiór zgodnych wejść; nie wskazuje jednej zmierzonej albo zapisanej liczby. Nie ustalono rozkładu prawdopodobieństwa w katalogu, dlatego nie wiadomo, czy wszystkie możliwości są równie częste.” Nawet gdy zbiór zawiera trzy liczby, ich średnia jest jedynie cechą tego zbioru, a nie odczytem jednej karty.

## E. Kolejność działań

**E1.** P→Q: 2→3→3; 5→6→6; 8→9→9; 11→12→12. 
**E2.** Q→P: 2→0→1; 5→3→4; 8→6→7; 11→9→10. Wszystkie cztery końcowe wyniki różnią się od E1. Pierwsza instrukcja wpływa na wartość przekazaną następnej, więc zamiana kolejności nie jest jedynie zmianą opisu.
**E3.** P→Q daje 6, gdy P(x) jest w zbiorze {6,7,8}; ponieważ P(x)=x+1, zgodne wejścia to {5,6,7}. Q→P daje zawsze liczbę o 1 większą od jednej z liczb 0,3,6,9,12,15,18; nie daje 6. Nie wprowadzamy dodatkowej hipotezy o innej regule poza tymi dwoma złożeniami.
**E4.** Modelowy podpis: „Dziedzina kodów 0…19, najpierw P dodające 1, następnie Q grupujące po trzy. Końcowy napis 6 dopuszcza wejścia 5,6,7, nie ustala jednego kodu. To wyłącznie ilustracja kolejności reguł papierowego katalogu, bez zastosowań diagnostycznych.” Własny podpis powinien zachować rozróżnienie między kodem i numerem wersji.

## 🔁 Rubryka samodoskonalenia

Oznacz „samodzielnie”, „po podpowiedzi” albo „do powtórki” bez punktowania. 
| umiejętność | oznaka opanowania | następna próba |
|---|---|---|
| Dokładne vs grupowane | wypisujesz zbiór Q, nie jedną liczbę | A2 |
| Znacznik vs brak | <4 nie jest zerem, ? nie ogranicza kodu | A4/D3 |
| Warunek pochodzenia | uzasadniasz kiedy przecięcie jest właściwe | C4 |
| Sprzeczność | zachowujesz B6 bez nadpisania | B4 |
| Kolejność | osobno pokazujesz oba złożenia | E1–E3 |

Wróć do stacji wymagającej podpowiedzi i sprawdź odpowiedzi przez podstawienie wszystkich zgodnych wartości. Nie zamieniaj zbioru możliwości na jedną liczbę, jeśli nie masz informacji rozróżniającej.

Źródła: [BIPM VIM3 – Indication](https://jcgm.bipm.org/vim/en/4.1.html), [OpenStax – Inverse Functions](https://openstax.org/books/college-algebra-2e/pages/3-7-inverse-functions), [Pi-stacja – Monotoniczność funkcji](https://www.youtube.com/watch?v=TQQu1H-7c_A), PL, ok. 2025, metadane zweryfikowane, pełne odtwarzanie i prawa ponownego użycia niepotwierdzone.
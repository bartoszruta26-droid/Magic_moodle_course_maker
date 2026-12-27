# 6.4 | 🔑 Klucz samokształceniowy: pusta plansza i średnia

Rozwiązania do [samodzielnej praktyki](6_4_praktyka_pusta_plansza_i_srednia.md), wyłącznie dotyczące fikcyjnej gry z papierowymi kwadratami. Nie ma żadnego zastosowania klinicznego, modelu zakażeń lub realnych danych. Nie wystawia się stopni. Uczestnik może wybrać inne poprawne przykłady, pod warunkiem zachowania jawnych reguł.

## Stacja A

| Reguła | m | E[Z_2] | E[Z_3] | f(s) | q_1 | q_2 |
|---|---:|---:|---:|---|---:|---:|
| A | 1 | 1 | 1 | s | 0 | 0 |
| B | 1 | 1 | 1 | (1+s²)/2 | 1/2 | 5/8 |
| C | 1 | 1 | 1 | (2+s³)/3 | 2/3 | 62/81 |

**A1.** Średnie są równe, ale na pierwszej planszy A występuje zawsze jeden znak, w C zaś zero albo trzy. Przykład potwierdza, że średnia nie wyznacza listy możliwych wartości. Przy C średnią daje 0·2/3+3·1/3=1.

**A2.** Każda funkcja daje jeden w argumencie jeden i p_0 w argumencie zero. Potęga s³ w C odpowiada trzem niezależnym wydarzeniom w trzech liniach, a współczynnik 1/3 jest prawdopodobieństwem, że pierwsza plansza ma trzy kwadraty. Wartość trzy jest z kolei liczbą nowych znaków uwzględnianą w obliczeniu średniej; użycie 3s zamiast s³ pomieszałoby sumowanie oczekiwanych liczebności z prawdopodobieństwem wspólnego zdarzenia.

**A3.** Dla C pustka w etapie drugim może wynikać z pustki już w pierwszym z prawdopodobieństwem 2/3 lub z trzech nowych znaków, po których każda z niezależnych linii nie daje nic: 1/3·(2/3)³=8/81. Łącznie 54/81+8/81=62/81. Te dwa przypadki są rozłączne.

**A4.** 62/81>5/8, ponieważ 62·8=496, a 5·81=405. W C prawdopodobieństwo pustki na drugiej planszy jest wyższe mimo tej samej wartości oczekiwanej liczby kwadratów. To nie jest twierdzenie o każdym możliwym katalogu, lecz porównanie dwóch jawnych gier.

**A5.** W A niepusta plansza pojawia się z prawdopodobieństwem 1, średnia warunkowa wynosi 1. W B analogicznie 1/2 i 2, w C 1/3 i 3. Mnożąc udział niepustej planszy przez odpowiadającą średnią warunkową, dostajemy jeden w każdym przypadku, ponieważ pusta plansza daje zero. Wykluczenie pustych arkuszy zmienia zakres uśredniania.

**A6.** Dla reguły zero lub cztery odpowiednie prawdopodobieństwa to 3/4 i 1/4, ponieważ 4·1/4=1. Funkcja to 3/4+s⁴/4, q_1=3/4. Podpis „Wszystkie cztery gry mają tę samą oczekiwaną liczbę znaków po jednym etapie, lecz różnią się rozkładem liczby znaków i prawdopodobieństwem pustki”. Wariant zawsze jeden ma prawdopodobieństwo pustki zero. Nie twierdzimy, że taki sam m wyznacza konkretną historię.

## Stacja B

**B1.** D ma m=3/2 i f_D=(1+3s²)/4; E ma m=3/2 i f_E=(s+s²)/2. Oczekiwane liczby po etapach 1,2,3 to 3/2, 9/4, 27/8 w obu modelach. D q_1=1/4, E q_1=0. Równość średnich nie oznacza równości q_1.

**B2.** q_1=1/4; q_2=(1+3/16)/4=19/64; q_3=(1+3·(19/64)²)/4=5179/16384. Każda pusta plansza pozostaje pusta w kolejnym etapie, więc w obrębie pojedynczego świata gry zdarzenie Z_1=0 zawiera się w Z_2=0, które zawiera się w Z_3=0. Nie jest to suma rozłącznych zdarzeń; dodawanie q_1+q_2 prowadziłoby do wielokrotnego liczenia wcześniejszej pustki.

**B3.** 3s²−4s+1=(3s−1)(s−1)=0. Punkty stałe to 1/3 i 1. Podstawienie (1+3·1/9)/4=1/3, oraz (1+3)/4=1. Zaczynamy od zera, funkcja jest niemalejąca i każda iteracja nie przekracza 1/3. Granica jest punktem stałym, zatem wynosi 1/3. Punkt 1 nie może być granicą tej iteracji. Wybór rozwiązania wymaga uzasadnienia, nie wyłącznie rozpoznania równań.

**B4.** E nie ma możliwości zastąpienia znaku zerem znaków. Od niepustej planszy nigdy nie przechodzimy w E do pustej, zatem q_n=0 i granica zero. E i D mają równy m, ale inny wyraz stały funkcji generującej.

**B5.** q_1=1/4 to prawdopodobieństwo pustki już na pierwszej planszy w D. q_2=19/64 dotyczy drugiej, a granica 1/3 oznacza prawdopodobieństwo pustki w którymś skończonym etapie dowolnie długiego ciągu w tym modelu. Jest większa od q_1 i q_2. Nie należy traktować granicy jako obserwacji trzeciej planszy.

**B6.** „Indeks etapu n, nienegatywna liczba całkowita; q_n prawdopodobieństwo pustej planszy przy stałej regule D”. Punkty 0,1,2,... są zdefiniowane; łączenie ich linią wyłącznie ułatwia odczyt kolejności. Nie istnieje w tym zadaniu plansza 2,5.

## Stacja C

| Model | Wyniki dwóch linii w etapie 1 | Prawdopodobieństwa | Pusta plansza | E[Z_1] |
|---|---|---|---:|---:|
| I | (0,0), (0,2), (2,0), (2,2) | każde 1/4 | 1/4 | 2 |
| S | (0,0), (2,2) | każde 1/2 | 1/2 | 2 |

**C1–C2.** Sumy w I to odpowiednio 0,2,2,4. W S to 0 i 4. Dodanie wartości oczekiwanych 1+1=2 nie wymaga niezależności, natomiast iloczyn 1/2·1/2 dla wspólnej pustki w I jest konsekwencją niezależności. Z samej sumy średnich nie można otrzymać rozkładu wspólnego.

**C3.** I: (5/8)²=25/64. S: 5/8, bo historie są identyczne. W I 25/64<5/8. Suma 2·5/8=5/4 oznacza oczekiwaną liczbę pustych linii w obu modelach, nie prawdopodobieństwo pustki całej planszy. To, że suma przekracza jeden, jest dopuszczalne dla liczebności, nie dla prawdopodobieństwa.

**C4.** Trzy niezależne początkowe znaki dają w etapie drugim (5/8)³=125/512. To warunkowy wynik przy jawnej niezależności wszystkich linii. Jeżeli podano tylko liczbę początkową, nie ma podstawy do takiej potęgi.

**C5.** Dolna granica to 5/8+5/8−1=1/4, górna 5/8. I daje 25/64, wartość między granicami, S daje górną granicę. Nieznana relacja między liniami nie dowodzi żadnego z tych wariantów. Zakres wynika jedynie z podanych dwóch marginesów.

**C6.** „Dwie linie startują z dwoma znakami, po jednym w każdej, a prawo pustki w drugiej planszy osobno wynosi 5/8. Dla niezależnych historii wspólna pustka wynosi 25/64, dla identycznych historii 5/8. Bez określenia ich zależności wartość pozostaje nieoznaczona w podanej granicy”. To porównanie konstrukcji, nie ustalenie prawdziwego mechanizmu.

## Stacja D

**D1.** f_U=(1+s²)/2, f_V=(s+s²)/2. m_U=1, m_V=3/2. Po dwóch etapach średnia w obu grach to 3/2. Jednak zgodność iloczynu średnich nie oznacza równości funkcji złożonych.

**D2.** UV: q_1=1/2. Jeżeli U tworzy dwa znaki, V tworzy co najmniej po jednym z każdego, więc końcowa pustka może pochodzić tylko z pierwszej pustki. q_2=1/2. f_U(f_V(0))=f_U(0)=1/2.

**D3.** VU: pierwszy etap daje jeden znak z szansą 1/2 albo dwa z szansą 1/2. Warunkowa szansa pustki po U to 1/2 lub 1/4. Suma 1/2·1/2+1/2·1/4=3/8. Alternatywnie f_V(f_U(0))=(1/2+1/4)/2=3/8. Nie wolno zamienić kolejności w formule, bo zewnętrzna funkcja odpowiada rozkładowi liczby znaków na pierwszej planszy.

**D4.** UV oraz VU mają różne prawdopodobieństwa pustej planszy po dwóch etapach, mimo identycznego zestawu reguł i średniej końcowej. Jedna różnica wystarczy do wykazania, że rozkłady nie są jednakowe. W przypadku dwóch identycznych funkcji f∘f pozostaje tym samym złożeniem po zamianie dwóch identycznych etapów.

**D5.** Jeśli po UV każdy znak zawsze daje jeden, q_3=1/2, bo pustka się zachowuje i niepuste plansze pozostają niepuste. Jeśli każdy znak zawsze daje zero, q_3=1, nawet gdy arkusz drugi był niepusty. Są to dwa różne możliwe warianty; pierwotna gra kończy się po dwóch krokach, nie posiada własnego q_3 bez następnego prawa.

**D6.** „Po dwóch etapach średnia obu gier wynosi 3/2; q_2 dla UV to 1/2, dla VU 3/8. Reguła dalszych etapów nie została zdefiniowana. Równanie punktu stałego dla jednej funkcji nie reprezentuje dowolnego ciągu zmiennych reguł”. Taki podpis nazywa zakres, nie obiecuje prognozy.

## 🌱 Rubryka samodzielnej nauki (bez oceny)

| Pojęcie | Wyjaśniam samodzielnie | Potrzebuję jednego przykładu | Wracam do teorii |
|---|---|---|---|
| Średnia i pustka | Podaję różne rozkłady o tej samej średniej | Odtwarzam tabelę A | Zrównuję oczekiwaną i rzeczywistą liczbę |
| Iteracja i granica | Rozróżniam q_n oraz najmniejszy punkt stały | Wracam do B | Wybieram dowolny pierwiastek |
| Linie i relacje | Rozumiem, kiedy potęguję i kiedy sumuję | Odtwarzam C | Zakładam niezależność bez podstawy |
| Kolejność reguł | Wyprowadzam f_U(f_V(0)) z warunków | Czytam D | Zakładam jedną regułę mimo zmiany |

Po sprawdzeniu wybierz jedną stację do powtórki. To informacja zwrotna we własnym tempie, a nie klasyfikacja uczestnika czy egzamin zawodowy.

# 1.10 — Klucz i rubryka: frakcja pozostała i zanik

Materiał towarzyszący [nieocenianemu ćwiczeniu](1_10_praktyka_frakcja_i_zanik.md). Wszystkie wartości są umownymi punktami na papierowych kartkach i nie opisują substancji, realnych jednostek czasu, ekspozycji czy zdrowia. Nie służą wyprowadzaniu indywidualnych zaleceń. W kluczu pokazano sposób obliczeń; jeśli zapisałeś wyniki jako ułamki, mogą być równoważne podanym liczbom dziesiętnym. Zapisuj także założenia, które są potrzebne do wyprowadzenia wniosku.

## A — Różnica i iloraz

**A1.** Tabela dla C i D:

| n | C | D |
|---:|---:|---:|
| 0 | 32 | 32 |
| 1 | 24 | 24 |
| 2 | 16 | 18 |
| 3 | 8 | 13,5 |
| 4 | 0 | 10,125 |

C odejmuje osiem punktów od poprzedniego wiersza, z dolnym ograniczeniem do zera. D mnoży poprzedni stan przez trzy czwarte; 24 × 3/4 = 18, a 18 × 3/4 = 13,5. Wartości ułamkowe są dozwolone, ponieważ nie liczymy rzeczywistych obiektów, lecz punkty umownego wskaźnika. Zamiana 13,5 na 13 zmieniłaby kolejny wiersz; byłaby zmianą reguły, a nie drobną zmianą zapisu.

**A2.** Od 0 do 1 oba ubytki to 8, a oba ilorazy 24/32 = 3/4. Od 1 do 2 C ma ubytek 8, iloraz 16/24 = 2/3. D ma ubytek 6, iloraz 18/24 = 3/4. W C stała jest różnica do osiągnięcia zera, natomiast D ma stały iloraz kolejnych stanów. To pokazuje, jakie znaczenie ma obserwacja więcej niż jednego przejścia.

**A3.** Połowa 32 to 16. C osiąga dokładnie połowę w kroku 2. D w kroku 2 nadal ma 18, a w kroku 3 ma 13,5. Pierwszą kartą z wartością nie większą niż połowa jest zatem krok 3, ale nie jest to dowód dokładnego przepołowienia w tej chwili. Zadano tylko dyskretne wiersze. Można powiedzieć, że wartość 16 leży pomiędzy zapisanymi stanami po dwóch i trzech krokach; dokładne zachowanie w ich wnętrzu nie zostało określone.

**A4.** Po trzech krokach C zachowuje 8/32 = 1/4 początku, zatem ubytek względem S0 wynosi 3/4, czyli 75%. D zachowuje 13,5/32 = 27/64, zatem ubytek to 37/64, czyli 57,8125%. Każde z trzech przejść D traci 1/4 aktualnego stanu, ale nie traci za każdym razem 1/4 z 32. Ubytek względem początku liczymy raz, odejmując pozostałą część od jedności.

**A5.** S0 = 64 dla C: S1 = 56, S2 = 48. D: S1 = 48, S2 = 36. Ubytek bezwzględny w pierwszym kroku C nadal wynosi 8; D teraz wynosi 16, podczas gdy wcześniej był równy 8. Zwiększenie wartości początkowej przy stałym r podwaja bezwzględny ubytek pierwszego kroku w tym modelu, lecz nie zmienia pozostałej frakcji. W C jest odwrotnie: ubytek bezwzględny pozostaje stały, frakcja zmiany jest inna.

**A6.** Dla kart zaczynających od 32 wspólne są wiersze 0 i 1. Wiersz 2 już je rozróżnia: 16 wobec 18. Jeżeli znamy dokładnie obie rozważane karty wraz z początkiem, wystarczy odczyt przy n = 2. Jeżeli celem jest rozpoznanie reguły na nieopisanym ciągu, trzeba porównać co najmniej trzy wiersze obejmujące dwa przejścia, i to w ramach przyjętych hipotez. Nie utożsamiamy rozróżnienia dwóch zadanych modeli z udowodnieniem, że nie istnieje trzeci.

## B — Ubytek względny a przepołowienie

**B1.** Dla E wiersze to 81,27,9,3,1. Zachowana frakcja jednego przejścia wynosi 1/3, ubytek względny 2/3 poprzedniego stanu. Dla F: 64,32,16,8,4. Frakcja zachowana 1/2, ubytek 1/2. Oba ciągi mają stały iloraz, lecz inną szybkość zaniku w umownej numeracji kroków. Nie nazywamy tych wartości parametrami chemicznymi lub biologicznymi.

**B2.** E po dwóch krokach: 9/81 = 1/9 pozostaje, ubytek 8/9 początku. Po trzech: 3/81 = 1/27 pozostaje, ubytek 26/27. Jeżeli ktoś pomnoży ubytek jednego przejścia, 2/3, przez trzy, otrzyma 2, czyli 200% początku. Ten rachunek jest błędny, ponieważ każde przejście odnosi się do innej podstawy. Prawidłowo zachowane frakcje się mnoży, a całościowy ubytek porównuje z jednym wspólnym początkiem.

**B3.** F dla n = 1 ma 32, czyli 1/2 S0; dla 2 ma 16, czyli 1/4, a dla 3 ma 8, czyli 1/8. Po dwóch krokach ubytek odniesiony do 64 wynosi (64 − 16)/64 = 3/4. W pierwszym kroku utracono 32, w drugim 16; razem 48, nie 64. Drugie przepołowienie dotyczy stanu 32 po pierwszym kroku.

**B4.** E ma 27 po jednym kroku, mniej niż 40,5 (połowa 81). Można oznaczyć krok 1 jako pierwszy zapisany wiersz poniżej połowy, ale nie jako dokładny moment jej osiągnięcia. W naszym modelu znamy tylko dwa stany oddalone o pełen umowny krok. Nie mamy zadanej reguły ułamkowych kroków ani żadnego rzeczywistego czasu. Jeżeli dodatkowo wybralibyśmy określoną funkcję ciągłą, moglibyśmy wyprowadzić jej punkt pośredni; nie jest to automatyczny wniosek z aktualnego zapisu.

**B5.** Dwa kroki o jednakowej dodatniej frakcji dają r × r = 1/9. Dodatni pierwiastek to r = 1/3. Jest to frakcja E, nie F; dla F dwa kroki dają 1/4. W rachunku trzeba zachować wymóg, że r jest dodatnie, bo ujemna liczba również może mieć ten sam kwadrat, ale nie mieści się w naszym modelu pozostałej frakcji.

**B6.** Przykładowa poprawka: „Po dwóch krokach pozostaje 1/4 początkowego stanu, ponieważ druga połowa odnosi się do połowy już pozostałej po pierwszym kroku”. Wzorzec 1, 1/2, 1/4, 1/8 jest wygodny do zapamiętania, ale ważniejsze jest rozumienie podstawy tego ułamka.

## C — Suma i zmieniające się wagi

**C1.** Dokładne wartości:

| n | G | H | Z |
|---:|---:|---:|---:|
| 0 | 32 | 32 | 64 |
| 1 | 16 | 8 | 24 |
| 2 | 8 | 2 | 10 |
| 3 | 4 | 0,5 | 4,5 |
| 4 | 2 | 0,125 | 2,125 |

Z jest sumą w obrębie tego samego kroku. Wiersz 4 karty H to jedna ósma punktu; nie odrzucamy jej tylko dlatego, że jest mała. Zadany model nie zawiera reguły zaokrąglania.

**C2.** Z1/Z0 = 24/64 = 3/8. Z2/Z1 = 10/24 = 5/12. Z3/Z2 = 4,5/10 = 9/20. Każdy z tych ilorazów leży między 1/4 i 1/2, ale nie są identyczne. Dodatkowo widzimy, że w tej serii zbliżają się do większej pozostałej frakcji 1/2. Nie przypisujemy sumie jednej stałej frakcji tylko dlatego, że każda jej składowa ma taką frakcję.

**C3.** Udział G: początek 32/64 = 1/2, krok 1: 16/24 = 2/3, krok 2: 8/10 = 4/5. W każdym kroku G ma większy pozostający ułamek niż H, więc jego udział w Z rośnie. To zmienia ważenie obu r przy liczeniu kolejnego ilorazu sumy. W szczególności nie twierdzimy, że sama reguła G lub H zmieniła się w czasie.

**C4.** G + I ma początek 64, potem 32, 16 i 8. Oba składniki zachowują połowę, zatem suma również zachowuje połowę niezależnie od ich podziału, ponieważ 1/2 × G + 1/2 × I = 1/2 × (G + I). Ten szczególny przypadek nie daje dowodu, że istnieje taki sam prosty iloczyn dla różnych r.

**C5.** Połowa Z0 to 32. Pierwszy zapis nie większy od 32 to Z1 = 24. W tym wierszu G osiąga własną połowę (16), H ma własną czwartą (8), lecz suma nie jest dokładnie połową. Sam fakt przekroczenia połowy w pierwszym kroku nie określa stałego charakteru kolejnych ilorazów. Znamy już z C2 przykłady ich różnicy.

**C6.** Wzór: Z(n+1)/Z(n) = [rG × G(n) + rH × H(n)]/[G(n)+H(n)]. Dzieląc oba składniki licznika przez sumę, otrzymujemy rG × [G/Z] + rH × [H/Z]. Wagi sumują się do jedności, ale zależą od konkretnego wiersza. Po pierwszym kroku mamy wagi 2/3 i 1/3; następny iloraz to 1/2 × 2/3 + 1/4 × 1/3 = 5/12. Nieważona średnia 3/8 pasowała początkowo tylko dlatego, że oba początkowe stany były równe.

## D — Brak historii między znanymi końcami

**D1.** Stosunek końca do początku to 8/64 = 1/8. Jeżeli stałe dodatnie r obowiązuje przez trzy kroki, r do potęgi trzeciej wynosi 1/8, czyli r = 1/2. Odtworzone stany to 64,32,16,8. Ta rekonstrukcja jest konsekwencją dodatkowego założenia o stałości reguły, a nie bezpośrednim odczytem pól S1 i S2.

**D2.** Frakcje w kolejności 1/4, 1, 1/2 dają 64 → 16 → 16 → 8. Początek i koniec takie same, środek inny niż w D1. Zachowanie całego stanu w drugim kroku nie jest nowym dopływem; oznacza brak ubytku w tej fikcyjnej historii.

**D3.** Frakcje 1/2, 1/4, 1 dają 64 → 32 → 8 → 8. Iloczyn trzech frakcji wynosi nadal 1/8. Mnożenie pozwala zamienić kolejność czynników w obliczeniu końcowym, lecz nie upoważnia do twierdzenia, że pośrednie stany pozostają takie same. Porównaj S1 w D2 i D3: 16 wobec 32.

**D4.** Zdanie odnosi się jedynie do końcowego ilorazu równego (1/2) do potęgi trzeciej. D2 oraz D3 stanowią konstrukcyjne kontrprzykłady względem twierdzenia, że każdy krok musiał być osobnym przepołowieniem. Taki wniosek wynika tylko wtedy, gdy uprzednio ustalono stałą frakcję w każdym kroku. Nie wyprowadzamy tego założenia wyłącznie z końcowego stanu.

**D5.** D1 i D3 są zgodne z nowym odczytem S1 = 32; D2 nie, bo daje S1 = 16. Nadal istnieją co najmniej dwa możliwe S2: 16 w D1 lub 8 w D3. Dodatkowy ślad zmniejszył zbiór możliwych historii, lecz go nie sprowadził do jednej. Wniosek o nierozstrzygnięciu jest tutaj dokładnym wynikiem dwóch zgodnych kontrprzykładów.

**D6.** Obserwowane: S0 = 64, S3 = 8, po dodaniu odczytu S1 = 32. Warunkowo wyliczone: przy stałym r mamy r = 1/2 i S2 = 16. Nierozstrzygnięte przy braku stałej reguły: S2 i poszczególne frakcje pośrednie. Końcowy iloraz jest obliczalny niezależnie od tych brakujących wpisów; historia nie jest jednoznacznie odtworzona. W tym miejscu dobrze widać różnicę między matematycznym związkiem początku i końca a założeniem o stałym mechanizmie.

## Rubryka samosprawdzenia

| Kompetencja | Wyjaśniam samodzielnie | Potrzebuję przykładu | Wracam do teorii |
|---|---|---|---|
| Ubytek i iloraz | Obliczam oba w kolejnych krokach | Mylę wielkość z proporcją | Powtarzam A |
| Wielokrotna frakcja | Odnoszę do właściwej podstawy | Sumuję procenty z różnych podstaw | Powtarzam B |
| Złożona suma | Uzasadniam zmienne wagi | Przyjmuję stały iloraz sumy | Powtarzam C6 |
| Niepełna historia | Buduję różne zgodne warianty | Odtwarzam środek bez założeń | Powtarzam D |
| Granice modelu | Mówię o kartach i założeniach | Brak zastrzeżenia | Nie przenoszę liczb na realne zjawiska |

Po samosprawdzeniu wybierz własny kontrprzykład do zdania „każdy równy iloraz końcowy oznacza identyczną historię”. Nie oceniaj innych osób ani rzeczywistych sytuacji. [12 pytań z feedbackiem](1_10_praktyka_frakcja_i_zanik_samosprawdzenie.gift) stanowi odrębne ćwiczenie, nie egzamin.

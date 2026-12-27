# 🔑 7.4 — Klucz i rubryka: granica, styk i połączenie

Nie jest to klucz egzaminacyjny. Służy samodzielnemu porównaniu obliczeń na kartach płytek. Nie ocenia rzeczywistego stanu zdrowia lub kompetencji zawodowych. Odpowiedzi tekstowe, rachunkowe albo rysunkowe z czytelną numeracją są równoważne. Przy każdej wielkości rozróżniaj długość boku, liczbę płytek i pole w jednostkach kwadratowych. Nie wystarczy poprawny wynik bez ustalenia, jaką granicę policzono.

## A — dwa sposoby ułożenia

| Karta | n_A | e_A | P_A | n_B | e_B | P_B | S_AB | P_U |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A1 | 2 | 1 | 6 | 2 | 1 | 6 | 2 | 8 |
| A2 | 2 | 1 | 6 | 2 | 1 | 6 | 1 | 10 |

A1. W obu kartach region A zawiera dwie stykające się poziomo płytki, ich wspólny bok jest wewnętrzny i nie należy do obwodu A. Analogicznie region B. Stąd P_A=P_B=4·2−2·1=6 w obu. Obwód osobny pozostaje identyczny, mimo różnego ustawienia obu regionów względem siebie.

A2. W A1 wspólny styk obejmuje pary (1,1)–(2,1) oraz (1,2)–(2,2), czyli dwa odcinki między pierwszym i drugim wierszem. W A2 tylko para (1,2)–(1,3) tworzy styk A/B. Każda z wymienionych par opisuje jeden bok, który można zapisać od strony A albo B, ale nie są to dwa różne boki.

A3. A1: 6+6−2·2=8; kontrola kwadratem 2×2: 2(2+2)=8. A2: 6+6−2·1=10; kontrola prostokątem 1×4: 2(1+4)=10. To różne obwody połączenia, mimo identycznych osobnych obwodów i identycznej liczby płytek. Różnica wynika wyłącznie z odmiennej długości styku A/B.

A4. „A1: P_A+P_B=12, S=2, pełny P_U=8”. „A2: P_A+P_B=12, S=1, pełny P_U=10”. Z samej sumy 12 nie wynika ani S, ani P_U. Oba przykłady są z nią zgodne, a wyniki połączenia różnią się. W takiej sytuacji zachowujemy sumę osobnych obwodów jako znaną liczbę i nie dopisujemy brakującej geometrii.

## B — punkt, nie odcinek

| Karta | P_A | P_B | S_AB | P_U |
|---|---:|---:|---:|---:|
| B1 | 4 | 4 | 0 | 8 |
| B2 | 4 | 4 | 1 | 6 |

B1. W B1 kwadraty (1,1) i (2,2) dotykają się wyłącznie narożnikiem. Ich wspólny punkt ma długość zero. Zgodnie z definicją S liczona jest wyłącznie długość całych wspólnych boków, więc S=0. Obwód połączenia 4+4−0=8. W B2 płytki są sąsiadami bokiem: S=1 i P_U=4+4−2=6.

B2. Karta tekstowa powinna mówić: „A znajduje się w górnym lewym polu, B w dolnym prawym, granice spotykają się w jednym narożniku bez odcinka wspólnego”. Nie ma sprzeczności między informacją o kontakcie punktowym i brakiem dodatniej długości styku. Pojęcie „styk” w pytaniu liczbowym zostało zawężone do boków.

B3. Wspólny bok B2 leży między polami (1,1) i (1,2). W P_A figuruje jako prawy bok A, w P_B jako lewy bok B. P_U nie zawiera go ani razu, więc odejmujemy dwa. Nie jest to zniknięcie dwóch odrębnych fizycznych krawędzi, tylko korekta podwójnego zliczenia jednego odcinka w sumie osobnych obwodów.

B4. Przykład: plansza w jednym wierszu A . B. P_A=P_B=4, S=0, P_U=8. Te długości są identyczne jak w B1, ale tutaj nie ma wspólnego narożnika. Ułożenie jest inne mimo identycznych czterech wartości. Sam zestaw obwodów nie odtwarza pozycji płytek; zachowujemy diagram, aby opisać geometrię. Nie trzeba szukać większej planszy: pojedyncze puste pole wystarczy w zadanym modelu.

## C — otwór

| Karta | n_A | e_A | P_A | n_B | e_B | P_B | S | P_U | P_zewn |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 4 | 3 | 10 | 4 | 3 | 10 | 2 | 16 | 12 |
| C2 | 4 | 3 | 10 | 5 | 5 | 10 | 4 | 12 | 12 |

C1. W C1 A zawiera trzy płytki górnego wiersza i lewy kwadrat środkowego wiersza. B zawiera prawy kwadrat środkowego wiersza i trzy płytki dolnego. W każdej literze są trzy wewnętrzne wspólne boki. S obejmuje dokładnie pary (1,3)–(2,3) oraz (2,1)–(3,1). Środkowe puste pole (2,2) nie należy do żadnego koloru, więc cztery sąsiadujące z nim boki należą do granicy z tłem, nie do S_AB.

C2. W C1 pełny obwód obliczamy 10+10−2·2=16. Zewnętrzny prostokąt 3×3 ma kontur długości 12, a środkowy otwór ma cztery boki. Zewnętrzna granica nie zmienia się przy obserwacji samej obwiedni. Jeżeli raport podaje 12 bez podpisu, może opisywać P_zewn, nie pełne P_U=16.

C3. W C2 dodano B w (2,2). Liczba A i jego wewnętrzne boki pozostają takie same. B ma dodatkowe dwa wewnętrzne boki względem stanu C1: (2,2)–(2,3), (2,2)–(3,2). e_B=5, n_B=5, P_B=20−10=10, tak samo jak przed zmianą. Nowe styki A/B: (1,2)–(2,2) oraz (2,1)–(2,2). S rośnie z 2 do 4, P_U=10+10−8=12. Dodanie płytki w środku likwiduje cztery granice z otworem, dlatego obwód maleje. To kontrprzykład dla intuicji „więcej płytek to dłuższa granica”.

C4. „C1 ma ośmiopolowy obszar U, pełna granica 16 (zewnętrzna 12 i otwór 4); C2 ma dziewięć pól i pełną granicę 12, identyczną z zewnętrzną. Kontur zewnętrzny pozostaje taki sam”. Nie należy opisywać C2 jako „mniejszej figury” tylko dlatego, że zniknął fragment pełnej granicy. Pole rośnie z 8 do 9 jednostek kwadratowych, pełny obwód maleje z 16 do 12 jednostek liniowych.

## D — wartość nierozstrzygnięta

D1. Cztery boki środkowego pola (2,2) mają sąsiadów: nad (1,2)=A, lewo (2,1)=A, prawo (2,3)=B, dół (3,2)=B. Potwierdzony styk niezależny od środka: (1,2)–(1,3), jeden bok. Pozostałe dodatkowe styki zależą od przypisania środka. Nie ma styku w narożnikach. W szczególności nie zliczamy (2,1)–(3,2), bo to przekątna.

| Wariant | n_A | e_A | P_A | n_B | e_B | P_B | S | P_U |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| D_A | 4 | 4 | 8 | 4 | 3 | 10 | 3 | 12 |
| D_B | 3 | 2 | 8 | 5 | 5 | 10 | 3 | 12 |
| D_tło | 3 | 2 | 8 | 4 | 3 | 10 | 1 | 16 |

D2. Bez środka A ma trzy płytki w kształcie L, e_A=2. B ma cztery płytki, trzy wewnętrzne boki: (1,3)–(2,3), (2,3)–(3,3), (3,2)–(3,3). Jeśli środek A, do A dochodzi płytka i dwa e_A, zaś do styku dwa boki z B. Jeśli środek B, analogicznie dwa e_B i dwa styki z A. W wariancie tła środek nie należy do żadnego regionu. Kontrola: D_A oraz D_B 8+10−6=12; D_tło 8+10−2=16. W obu wypełnionych wariantach U ma osiem płytek, w niewypełnionym siedem.

D3. Przy innych układach identyczny P_U może towarzyszyć różnym S (zobacz E1 i E2). W konkretnym D_A i D_B otaczają środek dokładnie dwa A i dwa B, więc S jest równy 3 w obu. Również osobne obwody i P_U są identyczne, choć n_A i n_B różnią się. Zgodność wielu obwodów nadal nie rozstrzyga koloru środka. Gdyby pokazano tylko P_U=12, można wykluczyć D_tło, ale nie wskazać A zamiast B.

D4. Potwierdzenie P_U=12 przy dokładnym diagramie oraz stosowanej w zadaniu konwencji jest zgodne z D_A i D_B. D_tło daje 16, więc jest wykluczone warunkowo. Poprawny podpis: „środek należy do U, ale jego litera A/B nierozstrzygnięta; wniosek z granicy P_U, nie odczyt uszkodzonej etykiety”. Nie wolno przedstawiać A jako pewnego wyłącznie dlatego, że była pierwszym rozpatrywanym wariantem.

## E — różny podział tego samego U

| Karta | e_A | e_B | P_A | P_B | S_AB | P_U |
|---|---:|---:|---:|---:|---:|---:|
| E1 | 2 | 2 | 8 | 8 | 3 | 10 |
| E2 | 0 | 0 | 12 | 12 | 7 | 10 |

E1. Każdy obszar E1 tworzy poziomy pasek trzech płytek, dwa boki wewnętrzne własnego koloru, P=12−4=8. Granica pomiędzy rzędami ma trzy boki. W E2 szachownica nie ma boków A/A lub B/B, wszystkie sąsiedztwa bokowe w U łączą różne litery. Są cztery wspólne boki wewnątrz wierszy i trzy pomiędzy wierszami: łącznie S=7. P_A=P_B=12. Kontrola 8+8−6=10, 12+12−14=10.

E2. Oba U to prostokąt 3×2 o tym samym obwodzie 10. Zewnętrzna granica nie rozróżnia układu liter. Długość styku S rozróżnia te dwa konkretne warianty, ponieważ wynosi 3 i 7. Nie oznacza to, że pojedyncza wartość S zawsze odtwarza dokładny układ.

E3. Trzeci wariant: [A A B] w górnym rzędzie, [A B B] w dolnym. Każda litera ma trzy płytki w układzie L, e_A=e_B=2, P_A=P_B=8. S obejmuje poziomo (1,2)–(1,3) i (2,1)–(2,2), pionowo (1,2)–(2,2), razem 3. P_U=8+8−6=10. Trzeci układ ma S takie samo jak E1 mimo różnej geometrii. Ten przykład potwierdza, że pojedyncza długość styku nie zastępuje mapy. Alternatywny poprawny układ jest dopuszczalny z odpowiednią kontrolą.

E4. Przykład podpisać: „E3, fikcyjna mapa 3×2: pole U=6 jednostek kwadratowych, P_A=P_B=8 jednostek liniowych, S_AB=3 jednostki liniowe liczony raz, P_U=10 z kontroli 8+8−2·3; P_zewn=P_U, bez otworu”. Ani pole, ani pojedynczy obwód nie ustala pełnego układu liter. Różne cele wymagają różnych jawnych wielkości oraz określenia zakresu.

## 🟢 Rubryka samodzielnej pracy

| Cel | Samodzielnie | Po podpowiedzi | Jeszcze ćwiczę |
|---|---|---|---|
| Obwód osobny | odejmuję tylko wewnętrzne boki swojej litery | liczę z rysunkiem | mylę P i n |
| Styk | liczony raz, tylko pełne boki | poprawiam po sprawdzeniu indeksów | zliczam narożniki lub duplikaty |
| U | sprawdzam obie metody | potrzebuję wzoru | odejmuję S tylko raz |
| Otwór | podpisuję pełną i zewnętrzną granicę | odróżniam po przykładzie | utożsamiam oba obwody |
| Brak | pozostawiam wszystkie zgodne warianty | rozpoznaję po podpowiedzi | zamieniam ? w tło |

Wybierz stację odpowiadającą konkretnemu błędowi. Nie ma punktacji ani limitu czasu. Nie przenoś pojęć geometrii płytek do rzeczywistych badań lub oceny człowieka.

# 3.1 • Klucz, uzasadnienia i samoocena

Dotyczy [fikcyjnego ćwiczenia o stopniach przynależności i losowaniu](3_1_praktyka_stopien_przynaleznosci_i_losowanie.md). Wszystkie karty i wartości są abstrakcyjne. Własności funkcji nie opisują osób, prawdziwych stanów lub klinicznych kategorii i nie są oceniane.

## Stacja A — słownik
1. Tabela:

| Karta | x | μ_L | μ_C | μ_R | suma |
|---|---:|---:|---:|---:|---:|
| A | 0 | 1 | 0 | 0 | 1 |
| B | 1 | 3/4 | 1/2 | 1/4 | 3/2 |
| C | 2 | 1/2 | 1 | 1/2 | 2 |
| D | 3 | 1/4 | 1/2 | 3/4 | 3/2 |
| E | 4 | 0 | 0 | 1 | 1 |

A i E mają sumę 1; B, C i D większą. Słownik definiuje każdy zbiór rozmyty odrębną funkcją; nie jest to podział losowania na rozłączne możliwości. Inny słownik mógłby mieć sumę mniejszą niż 1.
2. Min L,R dla A–E: 0,1/4,1/2,1/4,0. Max: 1,3/4,1/2,3/4,1. Choć R jest dopełnieniem L w tej umowie, w środkowej karcie przecięcie nie ma wartości 0, a unia nie ma wartości 1. Dla krańcowych kart klasyczne relacje mają miejsce.
3. Dla A min L,C=0, max=1; dla B min=1/2, max=3/4; dla C min=1/2, max=1. Żadna z tych trzech kart nie ma równych min i max. Warunkiem równości jest równość obu stopni; gdy oba zbiory mają np. stopień 1/3 dla pewnego elementu, oba działania dają 1/3.
4. Po podzieleniu trójki B przez 3/2 otrzymujemy (1/2,1/3,1/6). Porządek L>C>R pozostał, ale wszystkie trzy liczby zmieniły się. Świadomie stworzono nową reprezentację; nie wolno jej przedstawiać jako pierwotnej funkcji ani uzależnionej od losowania.
5. Funkcja charakterystyczna S to 1,1,0,0,0; dopełnienie 0,0,1,1,1. Przecięcie min daje pięć zer, unia max pięć jedynek. Gdy funkcje przyjmują tylko 0 i 1, działania przyjęte w ćwiczeniu odtwarzają klasyczne przecięcie i unię. Zmiana konwencji działania byłaby innym zadaniem.
6. "Karta B ma w L stopień 3/4 według słownika. W C ma stopień 1/2. Nie zdefiniowano losowania." P(B) nie został określony. Nie wolno obliczać go jako μ_L(B), mimo że jest to liczba między 0 i 1.

## Stacja B — rozkład losowania
1. W B1 P(A)=P(B)=1/5, P(S)=2/5. μ_L(B)=3/4 i μ_C(B)=1/2 dotyczą znanej B, a prawdopodobieństwo B dotyczy wyboru jej nazwy z urny.
2. W B2 suma kopii wynosi 8. P(A)=3/8, P(B)=1/8, P(C)=1/8, P(D)=1/8, P(E)=2/8. Suma 1; P(S)=4/8=1/2. Liczba kopii zmienia prawdopodobieństwa nazw, nie indeks danej karty ani jej funkcje.
3. B1: E[μ_C]= (0+1/2+1+1/2+0)/5=2/5, E[μ_R]=(0+1/4+1/2+3/4+1)/5=1/2. B2: E[μ_L]=(3·1+1·3/4+1·1/2+1·1/4+2·0)/8=(9/2)/8=9/16.
4. W B2 P({A,B})=1/2, E[μ_L]=9/16. Pierwsze jest sumą wag dwóch zdarzeń punktowych. Drugie jest średnią ważoną pięciu stopni słownika, nie sumą wag podzbioru nazw.
5. W B1 S∩T={B}, S∪T={A,B,C}. P przecięcia=1/5, P unii=3/5. P(S)=P(T)=2/5, min i max tych dwóch prawdopodobieństw mają oba wartość 2/5. Wzory min/max służą wybranym działaniom na funkcjach przynależności, nie określają ogólnie P przecięcia ani P unii.
6. P(E) w B1 wynosi 1/5, w B2 2/8=1/4. Zero μ_C(E) opisuje definicję kategorii C, nie wybór E. Przy braku kopii E w urnie P(E)=0, nawet jeśli nadal rozpatrujemy E jako element zadanego katalogu. Zdarzenie i słownik są odrębnymi częściami modelu.

## Stacja C — wersja słownika
1. μ_C* dla A–E ma wartości 1,1,1,1,1. W C1 tylko karta C miała stopień 1, więc tylko jej stopień się nie zmienił. Zmiana definicji nie zmieniła znaków, indeksów i rozkładu.
2. C1 dla B: suma 3/2; min L,C=1/2 i max=3/4. C2: suma 2; min L,C*=3/4, max=1. Jedyna zmieniona funkcja to C; L i R pozostają jak wcześniej.
3. B1: E[μ_C]=2/5 w C1 i E[μ_C*]=1 w C2. P({B,C})=2/5 w obu, ponieważ reguła losowania oraz zbiór nazw pozostały stałe. Równość 2/5 w C1 nie jest dowodem tożsamości pojęć; w C2 wyraźnie się rozchodzą.
4. Q przy x=1: (3/4,1/2,1/4), przy x=3: (1/4,1/2,3/4). μ_C=1/2 w obu; μ_L może wynosić 3/4 lub 1/4. Nie znamy prawdopodobieństw tych wariantów. Dla μ_R sytuacja analogiczna do μ_L.
5. Przy dodatkowym założeniu obu szans równych 1/2, E[μ_L]=1/2 i E[μ_R]=1/2. μ_C także ma oczekiwanie 1/2. Trójka średnich (1/2,1/2,1/2) nie jest żadną z dwóch możliwych trójek. Średnia funkcji nie identyfikuje karty.
6. "C1, Q indeks 1 lub 3, możliwe trójki (3/4,1/2,1/4) i (1/4,1/2,3/4), rozkład nieznany. Stopień środkowy jest 1/2 we wszystkich zgodnych wariantach, stopnie skrajne pozostają niejednoznaczne." Nie obliczamy oczekiwania bez jawnych wag. Nieznana szansa nie znosi informacji o dopuszczalnych wartościach.

## Stacja D — utrata szczegółów
1. U={B,C,D}, V={C}. B i D leżą dokładnie na umownej granicy matematycznej 1/2: w U są uwzględnione, w V nie. Klasyczny zapis listy nie mówi, czy stopień wynosił 1/2, 3/4 czy 1 dla elementów w U.
2. B1 P(U)=3/5, P(V)=1/5. B2 P(U)=3/8, P(V)=1/8. E[μ_C] w B1 to 2/5, inne niż oba prawdopodobieństwa. W U i V korzystamy z konkretnych list; oczekiwanie wykorzystuje wszystkie przypisane stopnie i każdy przypisany rozkład.
3. C' ma U={B,C,D}, jak C1; V={B,C,D}, w odróżnieniu od V={C}. E[μ_C']=(0+3/4+1+3/4+0)/5=1/2, podczas gdy E[μ_C]=2/5.
4. C1 i C' dają tę samą U, lecz inne wartości dla kart B,D. Z zachowanej U nie da się ustalić jednego słownika. Nawet przy znajomości rozkładu P losowania nie otrzymujemy utraconych stopni. To nie problem wyboru losowego, lecz utrata części informacji o funkcji.
5. Jeśli μ_C∈[0,1], min(3/4,μ_C) może przyjmować wszystkie wartości od 0 do 3/4, max od 3/4 do 1. To przedziały dopuszczalności wartości, nie rozkłady prawdopodobieństwa i nie przedziały statystyczne. Brak wartości nie jest zerem.
6. Wzorcowy raport dla D4: "Lista U zawiera B,C,D według reguły μ_C≥1/2; wersja funkcji niewiadoma pomiędzy C1 i C'. Nie zadano rozkładu w tym raporcie. Nie można odzyskać dokładnych stopni B,D z samej listy." D5: "Wiadomo jedynie μ_L(B)=3/4, μ_C(B) nieznane, funkcje min i max z ustalonej konwencji; podajemy zakres możliwych wartości, nie prawdopodobieństwo." 

## Rubryka samouczenia
| Konkretna umiejętność | Samodzielnie | Wróć do |
|---|---|---|
| Przynależność a losowanie | Odróżniam μ i P w W, A i B | W, B |
| Umowna konwencja działań | Prawidłowo liczę min/max, nie przypisuję ich zdarzeniom losowym | A, B |
| Rozkład i zmiana funkcji | Odróżniam zmianę kopii i zmianę definicji | B, C |
| Brak informacji i klasyczna lista | Zachowuję zakres możliwości, nie rekonstruuję bez podstaw | C, D |

Wybierz jedno zadanie, w którym odpowiedź była niepełna. Spróbuj podać kontrprzykład dla błędnego twierdzenia, a dopiero później sprawdź klucz. Nie oceniamy ludzi, stanów, objawów ani kompetencji klinicznych. 

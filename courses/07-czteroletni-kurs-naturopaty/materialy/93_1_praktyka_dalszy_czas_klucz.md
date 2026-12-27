# 93.1 – Klucz do czasu trwania i pozostałego czasu

Wszystkie liczby odnoszą się do fikcyjnych papierowych kart. Nie są danymi demograficznymi ani klinicznymi. Nie analizujemy ludzi, rokowania, stanu zdrowia lub rzeczywistych wydarzeń. W ćwiczeniu obowiązuje dokładnie konwencja T≥k: karta jest aktywna również na końcu ostatniego zapisanego kroku T. Dalszy czas po k wynosi T−k, jeśli T≥k. Należy trzymać się tej definicji, niezależnie od innych stosowanych w rzeczywistych badaniach.

## A. Średnia i liczba aktywnych

Czasy 1,3,3,4,6 mają sumę 17, średnią 17/5=3,4 K i medianę 3 K. Dla poszczególnych kroków:

| Krok | L_k | Udział L_k/5 |
|---|---:|---:|
| 1 | 5 | 1 |
| 3 | 4 | 4/5 |
| 4 | 2 | 2/5 |
| 6 | 1 | 1/5 |

E_3 dotyczy czterech kart z T=3,3,4,6; pozostałe czasy wynoszą 0,0,1,3; średnia 4/4=1 K. E_6 dotyczy jednej karty z T=6; dalszy czas to 6−6=0. To ustalona wartość dla niepustej grupy, a nie brak danych. W kroku 7 nie ma żadnej karty z T≥7: L_7=0. Średniej E_7 nie obliczamy, mianownik byłby zerowy. Różnica między liczbą 0 a średnią niezdefiniowaną jest znacząca dla interpretacji tabeli.

Jeśli uczestnik obliczył E_3 tylko dla T>3, otrzymałby (1+3)/2=2, lecz zastosował inną konwencję. W tym zadaniu definicja obejmuje również dwa przypadki T=3. Nie jest to kwestia „lepszego” lub „gorszego” zrozumienia życia, lecz poprawnego stosowania określonej reguły matematycznej. W odrębnym modelu można przyjąć inną konwencję, ale trzeba ją podać przed obliczeniem i zachować konsekwencję.

## B. Rozkład przy tej samej średniej

| Zbiór | średnia | mediana | L_3 | L_4 | L_5 |
|---|---:|---:|---:|---:|---:|
| B1 | 4 | 4 | 2 | 2 | 2 |
| B2 | 4 | 4 | 4 | 4 | 0 |

B1: po kroku 4 aktywne są dwie karty z T6, ich dalszy czas to 2 i 2, E_4=2. B2: wszystkie cztery mają T4 i dalszy czas 0, E_4=0. Szereg L_1…L_6 dla B1: 4,4,2,2,2,2; dla B2: 4,4,4,4,0,0. Wartości średnie i mediany są identyczne, lecz liczba kart aktywnych w poszczególnych krokach jest inna. Obie statystyki nie wyznaczają całej historii. 

Nie nazywamy B1 zbiorami „lepszymi” ani B2 „gorszymi”, ponieważ nie określono celu ani wartości, do której należałoby dążyć. To ważne szczególnie podczas uczenia się o długowieczności: sama liczba nie jest miarą jakości życia lub indywidualnej sytuacji. W zadaniu nie analizujemy ludzi; mechanizm matematyczny pomaga jedynie zrozumieć, dlaczego potrzebne bywa podawanie rozkładu zamiast pojedynczej średniej.

## C. Zbiór początkowy i warunkowy

N=6. W kroku 2 aktywne T2,3,5,7,8 – L_2=5, udział 5/6. W kroku 5 aktywne T5,7,8 – L_5=3, udział 3/6=1/2. Udział tych samych trzech kart wśród pięciu aktywnych w kroku 2 wynosi L_5/L_2=3/5. Odpowiada na inne pytanie niż 3/6. 

Iloczyn 5/6×3/5=3/6. W modelu skraca się L_2, ponieważ są to karty z jednej określonej początkowej listy. Nie wolno skracać liczb tylko dlatego, że wartości liczbowe przypadkowo są takie same. Jeżeli w innym dokumencie pierwsza liczba 5 odnosiłaby się do jednej listy kart, a druga identyczna liczba 5 do innej, bez przyporządkowania nie wiadomo, czy mowa o tych samych elementach. 

Udział warunkowy może być większy od bezwarunkowego, ponieważ rozpatrujemy mniejszy zbiór, a wspólna trójka pozostaje taka sama. Nie jest to wzrost liczby kart. W rzeczywistej analizie zdrowotnej trzeba rozróżnić wiele różnych definicji populacji i zdarzeń; tutaj jedynie uczymy się rachunku na kartach, bez wniosków o ryzyku, rokowaniu lub decyzjach medycznych.

## D. Częściowa informacja o historii

Trzecia karta została potwierdzona jako aktywna do końca kroku 3. Zatem T≥3, ale dokładna wartość nie jest znana. Minimalna suma przy T3 to 2+4+3+6=15, minimalna średnia 15/4=3,75. W zadaniu nie podano maksymalnego T, zatem na podstawie tych danych nie ma skończonej górnej granicy średniej. Nie oznacza to, że realny czas aktywności jest nieskończony: po prostu zadanie nie ogranicza nieznanej zmiennej od góry. 

| Uzupełnienie | Średnia początkowa | L_5 | E_5 |
|---|---:|---:|---:|
| T3 | 15/4 | 1 | 1 |
| T7 | 19/4 | 2 | 3/2 |

W pierwszej wersji w kroku 5 aktywna jest karta z T6 i dalszym czasem 1. W drugiej dołącza karta T7, dalszy czas 2; średnia 3/2. Żadna wersja nie jest pełnym odczytem trzeciej karty. Ustalenie jej ostatniego potwierdzonego kroku nie jest równoznaczne z ustaleniem ostatniego kroku aktywności. Nie przypisujemy brakującej wartości automatycznie jako 3, nie obliczamy rzeczywistego czasu życia ani nie proponujemy metody statystycznej imputacji.

## E. Wagi początkowe i warunkowe

E1: (2+4+6)/3=4. E2: jedyna karta T10, średnia 10. Połączony zbiór: (2+4+6+10)/4=22/4=5,5. Prosta średnia wartości dwóch grup wynosi (4+10)/2=7 i odpowiadałaby równemu ważeniu dwóch grup, nie równemu ważeniu czterech kart. To różne pytania. W prawidłowej średniej zbioru każda z czterech kart występuje raz. Średnie grupowe możemy skrócić jako 3/4×4+1/4×10 = 3+2,5=5,5.

W kroku 4 aktywne w E1 są T4 i T6, ich dalsze czasy 0 i 2, E_4=1. W E2 aktywna T10 i dalszy czas 6, E_4=6. Połączenie: dalsze czasy 0,2,6 dają 8/3 K. W tym momencie prawidłowe wagi grup wynoszą 2/3 oraz 1/3, a nie 3/4 oraz 1/4. Rachunek (2/3×1)+(1/3×6)=8/3. Jeżeli ktoś zastosował wagi początkowe, otrzymałby 0,75+1,5=2,25, odpowiadając na odmienne pytanie. Nie używamy wag w celu ustalenia wartości życia jednostki ani prognozy. One jedynie zapewniają poprawne odwzorowanie liczby papierowych kart w obliczeniu.

## F. Przeniesienie wiedzy

F1: od początkowej średniej nie odejmujemy k automatycznie, bo część kart może nie należeć do warunkowego zbioru, przykład początkowy. F2: B1 i B2 mają tę samą średnią i medianę, lecz odmienne szeregi L. F3: potwierdzenie obecności do kroku 3 nie określa dokładnego T, przykład D. F4: L=0 daje pustą grupę i średnią niezdefiniowaną, a nie liczbę 0; odmienny przykład E_6 w stacji A. 

Przykładowy wniosek: „W modelu średnia pozostałego czasu wymaga określenia grupy aktywnych i momentu, od którego liczymy dalszy czas. Miary grupowe nie określają historii poszczególnych elementów; w odniesieniu do ludzi nie stanowią indywidualnej obietnicy trwania życia”. To wystarcza do celu ćwiczenia. Nie wykonujemy żadnych obliczeń na rzeczywistych danych o osobach.

Dodatkowa kontrola H: suma T to 1+3+5+7=16. Suma L1–L7 to 4+3+3+2+2+1+1=16. Każda karta pojawia się w L dokładnie przez T kroków, więc sumowanie po wierszach lub kartach daje w pełnym modelu ten sam wynik. Po skreśleniu L4, przy znajomości wyłącznie pozostałych L i nierosnącej kolejności, L4 może być 2 lub 3. Suma wyniosłaby odpowiednio 16 lub 17. Jeśli zachowaliśmy pełną listę T, możemy odtworzyć L4=2; jeśli jej nie mamy, nie ma podstaw do jednego wyniku. Nie stosujemy tego do rzeczywistych danych o przeżyciu.

## Rubryka samodoskonalenia

| Kryterium | 0 pkt | 1 pkt | 2 pkt |
|---|---|---|---|
| A | pomieszane konwencje | część obliczeń | komplet i pusty zbiór |
| B | utożsamienie | część danych | pełny rozkład i ograniczenie |
| C | zły mianownik | jeden udział | oba udziały i warunek |
| D | brak jako koniec | jedna możliwość | dwie możliwości i granice |
| E | błędne wagi | jedna średnia | oba stany i wagi |
| F | prognoza osobista | częściowe | cztery korekty i ostrożność |

Maksimum 12 punktów samooceny, bez formalnego progu. Wybierz najsłabiej rozwiązaną stację i popraw jej uzasadnienie. Nie oceniaj zdrowia, wartości osoby lub możliwości zawodowych. Wszystkie materiały są wyłącznie repozytoryjnym projektem edukacyjnym, wymagają recenzji dydaktycznej i nie były importowane do Moodle.

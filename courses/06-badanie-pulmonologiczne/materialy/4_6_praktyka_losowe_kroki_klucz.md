# 🗝️ Klucz samooceny 4.6 — losowe kroki

Wyniki odnoszą się wyłącznie do [pracowni papierowej](4_6_praktyka_losowe_kroki.md). Nie stosujemy ich do rzeczywistych badań. Poniżej możesz sprawdzić nie tylko obliczenie, lecz także sens jednostki i założeń.

## Pracownia 1

| Historia | Po 1 | Po 2 | Po 3 | Droga | Odległość | x² |
|---|---:|---:|---:|---:|---:|---:|
| LLL | −1 | −2 | −3 | 3 | 3 | 9 |
| LLR | −1 | −2 | −1 | 3 | 1 | 1 |
| LRL | −1 | 0 | −1 | 3 | 1 | 1 |
| LRR | −1 | 0 | 1 | 3 | 1 | 1 |
| RLL | 1 | 0 | −1 | 3 | 1 | 1 |
| RLR | 1 | 0 | 1 | 3 | 1 | 1 |
| RRL | 1 | 2 | 1 | 3 | 1 | 1 |
| RRR | 1 | 2 | 3 | 3 | 3 | 9 |

Histogram ma pola −3,−1,+1,+3 z liczebnościami 1,3,3,1. Suma 8 oznacza liczbę historii, a liczba możliwych pozycji to 4. Uczestnik powinien potrafić przypisać konkretne historie do słupków, w szczególności trzy różne zakończone w −1: LLR,LRL,RLL. Średnia pozycja =0, ponieważ przeciwne położenia występują równie często. Średnia odległość =(3+3+6×1)/8=1,5 jednostki; średni kwadrat =(9+9+6×1)/8=3 jednostki kwadratowe. Każda droga wynosi 3 jednostki. Po trzech krokach wszystkie końcowe pola są nieparzyste, więc zero nie jest możliwym zakończeniem. Poprawione zdanie: „Istnieje osiem równoprawdopodobnych historii, cztery możliwe końce o różnej częstości; każdy skrajny koniec ma jedną historię, a centralne mają po trzy”. Jeżeli słupek powstał z trzech historii, nie wolno zmieniać liczebności tylko dlatego, że zapis miał wymieniać pozycje bez powtórzeń.

## Pracownia 2

**Metoda ważenia:** z −3 o liczebności 1 trafiamy do −4 (1) i −2 (1), z −1 o liczebności 3 do −2 (3) i 0 (3); z +1 o liczebności 3 do 0 (3) i +2 (3); z +3 o liczebności 1 do +2 (1) i +4 (1). Każda istniejąca historia zostaje wydłużona w dwa różne sposoby. Dopiero po wykonaniu wszystkich przedłużeń sumujemy ich liczebności, nie strzałki. 

| x | −4 | −2 | 0 | +2 | +4 |
|---|---:|---:|---:|---:|---:|
| liczba historii | 1 | 4 | 6 | 4 | 1 |
| wkład do sumy x² | 16 | 16 | 0 | 16 | 16 |

Suma =16 historii, położenie średnie =0, średnia odległość =(4+8+0+8+4)/16=1,5, średni kwadrat =64/16=4. Średni kwadrat dla modelu dwu-, trzy- i czterokrokowego wynosi odpowiednio 2,3,4; średnia pozycja pozostaje zerem. Średnia bezwzględna po trzech i czterech krokach jest taka sama (1,5), więc nie każdy wskaźnik rośnie ściśle w każdej kolejnej fazie. Wykresy średniego kwadratu i średniej odległości opisują inne wielkości. Wykres słupków liczebności nie jest automatycznie wykresem prawdopodobieństw; po podzieleniu słupków przez 16 otrzymamy wprawdzie te same proporcje, ale inne wartości i podpis osi.

LLRR daje 0, RLRR daje +2, RRRR daje +4. Każda historia przebyła cztery kroki o długości jednej jednostki; to nie znaczy to samo co odległość końcowa. Jeżeli ktoś widzi tylko położenie zero, nie wie, czy znaczniki poruszały się kolejno w przód i w tył, czy najpierw osiągnęły pozycję −2 lub +2. To rozróżnienie stanowi podstawę rzetelnej prezentacji modelu.

## Pracownia 3

W B dozwolone są LLLL i RRRR, każde z prawdopodobieństwem 1/2. Pozycje końcowe −4 i +4 znoszą się w średniej, ale |x|=4 w obu historiach, a x²=16. W C dostępne są LRLR oraz RLRL, każda z prawdopodobieństwem 1/2. Obydwie kończą się w 0; |x|=0, x²=0. Droga nadal cztery, bo zatrzymanie nie stanowi części reguł gry.

| Gra | Dostępne historie | Średnia x | Średnia odległość | Średni x² | Średnia droga |
|---|---:|---:|---:|---:|---:|
| A (niezależna) | 16 | 0 | 1,5 | 4 | 4 |
| B (powtarzanie) | 2 | 0 | 4 | 16 | 4 |
| C (naprzemienna) | 2 | 0 | 0 | 0 | 4 |

Równe średnie nie oznaczają równego rozrzutu; wszystkie trzy mają pozycję średnią 0, lecz średni kwadrat wynosi 4,16,0. W B znak kroku zależy od pierwszego znaku, w C także jest z góry wyznaczany przez poprzedni; A ma niezależne kierunki. Uczestnicy mogą zadać pytanie, czy można zmieszać wyniki. Można zdefiniować zupełnie nową grę, np. losowanie rodzaju gry, ale jej średnie byłyby ważone prawdopodobieństwem wyboru gry. Z samej tabeli nie wynika sposób doboru. Nie wolno automatycznie dzielić sumy składowych przez 3, jeśli nie wiadomo, czy trzy gry mają jednakowe szanse wyboru. To ważne rozróżnienie modelowych założeń, nie zalecenie pomiarowe.

Wspólne cechy: start 0, długość pojedynczego kroku 1, liczba kroków 4, pierwszy kierunek równoprawdopodobny. Różni je reguła zależności dalszych liter. Nie należy nadać im jednej etykiety „ruch losowy o jednakowym rozrzucie”. Bardziej precyzyjnie: trzy gry mają symetryczny pierwszy kierunek, lecz w dwóch dalsze kroki są determinowane przez historię.

## Pracownia 4

W A tylko RRL i RRR odwiedzają +2 w drugim kroku. Po trzech krokach kończą odpowiednio na +1 oraz +3. Pierwsze osiągnięcie +2 ma liczebność 2 z 8 historii, czyli 1/4. Nie istnieje historia zakończona na +2 po trzech krokach (końcowa pozycja musi być nieparzysta). To modelowo dowodzi, że pytanie „czy po drodze” nie jest równoważne pytaniu „gdzie na końcu”. 

W B* zatrzymujemy obie historie RRL i RRR na +2 po drugim kroku. W pełnym drzewie są to nadal dwie oddzielne zaplanowane sekwencje liter, lecz ostatnia litera nie zmienia położenia. Pozostałe historie kończą się jak w A. Rozkład B*: −3:1, −1:3, +1:2, +2:2, +3:0. Łącznie 8. Jeśli wyliczamy drogę w B*, zatrzymana gałąź przebyła tylko dwa rzeczywiste kroki mimo trzech zaplanowanych faz. W przeciwieństwie do A nie powinniśmy używać bez zmiany definicji zasady „droga=n” dla każdej historii. Przykład pokazuje, jak reguła graniczna wpływa na obie wielkości, bez podstaw do wnioskowania o realnym zjawisku fizjologicznym.

Podpis pierwszy: „W grze A dwie z ośmiu historii osiągnęły +2 do końca fazy trzeciej; żadna nie zakończyła w +2”. Podpis drugi: „W B* dwie z ośmiu pełnych planów kończą na brzegu +2, ponieważ reguła zatrzymuje znacznik po pierwszym osiągnięciu”. Gdy podpis nie nazywa modelu, dane od razu stają się dwuznaczne. Jeśli przytoczono wyłącznie liczbę 2, można pomylić zdarzenie przejściowe z wynikiem końcowym.

## Pracownia 5

W wariancie pierwszym cztery znaczniki zaczęły w 0 i śledzimy LL,LR,RL,RR. Ich końcowe pola to −2,0,0,+2. W wariancie drugim pozycje startowe były już −2,0,0,+2, a żaden znacznik nie ruszył. Oba warianty dają identyczne podsumowanie ostatnich pól. Średni kwadrat pola względem wspólnego zera wynosi w obu (4+0+0+4)/4=2. Średni kwadrat przesunięcia liczony względem własnego startu wynosi 2 w pierwszym i 0 w drugim. Nie powtarzamy więc mechanicznie nazwy wskaźnika bez podania odniesienia: położenie i przesunięcie to nie ta sama zmienna, nawet gdy w części danych ich wartości są identyczne.

| ID wariantu | Start | Reguła | Liczba kroków | Pozycja końcowa | Historia |
|---|---:|---|---:|---:|---|
| A1 | 0 | dwa niezależne kroki | 2 | −2 | LL |
| B1 | −2 | brak ruchu | 0 | −2 | nie ma kroków |

Dane startowe i historia pozwalają rozróżnić rekordy, choć pozycja końcowa jest taka sama. Przykładowa notatka: „Wykres końcowych pól jest zgodny zarówno z dwukrokową grą o wspólnym starcie, jak i z początkowo rozłożonymi nieruchomymi znacznikami. Aby wskazać jedno wyjaśnienie, potrzebujemy zapisów punktów startowych i reguły gry”. Bez tego nie przypisujemy wynikom przyczyny. Jest to ostrożna informacja o zakresie danych, nie diagnoza.

## Rubryka samooceny

Zapisz przy każdej umiejętności „samodzielnie”, „z kluczem” lub „do powtórzenia”: kompletna enumeracja historii; prawidłowe ważenie pozycji; rozróżnienie x, |x|, x² i drogi; zależne i niezależne kierunki; interpretacja pierwszego osiągnięcia versus końca; jawny punkt odniesienia i ograniczenie wniosku. Gdy mylisz liczbę historii z liczbą pól, wróć do drzewa dwóch kroków. Jeżeli uważasz średnią zero za brak ruchu, porównaj LR i RL. Jeśli nie zgadza się rozkład B*, nanieś na drzewo pierwsze +2, a nie tylko końce. Po porównaniu otwórz [samotest](4_6_praktyka_losowe_kroki_samosprawdzenie.md). Źródła: [MIT OCW 18.366](https://ocw.mit.edu/courses/18-366-random-walks-and-diffusion-fall-2006/521d5db639ed6c8761c96fa6d1627fca_lec01.pdf#page=4); [ZPE animacja PL](https://zpe.gov.pl/a/animacja/Dz07FYdkW) — odsyłacz do metadanych.

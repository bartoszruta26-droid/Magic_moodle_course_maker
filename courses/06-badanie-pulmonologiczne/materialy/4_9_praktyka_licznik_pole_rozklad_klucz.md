# 4.9. Klucz: licznik, pole, iloraz i rozkład żetonów

**Nieoceniana samokontrola, bez przesyłania wyników.** Powróć do [arkusza praktyki](4_9_praktyka_licznik_pole_rozklad.md), jeżeli potrzebujesz danych. Cały model jest fikcyjny, papierowy, bez rzeczywistych sił, ciśnienia, sprzętu, ciała, pomiarów i wniosków medycznych. Poprawność rozwiązania nie potwierdza wiedzy o jakiejkolwiek konkretnej osobie.

## A. Wagi różnej wielkości regionów

| Region | L | P | I |
|---|---:|---:|---:|
| A1 | 6 | 2 | 3 |
| A2 | 6 | 6 | 1 |
| A3 | 8 | 4 | 2 |
| Suma | 20 | 12 | 20/12 |

Największy iloraz to 3, najmniejszy 1, różnica 2. Gdy wszystkim regionom przypisujemy równą wagę, średnia trzech ilorazów wynosi (3+1+2)/3=2. Wspólny iloraz dla całego pola wynosi 20/12=5/3. Odtwarzając go z ilorazów regionów, używamy wag w postaci faktycznych pól: (2×3+6×1+4×2)/(2+6+4) = (6+6+8)/12 = 20/12. Wynik zwykłego sumowania 3+1+2=6 nie jest liczbą żetonów. Wymagałby przemnożenia każdego ilorazu przez jego właściwy mianownik. Ponadto 6 byłoby sumą trzech wartości typu symbol/kratka, a nie sumą samych symboli.

Przykład wariantu A′: przypisz A1 trzy żetony, A2 dziesięć, A3 siedem. Suma 3+10+7=20, pola bez zmian. Ilorazy to 3/2, 10/6 i 7/4. Różnica maksimum i minimum wynosi 7/4−3/2 = 1/4, mniejsza niż 2 w oryginale. Istnieją inne poprawne rozwiązania. Jeżeli proponujesz własne, sprawdź liczbę całkowitą, pola i faktyczne rozstępy. Nie wolno zmieniać pola tylko po to, aby łatwiej obliczyć iloraz. Warunki zadania przewidują te same regiony.

Raport: „W obu układach jest 20 żetonów i 12 kratek, więc wspólny iloraz to 5/3. Lokalne ilorazy w A mają wartości 3,1,2, a w A′ 3/2,5/3,7/4”. To zachowuje poprawny zakres porównania. Różnica lokalna dotyczy rozłożenia umownych żetonów, nie jakichkolwiek realnych właściwości.

## B. Granularność regionu

W Y1 każdy region ma osiem żetonów i cztery kratki, I=8/4=2. Razem 16/8=2. W Y2 te same wyniki są dostępne, ale tylko w postaci etykiety regionalnej. Dlatego nie możemy odtworzyć pełnego rozkładu kratek. Przykładowe rozkłady dla B2 to (4,4,0,0) i (3,3,1,1), oba z sumą 8. Wymienione układy są możliwe, nie wynikają jednoznacznie z etykiety.

W Y1 najwyższa liczba B1 wynosi 2, najmniejsza 2; w B2 najwyższa wynosi 8, najmniejsza 0. Z samej etykiety Y2 nie da się ustalić faktycznych maksimów i minimów. Możemy przy założeniu nieujemnych całkowitych liczb podać pewne granice możliwości, lecz nie prawdziwy układ danego regionu. Nawet przy znajomości sumy, maksimum i minimum pozostaje wiele możliwych rozkładów, np. (5,3,0,0) i (0,5,0,3) mają sumę 8, maksimum 5, minimum 0, ale wartości na kolejnych pozycjach są inne. Można również uzyskać odmienny zestaw wartości przy tej samej sumie i ekstremach: (4,4,0,0) oraz (4,2,2,0) mają sumę 8, maksimum 4, minimum 0. 

Prawidłowy opis Y2: „Agregat zachował liczby żetonów, pola i regionalne ilorazy, ale nie rozłożenie na cztery kratki. Brak danych o kratkach nie jest dowodem zmiany rozłożenia”. Gdy porównujesz wersje, trzeba nazwać, czy mowa o pełnym opisie, czy o reprezentacji zagregowanej. Nie należy używać określenia „jednorodny” wyłącznie dlatego, że wszystkie średnie regionalne są równe.

## C. Granica całego obszaru

C1+C2: licznik 16, pole 8, więc I=2. C3 w W0 ma pole 4, licznik 0, a łączny zakres C1+C2+C3 ma pole 12 oraz 16 żetonów, I=16/12=4/3. W W1 dodano zakres zawierający cztery żetony, łączna liczba wynosi 20, pole 12 i I=20/12=5/3. W W? znamy pole całego zakresu (12) i licznik dla pierwotnego zakresu (16), ale brakuje licznika C3. Nie ma podstawy do podania dokładnej wartości dla całej planszy, choć nadal znamy iloraz C1+C2=2.

Zmiana zakresu na W0 obniżyła wspólny iloraz; w C1 i C2 liczby i pola się nie zmieniły. Nie jest to dowód usunięcia żetonów z obszaru pierwotnego. Z kolei W1 daje większy całkowity licznik, ale dlatego, że dodano nowy fragment. Nie należy traktować tego porównania jako zmiany liczby w czasie przy tej samej granicy. Jeśli chcesz porównywać pierwotną część między wersjami, zachowaj C1+C2 jako wspólną podstawę. 

Raport W0: „Pierwotny zakres 16/8; rozszerzony o znany pusty C3 – 16/12”. W1: „Pierwotny zakres 16/8; rozszerzony o znane cztery żetony w czterech kratkach – 20/12”. W?: „W pierwotnym zakresie 16/8; dla rozszerzonego znamy 12 kratek i niepełny licznik, więc nie podajemy wspólnego ilorazu”. Podkreśl, że etykieta „puste” nie jest równoważna etykiecie „nieopisane”.

## D. Odtwarzanie całkowitej liczby z dokładnego ilorazu

| Region | P | I | L=P×I |
|---|---:|---:|---:|
| D1 | 2 | 3 | 6 |
| D2 | 5 | 2 | 10 |
| D3 | 3 | 4 | 12 |
| Razem | 10 | — | 28 |

Wspólny iloraz: 28/10=2,8. Zwykła średnia trzech I: (3+2+4)/3=3. W drugim rachunku każdy region ma taką samą wagę, niezależnie od pola. W pierwszym równorzędna jest każda kratka w łącznym obszarze. W obu przypadkach rachunek jest poprawny, jeśli podpis odpowiada rzeczywistemu pytaniu.

D′: D1 ma L=3×3=9, D2 nadal L=5×2=10, D3 L=2×4=8. Razem licznik 27, pole 10 i wspólny iloraz 2,7. Wszystkie lokalne I są identyczne z pierwotną tabelą, ale pola D1 i D3 zmieniły się, zatem liczby i wspólny iloraz nie są identyczne. Nie można z równości samych ilorazów odczytać całkowitej liczby, jeśli nie znamy także pól.

Gdyby I D2 podano jako przybliżenie, a nie wartość dokładną, mnożenie jej przez 5 prowadzi jedynie do przybliżenia licznika, nie gwarantuje prawdziwości dokładnej wartości 10. Aby odtworzyć zakres możliwego licznika, potrzebna byłaby znana reguła przybliżenia lub pierwotna liczba. Model nie podaje tych danych, dlatego nie dorabiamy reguły. Zdanie porównawcze: „D i D′ mają wspólne trzy lokalne ilorazy I, różne pola dwóch regionów i różne liczniki. Warianty sum wynoszą 28/10 i 27/10 przy założeniu dokładnych wartości wejściowych”.

## E. Połączenie regionów

Pierwotne lokalne I: E1=4, E2=0, E3=2, E4=2, E5=2. P razem=12, L razem=24, wspólny iloraz 2. Po połączeniu F=E1+E2 ma cztery kratki i osiem żetonów (I=2), G=E3+E4 ma sześć kratek i dwanaście żetonów (I=2), H ma dwie kratki i cztery żetony (I=2). Suma licznika i pola pozostaje 24/12. 

Maksimum 4 i minimum 0 występowały w pierwotnych pięciu regionach. W nowym trójka ilorazów wynosi 2,2,2. Nie jest to dowód wyrównania każdego położenia. Pozostałe wartości lokalne stały się niewidoczne po połączeniu. Rozkład w E1 i E2 może być (8,0), (6,2), (4,4), (0,8) i wiele innych par o sumie 8. Każda para może mieć dodatkowo własny rozkład wewnątrz regionu. Jeżeli nie znamy tych szczegółów, F=2 nie określa maksymalnej liczby w pojedynczej kratce. Podsumowanie: „Na poziomie całego obszaru zachowano wspólny iloraz 2. Po zmianie granic wszystkie agregaty F,G,H również mają iloraz 2, ale pierwotny rozkład ilorazów w E1–E5 był różny”. 

## Samoocena bez punktów

| Umiejętność | Jeszcze ćwiczę | Samodzielnie |
|---|---|---|
| Licznik i mianownik | Zapisuję jedną liczbę | Wskazuję żetony, kratki i iloraz |
| Średnia ważona | Pomijam wagi pól | Liczę sumy i porównuję z prostą średnią |
| Rozłożenie | Agregat = każda kratka | Rozróżniam region i kratki |
| Brak danych | Wpisuję zero | Odróżniam pustkę od nieznanej wartości |
| Zmiana granicy | Wnioskuję o zmianie znaków | Porównuję identyczny zakres |

Ponów jeden krok, przy którym potrzebowałeś klucza. Nie ustalamy oceny ani progu zaliczenia, a wynik nie ma znaczenia klinicznego.

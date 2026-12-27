# 5.10. Klucz: dwa katalogi i niewidoczna część

## Stacja A

1. A: K1,K2,K3,K4,K5,K6,K7, czyli siedem kart i osiem wpisów. B: dziewięć wpisów, dziewięć kart. K2 powtarza się w A, a zatem jeden z wpisów powiela ten sam obiekt.
2. Tylko A: K1,K2,K4,K6 (cztery), wspólne K3,K5,K7 (trzy), tylko B K8–K13 (sześć). U=7+9−3=13=4+3+6. Tożsamość działa dzięki rozłączności wymienionych klas, bez modelu losowania.
3. N̂=7·9/3=21, więc modelowe x=8. O: U=13, m=3; M: N̂=21,x̂=8. Z: jeden zamknięty zbiór, niezależne jednorodne wybory ustalonych rozmiarów i trwałe identyfikatory. Liczba 8 nie jest osobnym odczytem.
4. Błędne oszacowanie to 8·9/3=24, o trzy więcej, mimo że U nadal jest 13. Gdyby również obliczyć unię z wpisów A zamiast kart, wyszłoby 14; to błąd jednostki zliczania.
5. Dla identycznego K7 m=3,U=13,N̂=21. Dla homonimicznego K7 m=2,U=14,N̂=31,5. Ułamkowe oszacowanie nie jest liczbą kart z pełnego spisu: należy jawnie opisać konwencję ewentualnego zaokrąglenia. Bez potwierdzenia tożsamości K7 oraz założeń modelu nie wybieramy jednego wyniku.
6. Przykład: „W V wymieniono 13 różnych kart, trzy są wspólne. W V' bez ustalenia znaczenia K7 nie można wybrać jednej unii ani odpowiedniego oszacowania.” Zwróć uwagę, że nie prosimy o wymyślenie brakującego numeru.

## Stacja B

| Plansza | m | U | N̂ | x rzeczywiste w grze | x̂ |
|---|---:|---:|---:|---:|---:|
| B1 | 4 | 16 | 24 | 8 | 8 |
| B2 | 8 | 12 | 12 | 12 | 0 |
| B3 | 2 | 18 | 48 | 6 | 30 |

1. Trzy klasy to odpowiednio (4,4,8), (0,8,4), (6,2,10) w kolejności tylko A, wspólne, tylko B.
2. B1 zgadza się z N, B2 jest mniejsza, B3 większa. Wszystkie listy skonstruowano deterministycznie; zgodność wyniku nie dowodzi losowania.
3. Oczekiwane m=96/24=4. W modelu możliwe są odmienne realizacje, np. 2 lub 8, z różnymi prawdopodobieństwami. Średnia wartość z wielu hipotetycznych powtórzeń nie jest gwarancją konkretnego rezultatu.
4. Tabela pokazuje dokładne porównanie. B2 wylicza zero poza unią, a wiemy, że znajduje się tam 12 kart. B3 przewiduje 30, choć faktycznie jest 6. Algebra jest poprawna, ale nie potwierdza pełnego spisu. Nawet gdyby plansze były losowe, rozbieżność nie byłaby wykluczona.
5. B4: m=0,U=20,N=24,x=4. Iloraz 96/0 jest niezdefiniowany, nie mówi o rozmiarze pełnej kolekcji. Obie listy wnoszą informację do unii.
6. Przykład: „Przy N=24 i rozmiarach 8,12 większe nakładanie B2 zmniejszyło oszacowanie wobec B3. Sam wynik nakładania nie rozstrzyga, czy źródłem jest zależność doboru, czy konkretna realizacja modelu”. Nie twierdzimy, że kierunek błędu zawsze występuje w dowolnym mechanizmie.

## Stacja C

| Wariant | Tylko A | Wspólne | Tylko B | Poza unią | N |
|---|---:|---:|---:|---:|---:|
| C0 | 10 | 5 | 5 | 0 | 20 |
| C1 | 10 | 5 | 5 | 10 | 30 |
| C2 | 10 | 5 | 5 | 40 | 60 |

1. Marginesy A=10+5=15 i B=5+5=10, U=20 dla każdej koperty. Zmiana dotyczy wyłącznie czwartej komórki.
2. N̂=150/5=30, pasuje C1. Nie oznacza to wykluczenia C0 czy C2 na podstawie zbiorów.
3. Hipotetyczne oczekiwane przecięcie: 7,5; 5; 2,5. Tylko C1 daje równość z zaobserwowanym m. W pozostałych model mógłby dać m=5 przypadkiem, a przy nielosowej regule nie ma powodu wymagać tej równości.
4. D: m od 0 do 10 włącznie, U od 15 do 25; dla m dodatniego iloraz od 15 do 150 (dyskretne wartości 150/m, nie ciągły przedział wszystkich wyników). m=0 jest odrębnym przypadkiem niezdefiniowanym.
5. D0: unia dokładnie 25; iloraz nieokreślony. D?: unia może wynosić 15–25, iloraz nie ma jednej wartości, możliwe jest także zero w mianowniku. Brak odczytu nie jest retuszem zera.
6. Na przykład C0 i C2 w tabeli stanowią konstruktywny kontrprzykład: różnią się pełnym N o 40, lecz nie zmieniają niczego, co widać na dwóch kartkach. Dopiero informacja o brakującej części lub jawne założenie statystyczne pozwala na inne wnioskowanie; to drugie nie odsłania listy symboli.

## Stacja D

1. U=10+8−4=14, N≥14; przy hipotezie modelu N̂=10·8/4=20,x̂=6.
2. D1: b=10,m=10,U=10,N̂=10. Druga kartka jest kopią. To, że wzór przy wymuszonym przecięciu daje liczbę zaobserwowanych kart, nie dowodzi pełności koperty. Gdy kopia nie wnosi nowych symboli, obserwowana unia pozostaje bez zmian.
3. W obu U=14 jest obserwowana. D2 ma specjalnie ograniczony mechanizm, o którym nie wiemy, czy spełnia warunki prostego modelu; liczbowy iloraz 20 można policzyć formalnie, ale nie przypisać mu tego samego uzasadnienia co D3. W D3 podano jednorodność, niezależność i wspólny zamknięty zbiór. N̂=20 pozostaje przybliżeniem, nie wartością pewną.
4. Dla N=32: tylko A 6, wspólne 4, tylko B 4, poza unią 18. Marginesy to 10 i 8; oczekiwane m=80/32=2,5 różni się od obserwowanego 4. Nie wykluczamy możliwości obserwacji 4, gdy oczekiwane m=2,5.
5. „Obserwowane przecięcie wynosi cztery; przy zadanym modelu iloraz daje oszacowanie dwadzieścia, a nie pełny spis”. „Brak wspólnych kart nie pozbawia drugiej listy informacji o nowych symbolach; unię nadal można policzyć, choć iloraz nie jest określony”.
6. O: (6,4,4,?), U 14; Z: wspólna zamknięta kolekcja, jednoznaczne oznaczenia, niezależne jednakowo dostępne wybory; M: 20 i modelowa niewidoczna część 6; nie potwierdzono kompletności. Odmiennie od kopii, pełny spis pokazałby x bez przyjmowania modelu.

## Samoocena bez punktów

| Umiejętność | Wyjaśniam samodzielnie | Potrzebuję przykładu | Wracam do teorii |
|---|---|---|---|
| Rozróżniam wpis, kartę, wspólną komórkę i unię | A1–2 bez podglądu | A4 | W |
| Umiem uzasadnić model i status oszacowania | B3 i D3 | B1–2 | Teoria 2 |
| Rozumiem brak, zero i niemożność dzielenia | B5 i C5 | C4 | Teoria 3 |
| Buduję kontrprzykład przy nieobserwowanej komórce | C6 i D4 | C1 | W |
| Stosuję oznaczenia O–Z–M adekwatnie | D6 | A6 | W |

Wybierz jedno zadanie, którego rozwiązanie potrafisz samodzielnie uzasadnić, i jedno, które wymaga powrotu do przykładu. Zapisz krótką korektę własnego rozumowania. Jeżeli wynik oszacowania pomyliłeś z liczbą obserwowaną, powtórz C1–C3 i sprawdź, gdzie pojawiła się czwarta komórka. Jeżeli potraktowałeś zero jak brak, wróć do C5. Nie jest to ocena kompetencji zawodowych ani praktyka medyczna.

# 1.3 — Nasycenie i rezerwa: klucz samosprawdzenia

To materiał nieoceniany do [ćwiczenia](1_3_praktyka_nasycenie_i_rezerwa.md). Wyniki są wyłącznie żetonami umownego modelu. Nie opisują fizjologicznych wartości ani procedur i nie mogą być użyte do indywidualnej interpretacji zdrowia. Sprawdź najpierw swoją tabelę, potem wyjaśnij różnice w odpowiedziach. Warto dopisać do każdej poprawki, czy wynika ze zmiany liczby, zmiany pojęcia, czy nieuprawnionego założenia.

## A — Miejsce ograniczenia

**A1.** Tabele obok siebie pokazują, że pierwszy powtarzający się wiersz nie odpowiada w obu kartach temu samemu etapowi.

| x | z I | y I | z II | y II |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 |
| 1 | 3 | 6 | 3 | 6 |
| 2 | 6 | 12 | 6 | 12 |
| 3 | 9 | 18 | 9 | 12 |
| 4 | 9 | 18 | 12 | 12 |
| 5 | 9 | 18 | 15 | 12 |

W I y powtarza się po raz pierwszy przy x równym 4, a w II przy x równym 3. W I plateau wynika z ograniczenia A; B ma jeszcze dwa miejsca względem własnego kartonika. W II B ogranicza końcowy wynik przy x równym 2, mimo że A nadal może zwiększać z. Wnioski odczytujemy z porównania CA, CB i wyliczonego z, a nie tylko z widoku ostatniej kolumny.

**A2.** Przy x równym 4 I ma rezerwy A = 9 − 9 = 0, B = 20 − 18 = 2, końcową = 18 − 18 = 0. II ma A = 20 − 12 = 8, B = 12 − 12 = 0, końcową = 12 − 12 = 0. Nie dodajemy lokalnych różnic do siebie. W I dodatkowe nominalne miejsce w B jest niedostępne przy obecnym A. W II wzrost z może następować, nie zmieniając y.

**A3.** Dla I M to min(2 × 9, 20) = 18. Dla II M to min(2 × 20, 12) = 12. Sam CB jest równy M w II, ale nie w I. Stwierdzenie „maksimum to zawsze CB” pomija zasilanie B liczbą z. W tej konstrukcji nigdy nie można przesłać z większego niż CA.

**A4.** Nowe CB dla I to 24, więc M = min(18, 24) = 18. Dla II CB wzrasta do 16 i M = min(40, 16) = 16. Nie ma sprzeczności: w pierwszej karcie zmienia się nominalne miejsce w B, lecz ograniczeniem całego modelu nadal jest A. W drugiej kartonik B rzeczywiście był ograniczający. Zmiana tych umownych wartości nie jest eksperymentem biologicznym.

**A5.** Zmiana CA o trzy w I daje CA = 12, M = min(24, 20) = 20. Nie osiągniemy 24, ponieważ CB = 20. W II CA = 23 daje M = min(46, 12) = 12. Karta II już miała rezerwę A przy końcowym plateau; zwiększenie tej rezerwy nie powinno być mylone z podniesieniem wyniku osiągalnego.

**A6.** Dopuszczalne zdanie: „Obie karty zaczynają z iloczynem mnożników równym sześć, lecz sufit I jest ograniczany przez maksymalny przekaz A, a sufit II przez własny kartonik B”. Sprawdź, czy twoje wyjaśnienie nie opiera się wyłącznie na kolejności wierszy. Istotna jest relacja między granicami obu bloków.

## B — Mnożnik nie jest sufitem

**B1.** Wyniki III i IV:

| x | z III | y III | z IV | y IV |
|---:|---:|---:|---:|---:|
| 1 | 2 | 6 | 4 | 12 |
| 2 | 4 | 12 | 8 | 24 |
| 3 | 6 | 18 | 8 | 24 |
| 4 | 8 | 24 | 8 | 24 |

W obu kartach B otrzymuje najwyżej osiem z A, więc jego granica nominalna trzydzieści nie jest osiągalna. IV szybciej dochodzi do tego samego maksimum, ponieważ kolejne wejścia przed ograniczeniem dają większe z. Nie trzeba zmieniać kartonika CA, by zmienić początkowe nachylenie.

**B2.** M = 24 dla obu. Przy x równym 1 rezerwy końcowe: III 18, IV 12. Przy x równym 3: III 6, IV 0. Karta IV dochodzi do zera rezerwy przy x równym 2; III przy 4. Różnica pomiędzy kartami znika całkowicie przy 4, kiedy obie mają już rezerwę końcową zero. Samo osiągnięcie zera przez IV nie mówi, że III także je osiągnęła.

**B3.** Przyrost y od 1 do 2 wynosi dla III 6, dla IV 12. Od 3 do 4 wynosi odpowiednio 6 i 0. Początkowe iloczyny gA × gB są równe 6 i 12, ale po wejściu w zakres ograniczony przyrosty nie pozostają stale równe tym liczbom. Porównujemy zmiany na konkretnych odcinkach, nie wyciągamy stałego współczynnika przez wszystkie wiersze.

**B4.** Kontrprzykład: przy x równym 1 IV daje 12, III daje 6; obie mają M = 24. Większa wartość na pojedynczym wierszu jest zgodna z wyższym początkowym wzmocnieniem, ale nie pozwala stwierdzić większej wartości maksymalnej. To szczególnie ważne, gdy widzimy wyłącznie ograniczony fragment tabeli. Należy odróżniać funkcję na danym odcinku od jej globalnego sufitu.

**B5.** Karta III po zmianie gB na 4 ma M = min(4 × 8, 30) = 30, wcześniej 24. Zwiększenie gB zmienia także maksymalny przeliczony przekaz A. Zwiększenie gA nie zmienia CA, a ponieważ gA jest dodatnie i dopuszczamy dowolne nieujemne x, A może osiągnąć CA również przy niższym mnożniku. Wynik ten zależy od założeń modelu, między innymi dopuszczalnego zakresu x.

**B6.** Pytanie lokalne: „Jaki przyrost y otrzymujemy między dwiema sąsiednimi kartami x przed ograniczeniem?”. Globalne: „Jaki maksymalny przekaz może dostarczyć A i jaka część z niego mieści się w B po przeliczeniu?”. Pierwsze dotyczy odcinka, drugie granicy całego modelu. Oba pytania odnoszą się wyłącznie do symbolicznych kart.

## C — Nieidentyfikowalność wewnętrzna

**C1.** Tabela pokazuje różne z oraz równe y.

| x | z V | y V | z VI | y VI |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 |
| 1 | 2 | 6 | 3 | 6 |
| 2 | 4 | 12 | 6 | 12 |
| 3 | 6 | 18 | 9 | 18 |
| 5 | 6 | 18 | 9 | 18 |

Przy x równym 3 kartonik A jest osiągnięty w obu kartach. W V B nie jest nominalnie pełne, w VI jest. To dobry przykład tego, jak identyczna kolumna końcowa nie pozwala odtworzyć jedynej wewnętrznej konstrukcji.

**C2.** M V = min(3 × 6, 24) = 18. M VI = min(2 × 9, 18) = 18. Nie oznacza to identyczności wewnętrznych parametrów; wszystkie wymienione współczynniki i granice poza wynikiem złożonym są w obu kartach różne. Nie jest to błąd zaokrąglenia.

**C3.** Ponieważ gB jest dodatnie, można wprowadzić je do argumentów minimum: gB × min(gA × x, CA) = min(gB × gA × x, gB × CA). Zewnętrzny kartonik CB daje minimum trzech liczb, a więc y = min(gA × gB × x, gB × CA, CB). Po wprowadzeniu M otrzymujemy y = min(gA × gB × x, M). To równość dla określonych funkcji i dodatniego mnożnika, nie ogólna zasada dla każdej nieliniowej kaskady.

**C4.** W V i VI otrzymujemy y = min(6 × x, 18). Zatem dla wszystkich dopuszczonych nieujemnych x kolumny y są identyczne. Nawet większa liczba wierszy nie rozwiązuje tego dokładnie określonego problemu, jeśli nadal obserwujemy tylko y. Potrzebna byłaby odrębna informacja o budowie papierowej karty.

**C5.** Przy x równym 2 V: z = 4, y = 12, rezerwa A = 2, B = 12. VI: z = 6, y = 12, A = 3, B = 6. Rezerwa końcowa obu wynosi 6. Równość rezerwy końcowej nie wymusza równości rezerw lokalnych; każda różnica ma własną definicję. Jeżeli uczeń zapisał A + B, wynik byłby innym, tu niezdefiniowanym wskaźnikiem.

**C6.** Przykład VII: gA = 1, CA = 3, gB = 6, CB = 30. Współczynnik iloczynowy to 6, M = min(18, 30) = 18, więc y = min(6 × x, 18). CA = 3 różni się od 6 i 9. Inne odpowiedzi są prawidłowe, jeśli zachowują oba warunki wynikające z równania; nie wystarcza jedynie zgodność punktów x równych zero, jeden i dwa.

## D — Brak dalszych wierszy

**D1.** Jeśli pierwszy niezerowy wiersz nie jest ograniczony, iloczyn mnożników wynosi 5. W tej rodzinie funkcji obecność wartości 10 i 15 dla dalszych x wyklucza sufit równy pięć. Patrząc na wyrażenie min(k × x, M), już wiadomo, że M wynosi co najmniej 15; gdy x = 1, y = 5 musi zatem pochodzić z k. Równość k = 5 jest uzasadniona wszystkimi podanymi wierszami oraz założonym dokładnie modelem, nie osobnym odczytem bez kontekstu.

**D2.** Dwa przykłady: model R, gA = 1, CA = 3, gB = 5, CB = 40, M = 15; model S, gA = 1, CA = 5, gB = 5, CB = 40, M = 25. Obydwa mają początkowy iloczyn 5 oraz zachowują podane odczyty do x = 3. Można dobrać inne kartoniki przy zachowaniu wymaganych M.

**D3.** Dla R: y przy 4 i 5 to 15 i 15; rezerwa końcowa przy 3 to zero. Dla S: y przy 4 i 5 to 20 i 25; rezerwa przy 3 to 10. Te dwie konstrukcje pokazują, że najwyższa zaobserwowana liczba może być sufitem, lecz może także być jedynie końcem dostępnej tabeli.

**D4.** W obydwu przykładach z przy 2 jest równe 2. Ta obserwacja nie rozróżnia R i S, bo zakres A na tym odcinku jest liniowy dla obu. Dodatkowe pole dostarcza użytecznej informacji o modelach, lecz nie gwarantuje ich jedynej identyfikacji. Można zaproponować inne pary, które przy tej dodatkowej obserwacji się różnią; należy wtedy sprawdzić, którą z nich obserwacja rzeczywiście wyklucza.

**D5.** Podane: y(3) = 15, z(2) = 2 po dodaniu zapisu. Wyliczone warunkowo: iloczyn 5 w tej konkretnej rodzinie funkcji, dolna granica M wynosząca 15. Nieustalone: dokładna wartość M, końcowa rezerwa przy 3, wszystkie kartoniki. Największe y w tabeli nie jest równoznaczne z największym y dla wszystkich x.

**D6.** Wniosek: koperta Z pozostaje zgodna z różnymi rezerwami końcowymi, nawet po dodaniu z(2). Istnienie odmiennych kart o tych samych odczytach zostało wykazane konstrukcyjnie w D2 i D4. Nie trzeba wymyślać wartości brakujących pól. W rzeczywistych naukach każdy model wymaga osobnego uzasadnienia; to ćwiczenie nie zakłada, że organizm działa według tych kart.

## Rubryka nieocenianej samooceny

| Co sprawdzam | Wyjaśniam samodzielnie | Potrzebuję przykładu | Wracam do teorii |
|---|---|---|---|
| Odcinek liniowy a sufit | Obliczam oba | Myli mnie przejście do min | Powtarzam W |
| Rezerwa lokalna i końcowa | Nadaję trzy różne definicje | Przeliczam A2 | Rysuję dwa okienka |
| Zgodność całej funkcji | Dowodzę C3 i C6 | Porównuję tylko wiersze | Czytam przekształcenie minimum |
| Ograniczony odczyt | Buduję dwa zgodne warianty | Brakuje kontrprzykładu | Powtarzam D2 |
| Granice analogii | Oddzielam model od biologii | Uzupełniam zastrzeżenia | Nie przenoszę wartości z kart |

Jeśli jedna odpowiedź była nieprawidłowa, wykonaj tylko odpowiadającą jej stację ponownie na nowych symbolicznych kartach. W samosprawdzeniu uczymy się uzasadniać, nie uzyskiwać formalnej oceny. Zestaw [12 pytań](1_3_praktyka_nasycenie_i_rezerwa_samosprawdzenie.gift) stanowi odrębny materiał, a nie egzamin.

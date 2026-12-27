# 5.11 — Klucz prowadzącego, papierowe maski i rubryka oceny

Klucz dotyczy wyłącznie fikcyjnych siatek plastycznych. Każde obliczenie ocenia umiejętność matematyczną i interpretacyjną w granicach modelu, nie poprawność kliniczną. Nie istnieje tu próg Jaccarda, Dice'a lub innej miary, który przekładałby się na stan zdrowia albo wynik badań. Dopuszczamy równoważne opisy tekstowe, inne układy rysunków z tymi samymi współrzędnymi i inne poprawne przykłady własne. Osoba może korzystać wyłącznie z kartki.

## 1. Przecięcie, unia i mianowniki

I={a2,a3,b2,b3,c2,c3}, czyli sześć pól. Tylko A={a1,b1}; tylko B={c4,d3,d4}. Unia to {a1,a2,a3,b1,b2,b3,c2,c3,c4,d3,d4}, jedenaście pól. D=2+3=5. |A|=8, |B|=9. Tło wspólne ma dwadzieścia minus jedenaście, czyli dziewięć pól.

| Miara | Wynik |
|---|---|
| J | 6/11 |
| S | 12/17 |
| C_A | 6/8 = 3/4 |
| C_B | 6/9 = 2/3 |
| Zgodność ogólna | (6+9)/20 = 15/20 |

Sprawdzenie relacji: 2×(6/11)/(1+6/11) = (12/11)/(17/11)=12/17. Obie maski obejmują więcej niż połowę drugiej w czysto geometrycznym modelu, jednak odpowiednie udziały są różne. Po zamianie etykiet A i B J, S, I, U, D, tło i zgodność ogólna pozostają bez zmian. C_A i C_B zamieniają miejsca; listy tylko A i tylko B również. Jeżeli ktoś otrzymał J=6/17, użył sumy liczebności jako mianownika zamiast unii. W punkcie kontrolnym poproś o wskazanie sześciu pól wspólnych, które w sumie liczebności występują dwukrotnie. 

Dopuszczalny tekstowy rysunek w kolejności a–d:

| Wiersz | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| a | A | AB | AB | . | . |
| b | A | AB | AB | . | . |
| c | . | AB | AB | B | . |
| d | . | . | B | B | . |

Uczestnik powinien zachować współrzędne, nie tylko liczbę znaków. Równoważny zapis listowy ma identyczną wartość dydaktyczną.

## 2. Ta sama wartość, odmienny układ

P oraz Q mają po cztery pola A i B oraz po dwa pola wspólne; U=6, D=4. W obu J=2/6=1/3, S=4/8=1/2, C_A=C_B=2/4=1/2. Jednak w P wspólne a3 i a4 sąsiadują przez krawędź, tworząc jeden połączony fragment. W Q wspólne a1,c1 są rozdzielone o wiersz b, tworzą dwa fragmenty. Ta właściwość nie jest zawarta w liczbie J, mimo że wyniki identyczne. Uczestnik może dodatkowo wskazać, że różnice tylko A i tylko B rozmieszczono w innym układzie, ale nie musi obliczać nowych miar. 

Trzeci przykład ma I=2, U=4, J=1/2, C_A=1/2, C_B=1. Cała B zawiera się w A. Przykład czwarty bez zawierania: A={a1,a2,a3,a4}, B={a2,a3,a4,a5,a6}. I=3, U=6, J=1/2; tylko A={a1}, tylko B={a5,a6}. Obie różnice są niepuste, więc żadna maska nie jest podzbiorem drugiej. C_A=3/4, C_B=3/5. To dowodzi, że identyczna wartość J nie rozstrzyga zawierania. Jeżeli uczestnik użył 2/4=1/2 w obu przykładach, zachowując zawieranie, przedyskutuj warunek, by zarówno |A\B|, jak i |B\A| były dodatnie. Przypomnij, że możemy wybrać inne liczby pól, nie zmieniając wartości ilorazu.

## 3. Wspólne tło i okna

| Widok | N | Liczba A | Liczba B | I | U | J | S | Tło | Zgodność ogólna |
|---|---:|---:|---:|---:|---:|---:|---|---|---:|---|
| 4×4 | 16 | 2 | 2 | 1 | 3 | 1/3 | 1/2 | 13 | 14/16 |
| 8×4 | 32 | 2 | 2 | 1 | 3 | 1/3 | 1/2 | 29 | 30/32 |
| 2×2 | 4 | 2 | 2 | 1 | 3 | 1/3 | 1/2 | 1 | 2/4 |

W pierwszych trzech widokach maski są identyczne jako zbiory współrzędnych. Zmienia się tylko N i wspólne tło. J i S pozostają takie same. Warto zwrócić uwagę, że największy widok ma bardzo dużo wspólnego tła i przez to wyższą zgodność ogólną. Nie powiększyła się wspólna część zaznaczonych pól. 

W widoku b2,c2 ograniczona A={b2}, ograniczona B jest pusta. N=2, I=0, U=1, J=0/1=0, S=0/1=0, C_A=0/1=0, C_B=0/0 nieokreślona według reguły gry. Wspólne tło c2 daje zgodność ogólną 1/2. Nie oznacza to, że oryginalna B była pusta. Jej zaznaczenia pozostają poza przyjętym widokiem. W widoku a1,a2 obie maski ograniczone są puste, N=2, tło=2, I=U=0, J,S,C_A,C_B są nieokreślone, zgodność ogólna 2/2=1. Poprawny podpis: „W tym konkretnym widoku obie maski nie mają zaznaczonych pól, więc nie da się ustalić ilorazu nakładania zaznaczeń. Pola tła są zgodne. Poza tym widokiem nie wyciągamy wniosków”. Rozróżnienie wartości zero od nieokreślonej jest tu główną częścią kompetencji.

## 4. Wzorzec niezależny

Dla A/B I=6, U=6, J=1, S=1. Jednak każda z tych masek i W ma cztery wspólne pola, po sześć pól w maskach, U=8. J=4/8=1/2, S=8/12=2/3. Obie są zgodne ze sobą, ale różnią się od odrębnego wzorca W w tych samych dwóch brakujących polach c1,c2 i dwóch nadmiarowych d1,d2. 

Dla A'/B' I=5, U=7, J=5/7, S=10/12=5/6. A' i W są identyczne: J=S=1. B' i W dają J=5/7 i S=5/6; tylko B' zawiera d1, tylko W zawiera c2. Para A'/B' ma mniejszą wzajemną zgodność niż A/B, ale A' jest identyczna z W, a B' także ma większą zgodność z W niż A lub B. Przykład pokazuje różnicę między wzajemną zgodnością a zgodnością z podanym wzorcem.

Bez wzorca nie ma podstawy do przypisania A lub B roli prawidłowej. Można określić liczbę wspólnych pól i różnicę, ale nie wiadomo, czy któreś oznaczenie odpowiada zamierzonemu wzorowi katalogu. Hipotetyczny W=A oraz alternatywny W=B są dwoma możliwymi założeniami, nie stwierdzeniami rzeczywistymi. Uczestnik, który uznał A za wzorzec z powodu pierwszeństwa w tabeli, dopisał informację, której w grze nie określono. Nie traktujemy kolejności nazw jako dowodu prawidłowości.

## 5. Korekta i gęstszy podział

Pierwotne maski mają |A|=4, |B|=4, I=2, U=6, D=4, J=1/3, S=1/2, C_A=C_B=1/2. B1={a2,b2,b3,a1} ma I=3, U=5, D=2, J=3/5, S=6/8=3/4, C_A=C_B=3/4. B2={a2,b2,b3,c3,a1} ma I=3, U=6, D=3, J=3/6=1/2, S=6/9=2/3, C_A=3/4 i C_B=3/5. B1 i B2 mają więc tę samą liczność przecięcia, ale inne mianowniki unii i sumy liczebności. Nie wystarczy komentarz „wspólnych jest 3” do pełnego porównania.

Po zastąpieniu wszystkich pól oryginalnej planszy blokami 2×2 nowa plansza ma 64 drobniejsze pola. |A|=16, |B|=16, I=8,U=24,D=16. Wspólne tło wynosi 40; J=8/24=1/3, S=16/32=1/2, C_A=C_B=1/2, zgodność ogólna=(8+40)/64=48/64=3/4. Pierwotna zgodność ogólna (2+10)/16=12/16=3/4. Wszystkie proporcje zachowują się, bo liczniki i mianowniki przemnożono przez ten sam czynnik cztery. Nowa liczba pól nie oznacza nowej informacji o granicach. Żadne pole wyjściowe nie uzyskało szczegółowego opisu wewnętrznego, tylko powielono poprzednią etykietę.

Przykładowy podpis: „Porównanie dotyczy wersji z planszy 4×4. Początkowa unia ma sześć pól i przecięcie dwa. W B1 zamieniono c3 na a1, w B2 dodano a1 bez usuwania c3. Obie korekty zwiększają przecięcie do trzech, ale zmieniają unię odmiennie. Osobny wariant 8×8 jedynie powiela etykiety, zwiększając liczbę komórek bez nowych informacji. Obliczenia dotyczą wyłącznie papierowych zbiorów, nie interpretacji obrazów medycznych”.

## Rubryka (12 pkt dydaktycznych, do recenzji)

Każdy zakres oceniać 0–2: pełny odpowiednio udokumentowany wynik 2, częściowe poprawne rozumowanie 1, brak prawidłowego rozróżnienia 0. Nie ustalamy progu zaliczenia; to ocena wyłącznie kompetencji z modelu papierowego.

- **2 pkt:** poprawna siatka i listy I,U,D, osobne mianowniki oraz relacja J/S.
- **2 pkt:** jednakowe miary P/Q przy odmiennych spójnych fragmentach, poprawny przykład zawierania i jego braku.
- **2 pkt:** wpływ tła oraz zmiany okna, rozróżnienie zerowego wyniku i nieokreślonego ilorazu.
- **2 pkt:** porównania z niezależnym W; brak automatycznego przypisania prawidłowości oznaczeniu.
- **2 pkt:** rachunki B1/B2, zachowanie proporcji przy zagęszczeniu siatki.
- **2 pkt:** samodzielny opis zakresu i granic modelu, wskazanie reprezentacji i brak wniosków medycznych.

Nie wymagać H5P ani koloru, nie oceniać sprawności manualnej i nie zastępować odpowiedzi opisowych wynikami quizu. W razie pomyłki poprosić o pokazanie dwóch reprezentacji tego samego fragmentu i ponowne policzenie mianownika. Nie używać wyników tego zadania w analizie rzeczywistych badań.

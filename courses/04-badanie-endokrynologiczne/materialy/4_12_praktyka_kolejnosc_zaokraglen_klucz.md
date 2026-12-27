# Klucz samokształceniowy — 4.12 Kolejność zaokrągleń

Wszystkie przedstawione liczby są dokładnie zadanymi, fikcyjnymi zapisami katalogu. Nie przedstawiają pomiarów, niepewności laboratoryjnej, wielkości fizycznych czy klinicznych. Rachunki służą wyłącznie rozumieniu kolejności transformacji. W rozwiązaniu można przyjąć inne równoważne przykłady, jeśli ich zapis i uzasadnienie są poprawne. Nie oceniamy na tej podstawie ludzi, wyników medycznych ani pracy rzeczywistej instytucji.

## Stacja 1. Suma dwóch różnych rodzajów zapisów

Dla pierwszego zestawu dokładna suma trzech wartości 2,16 wynosi 6,48. Jednokrotne R daje 6,5. Każda liczba zaokrąglona do jednej dziesiątej daje osobno 2,2; suma skrótów wynosi 6,6. Różnica pomiędzy zapisami końcowymi wynosi 0,1. To wynik odmiennej kolejności, a nie automatycznie błędnego dodawania.

Dla drugiego zestawu 2,14 + 2,14 + 2,14 = 6,42, co po R daje 6,4. Skróty każdej wartości to 2,1. Ich suma to 6,3. Tym razem sumowanie skrótów prowadzi do liczby mniejszej od końcowego skrótu pełnej sumy. Widać, że nie ma jednej reguły kierunku różnicy: może ona przyjąć znak dodatni albo ujemny zależnie od części dziesiętnych.

| Zestaw | Pełna suma | R pełnej sumy | Suma R składowych |
|---|---:|---:|---:|
| 2,16 trzy razy | 6,48 | 6,5 | 6,6 |
| 2,14 trzy razy | 6,42 | 6,4 | 6,3 |
| 2,11 trzy razy | 6,33 | 6,3 | 6,3 |

Ostatni wiersz jest przykładem, w którym oba sposoby dają identyczny wynik końcowy mimo wcześniejszej utraty części cyfr. Zgodność przy jednym przykładzie nie potwierdza, że operacje można zamieniać we wszystkich przypadkach. Nie należy też obliczać różnicy dwóch liczb, ignorując rodzaj zapisu. Można wykorzystać tabelę do weryfikacji sprawozdania, jeżeli podano sposób przeliczenia. Jeżeli nie podano sposobu, mamy liczby bez pełnego opisu ich pochodzenia.

Przydatny podpis pod kolumną trzecią: „R zastosowane raz do pełnej sumy”; pod kolumną czwartą: „Suma trzech zapisów po R, każda karta osobno”. Informacja powinna być czytelna również bez koloru i układu graficznego. Jeśli ktoś wyrwie ostatnią kolumnę z tabeli, sam tytuł lub notka towarzysząca powinny umożliwić jej prawidłowe odczytanie.

## Stacja 2. Dokładna połowa nie jest wszelką piątką

| Liczba | R | E |
|---|---:|---:|
| 3,25 | 3,3 | 3,2 |
| 3,35 | 3,4 | 3,4 |
| 3,45 | 3,5 | 3,4 |
| 3,55 | 3,6 | 3,6 |
| 3,249 | 3,2 | 3,2 |
| 3,251 | 3,3 | 3,3 |

Przy pierwszych czterech wartościach zachodzi dokładny remis pomiędzy dwiema sąsiednimi dziesiątymi. Na przykład 3,25 jest w połowie między 3,2 i 3,3. R wybiera większą, E tę z parzystą cyfrą dziesiątych, więc różnią się wyniki. W przypadku 3,35 wartością z parzystą cyfrą dziesiątych jest 3,4, co również jest wynikiem R. Wiersze 1 i 3 dają zatem odmienne odpowiedzi, w pozostałych reguły są zgodne.

Dla 3,249 odległość od 3,2 jest mniejsza niż od 3,3. Dla 3,251 sytuacja jest odwrotna. Nie rozstrzygamy tych dwóch liczb przez regułę remisu, bo nie są dokładnie pośrodku. Samo występowanie cyfry pięć w dalszych miejscach po przecinku nie ma automatycznie znaczenia remisu. Jeżeli redaktor najpierw skróciłby obie liczby do 3,25, wytworzyłby sztuczny remis wynikający z dodatkowej transformacji.

W ramach podanych dodatnich liczb E nie daje wartości wyższej od R: może być równa albo mniejsza. Nie jest jednak zawsze mniejsza, co pokazują wiersze z kończącą się parzystą wybraną cyfrą. Nie oznacza to żadnej ogólnej przewagi jednej reguły nad drugą ani właściwego zastosowania do rzeczywistych danych. W tym ćwiczeniu najważniejsze jest poznanie jawnie zadanej konwencji.

## Stacja 3. Podwójne przekształcenie

| Liczba źródłowa | Bezpośrednio R | Pośrednio do dwóch miejsc | Następnie R |
|---|---:|---:|---:|
| 5,449 | 5,4 | 5,45 | 5,5 |
| 5,451 | 5,5 | 5,45 | 5,5 |
| 5,441 | 5,4 | 5,44 | 5,4 |

Pierwsza liczba leży poniżej połowy między 5,4 a 5,5. Bezpośrednio daje 5,4. Po zaokrągleniu do dwóch miejsc staje się 5,45, tworząc remis przy drugim zaokrągleniu. R wybiera wtedy 5,5. Druga liczba była powyżej połowy, ale po pierwszym skrócie również trafia do 5,45. Tym razem oba końcowe wyniki zgadzają się. Trzecia liczba nawet po pośredniej transformacji nie trafia do punktu remisu, więc również daje tę samą wartość końcową.

Dwie różne liczby mogą dać identyczny skrót pośredni 5,45 i jednocześnie w innym przebiegu prowadzić do różnych wyników bezpośrednich. To szczególnie ważna obserwacja: usunięcie części cyfr uniemożliwia odtworzenie następnego rachunku, jeśli ten rachunek miał być wykonany na pełnej liczbie, a my mamy tylko krótszy zapis. Nie ma pewności, czy wartość źródłowa znajdowała się poniżej, powyżej, czy dokładnie w miejscu połowy. W zadaniu konwencja R na końcu jest umownym założeniem. Nie nakazujemy stosować jej w dokumentacji medycznej. 

Jeżeli archiwum zawiera jedynie 5,45, można wykonać R na 5,45 i oznaczyć wynik jako rachunek na skrócie. Nie można przedstawić go automatycznie jako wynik R wartości pierwotnej. Taki opis powinien pozostać warunkowy i zawierać informację, że wcześniejszych cyfr nie zachowano.

## Stacja 4. Dwie wartości niemal równe

W pierwszym przykładzie 9,46 − 9,44 = 0,02. R tej różnicy do jednej dziesiątej daje 0,0. Zaokrąglenia składowych dają jednak 9,5 oraz 9,4, więc otrzymujemy różnicę 0,1. W obu drogach rachunek jest zgodny z wejściem, ale jedna droga odnosi się do pełnych wartości, druga do skróconych. 

W drugim przykładzie 9,44 − 9,41 = 0,03, po R również 0,0. Obie karty po skrócie dają 9,4 i ich różnica to 0,0. Nie dowodzi to równej wartości pierwotnej. Różnica w pełnych zapisach jest niezerowa. Trzeci możliwy przykład: 4,21 oraz 4,24 dają 4,2 po R, ale ich różnica ma wartość 0,03 lub −0,03 w zależności od kolejności odejmowanych liczb. W zadaniach odejmowaliśmy większą wartość minus mniejsza, tak aby konwencja R dla dodatnich liczb była jednoznaczna.

Przykłady pokazują, jak odróżniać „zero wyświetlonej różnicy” od „równych oryginalnych wartości”. Jeśli zachowano wyłącznie dwa skróty, nie jest możliwe rozstrzygnięcie znaku i wielkości źródłowej różnicy w każdym przypadku. To nie jest twierdzenie o tym, kiedy różnica ma znaczenie kliniczne; nie dysponujemy żadnymi takimi danymi. Jest to informacja o arytmetycznej utracie szczegółu i właściwym opisie statusu wyniku. Na kartce wolno powiedzieć, jaką różnicę obliczono i z których zapisów, ale nie odtwarzać utraconego kontekstu.

## Stacja 5. Zbiór zgodnych zapisów

Dla reguły R dodatnia liczba od 6,15 włącznie do 6,25 wyłącznie daje 6,2. Dolny punkt jest remisem, w którym wybór większej dziesiątej prowadzi do 6,2. Górny punkt jest remisem, w którym wybór większej prowadzi już do 6,3. To zakres matematycznie zgodny z konkretną regułą, a nie przedział niepewności realnego pomiaru ani wartość prawdopodobieństwa.

Przy dokładnie dwóch cyfrach po przecinku najniższa możliwość to 6,15, najwyższa 6,24. Dwie karty (6,15; 6,15) dają po skróceniu obie 6,2. Ich pełna suma to 12,30, a R daje 12,3. Dwie karty (6,24; 6,24) również dają obie 6,2, ale pełna suma 12,48 po R daje 12,5. Suma dwóch skrótów 6,2 + 6,2 = 12,4 jest identyczna dla obu sytuacji. Nie można z niej odtworzyć pełnego wiersza.

Wystarczy przykład dwóch różnych zgodnych katalogów, aby pokazać niejednoznaczność odtworzenia. Wiedza o dokładnej konwencji pozwala ograniczyć rozważane zapisy, ale nie wybiera jednego. Jeżeli informacja o konwencji również zaginęła, nie można nawet bez dodatkowego uzasadnienia podać tych samych granic. W raporcie należy jawnie wskazać warunek znanej reguły, szczególnie kiedy wartości graniczne mają znaczenie dla matematycznego przykładu. Dopisanie zera do 6,2 tworzy liczbę 6,20, która jest jedną z możliwych wcześniejszych wartości, a nie dowodem, że właśnie taką wartość źródłową zapisano.

## Stacja 6. Dwa sposoby raportowania

Pełny katalog A daje sumę 12,78 i po R wartość 12,8. B ma trzy wydrukowane wartości 4,3, które sumują się do 12,9. Raport A dotyczy pełnej sumy. Raport B dotyczy sumy zapisów po skróceniu. Gdyby B pochodziło z kart A, takie dwa wyniki byłyby zgodne z odmienną kolejnością operacji. Nie dowodzi to jednak tożsamości katalogów.

Przy regule R również katalog (4,28; 4,28; 4,28) byłby zgodny z trzema skrótami 4,3, a jego pełna suma wyniosłaby 12,84. Można podać inny zgodny katalog, w którym każda liczba mieści się w przedziale od 4,25 włącznie do 4,35 wyłącznie. Nie uznajemy żadnego z tych przykładów za odtworzony fakt. 

Przykładowy raport: „Redakcja A wyliczyła z pełnych zapisów sumę 12,78 i zastosowała R do 12,8. Redakcja B dodała trzy skróty 4,3, uzyskując 12,9. Bez ustalenia tożsamości kartek i sposobu powstania skrótów nie wiadomo, czy różne końcowe liczby pochodzą z identycznego katalogu”. Różnica może powstać jedynie z kolejności skracania, ale może też współistnieć z różnicą źródeł. Odpowiedź nie przypisuje winy redaktorowi, nie stwierdza naruszenia i nie wykracza poza opis arytmetyczny.

## 🔎 Rubryka samokontroli bez oceny formalnej

| Stacja | Potrafię | Do czego wracam |
|---|---|---|
| 1 | obliczyć dwie ścieżki sumowania | pełne wartości vs skróty |
| 2 | rozpoznać dokładne remisy | R i E |
| 3 | objaśnić efekt pośredniego skrótu | 5,449 vs 5,451 |
| 4 | odróżnić równe źródła od równego zapisu | różnica i utrata szczegółu |
| 5 | wyznaczyć możliwe wcześniejsze zapisy | zakres i granice |
| 6 | napisać warunkowy raport | tożsamość, pochodzenie, reguła |

Oznacz „samodzielnie”, „po wskazówce” albo „do powtórzenia”. Nie sumuj wyników ani nie ustanawiaj progu zaliczenia. Powtórz zadanie przy innych dokładnych liczbach i zweryfikuj podpis. Źródła i trzy odnośniki multimedialne opisano w [instrukcji](4_12_praktyka_kolejnosc_zaokraglen.md).
# 2.1 — Klucz i rubryka samooceny

Wszystkie wartości odnoszą się wyłącznie do jawnego modelu ośmiu albo czterech papierowych identyfikatorów. Oceniasz poprawność obliczeń i umiejętność określenia ich zakresu, nie rzeczywiste pytania wywiadu, decyzje kliniczne ani wiedzę o osobach. Zysk informacji zależy od zadanej zmiennej celu, rozkładu oraz podziału, nie jest miarą społecznej, moralnej lub medycznej ważności informacji. Nie wykorzystujemy tej konstrukcji do wyboru pytań dla pacjentów.

Dopuszczalne są przybliżenia do trzech miejsc po przecinku, zgodnie z tabelami. Odmienny sposób obliczenia jest poprawny, jeśli uczestnik jawnie opisze wagi, zmienną celo­wą i stan przed oraz po podziale. W szczególności nie wystarczy wskazać większą liczbę gałęzi, wybrać na oko równy podział lub przytoczyć jeden skrajny wynik.

## Stacja 1

H(X)=3 dla katalogu B. Q3: dwa identyfikatory dają log₂2=1 bit, sześć identyfikatorów log₂6≈2,585 bitu. Wagi wynoszą 2/8 i 6/8. Oczekiwana niepewność ≈ 0,25×1 + 0,75×2,585 = 2,189 bitu. Zysk ≈ 0,811 bitu.

Q4: trzy identyfikatory dają log₂3≈1,585, pięć log₂5≈2,322. Wagi 3/8 i 5/8. Oczekiwana niepewność ≈ 0,375×1,585 + 0,625×2,322 = 2,046. Zysk ≈ 0,954 bitu. Różnica Q3/Q4 wynika z różnicy rozkładów odpowiedzi, nie z liczby gałęzi, która jest taka sama.

Q5 zawsze daje ten sam znak, więc warunkowa niepewność identyfikatora pozostaje 3 bity. Zysk wynosi 0 bitów. Wiadomość istnieje, lecz nie rozdziela możliwości dotyczących X. Porządek oczekiwanych zysków dla jawnie równych prawdopodobieństw: Q1=1, Q4≈0,954, Q3≈0,811, Q2≈0,544, Q5=0. Nie przesądzamy, jaki konkretny wynik wystąpi, bo porównujemy średnią przed jego poznaniem. Nie należy rozciągać tej kolejności na inne prawdopodobieństwa ani na rzeczywiste działania.

**2 pkt:** poprawna niepewność obu gałęzi, wagi, zyski, Q5 i kolejność. **1 pkt:** prawidłowy H(X) i jeden zysk, lecz niepoprawne wagi lub pominięty Q5. **0 pkt:** przypisanie obu podziałom tego samego oczekiwanego zysku tylko dlatego, że mają po dwie gałęzie.

## Stacja 2

| Cel | H przed | Q6: H po | Q6: zysk | Q7: H po | Q7: zysk |
|---|---:|---:|---:|---:|---:|
| Identyfikator X | 3 | 2 | 1 | 2 | 1 |
| Kategoria K | 1 | 0 | 1 | 1 | 0 |

Jeżeli celem jest identyfikator, oba podziały dzielą osiem równoprawdopodobnych kart na cztery i cztery, a każda gałąź zawiera cztery ID. Jeżeli celem jest kategoria K, początkowo cztery karty należą do S i cztery do T, czyli H(K)=1. Q6 oddziela wszystkie S od wszystkich T. W każdej gałęzi kategoria jest znana i H(K|Q6)=0. Q7 ma po dwie S i dwie T w każdej gałęzi. Niepewność kategorii pozostaje 1 bit niezależnie od wyniku, więc średnia również wynosi 1 bit, a zysk zero.

Poprawka: "Równy podział identyfikatorów o jednakowych prawdopodobieństwach daje jeden bit o samym identyfikatorze w tej grze. Informacja o kategorii zależy od jej rozkładu wewnątrz gałęzi." Nie ma tu sprzeczności: pytamy o dwie różne zmienne celu. Przy ocenie warto zaznaczyć, że znajomość czterech identyfikatorów nie jest tym samym co znajomość jednej kategorii.

**2 pkt:** pełna tabela, wyjaśnienie różnego celu i kontrprzykład Q7. **1 pkt:** poprawne wyniki dla X bez całego porównania K. **0 pkt:** przypisanie jednego bitu o K obu podziałom jedynie na podstawie ich równej liczebności.

## Stacja 3

H(X) = (1/2)×1 + (1/4)×2 + (1/8)×3 + (1/8)×3 = 0,5 + 0,5 + 0,375 + 0,375 = 1,75 bitu.

R1 dzieli masę na 1/2 i 1/2, zatem entropia odpowiedzi i zysk wynoszą 1 bit. Niepewność po podziale wynosi 0,75 bitu. R2 dzieli masę na 3/4 i 1/4, choć liczba kart w każdej gałęzi jest równa. Entropia odpowiedzi h(1/4)=0,811, a niepewność po podziale ≈ 1,75−0,811=0,939. R1 dostarcza więc więcej oczekiwanej informacji o ID niż R2 przy zadanych prawdopodobieństwach.

Uzasadnienie, dlaczego zysk jest równy entropii odpowiedzi: odpowiedź jest deterministyczną funkcją ID, więc po ustaleniu ID nie ma żadnej dodatkowej niepewności co do Q. W tożsamości I(X;Q)=H(Q)−H(Q|X) drugi składnik wynosi zero. Nie potrzebujemy zaawansowanego dowodu; wystarczy wyjaśnienie, że każdy identyfikator ma jedną znaną gałąź. W przypadku innego, niepewnego sposobu otrzymania odpowiedzi ta uproszczona postać nie musi obowiązywać.

**2 pkt:** poprawne H(X), wagi obu podziałów, zyski i wniosek ograniczony do podanego rozkładu. **1 pkt:** poprawne H(X) i jedna para wag bez dokładnej interpretacji. **0 pkt:** przypisanie R2 jednego bitu wyłącznie z powodu liczebności dwóch kart w obu gałęziach.

## Stacja 4

Początkowo T ma prawdopodobieństwo 2/8=1/4, S=3/4. H(K)≈0,811 bitu. Gałąź U ma cztery S i zero T: H(K|U)=0. Gałąź V ma dwie S i dwie T: H(K|V)=1. Wagi obu gałęzi wynoszą po 4/8=1/2. Oczekiwana niepewność po podziale wynosi 0,5×0+0,5×1=0,5 bitu. Zysk o K wynosi około 0,311 bitu. O identyfikatorze ten sam podział zapewnia jeden bit, ponieważ dzieli osiem równoprawdopodobnych identyfikatorów na dwie równe części. Żadna z tych liczb nie zastępuje drugiej.

Gdyby ujawniono jedynie wielkości obu gałęzi, skład S/T pozostawałby niewiadomą. Na przykład podział po trzy S i jednej T w każdej gałęzi dawałby identyczne rozkłady jak przed podziałem, a więc zysk o K równy zero. To kontrprzykład zgodny z liczebnościami 4/4 i łączną liczbą sześciu S oraz dwóch T. Nie jest to stwierdzenie, że taki podział naprawdę wystąpił w D.

**2 pkt:** poprawne entropie kategorii, wagi, zysk i ograniczenie brakującego składu. **1 pkt:** prawidłowe rozkłady w gałęziach, ale błędna średnia lub brak kontrprzykładu. **0 pkt:** podanie jednego bitu o K wyłącznie z wielkości gałęzi.

## Stacja 5

Jeżeli odpowiedź wskazuje wyróżnioną kartę, pozostaje H=0, więc redukcja w tym konkretnym wyniku wynosi 3 bity. Jeżeli odpowiedź wskazuje grupę siedmiu kart, redukcja wynosi 3−2,807≈0,193 bitu. Zważenie obu redukcji: 1/8×3 + 7/8×0,193≈0,544. Równy podział daje oczekiwany jeden bit. Rozdzielamy więc konkretną redukcję 3 od oczekiwanej redukcji 0,544, bo rzadki wynik jest ważony prawdopodobieństwem 1/8.

Poprawiony protokół: "W wariancie Q z wyróżnioną kartą możliwy jest wynik o redukcji 3 bitów. Ważona średnia dla wszystkich wyników tego podziału wynosi około 0,544 bitu. Równy podział daje 1 bit oczekiwanego zysku o identyfikatorze." Nie twierdzimy, że pojedynczy wynik jest niemożliwy albo błędny. Błędem jest rozszerzenie go na średnią oczekiwaną całego modelu bez uwzględnienia innych możliwych wyników.

**2 pkt:** obie redukcje, wagi, średnia i jasny raport. **1 pkt:** poprawna redukcja rzadkiego wyniku bez rozliczenia pozostałej gałęzi. **0 pkt:** przypisanie trzech bitów jako oczekiwanego zysku Q.

## Stacja 6

H(K)=1, bo katalog ma po cztery karty S i T. Brakuje składu kategorii każdej gałęzi Q. Hipoteza 1: jedna gałąź zawiera 4S, druga 4T; obie mają H=0, zysk=1 bit. Hipoteza 2: obie gałęzie zawierają 2S2T; obie mają H=1, zysk=0. Obie są zgodne z jawnie podanymi liczebnościami. Wobec tego nie można bez dodatkowych danych wyznaczyć konkretnego zysku o K. Również w tym modelu nie przyjmujemy rzeczywistego składu przez uzupełnianie nieznanej dokumentacji najbardziej dogodnym wariantem.

Możliwa neutralna notatka: "W katalogu F znamy równy podział identyfikatorów i równy rozkład kategorii. Skład kategorii wewnątrz gałęzi pozostaje nieznany. Przy różnych zgodnych z dokumentacją składach zysk o kategorii może być odmienny. Nie potwierdzono przypisanej wartości jednego bitu". Nie trzeba obliczać wszystkich pośrednich możliwości, ponieważ dwa kontrprzykłady wystarczą do wykazania braku logicznego uzasadnienia raportu.

**2 pkt:** obie hipotezy, oba zyski, brakujący skład i neutralny wniosek. **1 pkt:** poprawne H(K) i co najmniej jeden przykład bez drugiego kontrprzykładu. **0 pkt:** bezpodstawne przyjęcie czystych gałęzi jako faktu.

## Samoocena

Łącznie 12 pkt, po 0–2 za stację. Nie jest to egzamin ani ustawienie ocen Moodle. Wybierz jedno rozróżnienie do poprawy. Jeśli mylisz cel X z K, wróć do stacji 2. Jeśli używasz liczebności zamiast prawdopodobieństwa, wróć do stacji 3. Jeśli wprowadzasz nieznany skład jako pewnik, wróć do stacji 6. W osobnym zestawie GIFT rozwiązuj krótkie pytania z feedbackiem po pracy samodzielnej. Prawidłowości w modelu matematycznym nie wolno przenosić na rzeczywistą diagnostykę lub na wartościowanie informacji o osobach.

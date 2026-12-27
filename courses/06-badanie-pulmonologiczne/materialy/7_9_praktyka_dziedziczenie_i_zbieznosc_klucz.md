# 7.9 — Klucz: dziedziczenie znaku i zbieżność historii

Nieoceniany klucz do [samodzielnego ćwiczenia](7_9_praktyka_dziedziczenie_i_zbieznosc.md). To fikcyjne papierowe konstrukcje, nie geny, kliniczne rodowody, wyniki badań ani scenariusze postępowania. Porównuj reguły, zbiory i możliwe drzewa. Inny rysunek może być zgodny z tabelą, jeśli zachowuje relacje i przestrzega zadanych reguł. W szczególności nie oceniaj zgodności na podstawie położenia znaków po lewej lub prawej stronie diagramu.

## A — Zgodne zbiory

**A1.** P = ABCDE, Q = AB, R = A, S = CD, T = CD. Znak P jest wspólny dla wszystkich pięciu kart, Q dla A i B, R jest prywatny dla A, a S i T mają ten sam zbiór nosicieli CD. Identyczność zbiorów S oraz T nie oznacza identyczności samych znaków. Obserwacja nie mówi, czy zostały dodane jednocześnie, czy w różnym czasie przed tym samym rozgałęzieniem kart końcowych.

**A2.** R zawiera się właściwie w Q: A należy do obu, B do Q, ale nie R. Q i S są rozłączne, ponieważ AB oraz CD nie mają żadnej wspólnej końcowej karty. S i T są równe jako zbiory nosicieli: oba CD. Wszystkie pary są zgodne z idealnym modelem, ponieważ każdy zbiór jest potomnym zakresem jednego przyrostu na drzewie. Nie jest wymagane, aby każde dwa znaki rozdzielały dokładnie dwa różne zbiory.

**A3.** Przykładowy zapis drzewa w formie tekstowej: O → dodanie P → trzy gałęzie AB, CD i E. Na AB dodaj Q; potem na końcu A dodaj R, B nie zyskuje dalszego znaku. Na CD dodaj S i T, po czym rozdziel C i D. E ma tylko P. Wielogałęziowy zapis jest skrótem; można rozdzielić go na kolejne węzły bez dodatkowych zmian znaków. Każdy odczyt końcowy jest zgodny z tabelą. Nie trzeba przypisywać znaków każdemu rozgałęzieniu, bo reguły dopuszczają rozdzielenie bez przyrostu.

**A4.** W wersji pierwszej na gałęzi CD dodajemy S, później T; w drugiej najpierw T, później S. Obie mają ten sam zbiór CD dla S i T, ponieważ między zdarzeniami nie istnieje w odczycie żadna końcowa karta rozdzielająca ich występowanie. Mogłyby też zostać odnotowane na jednym niepodzielonym odcinku. Nie znamy kolejności i nie wolno wyczytywać jej z porządku kolumn tabeli. Dodatkowy papierowy ślad pokazujący S bez T na tej właśnie gałęzi byłby informacją rozróżniającą w ramach modelu bez utraty.

**A5.** Zmiana kolejności rysowania A i B nie zmienia ich wspólnego węzła Q ani położenia A wobec C. W narysowanym drzewie wspólna historia A i C prowadzi przez P; ich odgałęzienia Q i CD rozdzielają się później. Odpowiedź nie zależy od tego, która litera na ekranie jest bliżej C; bliskość graficzna nie jest miarą pokrewieństwa.

**A6.** Dla F oddzielonej przed P znak P jest nieobecny w idealnym modelu; jeżeli po rozdzieleniu nie dodano jej innych nowych znaków, wszystkie pięć pól może być zerowych. Dla F powstałej po Q dziedziczone są P i Q; jeśli oddziela się przed R i nie ma własnych przyrostów, R jest zerem, podobnie S i T. Obie wersje są zgodne z samą tabelą A–E, która nic nie mówi o F. Nie znamy stanu F bez dodatkowego papierowego śladu lub jawnie określonej hipotezy.

## B — Konflikt i alternatywy historyczne

**B1.** Q = AB, R = AC. Wspólny jest A, tylko Q ma B, tylko R ma C. D ma oba znaki nieobecne. Zatem Q nie zawiera R (C nie należy do Q), R nie zawiera Q (B nie należy do R), a zbiory nie są rozłączne (wspólne A). Nie da się przyjąć idealnego drzewa z obydwoma znakami dodanymi raz i nigdy nietraconymi.

**B2.** Historia H1: O → P, podział na AB i CD. Na AB dochodzi Q. Na końcu A dodaj R niezależnie od dodania R na końcu C. A ma P,Q,R; B P,Q; C P,R; D P. Znak Q ma jedno zdarzenie dodania, R dwa. Reguła pojedynczego przyrostu dla R została jawnie porzucona, natomiast niczego nie tracimy. Nie twierdzimy, że H1 opisuje jakikolwiek rzeczywisty przypadek.

**B3.** Historia H2: O → P → R przed podziałem AB/CD. Na AB dodaj Q. Na końcach B i D usuń R. Końcowe stany A–D są takie same jak w H1: A zachowuje wszystkie, B zachowuje P,Q, C zachowuje P,R, D tylko P. Zdarzenia R są trzy: jedno dodanie oraz dwie utraty. Reguła jednego przyrostu jest zachowana dla R, ale rozluźniliśmy warunek braku utraty.

**B4.** H1 wymaga dwóch niezależnych dodań R; H2 trzech zdarzeń R, przy czym typy zdarzeń są różne. Przy prostym, jednakowym koszcie każdego zdarzenia w tym modelu H1 ma mniej zdarzeń R. Nie dowodzi to, że każdy prawdziwy proces jest najkrótszym opisem; koszty, mechanizmy i częstość nie zostały dane. W papierowej zabawie rozróżnienie mogłaby wprowadzić kartka z pośredniego węzła AB, sprzed rozdziału A i B, pokazująca stan R. Dla H1 byłby on 0, dla H2 1 przy przyjętej lokalizacji utraty na końcowej gałęzi B. Takiego śladu jednak nie ma w tabeli.

**B5.** Historia H3: O → P, podział na AC i BD; na AC dodaj R, następnie dodaj Q na końcu A i niezależnie na końcu B. A ma P,R,Q; C P,R; B P,Q; D P. Tabela jest identyczna, ale wspólne rozgałęzienie A i B nie leży teraz na wspólnej gałęzi Q. W H1 A i B mają wspólny odcinek AB po P, w H3 rozdzielają się wcześniej na AC/BD. Również w H3 Q może mieć dwa zdarzenia; preferencja prostszego zapisu nie rozróżni H1 i H3 przy identycznym koszcie.

**B6.** Poprawne zdanie: „Przy ustalonych stanach A–D nie istnieje historia zgodna z pojedynczym przyrostem każdego znaku, brakiem utraty i jednym drzewem o korzeniu bez znaków”. Stwierdzenie „R musiał pojawić się dwa razy” mija się z zakresem danych, bo H2 ma jedno pojawienie R, a H3 też ma jedno pojawienie R. Pytanie o to, które założenie należy zmienić, pozostaje otwarte.

## C — Nieznane pole jako dwie hipotezy

**C1.** Przy R(B) = 0 nosiciele R to AC. Przy R(B) = 1 są nimi ABC. W żadnej hipotezie nie zmieniamy odczytu A, C ani D. Nieznane pole oznacza dwa możliwe stany, nie brak znaku.

**C2.** Pierwsza hipoteza ma konflikt Q = AB, R = AC (jak B1). W drugiej Q = AB zawiera się w R = ABC. Zbiory zgodne z idealnym modelem są zagnieżdżone. W obu przypadkach P nadal ma wszystkich czterech nosicieli. Zgodność oceniamy na podstawie konkretnego uzupełnienia, nie zamieniając go na obserwację.

**C3.** Dla R(B) = 1 można zbudować O → P, podział na ABC i D, dodanie R na ABC, późniejsze rozdzielenie C oraz AB, dodanie Q na AB. W C pojawia się P,R, w A i B P,Q,R, w D tylko P. Nie wolno odwrócić miejsca Q i R na wspólnym odcinku, ponieważ wówczas C dziedziczyłaby również Q.

**C4.** Stwierdzenie, że R(B) musi wynosić 1, jest wnioskiem warunkowym przy idealnych regułach i pozostałych pewnych polach. W szczególności model H1 lub H2 przy R(B) = 0 odtwarza tabelę, jeśli dopuszczamy odpowiednio niezależne pojawienie lub utratę. Nieznana wartość z archiwum pozostaje nieznana. Uzupełnienie zgodne z modelem nie jest odzyskaniem utraconego odczytu.

**C5.** Przy dwóch nieznanych polach:

| R(B) | R(C) | Nosiciele R | Zgodność z Q = AB |
|---:|---:|---|---|
| 0 | 0 | A | Tak, A zawiera się w AB |
| 0 | 1 | AC | Nie, konflikt |
| 1 | 0 | AB | Tak, równość |
| 1 | 1 | ABC | Tak, AB zawiera się w ABC |

W trzech wariantach można narysować historię idealną, choć miejsca Q i R różnią się. W wariancie AB/AB kolejność ich dodawania przed rozdziałem A/B pozostaje nieznana. Wariant A oznacza, że Q poprzedza R na drodze do A. Wariant ABC oznacza, że R poprzedza Q na drodze do AB.

**C6.** Odpowiedź powinna rozdzielić trzy kategorie: pewne wpisy tabeli, ukryte pola oraz uzupełnienia wyprowadzone przy określonych regułach. Przykład: „Nie znamy dwóch stanów. Trzy wypełnienia są zgodne z modelem idealnym, jedno nie. Bez nowego odczytu lub mocniejszych uzasadnionych założeń nie wybieramy jednego jako faktu”. W innych modelach mogą być możliwe dodatkowe historie.

## D — Zmiana zakresu obserwacji

**D1.** E odłączona przed P, bez własnych przyrostów, ma P = 0, S = 0. Q i R są zerami zgodnie z jej obserwowanymi polami. W tej historii P jest wspólny dla A–D, ale nie dla E.

**D2.** E po P, przed Q/R, bez dalszych przyrostów: P = 1, S = 0. Q i R pozostają zerowe. Obie konstrukcje dają identyczne obserwacje W oraz Q(E)=0 i R(E)=0. Różnią się zakresem wspólnego P. Nie ma informacji, która sama rozstrzyga te dwie historie w pierwszej wersji zadania.

**D3.** Pierwsze zdanie, że P jest wspólne dla A–D, wynika bezpośrednio z tabeli. Drugie, obejmujące E, jest hipotezą. Nie można przekształcić zgodności wszystkich znanych końców w wiedzę o wszystkich niewidocznych końcach. Jeśli ktoś uznał P za „pień”, trzeba wyjaśnić, że opisywał pień w ograniczonej rekonstrukcji przedstawionych kart, a nie wszystkie możliwe karty archiwum.

**D4.** Przy P(E)=1 i jednym przyroście bez utraty E musi być potomkiem miejsca dodania P. Nadal nie znamy układu rozgałęzień bez przyrostu znaków, ich długości ani dokładnych odstępów czasowych. Stan Q(E)=0 i R(E)=0 wyklucza umieszczenie E po jednorazowym dodaniu Q lub R w idealnym modelu, ale nie rozstrzyga każdej możliwej topologii przed tymi zdarzeniami.

**D5.** S = AE, Q = AB. A należy do obu, E tylko do S, B tylko do Q. To konflikt dokładnie tego samego rodzaju co B1. Idealne założenia nie wystarczą; można rozważyć np. niezależne dodania S do A i E albo utratę według innej historii, ale sama tabela nie rozstrzyga. Podobnie jak w B1, nie jest to dowód określonego zdarzenia, jedynie niezgodność danego modelu z określonym zestawem obserwacji.

**D6.** Przykładowy wniosek: „Wspólny P dla A–D został odczytany, a zakres wspólnego P po uwzględnieniu E zależy od ukrytego pola i założeń. Nieobserwowana karta nie jest kartą o zerowych stanach”. Wskazanie ograniczeń nie jest porażką w rekonstrukcji. Jest częścią poprawnego procesu rozumowania o niepełnej historii.

## Rubryka samosprawdzenia

| Kompetencja | Wyjaśniam samodzielnie | Potrzebuję przykładu | Wracam do teorii |
|---|---|---|---|
| Zgodność zbiorów | Wskazuję relację z literami kart | Myli mnie równość i konflikt | Powtarzam W |
| Jedno dodanie vs zbieżność | Buduję H1 i H2 | Znam tylko jeden wariant | Powtarzam B |
| Zmiana założeń | Nazywam dokładną luźniejszą regułę | Nie odróżniam utraty od braku | Rysuję odrębne ślady |
| Nieznane pole | Sprawdzam wszystkie uzupełnienia | Wstawiam zero z przyzwyczajenia | Powtarzam C |
| Zakres historii | Oddzielam obserwowane końce i E | Zakładam brak niewidocznej karty | Powtarzam D |

Uzupełnij osobny [zestaw samosprawdzenia](7_9_praktyka_dziedziczenie_i_zbieznosc_samosprawdzenie.gift), a następnie własnymi słowami wyjaśnij jedną różnicę między zdarzeniem i odczytem, jedno ograniczenie modelu oraz jeden warunkowy wniosek. Nie uzyskujesz tu formalnej oceny ani kwalifikacji.

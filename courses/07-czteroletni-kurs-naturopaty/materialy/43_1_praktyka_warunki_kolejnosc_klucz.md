# 43.1 — Klucz i informacja zwrotna: warunki wspólne i kolejność

Materiał wyłącznie do samodzielnej pracy na fikcyjnych kartach papierowych. Nie jest ocenianiem ani planem czynności związanych z ciałem lub zdrowiem. Porównuj zapisane warunki, potwierdzenia i rzeczywiste znaczenie symboli w obrębie zadania. W razie innej odpowiedzi sprawdź najpierw, czy nie zmieniłeś założeń modelu.

## Stanowisko 1 — Strzałki wyznaczają ograniczenia

| lista | wynik | powód |
|---|---|---|
| L1 | zgodna | wszystkie poprzedniki przed następcami |
| L2 | zgodna | D po B; C po A i B; F po E i D |
| L3 | niezgodna | C przed B, choć B→C |
| L4 | niezgodna | F przed D, choć D→F |
| L5 | zgodna | wszystkie wymagane poprzedniki wcześniej |

Bezpośrednimi poprzednikami F są D i E. Pośrednimi poprzednikami są B przez D, C przez E oraz A i B przez C. Jeżeli zbierzemy w jedną listę wszystkie poprzedniki, dostaniemy A,B,C,D,E; B występuje w niej jednokrotnie, mimo że łączą go z F dwie drogi zależności. A nie jest bezpośrednim poprzednikiem F, ale w pełnej kolejności powinno wystąpić wcześniej, ponieważ A→C→E→F. Dopuszczalna kolejność dodatkowa: A,B,D,C,E,F. Jest inna od pięciu podanych, ale nadal zachowuje wszystkie relacje.

Rozmieszczenie graficzne kart nie stanowi dodatkowej umowy. Zamiana położenia A i B na kartce bez zmiany strzałek nie zmienia decyzji. Nawet jeśli C znajduje się fizycznie bliżej A niż B na diagramie, oba pozostają poprzednikami C. Jeśli podałeś inną poprawną kolejność, zapisz obok każdej strzałki pozycję początku i końca. Wszystkie pozycje początku powinny być mniejsze niż pozycje końca. To jawna kontrola zgodności, która nie wymaga odgrywania czynności. Nie ma powodu preferować porządku alfabetycznego, jeśli zadanie nie zawiera takiego ograniczenia.

## Stanowisko 2 — Logika wspólna i alternatywna

| przypadek | W1: X i Y | W2: co najmniej jedno | W3: dokładnie jedno |
|---|---|---|---|
| P1 | nie | nie | nie |
| P2 | nie | tak | tak |
| P3 | nie | tak | tak |
| P4 | tak | tak | nie |
| wszystkie spełnione | 1 | 3 | 2 |

W1 jest spełniony raz na cztery, W2 trzy razy, W3 dwa razy. Gdy ograniczymy analizę do P1–P3, W2 i W3 dają po dwa pozytywne przypadki, dokładnie P2,P3. Gdy dodamy P4, różnica stanie się widoczna. Wniosek: dwie różne definicje mogą na ograniczonej próbce dawać identyczne odpowiedzi; nie jest to dowód, że są tą samą definicją. W tej tabeli nie ma żadnych pomiarów, wyłącznie określone odpowiedzi logiczne.

P5: X potwierdzone, Y niewiadome. W2 jest rozstrzygnięte pozytywnie, ponieważ X wystarcza do spełnienia warunku „co najmniej jedno”. W1 jest zależne od tego, czy Y okaże się potwierdzone. W3 również jest warunkowe: jeśli Y będzie jawnie niespełnione, wtedy dokładnie jedno; jeśli Y potwierdzone, wtedy oba. To dwa odmienne warunki, które wymagają doprecyzowania Y. Nie wpisuj tam „nie” dla wygody. P2 ma jawny negatywny zapis, więc W1 i W3 rozstrzygnięte. P5 nie ma tej samej informacji, mimo że oba przypadki mają potwierdzone X. Pytanie do autora: „Czy status Y oznacza brak potwierdzenia, czy potwierdzone niespełnienie tego warunku?”. Pytając, nie sugerujemy, że karta Y powinna być zaakceptowana.

## Stanowisko 3 — Warunek a stan własny

Początkowo warunki poprzedzania są spełnione dla R1 i R2 (nie mają poprzedników) oraz R4 (R1 potwierdzone). R3 nie ma pełnego potwierdzenia warunków, ponieważ wymagane R2 jest zaplanowane. R5 wymaga R3, które ma stan rozpoczęte, nie zakończone. R6 ma potwierdzone R4, ale nie ma potwierdzonego R5. Lista gotowości to R1,R2,R4, a lista potwierdzonych zakończeń R1,R4. Te listy nie są identyczne. Brak przypisania poprzednika nie świadczy automatycznie o ukończeniu zadania.

W R3 widnieje rozpoczęcie, mimo że w modelu wymagano wcześniejszego zakończenia R2. To rozbieżność pomiędzy zapisaną regułą i stanami; może dotyczyć zapisu albo przebiegu, nie da się ustalić jej przyczyny z tabeli. Nie przypisujemy winy osobie ani nie dopisujemy potwierdzenia wstecz. Można wskazać R2 i R3 jako karty wymagające wyjaśnienia.

Po potwierdzeniu R2 gotowości odpowiadają R1,R2,R3,R4. Zakończenia odpowiadają R1,R2,R4. R3 ma potwierdzone oba warunki, jednak jego własny stan pozostaje rozpoczęte. R5 nadal czeka na zakończenie R3, a R6 na R5. To nie jest brak możliwości ukończenia pakietu, tylko brak potwierdzenia w danym momencie. Własny komunikat może brzmieć: „Uzupełniono potwierdzenie R2, więc teraz obie przesłanki R3 są udokumentowane. Nie potwierdzono ukończenia R3; dalsze zależności pozostają otwarte”. Nie zmieniamy innych wpisów bez nowego źródła.

## Stanowisko 4 — Zbiory potwierdzeń, nie tylko liczba

| wersja | potwierdzone ID | spełnione warunki C,D,E,F |
|---|---|---|
| X | A,B,D (3) | C,E (2) |
| Y | A,C,D (3) | D (1) |
| X z C potwierdzonym | A,B,C,D (4) | C,D,E (3) |
| Y z B potwierdzonym | A,B,C,D (4) | C,D,E (3) |

W początkowym X potwierdzone A i B spełniają warunek C. B potwierdzone spełnia również warunek E. Warunek D wymaga C, a C jeszcze nie jest potwierdzone. Mimo to D ma własny stan tak, co wymaga wyjaśnienia. F wymaga D i E, ale E nie jest potwierdzone. W Y brakuje B, więc C nie ma pełnego potwierdzenia warunków, mimo że C na liście jest już potwierdzone. D ma potwierdzone C, a F nadal czeka na E. E wymaga B, którego brakuje. Własny stan potwierdzone może być inaczej powiązany z udokumentowaniem poprzedników. Nie rozstrzygamy, czy faktycznie naruszono kolejność, skoro nie mamy zapisów czasowych i nie znamy przyczyny rozbieżności.

Uzupełnienia w obydwu pakietach prowadzą do tych samych czterech ID A,B,C,D. Teraz gotowości warunków są identyczne: C przez A i B, D przez C, E przez B. F pozostaje niewykazane, ponieważ brak E. W pierwotnych listach liczba potwierdzeń była równa, lecz możliwości warunkowe różne. Po właściwych uzupełnieniach równe liczby odpowiadają również równym zbiorom, co potwierdzamy przez wypisanie ID, nie samą arytmetykę. Nadal nie dowodzi to jakości wykonania, zgodności historycznej ani jakiegokolwiek efektu dotyczącego osoby.

## Stanowisko 5 — Cykl i nieokreślona alternatywa

Z1 zawiera cykl A→B→C→A. Gdyby A wystąpiło przed B, B przed C, a C przed A, oznaczałoby to w efekcie że A powinno wystąpić przed samym sobą. Przy naszej ścisłej umowie zakończenie poprzednika przed rozpoczęciem następcy jest to niemożliwe. Nie można stworzyć legalnej pełnej kolejności. Nie wybieramy bez konsultacji strzałki do usunięcia. Komunikat: „Warunki A→B→C→A tworzą cykl w zadaniu. Proszę potwierdzić, które zależności są konieczne i czy któraś ma inne znaczenie”.

W Z2 autor jawnie odwołał jedną relację, więc poprawna kolejność A,B,C,D respektuje wszystkie pozostałe strzałki. Z3 ma poprzednik A zarówno dla B, jak i C. Jeżeli „lub” oznacza co najmniej jeden, potwierdzenie B oraz C spełnia warunek D. Jeżeli oznacza dokładnie jeden, obydwa potwierdzenia nie spełniają warunku. Nie wpisujemy końcowego D=tak jedynie z powodu rozstrzygnięcia warunku poprzedzania. Potrzebna jest odrębna informacja o D. Pytanie: „Czy w Z3 autor dopuszcza oba potwierdzenia razem, czy wymaga dokładnie jednego?”. To przywraca jednoznaczność reguły.

Przykład własnej planszy pięciu kart: A→C, B→C, C→D, C→E. Poprawne kolejności A,B,C,D,E i B,A,C,E,D; błędna A,C,B,D,E. Porównując własne listy, sprawdź każde wymaganie po kolei. Nie wystarczy, że ostatni symbol znajduje się na końcu.

## 📝 Rubryka samodzielnego namysłu

| Obszar | Jeszcze ćwiczę | Potrafię samodzielnie |
|---|---|---|
| P — poprzednik | traktuję położenie na kartce jako warunek | odczytuję jawne strzałki i rozpoznaję cykl |
| W — logika | mylę wszystkie, dowolne i dokładnie jedno | porównuję tabelę czterech przypadków |
| K — kolejność | zakładam jeden dopuszczalny porządek | wykazuję kilka kolejności zgodnych |
| D — dowód | mylę gotowość i zakończenie | osobno notuję warunki i stan własny |
| niepewność | wypełniam brak domysłem | zadaję pytanie do źródła, zostawiam nieustalone |

Bez punktacji ani ocen. Wybierz jeden wiersz do powtórzenia i ułóż nową fikcyjną listę kart do sprawdzenia. Porównaj swoje rozumowanie z [materiałem](43_1_praktyka_warunki_kolejnosc.md) i [samotestem](43_1_praktyka_warunki_kolejnosc_samotest.md). Nie wykorzystuj planszy jako schematu prowadzenia rzeczywistej czynności ruchowej lub zdrowotnej.

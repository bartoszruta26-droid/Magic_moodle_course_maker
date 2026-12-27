# 72.1 — Klucz i rubryka: granica i grupowanie

Nieoceniany klucz do [niemej pracowni](72_1_praktyka_granica_i_grupowanie.md). Wszystkie pola są statycznymi kolumnami na autorskich papierowych diagramach, nie nutami, rytmem, zdarzeniami dźwiękowymi ani jednostkami rzeczywistego czasu. Nie odtwarzamy niczego. Wyniku nie interpretujemy jako terapii ani decyzji dotyczącej zdrowia. Najpierw porównaj własny podział z tabelą, następnie zaznacz, na jakim poziomie popełniono ewentualny błąd. Warto mieć dwie osobne rubryki dla granic grup i granic nadrzędnych.

## A — Hierarchie na identycznej płycie

**A1.** Tabela obejmująca C, D i E:

| Płyta | Kolumny | Prostokąty nadrzędne | Grupy w prostokącie | Kolumny w grupie | Grupy razem |
|---|---:|---:|---:|---:|---:|
| C | 24 | 4 | 3 | 2 | 12 |
| D | 24 | 4 | 2 | 3 | 8 |
| E | 24 | 2 | 4 | 3 | 8 |

Sprawdzenie C: 4 × 3 × 2 = 24. D: 4 × 2 × 3 = 24. E: 2 × 4 × 3 = 24. Każdy rachunek daje tę samą sumę, ale poszczególne mnożniki mają różne znaczenie. Pierwszy to liczba prostokątów nadrzędnych, drugi liczba grup w jednym z nich, trzeci liczba kolumn w grupie. Nie wolno ich zamieniać w opisie tylko dlatego, że wynik mnożenia się nie zmienia.

**A2.** D i E mają po osiem grup w całej płycie. D ma dwie grupy w każdym prostokącie nadrzędnym, E cztery. Jeżeli w katalogu podano tylko liczbę wszystkich grup oraz ich jednakową wielkość, informacja o wyższym podziale nie jest kompletna. Osoba opisująca płytę może zatem poprawnie policzyć osiem grup, a mimo to błędnie odtworzyć nadrzędne prostokąty.

**A3.** W C i D granice wyższego poziomu są po 6, 12, 18. W E występuje jedynie granica po 12. Krawędź po 24 jest końcową krawędzią zewnętrzną. Pytanie „czy mają wspólne granice?” wymaga sprecyzowania, czy chodzi o dokładnie ten sam zbiór, czy o pewną część wspólną. C i D mają identyczne zbiory wewnętrznych granic nadrzędnych; wszystkie trzy mają wspólną granicę po 12.

**A4.** D i E mają na niższym poziomie grupy o wielkości trzy oraz te same pozycje granic po 3, 6, 9, 12, 15, 18 i 21. Same te linie nie rozróżnią D od E. Dopiero oznaczenie, które z tych linii są jednocześnie granicami prostokątów nadrzędnych, pozwala stwierdzić, czy każda nadrzędna część obejmuje dwie czy cztery grupy. Jeśli skryba na odpisie usunie grubość linii lub inną odpowiadającą jej oznakę, nie musi usunąć żadnej niskopoziomowej granicy, a jednak utraci informację o hierarchii.

**A5.** F: 24 kolumny, 2 prostokąty nadrzędne po 12, sześć grup w każdym, dwie kolumny na grupę, 12 grup w całości. F oraz C mają identyczne granice grup o kolejnych parzystych numerach od 2 do 22. Różnią się poziomem wyższym: F ma granicę po 12, C po 6,12,18. Zwłaszcza linia po 6 istnieje w obu, lecz tylko w C jest dodatkowo nadrzędna. Na tym polega różnica między położeniem granicy i przypisaną jej funkcją organizacyjną.

**A6.** Przykład: „Z liczby 24 wiem, jak duża jest płyta w kolumnach. Do odtworzenia hierarchii muszę znać liczbę i wielkość grup oraz pozycje granic prostokątów nadrzędnych”. Rachunek jest analogią struktury metrycznej, nie opisem jakiejkolwiek wykonywanej muzyki. W tym modelu kolumna jest elementem prostokąta, a nie nutą czy zdarzeniem.

## B — Granice wspólne i udokładnienia

**B1.** I na 30 kolumnach ma pięć grup po sześć, granice wewnętrzne po 6,12,18,24. II ma trzy grupy po dziesięć, granice po 10 i 20. Granica końcowa po 30 nie występuje w zbiorze wewnętrznych linii. Gdy policzymy obie krawędzie zewnętrzne, uzyskamy więcej kresek niż wewnętrznych granic: liczba linii i liczba podobszarów nie są równoważne bez ustalenia konwencji.

**B2.** Część wspólna wymienionych zbiorów jest pusta. Zewnętrzna krawędź po 30 wspólna jest obu podziałom, ale nie jest wewnętrzną granicą jednej z grup wyznaczoną pomiędzy kolumnami. Stwierdzenie „mają wspólną krawędź” jest prawdziwe, „mają wspólną wewnętrzną granicę” nie. Taką różnicę warto zapisać nawet wtedy, gdy rysunek wizualnie pokazuje tę samą zewnętrzną ramkę.

**B3.** Nałożone wewnętrzne linie: 6,10,12,18,20,24. Od lewej krawędzi powstają podobszary wielkości 6,4,2,6,2,4,6. Sprawdzenie sumy: 6+4+2+6+2+4+6 = 30. Jest to wspólne udokładnienie w sensie zachowania wszystkich oryginalnych wewnętrznych linii bez dodatkowych. Każdy wynikowy podobszar mieści się w jednej z grup I i jednej z grup II. Nie ma potrzeby dzielić wszystkich podobszarów na najmniejsze jednakowe prostokąty.

**B4.** Wielkości podobszarów w B3 nie są równe. Jednolity podział po dwie kolumny zachowuje wszystkie linie I oraz II, ponieważ ich numery są parzyste. Jednak dodaje też linie np. po 2 i 4, których nie było w żadnym ze schematów. To poprawne bardziej szczegółowe udokładnienie, ale nie minimalne pod względem koniecznych linii. Jeśli celem jest wyłącznie zachowanie istniejących granic, wystarczy dołączyć ich sumę zbiorową; jeśli celem są identyczne najmniejsze prostokąty, potrzebujemy innej reguły.

**B5.** Na 60 kolumnach pierwsza wspólna wewnętrzna granica jest po 30. Wielokrotności sześciu i dziesięciu po raz pierwszy pokrywają się dodatnio na 30, ponieważ 6 = 2 × 3, 10 = 2 × 5 i najmniejsza wspólna wielokrotność to 2 × 3 × 5 = 30. Na 30-kolumnowej płycie było to miejsce zewnętrzne, natomiast na 60-kolumnowej jest wewnętrzne. Nie zmieniono reguł grupowania; zmieniono jedynie zasięg prostokąta. Zjawisko jest przestrzenną własnością podziałów, nie rytmem ani okresem dźwięku.

**B6.** Średnia wielkość grup I i II, czyli (6+10)/2 = 8, nie odtwarza żadnego z obu podziałów. Na trzydziestu kolumnach nie wyznacza nawet całkowitej liczby równych grup bez dodatkowego uzgodnienia ostatniego fragmentu. Zachowanie położeń granic wymaga informacji o dwóch odrębnych strukturach. Podobnie w abstrakcyjnym opisie hierarchii jedna suma nie zawiera informacji o wszystkich poziomach grupowania.

## C — Pieczęć nie jest granicą

**C1.** Granice J: 3,6,9; pieczęcie 1 i 7. Granice K: 2,4,6,8,10; pieczęcie 1 i 7. Granice L: 3,6,9; pieczęcie 3 i 8. Liczby w pierwszej kolumnie tego porównania wskazują pozycje linii po danej kolumnie; w drugiej wskazują same wyróżnione kolumny. Zbieżność liczby, np. pieczęć L przy 3 i granica J po 3, nie sprawia, że stają się tym samym obiektem w legendzie.

**C2.** J i K mają identyczny zbiór pieczęci {1,7}, lecz różne grupowania. W J istnieje granica po 3, której nie ma w K; w K istnieje linia po 2, której nie ma w J. Jeżeli skryba oznaczył pieczęcie jako jedyne widoczne metadane odpisu, obie konstrukcje są możliwe mimo różnicy strukturowej.

**C3.** J i L mają ten sam podział na grupy po trzy. J nosi pieczęcie na 1 i 7, L na 3 i 8. Liczba kolumn oraz położenia granic grup pozostały takie same. Zmiana pieczęci zmienia warstwę wyróżnień dokumentacyjnych, nie musi zmieniać warstwy organizacyjnej. Wynik nie zależy od kolorów stosowanych przy pieczęciach.

**C4.** J: kolumna 1 należy do grupy 1 obejmującej 1–3, kolumna 7 do grupy 3 obejmującej 7–9. K: kolumna 1 należy do grupy 1 (1–2), 7 do grupy 4 (7–8). L: kolumna 3 należy do grupy 1 (1–3), kolumna 8 do grupy 3 (7–9). Ta sama globalna pozycja pieczęci może zatem należeć do różnie ponumerowanej grupy, w zależności od poziomu opisu.

**C5.** J i K są dwiema konstrukcjami zgodnymi z takim odpisem. Brakuje w nim informacji o liniach i legendzie grup. Nie da się wybrać J tylko dlatego, że pieczęć na 7 przypomina początek którejś grupy: w obu modelach ta pozycja ma pieczęć. Trzeba zachować niezależnie strukturę podziału, nie odtwarzać jej z wybranego wyróżnienia powierzchniowego.

**C6.** Poprawny przykład: „Pieczęć jest atrybutem pojedynczej kolumny. Granica oddziela grupy i ma odrębną legendę. Podział nie wynika automatycznie z wykazu pieczęci, ani wykaz pieczęci nie wynika z podziału”. To analogia rozróżnienia dwóch warstw w opisie struktury artystycznej; nie opisujemy żadnego konkretnego akcentowania, rytmu, nagrania czy reakcji człowieka.

## D — Brak wyższego poziomu na wycinku

**D1.** Przy jawnej informacji o grupach po dwie widoczne lokalne kolumny 1–2, 3–4 i 5–6 tworzą trzy pełne grupy. Wynik nie zależy od tego, czy większy oryginał miał sześć, osiem lub dwanaście kolumn w prostokącie nadrzędnym. Znana jest organizacja niższego poziomu w odpisie, a nie zasięg wyższego poziomu.

**D2.** Możliwa konstrukcja pierwsza: pełny prostokąt nadrzędny o sześciu kolumnach, z grupami po dwie, czyli trzema grupami. Wycinek obejmuje cały prostokąt. Na odpisie pozostają linie grup po lokalnych kolumnach 2 i 4, a zewnętrzne linie nie zostały zachowane jako osobne oznaczenia wyższego poziomu. Geometria widocznego środka jest zgodna z zapisem.

**D3.** Prostokąt o ośmiu kolumnach ma cztery grupy po dwie. Wycinek ostatnich sześciu kolumn jest równy oryginalnym kolumnom 3–8. Przed nim brakującą część stanowią dwie kolumny, jedna pełna grupa. Zachowane linie oryginalne po 4 i 6 stają się lokalnymi liniami po 2 i 4. Mimo innej liczby grup nadrzędnych widoczny odpis się nie zmienia.

**D4.** Przykład prostokąta o dwunastu kolumnach: przed wycinkiem dwie kolumny, po nim cztery. Widoczne są oryginalne 3–8. Przed pozostaje jedna pełna grupa, po dwie. Alternatywa: cztery przed, dwie po. W obu przypadkach odpis sześciu kolumn zawiera trzy pełne grupy i identyczne wewnętrzne linie. Nie wymagano symetrii, więc wybór trzy przed i trzy po nie spełniałby podanego warunku pełnych grup po dwie.

**D5.** Dwie linie w wycinku i jawna reguła potwierdzają trzy lokalne grupy po dwie, ale nie pokazują, czy część nadrzędna ma trzy, cztery czy sześć grup. Potrzebne byłyby odrębne granice wyższego poziomu i pozycja wycinka względem kompletnego prostokąta. Jeżeli ktoś poda tylko całkowitą liczbę kolumn odpisu, nadal nie jest to informacja o wielkości oryginału.

**D6.** Przykładowe podsumowanie: „Wiadomo: sześć lokalnych kolumn, dwie wewnętrzne linie i trzy grupy po dwie. Możliwe: wyższy prostokąt sześć, osiem lub dwanaście. Nieustalone: dokładny zasięg oryginalnego nadrzędnego prostokąta oraz początkowa pozycja odpisu”. Każdy z podanych wcześniej przykładów jest konstrukcyjną demonstracją możliwości przy określonych założeniach. Nie dowodzi jedyności. Podsumowanie pozostaje całkowicie nieme.

## Rubryka samosprawdzenia

| Kompetencja | Wyjaśniam samodzielnie | Potrzebuję przykładu | Wracam do teorii |
|---|---|---|---|
| Poziomy hierarchii | Odróżniam liczby na każdym poziomie | Mylę grupy i kolumny | Powtarzam A |
| Granice | Rozdzielam zewnętrzną i wewnętrzną | Łączę zbiory bez sprawdzenia | Powtarzam B |
| Warstwa informacyjna | Znam legendę pieczęci | Każdy znak uznaję za granicę | Powtarzam C |
| Niepełny odpis | Buduję różne zgodne wersje | Wymyślam brakujący poziom | Powtarzam D |
| Zakres analogii | Opisuję podział zamiast wykonania | Mylę diagram z zapisem muzyki | Zachowuję ćwiczenie nieme |

[12 pytań samosprawdzenia](72_1_praktyka_granica_i_grupowanie_samosprawdzenie.gift) stanowi odrębne nieoceniane zadanie. Uczymy się terminologii i rozróżniania struktur, a nie kompetencji do prowadzenia terapii. Nie odtwarzaj żadnej muzyki.

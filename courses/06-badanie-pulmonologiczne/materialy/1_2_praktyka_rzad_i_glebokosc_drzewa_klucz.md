# 1.2 • Klucz samodzielny: rząd i głębokość drzewa

Odpowiedzi są objaśnieniami rachunków dla fikcyjnych papierowych szkiców. Nie są normami ani wynikiem pomiarów. Porównuj zapis połączeń, następnie sposób obliczenia liczby, wreszcie zakres wniosku. Jeżeli nazwy pomocniczych węzłów różnią się od klucza, to nie błąd, pod warunkiem zachowania połączeń. Jeżeli wynik S jest większy od H dla pełnego drzewa, sprawdź obie reguły od końców. W każdej parze podajemy S jako pierwszą, H jako drugą.

## A. Różne połączenia lokalne

**A1.** Końce a–e mają S/H = 1/1. U=(a,b) ma 2/2, V=(U,c) ma 2/3, W=(d,e) ma 2/2. Korzeń R=(V,W) ma 3/4. W V dziecko U ma oba rzędy równe dwa, c ma oba równe jeden, więc w S zachowujemy większy rząd 2, a w H uzyskujemy 3. W R rzędy S dzieci są teraz równe dwa i dwa, lecz ich H to trzy i dwa. Wynik obliczony w dwóch konwencjach jest odmienny. Jeżeli dla R uzyskałeś S równe cztery, prawdopodobnie do rachunku Strahlera użyłeś rzędu H dziecka V zamiast jego rzędu S. Sprawdź najpierw tabelę lokalną.

**A2.** G(R)=0, G(V)=G(W)=1, G(U)=2. Końce a,b są na G=3, c na G=2, d,e na G=2. Minimalna głębokość końców to dwa, maksymalna trzy. Zatem H korzenia wynosi cztery. H U wynosi dwa, mimo że U znajduje się na głębokości dwa; to przypadkowa zgodność wartości, nie definicja. H korzenia nie oznacza czterech krawędzi w najdłuższej drodze, ponieważ końcowi przypisujemy jeden. Na rysunku możesz przejść od R przez V i U do a, oznaczając każdą z trzech krawędzi.

**A3.** S R to 3, S V to 2. Nierówne połączenie w V nie zablokowało możliwości wzrostu rzędu S w innym węźle. V=(U,c) po prostu zachowało S=2; teraz W także ma S=2 i ich równość powoduje wzrost R do 3. Rzędy H dzieci R wynoszą V=3 i W=2, zatem H R wynosi cztery. Tego nie należy przedstawiać jako dwóch pomiarów tego samego parametru. Obie liczby mają odrębne reguły i obie mogą być poprawne.

**A4.** Nowe (f,g) ma S/H=2/2. W połączone z d (1/1) ma 2/3. V nadal ma 2/3, więc R ma 3/4. U i V nie trzeba przeliczać, bo ich dzieci i poddrzewa są identyczne jak wcześniej. Rząd H W wzrósł, lecz H korzenia nie wzrósł, ponieważ maksymalna głębokość całego drzewa już wynosiła trzy. Rozróżnij zmianę lokalną i zmianę podsumowania całego drzewa. Przybyła jedna końcówka netto: przed zmianą końcem było e, po zmianie końcami są f,g.

**A5.** Zmiana (d,e) na (e,d) zamienia rysunkowe położenie dzieci, nie zmienia relacji rodzica z żadnym z nich. G obu nadal wynosi dwa, S/H obu po 1/1. S i H W oraz R pozostają takie same. Nasz formalny model nie rozróżnia uporządkowania lewe–prawe, dlatego inny układ graficzny może reprezentować te same połączenia. Jeśli w innym modelu porządek dzieci niósłby dodatkowe znaczenie, należałoby to określić w legendzie, ale tu takiego znaczenia nie wprowadziliśmy.

**A6.** A przed zmianą: pięć końców, S R=3, H R=4. Po zamianie e na (f,g): sześć końców, S R=3, H R=4. Oba rzędy korzenia pozostają takie same. H W zmienił się z 2 do 3, co nie stanowi jednak ogólnego przelicznika liczby nowych końców. W tym przykładzie dodatkowa końcówka wyrównała głębokości dwóch poddrzew, które wcześniej miały inną długość maksymalnej drogi. Podpis musi wymieniać węzeł, którego numer opisujemy.

## B. Identyczność liczby i nieidentyczność drzewa

**B1.** B1 ma sześć końców i kolejne nawiasy wzdłuż głównego zagnieżdżenia. Pierwsza para ma S/H=2/2. Każdy następny nawias łączy dotychczasowe poddrzewo z nową końcówką, zatem S pozostaje dwa, a H rośnie do sześciu. Korzeń B1 ma 2/6. B2 ma sześć końców, dwa poddrzewa po trzy końce z S/H=2/3, korzeń 3/4. B3 ma pięć końców, poddrzewa o rzędach 2/3 i 2/2, korzeń 3/4. Różnice H−S to kolejno cztery, jeden, jeden. Ta różnica opisuje zgodność dwóch konwencji na tym węźle, a nie odległość geometryczną lub stopień zaburzenia modelu.

**B2.** B1 i B2 mają sześć końców, lecz rzędy korzenia 2/6 i 3/4. Największe głębokości to odpowiednio pięć oraz trzy krawędzie. B1 zawiera długi ciąg nierównych połączeń, B2 kończy się połączeniem dwóch poddrzew o identycznym S. Identyczna liczba końców nie rozstrzyga, jak są pogrupowane. Wymagałaby dodatkowo listy węzłów i połączeń.

**B3.** B2 i B3 mają jednakowe oba rzędy 3/4, lecz różnią się liczbą końców (sześć i pięć). Nie są tym samym formalnym drzewem po przemianowaniu, ponieważ przemianowanie nie zmienia liczby obiektów. Nawet przy dwóch równych podsumowaniach nie otrzymujemy kompletnej informacji o topologii. To konkretny kontrprzykład dla twierdzenia, że znajomość dwóch rzędów wyczerpuje opis struktury drzewa.

**B4.** Przykład to ((a,b),(c,d)). Każda dolna para musi zawierać przynajmniej dwa końce, aby uzyskać S=2, a obie pary spotykają się w korzeniu, który ma S=3. Trzy końce pozwalają zbudować jedynie jedną pełną parę i jeden samotny koniec przy korzeniu (z pominięciem kolejności lewej i prawej); wynik S=2. Zatem cztery końce to minimum. H tego drzewa wynosi trzy, ale nie jest potrzebny do dowodu minimalnej liczby końców dla zadanego S.

**B5.** Do dolnej pary (a,b) dodajemy końcówkę e, tworząc ((a,b),e). Całość to (((a,b),e),(c,d)). Nowy lewy fragment ma S/H=2/3, prawy 2/2, korzeń nadal S=3, H wzrasta do 4. Powiększenie poddrzewa przez połączenie rzędu dwa z rzędem jeden nie wymusiło wzrostu S tego fragmentu; najwyższy rząd H rośnie ze względu na nową najdłuższą drogę. Zapis zachowuje dwa dzieci każdego węzła wewnętrznego, więc nadal mieści się w przyjętym modelu.

**B6.** Poprawnie: „B2 oraz B3 mają rzędy korzenia 3/4, lecz inny układ końców i inną ich liczbę”. Zbyt szeroko: „B2 i B3 są identyczne, ponieważ obie liczby są równe”. Rzędy korzenia nie zawierają listy dzieci, rozmieszczenia rozgałęzień w obu poddrzewach ani liczby końców. Rysunki można porównać dopiero po określeniu cechy, która jest badana. Nie zastępuj rzeczywistej listy połączeń dwoma liczbami.

## C. Zakres widoku

**C1.** J,K,M mają S/H=2/2. L ma 3/3, R ma 3/4. Końców jest sześć, maksymalna głębokość to trzy. Nie należy sumować samych rzędów, aby uzyskać liczbę końców. R ma dziecko L o S=3 i M o S=2, dlatego zachowuje S=3. W H dodaje jeden do maksymalnie trzech, czyli otrzymuje cztery.

**C2.** Widoczne jednoznaczne końce to c,d,e,f. J? to miejsce z niepełną informacją; kreska może prowadzić do zasłoniętego fragmentu. Brak widocznych dzieci nie stanowi dowodu, że ich nie ma. W częściowym widoku K oraz M są oznaczone jako kompletne, dlatego można ustalić ich rzędy, lecz rząd L zależy od nieznanego J?. Odróżnij oznaczenie stanu widoczności od oznaczenia węzła końcowego.

**C3.** Jeśli świadomie zdefiniujemy nowe drzewo, w którym J? to końcówka j o obu rzędach jeden, L ma S/H=2/3, M ma 2/2, R ma 3/4. Choć oba rzędy R są takie same jak w Cpełne, liczba końców zmniejszyła się z sześciu do pięciu i S L zmniejszył się z trzech do dwóch. Wniosek: identyczne podsumowanie korzenia nie potwierdza pełności widoku. W umownie zamkniętym modelu obliczenie jest prawidłowe, ale nie stanowi odkrycia rzeczywistego zasłoniętego fragmentu.

**C4.** J? = (((u,v),w),z) ma cztery końce, rzędy 2/4, bo każde kolejne nierówne połączenie zachowuje S=2 i zwiększa H. K ma 2/2, więc L ma 3/5. M ma 2/2, R ma 3/6. Bez odsłonięcia dzieci lub dodatkowej jednoznacznej informacji o J? nie można ustalić H korzenia. Dwa możliwe zakończenia tego samego widoku dały H równe cztery lub sześć. Nie wybieramy z nich arbitralnie.

**C5.** Symetryczne J? = ((u,v),(w,z)) ma 3/3, K ma 2/2, zatem L ma 3/4, R ma 3/5. C4 i C5 mają taką samą liczbę końców w J?, cztery, a w całym C osiem. Ich rzędy S korzenia są jednakowe, H różne. Wariant C5 ma krótszą maksymalną drogę przez J? niż C4. To dodatkowy dowód, że informacja o liczbie niewidocznych końcówek nie wystarcza do ustalenia obu rzędów.

**C6.** Metryka: „Cwidok: J? niekompletny, K i M kompletne i oba 2/2; S/H całego nieustalone. Czam: j jako umowna końcówka, R=3/4. C4: J nierówne cztery końce, R=3/6. C5: J symetryczne cztery końce, R=3/5”. Ostatnie trzy są obliczalne jedynie jako jawnie zdefiniowane wersje papierowych drzew. Nie przedstawiają dowodu o zasłoniętym fragmencie.

## D. Jednostka zliczania

**D1.** P=2/2, Q=2/3, V=2/4. K i L mają po 2/2, M=3/3, R=3/5. Osiem końców ma 1/1. Maksymalna droga R–V–Q–P–a ma cztery krawędzie. H R wynosi pięć, zgodnie z regułą. Najdłuższy fragment w H nie musi też mieć najwyższego S: V ma H=4 i S=2, M ma H=3 i S=3.

**D2.** Histogram węzłów S: rząd 1 ma osiem węzłów, rząd 2 ma pięć (P,Q,V,K,L), rząd 3 ma dwa (M,R). Razem piętnaście. Zgodność z listą węzłów jest kontrolą kompletności tego zliczenia, lecz nie gwarantuje prawidłowości każdego przypisanego rzędu. Podaj jednoznaczną legendę: liczba węzłów, nie krawędzi ani grup.

**D3.** Sąsiadującymi połączeniami o równych S są V–Q, Q–P i R–M. Pierwsze dwa tworzą jedną ciągłą grupę V,Q,P; trzeci tworzy grupę R,M. Pozostałe K i L pozostają oddzielnymi grupami S=2; końce a–h są oddzielnymi grupami. Histogram grup: osiem S=1, trzy S=2, jedna S=3; łącznie dwanaście grup. Zmiana z piętnastu do dwunastu wynika ze zmiany jednostki, nie z fizycznego usunięcia trzech węzłów.

**D4.** Histogram H: osiem H=1, trzy H=2 (P,K,L), dwa H=3 (Q,M), jeden H=4 (V), jeden H=5 (R). Rozkład różni się od S. Dodanie liczebności obu histogramów dałoby trzydzieści przypisań, lecz nadal istnieje tylko piętnaście węzłów. Są to dwa opisy tego samego zbioru. Możliwe jest ułożenie tabeli z jedną kolumną S i drugą H, przy zachowaniu tego samego identyfikatora węzła.

**D5.** Zmieniła się długość kreski na kartce, nie zmieniły się nawiasy, relacje rodzic–dzieci ani liczba krawędzi każdej drogi. S, H i G pozostają zachowane. Geometria fizycznej prezentacji nie występuje w definicjach tych rzędów. Rysunek z dłuższą kreską nie reprezentuje przez to większego rzędu węzła.

**D6.** „D2: piętnaście węzłów, histogram S 8/5/2. D3: dwanaście ciągłych grup sąsiadujących równorzędnych węzłów, histogram S 8/3/1. To samo kompletne formalne drzewo D, dwie jednostki zliczania. Rzędy nie opisują długości kreski”. Przy porównywaniu histogramów trzeba zatem podać zarówno konwencję rzędu, jak i regułę zliczania. Żadna z tych liczb nie ma znaczenia klinicznego.

## Rubryka samouczenia

| Obszar | Wyjaśniam samodzielnie | Potrzebuję przykładu | Wracam do teorii |
| --- | --- | --- | --- |
| Rząd | S i H liczę niezależnie | Wracam do W | Mylę oba wzory |
| Głębokość | Odróżniam kierunki i korzeń | Prowadzę kreski G | H utożsamiam z G |
| Kompletność | Rozpoznaję J? i jawne warianty | Korzystam z C | Traktuję brak jako koniec |
| Jednostka | Nazywam węzły i grupy | Potrzebuję D3 | Dodaję histogramy jak rozłączne dane |

Nie sumuj samooceny do punktów. Przejdź do samosprawdzenia, zweryfikuj uzasadnienia i wróć do odpowiedniego miejsca w razie pomyłki.

# 🔑 9.4 — Klucz prowadzącego i rubryka papierowego zadania

Materiał dotyczy wyłącznie fikcyjnego katalogu znaków, nie biologii, terapii, osób czy czynności medycznych. Nie wolno przedstawiać zadań jako oceny kompetencji do leczenia ani stosować wyników w praktyce klinicznej. Przed omówieniem odpowiedzi przypomnij, że modelowa rodzina F jest ustalona odrębnie od dopasowania D; S stanowi osobny zapis zdarzenia. W razie użycia materiału w kursie ocena dotyczy wyłącznie poprawności rozumowania. To nie jest oficjalny klucz egzaminacyjny. Uczestnik może uzyskać pełne punkty, stosując inne równoważne sformułowania oraz prawidłowe uzasadnienia. 

## 1. Dopasowanie i rodzina

F = {a1,a2,a3}; R1 wymaga A=1 i B=1; R2 dodatkowo C=0.

| Reguła | D | Rozpoznane z F | Uboczne spoza F | Pominięte z F |
|---|---|---|---|---|
| R1 | a1,a2,a4 | a1,a2 | a4 | a3 |
| R2 | a1,a4 | a1 | a4 | a2,a3 |

R2 nie usuwa a4, ponieważ a4 ma identyczną trójkę cech (1,1,0) jak a1. Obie karty spełniają obie reguły. Rodzina pozostaje identyczna w obu porównaniach. Zmiana wzorca nie jest zmianą rodziny. Karta a3 jest w F mimo niespełnienia R1, a a4 pozostaje spoza F mimo dopasowania. Reguła węższa zmniejszyła zbiór D, ale nie rozwiązała problemu rozpoznania ubocznego a4 i dodatkowo pominęła a2. Nie należy utożsamiać zmniejszenia liczby dopasowań z poprawą we wszystkich aspektach rozróżniania.

Odpowiedź na pytanie o identyczne cechy powinna wskazać a1 i a4. Na podstawie podanej trójki cech nie da się rozróżnić ich względem członkostwa w F. W tej sytuacji nie wolno stworzyć ad hoc etykiety, która rozpoznaje a1 po samym identyfikatorze, i przedstawiać tego jako potwierdzenia poprzedniego wzorca. To nowa reguła używająca innej informacji. Dla tej pracowni wystarczy zauważyć ograniczenie.

**Informacja zwrotna:** jeżeli wpisałeś a3 jako niedocelową dlatego, że nie pasuje, wróć do niezależnego źródła F. Pytanie dotyczy właśnie różnicy między zbiorem, który chcemy rozróżnić, i zbiorem rozpoznanym. Jeśli odrzuciłeś a4 w R2, sprawdź kolejno A, B i C; wszystkie mają wymagane wartości.

## 2. Zmiana cechy czy celu?

Początkowo D3 = {b1,b2}; D4 = {b1,b2,b3,b5}. F2 = {b1,b2}. R3 rozpoznaje dokładnie obie karty F i nie ma w tym katalogu dopasowań ubocznych. R4 również rozpoznaje obie karty docelowe, ale dodatkowo b3 i b5. B4 nie pasuje do żadnej z reguł z powodu C=0. Tu nie występuje pominięcie F w żadnej początkowej regule.

Po zmianie A dla b2 z 1 na 0 przy niezmienionej F2, D3 = {b1}, a D4 = {b1,b2,b3,b5}. Reguła R3 pomija b2, ponieważ wymaga A=1. R4 nie używa A, więc jego wynik dopasowania jest identyczny. Członkostwo b2 w rodzinie nie zostało zmienione.

W odrębnym wariancie powracamy do pierwotnych cech, a F2 ograniczamy do {b1}. D3 pozostaje {b1,b2}, D4 pozostaje {b1,b2,b3,b5}. Zmienia się jednak klasyfikacja b2: teraz jest dopasowaniem ubocznym. W pierwszej wersji R3 nie miała rozpoznania ubocznego względem F2, w drugiej wersji ma b2. Reguła i cechy nie zmieniły się, zmieniła się granica oczekiwanej rodziny. Odpowiedź musi nazwać ten rodzaj zmiany. Nie można twierdzić, że reguła sama uległa zmianie wyłącznie dlatego, że inaczej interpretujemy dopasowany zbiór.

**Informacja zwrotna:** jeśli mieszasz oba warianty, zrób dwie osobne tabele z nagłówkami cecha i rodzina. Zapisz osobno informację, którą zmodyfikowano, oraz dwie pozostałe zmienne, które zachowano. Brak identycznych wniosków nie jest sprzecznością, gdy zmienia się przesłanka.

## 3. Zgodność i nowa karta

W K3 F3 = {c1,c2} i D5 = {c1,c2}. W obrębie tego katalogu zachodzi równość. Karta c3 nie spełnia A, a c4 nie spełnia B. Nie pomijamy w danym modelu żadnej karty z rodziny.

W K3b D5 = {c1,c2,c5}, F3 pozostaje {c1,c2}. C5 jest dodatkowym dopasowaniem, więc równość przestaje zachodzić w rozszerzonej kartotece. Wcześniejszy wniosek pozostaje prawdziwy dla K3. Nie jest prawdziwy bez kwalifikacji dla K3b. Jeśli ktoś pierwotnie twierdził, że reguła nigdy nie rozpoznaje żadnej niedocelowej karty bez określenia zakresu, jego twierdzenie nie było uzasadnione nawet przed rozszerzeniem.

Jeżeli c6 należy do F3, ale ma nieznane B, dla B=0 spełni R5, dla B=1 nie spełni. Dodatkowo wiemy niezależnie o jej przynależności do F3. Nie można wpisać jej definitywnie do D5 bez ustalenia B. W odmiennym wariancie c6 ma A=1 i B=0, lecz członkostwo w F3 nieustalone: potwierdzamy dopasowanie, ale nie wolno sklasyfikować go jako docelowe lub uboczne. Te dwa rodzaje braków odnoszą się do innych informacji.

**Informacja zwrotna:** nie myl nieustalonego B z B=0. Gdy karta spełni wymagane cechy, nadal nie oznacza to automatycznie członkostwa w F. Przy obu brakach odpowiedzi warunkowe są konkretnym i pełnoprawnym rozwiązaniem. Nie trzeba przypisywać prawdopodobieństwa żadnemu wariantowi.

## 4. Dopasowanie i skutek

| ID | W F4 | W D6 | S |
|---|---|---|---|
| d1 | tak | tak | + |
| d2 | tak | tak | − |
| d3 | nie | nie | + |
| d4 | nie | tak | ? |

D6 = {d1,d2,d4}. Rozpoznano obie karty docelowe, a d4 także jest dopasowana pomimo braku członkostwa w F4. Kontrprzykład dla twierdzenia „każdy dopasowany obiekt ma S+” to d2. Kontrprzykład dla „każdy z S+ jest dopasowany” to d3. Znak minus dla d2 nie wynika z dopasowania; został podany osobno. D4 posiada S?, czyli brak rozstrzygnięcia w tej karcie. Nie zastępujemy go dowolnie minusem albo plusem na podstawie innych zmiennych.

Po dodaniu potwierdzonego S+ dla d4 zmienia się wyłącznie osobny wpis S. D6 i F4 są identyczne, zatem d4 nadal jest dopasowaniem ubocznym. Nowy wpis nie wyjaśnia przyczyny. Przykład odpowiedzi: „D4 spełnia R6 i pozostaje spoza rodziny F4. W osobnym zapisie potwierdzono S+, lecz karta nie przypisuje przyczyny tego wpisu”. Nie twierdzimy, że rozpoznanie spowodowało skutek, ani że go wykluczyło; nie ma w modelu reguły powiązania przyczynowego.

## 5. Pełny opis

Dla K1: F = {a1,a2,a3}; R1 wymaga A=1 oraz B=1; D = {a1,a2,a4}; S nie podano w katalogu. Dla K4 przykładowy opis zawiera F4 = {d1,d2}, R6 jak w zadaniu, D6 = {d1,d2,d4}, osobny wykaz znaków S dla każdego identyfikatora. 

Pierwsza błędna wypowiedź myli identyczny wzorzec z członkostwem. A4 ma takie same cechy jak a1, ale z niezależnej rodziny wynika, że należy do innej kategorii. Druga wypowiedź myli zawężenie zbioru z poprawą całego porównania. R2 pomija a2 i nie usuwa a4, zatem nie rozpoznaje całej F, mimo węższego wymagania. Trzecia wypowiedź przypisuje przyczynę wyniku na podstawie współwystąpienia. W d1 podano dopasowanie i S+, ale nie podano mechanizmu wpływu jednego na drugie. Kontrprzykład d2 ponadto pokazuje, że wspólnemu dopasowaniu nie musi towarzyszyć identyczny wpis S.

Własny przykład uczestnika może zawierać e1 i e2 obie o cechach (1,0,1), F = {e1}, R wymaga A=1 i C=1, D = {e1,e2}, S(e1)=− oraz S(e2)=+. Obie karty spełniają regułę, tylko jedna należy do rodziny. Ostatnie zdanie powinno ograniczyć wniosek do naszej fikcyjnej tablicy, ustalonej definicji F i R oraz podanych wpisów S. Nie jest to opis rzeczywistego leku ani organizmu.

## Rubryka oceniania — 12 punktów

- **3 pkt:** poprawny D1/D2, poprawne rozdzielenie dopasowanych docelowych/ubocznych/pominiętych i kontrprzykład a1–a4.
- **3 pkt:** poprawne wyniki początkowe K2, ponowne wyniki po zmianie cechy, odrębny wariant po zmianie rodziny.
- **3 pkt:** poprawna zgodność w K3 oraz ograniczenie po dodaniu c5, odrębne rozstrzygnięcia brakującego B i nieznanego F.
- **3 pkt:** poprawny K4, dwa kontrprzykłady i uzasadniona korekta wypowiedzi w stacji 5 bez przypisywania przyczynowości.

Każde konkretne rozróżnienie zasługuje na osobny punkt. Przy błędnym przyporządkowaniu identyfikatora sprawdź, czy uczestnik mimo tego rozumie rodzaj informacji. Nie wymagaj wyłącznie wskazanego sposobu sformułowania. Nie ustanawiamy progu egzaminu ani nie wprowadzamy ocen do Moodle. GIFT: [12 pytań](../../question-bank/9_4.gift), statycznie zweryfikowane, bez importu. 

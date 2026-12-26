# 7.3 — Klucz i informacja zwrotna: połączenie, kierunek, skrzyżowanie, droga

To rozwiązania samodzielnych, nieocenianych stanowisk logicznych. Żadna część nie przedstawia rzeczywistej anatomii, diagnostyki, terapii lub analizy parametrów biologicznych. Wszystkie strzałki to dozwolone przejścia pomiędzy papierowymi punktami fikcyjnej gry. Zanim porównasz odpowiedź liczbową, sprawdź, czy podajesz tę samą jednostkę i źródłową tabelę.

## Stanowisko 1 — Osiągalność jest skierowana

| Start | sąsiedzi bezpośredni |
|---|---|
| P | Q |
| Q | R, S |
| R | P |
| S | brak |
| T | S |

P może dojść do S przez P→Q→S. S nie może dojść do P, ponieważ w modelu nie ma żadnej strzałki wychodzącej z S; lista osiągalnych punktów różnych od startu jest pusta. T nie może dojść do Q; po T→S nie ma kolejnego kroku, więc jedyny osiągalny punkt poza T to S. R może dojść do S przez R→P→Q→S. Zawrócenie nie jest potrzebne, nawet jeśli w innym miejscu istnieje zamknięta droga. Cykl z P,Q,R to P→Q→R→P, albo jego zapis zaczynający się w Q lub R z zachowaniem tego samego kierunku. Nie powtarzamy go w nieskończoność, aby stworzyć dodatkową prostą drogę do celu.

W odrębnym rysunku T może leżeć bardzo blisko Q, lecz z listy nadal wynika tylko T→S. Jeżeli autor zachował listę strzałek, zmieniła się prezentacja, nie połączenia. Można narysować bardzo długi zakręt od T do S i krótki odcinek P→Q; nie wpłynie to na długość drogi liczoną w krawędziach. Do komunikatu bez grafiki wystarcza lista: „Z P do Q; z Q do R lub S; z R do P; z T do S; z S brak dalszego kroku”. Dzięki temu czytelnik nie musi znać prawej i lewej strony planszy.

Jeśli w odpowiedzi użyłeś strzałki Q→P, porównaj ją z listą wejściową: istnieje P→Q, lecz nie odwrotność. Można dojść pośrednio przez R, ale to dwie krawędzie, nie jedna. Ta różnica między sąsiedztwem i osiągalnością jest kluczowa nawet wtedy, gdy oba punkty w graficznej wersji stykają się etykietami.

## Stanowisko 2 — Dwie umowy skrzyżowania

M1 ma cztery węzły i dwie skierowane krawędzie. P osiąga narożnik S, Q osiąga narożnik R. Nie ma połączenia P→R, ponieważ jedyna dozwolona droga od P kończy się w S. M2 ma pięć węzłów i cztery strzałki. P może przejść do X, następnie do S lub R; Q może zrobić to samo, wybierając jedną z dwóch możliwych strzałek wychodzących z X. Zatem z obu startów osiągalne są oba dolne narożniki. Jedna z dróg P→R to P→X→R. Licząc same narożniki celu, pomijamy X, ponieważ pytanie zawęża zakres, nie dlatego że X jest nieistotny.

Wydania M1 i M2 mogą mieć pozornie identyczny kształt krzyża, ale różnią się znaczeniem. W M1 linie przecinają się graficznie, nie ma zdefiniowanego wspólnego wierzchołka. W M2 dodatkowy punkt X z jawnymi relacjami zmienia dostępne ścieżki. Dopisywanie połówek dwóch przekątnych jako strzałek byłoby wymyśleniem relacji nieprzewidzianych w M1.

M3 nie pozwala rozstrzygnąć, który model jest właściwy. Dwie odpowiedzi warunkowe brzmią: przy umowie M1 P nie dochodzi do R; przy umowie M2 dochodzi przez X. Dobre pytanie: „Czy miejsce przecięcia linii jest węzłem w tabeli autora, a jeśli tak, jakie krawędzie łączą je z pozostałymi punktami?”. To prośba o informację, nie sugestia, aby autor koniecznie przyjął X. Brak danych nie jest równoważny z brakiem połączenia.

## Stanowisko 3 — Wspólna krawędź a wspólny węzeł

| Droga | krawędzie | długość |
|---|---|---:|
| S,A,C,E,T | S→A; A→C; C→E; E→T | 4 |
| S,A,D,E,T | S→A; A→D; D→E; E→T | 4 |
| S,B,C,E,T | S→B; B→C; C→E; E→T | 4 |

Trzy drogi proste. Wspólną krawędzią wszystkich jest tylko E→T. Wspólne węzły to S,E,T. Te zbiory mają inny typ elementów: węzeł jest punktem, krawędź uporządkowaną parą punktów. Nie pisz „węzeł E→T”, ponieważ mieszałoby to dwa pojęcia. C→E występuje w pierwszej i trzeciej drodze, a D→E w drugiej. S→A jest wspólne pierwszej i drugiej, lecz nie trzeciej.

Jeżeli w kopii N2 usuniemy E→T, nie ma już żadnej drogi z S do T — wszystkie poprzednie korzystały z tej krawędzi, a żadna inna strzałka do T nie jest podana. W niezależnej kopii N3 po usunięciu A→D pozostają drogi S,A,C,E,T oraz S,B,C,E,T. Zwróć uwagę, że usunięcie jednej krawędzi nie zawsze daje zmianę o jedną drogę; może dać zmianę o zero, jedną lub więcej, zależnie od struktury modelu. Tu to konkretne porównanie wynika z listy trzech dróg, nie z arbitralnej zasady.

Komunikat: „W N istnieją trzy proste drogi; N2 nie zawiera drogi do T, zaś niezależna wersja N3 zachowuje dwie. Wynik dotyczy wyłącznie relacji na podanych papierowych planszach”. Nie wolno wyprowadzać z liczby dróg informacji o czasie, przepływie lub stanie czegokolwiek fizycznego. Jeśli obliczyłeś zero także dla N3, sprawdź, czy przypadkowo nie wykonałeś obydwu zmian na tej samej kopii. Zadanie prosi o porównanie osobnych wariantów ze wspólnym punktem odniesienia.

## Stanowisko 4 — Długość a suma punktów

| Droga | liczba krawędzi | W1: punkty | W2: punkty |
|---|---:|---:|---:|
| S,A,T | 2 | 4+5=9 | 2+2=4 |
| S,B,C,T | 3 | 2+1+2=5 | 2+1+2=5 |

Pierwsza droga ma mniej krawędzi we wszystkich wydaniach. Druga ma mniej punktów w W1, natomiast pierwsza ma mniej punktów w W2. W obu wydaniach lista relacji jest identyczna. Wniosek o topologii: „S,A,T ma dwa kroki, a S,B,C,T trzy; zmiana punktów nie zmieniła sąsiedztwa”. Wniosek o miarze: „W W1 droga trzystrzałkowa ma 5 punktów wobec 9; w W2 dwustrzałkowa ma 4 wobec 5”. Termin „najkrótsza” jest wieloznaczny, jeżeli nie wskażemy miary.

Przykładowe własne wagi: dla S→A 3 i A→T 4, dla S→B 2, B→C 2, C→T 3. Obie sumy wynoszą 7, ale listy strzałek pozostają różne. Nie jest to dowód, że są to równoważne drogi w każdym innym sensie. Jeśli zadanie dotyczyłoby liczby kroków, nadal odpowiedzi to 2 i 3. Gdyby pojawiły się dodatkowe miary, konieczne byłoby wskazanie ich definicji, zamiast zakładać, że istniejący wynik opisuje wszystkie.

## Stanowisko 5 — Stan nieustalony nie jest wynikiem ujemnym

W U1 potwierdzona jest S→A→T. Druga droga nie jest potwierdzona, ale nie jest też wykluczona przez „?”. Nie możemy uczciwie napisać „dokładnie jedna droga w pełnym modelu”, gdyż nie znamy końca strzałki C. Jeżeli deklarujemy dodatkowe założenie, że nieznany wiersz dotyczy jednej strzałki wychodzącej z C i nie ma innych niewidocznych relacji, możliwe są w szczególności jedna lub dwie proste drogi do T. Nie jest to fizyczna niepewność, tylko niewiedza o liście relacji w grze.

U2 ma dwie proste drogi: S,A,T oraz S,B,C,T. U3 ma nadal tylko S,A,T. Strzałki S→B→C→S tworzą cykl, ale przejście do T po powrocie do S wymagałoby powtórzenia S. Nie spełnia to uzgodnionej definicji drogi prostej. Jeżeli zmienilibyśmy definicję i liczyli dowolne spacery z powtórzeniami, powstałoby inne zadanie, którego tutaj nie rozwiązujemy.

Przykładowe komunikaty: „U1: potwierdzona jedna droga, drugi wariant nieustalony z powodu nieczytelnej relacji C”; „U2: dwie drogi proste potwierdzone pełną listą”; „U3: jedna droga prosta oraz zamknięty cykl w innej gałęzi”. Pytanie do autora: „Jakiego punktu docelowego dotyczy wiersz C w U1? Czy zapis oznacza relację, brak relacji, czy brak informacji?”. W U4 odwrócono S→B do B→S; ponieważ z S nie ma innej drogi do B ani C, ani B, ani C nie są osiągalne w tym modelu, mimo że C→T istnieje. Jedyna potwierdzona droga to S,A,T.

Własna plansza może mieć S→A→T i S→B→T. Po zmianie S→B na B→S zostaje pierwsza. Jeśli partner twierdzi, że obie nadal istnieją, sprawdźcie wspólnie konwencję zwrotu grotu i potwierdzoną listę strzałek.

## 📝 Rubryka samodzielnego namysłu

| Obszar | Jeszcze ćwiczę | Potrafię samodzielnie |
|---|---|---|
| Węzeł | rozpoznaję punkty tylko wzrokiem | odczytuję ID z listy |
| Kierunek | traktuję połączenie jak dwustronne | respektuję kolejność par |
| Droga | łączę odległe punkty domyślnie | sprawdzam każdy kolejny krok |
| Umowa | przyjmuję każde skrzyżowanie za węzeł | pytam o legendę i relacje |
| Miara | zrównuję punkty i liczbę krawędzi | opisuję oddzielnie miary i wersje |

Wybierz obszar do ponownego ćwiczenia, bez ocen i punktacji. Zamiast uczyć się wyników na pamięć, zmień oznaczenia węzłów i powtórz zadanie na własnym neutralnym modelu. Wróć do [materiału](7_3_praktyka_drogi_kierunek.md), a następnie przejdź do [samotestu](7_3_praktyka_drogi_kierunek_samotest.md).

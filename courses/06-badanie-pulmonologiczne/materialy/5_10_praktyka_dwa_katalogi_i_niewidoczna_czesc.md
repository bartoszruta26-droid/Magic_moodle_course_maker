# 5.10. Dwa katalogi i niewidoczna część kolekcji 🔎

**Samodzielny materiał formujący, nieoceniany.** Powiązanie z tematem [5.10 Integracja wyników diagnostycznych](../5_10_integracja_wynikow_diagnostycznych.md) dotyczy wyłącznie rozumowania o niekompletnych informacjach. Wszystkie liczby, oznaczenia, katalogi i przedmioty poniżej są samodzielnie wymyślonymi papierowymi obiektami. Nie reprezentują ludzi, zwierząt, badań, wyników medycznych ani rzeczywistych zbiorów. Nie stosuj modelu do decyzji dotyczących zdrowia.

## 1. Cel i przygotowanie

Po tym warsztacie potrafisz rozdzielić trzy bardzo różne wielkości: policzoną liczbę kart, które naprawdę znalazły się na którejś liście; liczbę wszystkich kart w fikcyjnej zamkniętej kolekcji, której nie widzisz; oraz oszacowanie drugiej wielkości przy jawnie przyjętym modelu. Rozpoznasz także sytuację, kiedy prosty iloraz nie jest określony lub kiedy daje liczbowo sensowny wynik bez uzasadnienia przyjętych założeń. Nie będziesz zastępować brakującego polecenia domysłem.

Przygotuj kartkę i ołówek. Wpisuj osobno oznaczenie katalogu A, katalogu B i numer wersji planszy. Nie potrzebujesz losowania prawdziwych przedmiotów: kompletne zestawy danych do ćwiczeń są podane. Przeczytaj rozwiązany przykład, zakryj klucz, rozwiąż cztery stacje. W każdej stacji zaznacz literą O to, co wynika wprost z dostarczonych list, literą M to, co jest wynikiem modelu, oraz Z założenia, które trzeba było przyjąć. Zapisz odpowiedź także słowami, nie tylko liczbą. Cel nie polega na jak najszybszym dzieleniu, lecz na trafnym określeniu, czym jest otrzymana wartość.

## 2. Teoria w czterech pytaniach

### Co zostało zaobserwowane?

Każda karta ma w grze jeden trwały symbol. Dwie listy mogą wymieniać tę samą kartę, ale wystąpienie symbolu na drugiej liście nie tworzy drugiej karty. Niech a oznacza liczbę różnych symboli A, b liczbę różnych symboli B, a m liczbę symboli wspólnych. Wtedy liczba rzeczywiście wymienionych symboli U wynosi a+b−m. Tożsamość zbiorowa nie potrzebuje losowości. Działa nawet wtedy, gdy katalogi wykonano według bardzo podobnych reguł. Wymaga jedynie poprawnego ustalenia, które wpisy oznaczają te same karty, i tej samej definicji obiektu.

| Pole tablicy | Liczba | Status |
|---|---:|---|
| Tylko A | a−m | obserwowane z list |
| Tylko B | b−m | obserwowane z list |
| A i B | m | obserwowane z list |
| Ani A, ani B | x | niewidoczne |
| Cały zamknięty zbiór | N=U+x | nieznany bez dodatkowej informacji |

Z samej tablicy wynika jedynie, że N jest całkowite i co najmniej tak duże jak U. Można dopisać do hipotetycznej koperty dowolną liczbę nowych kart, które nie trafiają na żadną listę, i zachować wszystkie dotychczasowe wpisy. Oznacza to, że samo naliczenie wspólnych symboli nie odsłania brakującej czwartej komórki.

### Skąd bierze się iloraz?

Jeżeli gra mówi wyraźnie, że obie listy to niezależnie wybrane, jednakowo dostępne podzbiory z tej samej niezmiennej kolekcji N kart i ich rozmiary a,b są ustalone, to dla każdej karty z A szansa obecności na B w tym modelu wynosi b/N. Oczekiwana wartość liczby wspólnej wynosi zatem ab/N. W wersji prostego oszacowania Lincoln–Petersena podstawiamy za oczekiwane nakładanie się faktycznie zapisane m. Otrzymujemy modelową wartość N̂=ab/m, o ile m jest dodatnie. Jest to metoda momentów, czyli dopasowanie wartości oczekiwanej do jednego zaobserwowanego wyniku. Nie oznacza, że w każdej osobnej realizacji gry wspólnych kart będzie dokładnie ab/N.

W szczególności oczekiwanie ilorazu nie musi być ilorazem oczekiwań. Nawet przy spełnionych założeniach prosta estymacja może mieć obciążenie i znaczną zmienność. Nie naprawiamy tego przemianowaniem oszacowania na prawdziwą liczbę, nie dodajemy arbitralnej stałej do mianownika. W literaturze istnieją inne estymatory, ale to ćwiczenie świadomie sprawdza jedną metodę i granicę jej stosowalności.

### Co oznacza małe przecięcie?

Przy ustalonych a,b mniejsze dodatnie m daje większą wartość ab/m. To algebraiczna własność ilorazu, a nie dowód, że realna kolekcja musi być większa. Niezależność i jednakowa dostępność to właściwości reguły tworzenia katalogów, nie etykieta przyklejona do dwóch plików. Dwie listy mogą pochodzić od dwóch kopistów, którzy mieli tę samą kartkę pomocniczą. Mogą też powstać według przeciwnych, rozłącznych kryteriów. W obu przypadkach wspólna część będzie się zachowywała inaczej niż w zadanym modelu. Zobaczymy na papierze, że zmiana samej reguły doboru, przy stałej kolekcji N, może zmienić modelowe N̂ w przeciwnych kierunkach.

Jeżeli m=0, proste wyrażenie ab/m nie ma wartości. Nie otrzymujemy nieskończonej liczby kart ani automatycznego dowodu braku drugiego katalogu. Znamy unię a+b, ale nie znamy brakującej komórki. Jeżeli m jest nieodczytane, status jest jeszcze inny: nie znamy nawet dokładnej unii. Należy odróżnić potwierdzone zero od pustego pola na kartce, którego znaczenia autor nie określił.

### Czy da się sprawdzić założenie o pełnej kolekcji?

Nie z trzech samych liczb. Przykładowo 10 kart tylko A, 6 tylko B i 2 wspólne pasują do kolekcji 18, 30 lub 70 kart, jeśli dopuszczamy dowolny mechanizm tworzenia list. Dla każdej większej kolekcji wystarczy, że pozostałe karty nie pojawią się w katalogach. Model może narzucać dodatkową strukturę na tę niewiadomą, ale ta struktura nie jest czwartą bezpośrednią obserwacją. Rozumowanie kontrprzykładem pokaże dokładnie, dlaczego rozdzielenie faktu i modelu jest ważniejsze niż samo zapamiętanie wzoru.

![Dwa katalogi: trzy znane części i zakryta komórka, dopasowanie modelu oraz dwa różne pełne zbiory o identycznych listach](5_10_praktyka_dwa_katalogi_i_niewidoczna_czesc.svg)

```mermaid
flowchart TD
 A["📄 lista A: a"] --> I["✅ część wspólna m"]
 B["📄 lista B: b"] --> I
 I --> U["O: unia a+b−m"]
 U --> X["❓ niewidoczna część x"]
 I --> Z{"m dodatnie i jawny model?"}
 Z -->|tak| M["M: ab/m, nie odczyt"]
 Z -->|nie| L["tylko znane ograniczenia"]
```

Alternatywa tekstowa: z dwóch list obliczamy wspólną część i unię. Niewidoczna część nie jest dana. Iloraz obliczamy osobno tylko dla dodatniej wspólnej części pod jawnym założeniem; w przeciwnym razie pozostajemy przy obserwowanych ograniczeniach.

## 3. Rozwiązany przykład W: plansza z numerami

A zawiera symbole 1,2,3,4,5,6. B zawiera 3,5,7,8,9,10,11,12. Różnych symboli jest odpowiednio sześć i osiem; wspólne są dokładnie 3 i 5. Naliczam najpierw O: m=2, tylko A cztery, tylko B sześć, wspólne dwa. Otrzymuję U=6+8−2=12. Wypisane symbole od 1 do 12 tworzą rzeczywiście pełną unię tych dwóch list, nie pełną kolekcję.

We właściwym modelu losowania M otrzymuję 6·8/2=24. Modelowa liczba kart nieobecnych na żadnej liście to 24−12=12. Sprawdzam rozmiary: 4+2+6+12=24, a porównując udziały, 2/6=8/24. Te dwa ułamki są zgodne, ponieważ oszacowanie zostało tak skonstruowane, nie dlatego, że odczytałem zakrytą kopertę. Przy rzeczywistym w fikcji N=30 oczekiwane m wynosi 48/30=1,6; uzyskanie dokładnie dwóch wspólnych symboli pozostaje możliwe w pojedynczej realizacji. Wynik m=2 nie wyklucza więc N=30.

Jeżeli B zostało wybrane tak, aby celowo ominąć część A, założenie niezależności odpada mimo identycznych symboli. U nadal wynosi 12. W podsumowaniu wpisuję „O: 12 wymienionych kart; M: 24 przy modelu równomiernego niezależnego doboru; Z: brak potwierdzenia pełnej kolekcji”. Osobno zaznaczam, że hipotetyczne N=30 daje niewidoczną część 18. To nie jest poprawka do pierwszego oszacowania, ale przykład alternatywnej kompletacji tej samej obserwacji.

## 4. Stacje praktyczne 📝

### A. Najpierw tożsamość, potem model

A1 w wersji V jest ciągiem K1, K2, K2, K3, K4, K5, K6, K7. B1 zawiera K3, K5, K7, K8, K9, K10, K11, K12, K13. Powtórzenie K2 oznacza ponowny zapis tej samej karty, a nie nową kartę. Wersja V zakłada trwałość oznaczeń. Nikt nie przekazał pełnej listy. Wersja V' wygląda tak samo, ale wydawca przy K7 dopisał, że drugi spis mógł niezależnie nadać ten sam symbol nowej karcie. Tylko w V można automatycznie uznać wszystkie trzy jednakowe oznaczenia za identyczność.

1. Przepisz unikatowe oznaczenia w każdej z list V. Obok każdej wpisz rozmiar liczony jako karty i jako wpisy. Wyjaśnij różnicę między tymi dwiema operacjami w odniesieniu do K2. Nie zastępuj listy nowo wymyślonymi wartościami.
2. Wypisz trzy rozłączne klasy: tylko A, wspólne, tylko B. Zapisz m oraz dokładną unię, sprawdź jej wartość dwoma metodami: przez wzór oraz przez wyliczenie trzech klas. Dlaczego oba sposoby powinny się zgadzać?
3. Oblicz N̂ oraz modelową niewidoczną część przy wyraźnie dodanej hipotezie niezależnego jednorodnego doboru w jednej zamkniętej kolekcji. Wypisz wartości jako O lub M, osobno wymień założenie Z. Wyjaśnij, dlaczego wartość nieobecnych kart jest jedynie implikacją modelu.
4. Porównaj z błędnym rachunkiem wykorzystującym osiem wpisów A zamiast siedmiu kart. Jak zmienił się wynik ilorazu? Co z niezmienioną prawdziwą unią? Wskaż konkretny krok, na którym kopia została błędnie potraktowana jako osobny obiekt.
5. W V' przyjmij dwie jawne alternatywy: wspólne K7 identyczne lub wspólne K7 przypadkowo homonimiczne. Oblicz dla obu możliwości wartości m, U i N̂. Zapisz warunek, bez którego nie wolno wybrać jednej gałęzi za prawdziwą.
6. Przygotuj dwuzdaniowy podpis pod planszą. Pierwsze zdanie ma opisywać wynik pewny dla V. Drugie ma mówić, że przy V' porównywalność oznaczeń warunkuje zarówno unię, jak i iloraz. Nie przypisuj hipotetycznej karcie nowego numeru bez informacji.

### B. Różne nakładanie, te same wielkości list

Pełna fikcyjna koperta P ma dokładnie 24 oznaczone karty G1–G24; ta informacja jest tu jawna tylko po to, aby rozpoznać działanie modelu. Na trzech papierowych planszach A ma zawsze G1–G8, natomiast B ma zawsze 12 różnych kart: B1: G1–G4 i G9–G16; B2: G1–G8 i G9–G12; B3: G1–G2 i G9–G18. Wszystkie trzy przygotowano celowo według z góry wypisanych list, nie są wynikami rzeczywiście przeprowadzonego losowania. Wykorzystaj je jako matematyczny eksperyment myślowy o trzech możliwych wielkościach przecięcia.

1. Dla każdej planszy policz m i U. Ułóż tabelę i sprawdź, czy trzy rozłączne obserwowane komórki sumują się do U. Użyj jednego numeru pełnej koperty P dla wszystkich trzech plansz.
2. Oblicz ilorazy ab/m i porównaj je z jawnym N=24. Który wynik jest dokładnie równy N, które są niżej i wyżej? Czy zgodność pierwszego ilorazu dowodzi, że listę wylosowano?
3. Przy jawnie równomiernym hipotetycznym doborze jaka jest oczekiwana liczba wspólnych kart? Dlaczego oczekiwanie nie zapewnia takiego wyniku w każdym przygotowanym egzemplarzu? Wyjaśnij na przykładzie dwóch plansz.
4. Podaj dla każdej planszy prawdziwą niewidoczną część wynikającą z jawnej kompletnej koperty P oraz modelową z ilorazu. Porównaj przypadek, w którym oba wyniki się zgadzają, i przypadek, gdzie modelowa wartość jest bez sensu jako literalny odczyt, choć rachunek jest poprawny.
5. Wyobraź sobie czwartą planszę B4 z 12 kartami wybranymi wyłącznie z G9–G24. Bez wypisywania konkretnych kart ustal m i U. Co mówi jawna pełna koperta P? Co może powiedzieć iloraz? Zapisz oddzielne zdania, nie używaj symbolu nieskończoności.
6. Napisz porównanie B2 i B3 w formie komunikatu: „przy tym samym N i tych samych rozmiarach list, zmiana ... zmieniła ...”. Uzupełnij także zdaniem wskazującym, że podobny rezultat może powstać przypadkiem w modelu losowym i sam m nie rozpoznaje mechanizmu.

### C. Nieznany rozmiar za zakrytą komórką

Otrzymujesz kartkę z podsumowaniem a=15,b=10,m=5. Nie ma informacji o pełnym zbiorze. Na potrzeby zadania zaprojektowano trzy możliwe dopełnienia: C0 ma 0 kart poza unią, C1 ma 10 kart poza unią, C2 ma 40 kart poza unią. Poniżej znajduje się osobny wariant D, w którym a=15 i b=10 są znane, ale wspólna część nie została odczytana. Symbol „?” nie jest liczbą.

1. Wypełnij cztery komórki tablicy dla C0,C1,C2. Zapisz N każdej koperty, a potem sprawdź, czy ich obserwowane marginesy A oraz B są identyczne. Wymień, co zostało dopisane do każdej w stosunku do C0.
2. Oblicz pojedynczy N̂ dla dostarczonego a,b,m. Wskaż dopełnienie, które pasuje dokładnie do wartości oszacowania. Wyjaśnij, czy zgodność oznacza, że pozostałe dopełnienia są niemożliwe przez samą definicję zbioru.
3. Dla trzech możliwych N oblicz wartość oczekiwaną ab/N przy hipotetycznej regule równomiernej. Nie mieszaj jej z zapisanym m=5. Wyjaśnij, że modelowa równość wartości oczekiwanej i obserwacji jest regułą oszacowania, nie warunkiem, który musi spełniać wynik pojedynczej próby.
4. W wariancie D wyznacz wszystkie dopuszczalne całkowite wartości m wynikające wyłącznie z rozmiarów katalogów. Podaj zakres możliwych unii oraz, osobno, zakres skrajnych wartości prostego ilorazu dla dodatniego m. Co zmienia dopuszczenie m=0?
5. Porównaj dwie karty kontrolne: D0 z wyraźnie zadanym m=0 i D? z nieodczytanym m. Jakie zdania możesz napisać o unii w obu? Czy w obu przypadkach można podać konkretną skończoną liczbę N̂? Zwróć uwagę, że różne przyczyny uniemożliwiają podanie jednej wartości.
6. Sporządź kontrprzykład obrazujący nieidentyfikowalność: podaj dwa różne pełne N oraz cztery komórki dla każdego, które dają te same obserwowane wartości a,b,m. Zakończ zdaniem wyjaśniającym, dlaczego dodatkowa hipoteza lub wiedza o pełnym zbiorze nie jest nową obserwowaną kartą.

### D. Jedna kopia i zmiana obszaru

Katalog A w fikcyjnej wersji W2 zawiera 10 symboli, katalog B zawiera 8, wspólne są 4. W kolejnej kopercie wydawca oferuje trzy różne warianty, niezwiązane ze sobą czasowo: D1 to dosłownie kopia A podpisana jako B; D2 to osobna lista B o rozmiarze 8 i m=4, ale zawężona zasadą wyboru do wcześniej wyróżnionego podzbioru; D3 to osobna lista B o rozmiarze 8, m=4, wybrana według zadanej zasady losowej z tego samego pełnego zbioru co A, przy niezależności obu wyborów. Dla D2 nie podano rozmiaru wyróżnionego podzbioru. Dla D3 nie podano pełnego N.

1. Rozpisz dla W2 a,b,m,U,N̂ przy hipotetycznym modelu, pamiętając, że sama kartka z trzema liczbami nie opisuje sposobu doboru. Podaj znaną dolną granicę N. Oblicz modelową niewidoczną część.
2. Dla D1 napisz odpowiednie nowe b i m, oblicz unię oraz iloraz. Wyjaśnij, dlaczego wynik jest zgodny z liczbą unii, ale nie jest niezależnym oszacowaniem wielkości całego zbioru. Podpis „B” nie wystarcza do otrzymania kolejnej porcji informacji.
3. D2 i D3 mają identyczne trzy liczby. Porównaj status U i N̂ w obu. Zapisz dokładnie, które zdanie o zasadzie doboru jest dostępne w D3, a czego nie wiadomo w D2. Nie obliczaj wielkości wyróżnionego podzbioru z niepodanego mianownika.
4. Zbuduj hipotetyczną kopertę o N=32 dla W2. Wypełnij wszystkie cztery komórki i wskaż, ile kart poza unią musiałaby mieć taka koperta. Pokaż, że nie zmienia to żadnej obserwowanej liczby. Następnie ustal oczekiwane m w modelu przy N=32; porównaj z obserwacją.
5. Przygotuj dwa zdania do korekty: „Na dwóch kartkach widzę cztery wspólne symbole, więc pełna kolekcja ma dokładnie dwadzieścia kart” oraz „Jeżeli wspólnych symboli brak, druga lista jest bezużyteczna”. Zastąp oba zdania takimi, które zachowują informację z obserwacji oraz osobno określają możliwość i ograniczenie modelu.
6. Na zakończenie narysuj małą tablicę O–Z–M dla D3. Zapisz trzy obserwowane komórki, status niewidocznej, konkretne warunki modelu, wartość ilorazu i osobny komentarz do zakresu pewności. Podaj przykład informacji, która faktycznie zamknęłaby nieznaną komórkę bez używania ilorazu: może to być hipotetyczny pełny spis, ale nie podpis na kopii.

## 5. Źródła i materiały uzupełniające

- Penn State STAT 506, [12 Capture-Recapture Sampling](https://online.stat.psu.edu/stat506/Lesson12) — model i jego warianty, EN, dostęp 27.12.2026.
- Brittain i Böhning, [Estimators in capture–recapture studies with two sources](https://www.personal.soton.ac.uk/dab1f10/Brittain_Boehning.pdf), 2009, EN — rozróżnienie estymatorów i problem zerowego przecięcia; ćwiczenie nie implementuje pozostałych metod.
- [Vidéo – La méthode de capture – marquage – recapture](https://ent2d.ac-bordeaux.fr/disciplines/enseignement-scientifique/enseigner/terminale/biodiversite-pnf-enseignement-scientifique-mai-juin-2020/video-la-methode-de-capture-marquage-recapture/), Académie de Bordeaux, 2020, FR, publiczna karta edukacyjna.
- [Capture Recapture](https://www.youtube.com/watch?v=IgYrPnA14tM), Corbettmaths, ok. 2017, EN, materiał szkolny.
- [MA: Método captura-recaptura – Estimador de Perersen (Aragón 2018)](https://www.youtube.com/watch?v=w2ia0D-Z_d8), ByG – Ejercicios de Oposiciones, ok. 2021, ES.

Źródła i metadane odnośników sprawdzono 27.12.2026, filmów nie odtwarzano. Licencji ponownego użycia nagrań nie potwierdzono; podano tylko odnośniki. Nie kopiujemy ich zasobów ani nie przenosimy przykładów dotyczących organizmów na praktykę. Wszystkie tabele, SVG i animacja w pakiecie są własnymi abstrakcyjnymi modelami papierowymi.

## 6. Interaktywny materiał i samosprawdzenie

[Otwórz pakiet H5P](../h5p/5_10_praktyka_dwa_katalogi_i_niewidoczna_czesc.h5p): cztery hotspoty, cztery ręcznie przełączane plansze, oryginalny czteroklatkowy GIF (1,8 s na klatkę, bez zapętlonego odtwarzania), trzy pytania z feedback. Dostępny odpowiednik tekstowy pod animacją oraz powyżej. Pakiet sprawdzono statycznie, bez importu i bez potwierdzenia renderu w Moodle. Nie wymaga oglądania animacji do rozwiązania stacji.

Na końcu przejdź do [osobnego klucza](5_10_praktyka_dwa_katalogi_i_niewidoczna_czesc_klucz.md) i [12 pytań samosprawdzenia](5_10_praktyka_dwa_katalogi_i_niewidoczna_czesc_samosprawdzenie.gift), nie jest to bank oceniania.

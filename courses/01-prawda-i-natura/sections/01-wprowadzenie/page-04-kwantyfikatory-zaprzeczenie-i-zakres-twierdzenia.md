# 🔎 Każdy, niektórzy, nikt: kwantyfikatory i zakres twierdzeń o rzeczywistości

**Plik:** page-04-kwantyfikatory-zaprzeczenie-i-zakres-twierdzenia.md  
**Typ modułu:** page  
**Konwersja:** Markdown → Moodle Page  
**Sekcja:** 01 — Wprowadzenie: Czym jest prawda?  
**Kurs:** Prawda i Natura  
**Czas:** 75–90 minut oraz samodzielna lektura. Opracowanie do recenzji dydaktycznej. Wszystkie dane, osoby, grupy i dokumenty w ćwiczeniach są całkowicie fikcyjne. Nie oceniamy rzeczywistych osób, nie przetwarzamy informacji prywatnych ani nie orzekamy o prawach konkretnych ludzi.

## 1. 🎯 Cele kształcenia

Klasyczna definicja prawdy wiąże poznanie z rzeczywistością. Aby ocenić prawdziwość wypowiedzi, trzeba jednak rozumieć, co dokładnie ona stwierdza. W dotychczasowym materiale poznaliśmy różnicę między prawdziwością zdań a poprawnością rozumowania oraz znaczenie definicji i zakresu pojęcia. Teraz rozwijamy odrębną kompetencję: rozpoznawanie zakresu słów „wszyscy”, „niektórzy”, „żaden”, ich zaprzeczeń oraz kolejności występowania w zdaniach o relacjach. Takie rozróżnienia mają znaczenie nie tylko podczas rozwiązywania zadań logicznych, lecz również w codziennym czytaniu komunikatów i formułowaniu rzetelnej informacji.

Uczestnik potrafi:

- wyznaczyć dziedzinę obiektów i własność, której dotyczy twierdzenie;
- odróżnić twierdzenie ogólne, szczegółowe i ich zaprzeczenia;
- wskazać kontrprzykład wystarczający do obalenia określonej tezy ogólnej;
- odróżnić brak danych od zaobserwowanego wyjątku;
- wyjaśnić znaczenie kolejności kwantyfikatorów w relacji dwuargumentowej;
- przełożyć matematyczny wniosek na czytelny komunikat, który nie przypisuje ludziom nieznanych motywów.

## 2. 📖 Dziedzina i własność

Zwykłe zdanie „Wszystkie wpisy są sprawdzone” wymaga określenia, co należy do grupy wpisów oraz co oznacza sprawdzenie. Może chodzić o wpisy z jednego wydania, całą kolekcję ze wszystkich lat, tylko materiały opublikowane albo materiały przeznaczone do recenzji. Zmiana zbioru zmienia sens twierdzenia, nawet jeśli pozostała część zdania brzmi identycznie.

Wprowadzamy dwa podstawowe oznaczenia: ∀ (dla każdego) i ∃ (istnieje co najmniej jeden). Jeżeli dziedziną D jest zbiór fikcyjnych kart, a P(x) oznacza, że karta x została poddana określonej kontroli, to:

| Zapis | Znaczenie |
|---|---|
| ∀x ∈ D: P(x) | Każdy element dziedziny spełnia warunek P |
| ∃x ∈ D: P(x) | Co najmniej jeden element dziedziny spełnia warunek P |
| ∀x ∈ D: ¬P(x) | Żaden element dziedziny nie spełnia warunku P |
| ∃x ∈ D: ¬P(x) | Co najmniej jeden element dziedziny nie spełnia warunku P |

Symbol ¬ oznacza zaprzeczenie. W zdaniu szczegółowym „niektóre” przyjmujemy na potrzeby klasycznej logiki znaczenie „co najmniej jeden”. Nie wyklucza ono sytuacji, w której wszystkie elementy spełniają dany warunek. W rozmowie potocznej słowo może sugerować, że chodzi o część, lecz nie całość zbioru. Dlatego w raporcie warto używać sformułowania „co najmniej jeden”, jeśli zależy nam na precyzyjnym znaczeniu egzystencjalnym.

W podstawowych ćwiczeniach zakładamy, że dziedzina D jest niepusta. Jeżeli rozważamy predykat S ograniczający tę dziedzinę, np. „jest kartą danego wydania”, zdanie „każda karta danego wydania ma podpis” możemy zapisać jako ∀x (S(x) → P(x)). Zdanie „istnieje karta danego wydania z podpisem” zapisujemy jako ∃x (S(x) ∧ P(x)). W pierwszym przypadku potrzebujemy implikacji, w drugim koniunkcji: karta musi należeć do badanego wydania i mieć podpis. Zamiana spójnika zmienia sens zdania.

## 3. Sprzeczność i przeciwieństwo w tradycji klasycznej

W traktacie O interpretacji, zwłaszcza w rozdziale 7, Arystoteles rozróżnia wypowiedzi ogólne, jednostkowe oraz odmienne sposoby przeciwstawiania stwierdzeń i zaprzeczeń. Rozpoznanie właściwej pary zdań ma znaczenie dla zasady niesprzeczności. Nie wystarczy bowiem, że dwie wypowiedzi powierzchownie wyglądają na przeciwstawne. Trzeba określić dokładnie ich przedmiot i zakres.

Rozważmy zdania „wszystkie karty mają podpis” i „żadna karta nie ma podpisu”. Dla niepustej grupy kart te dwa zdania nie mogą być jednocześnie prawdziwe. Mogą jednak być jednocześnie fałszywe, gdy część kart posiada podpis, a pozostałe nie. Są przeciwne, ale nie są dla siebie dokładnymi zaprzeczeniami.

Zaprzeczeniem zdania „wszystkie karty mają podpis” jest „istnieje co najmniej jedna karta bez podpisu”. Zaprzeczenie „nie wszystkie” nie oznacza „żadna”. Analogicznie zaprzeczeniem zdania „istnieje podpisana karta” jest „żadna karta nie jest podpisana”. Współczesny rachunek kwantyfikatorów opisuje te relacje w sposób symboliczny:

- ¬∀x P(x) jest równoważne ∃x ¬P(x);
- ¬∃x P(x) jest równoważne ∀x ¬P(x).

To sformułowanie dotyczy klasycznej interpretacji logiki. Historia tzw. kwadratu opozycji obejmuje pytania o założenie istnienia elementów danego rodzaju. Jeżeli w rozważanym zbiorze nie ma kart danej klasy, nie można wnioskować o istnieniu podpisanej karty z samego zdania ogólnego. Na przykład „Każda karta z wydania Z ma podpis” może w klasycznym ujęciu implikacyjnym być prawdziwe, jeśli żadnej karty z tego wydania jeszcze nie utworzono. Nie dowodzi to istnienia choćby jednej takiej karty. Nie wprowadzamy tego przypadku jako wymówki w codziennej rozmowie; pokazujemy, dlaczego warto z góry ustalić rzeczywiste istnienie i liczebność opisywanej grupy.

## 4. 🧩 Rozwiązany przykład — fikcyjny katalog „Cztery karty”

Wymyślona redakcja ma cztery karty. Warunek P oznacza obecność podpisu redaktora w chwili kontroli. Nie oznacza jakości, prawdziwości całego opisu ani uprawnienia do publikacji.

| Karta | Stan podpisu |
|---|---|
| A | Potwierdzono obecność |
| B | Potwierdzono obecność |
| C | Potwierdzono brak |
| D | Nie sprawdzono |

**Krok 1 — określenie dziedziny.** D zawiera A, B, C i D. Kwantyfikator ogólny obejmuje wszystkie cztery karty, nie tylko te, które sprawdzono. Jeżeli ograniczymy dziedzinę do kart A, B i C, będzie to inne twierdzenie.

**Krok 2 — znalezienie kontrprzykładu.** Dla twierdzenia „wszystkie karty mają podpis” karta C stanowi wystarczający kontrprzykład. Nie musimy znać stanu D, żeby odrzucić ogólną tezę. Dla twierdzenia „żadna karta nie ma podpisu” wystarczy karta A. Oba zdania ogólne są fałszywe, choć nie znamy pełnego stanu zbioru. Natomiast zdania „istnieje karta podpisana” i „istnieje karta bez podpisu” można już potwierdzić.

**Krok 3 — granice danych.** Załóżmy teraz alternatywną wersję przykładu: C również nie została sprawdzona. Mamy wtedy dwie karty z potwierdzonym podpisem i dwie o nieznanym stanie. Brak danych nie jest kontrprzykładem dla twierdzenia ogólnego; jest powodem, dla którego nie możemy go jeszcze potwierdzić. Nie wpisujemy automatycznie „fałsz” przy P(C) lub P(D), ponieważ nieodczytanie pola nie oznacza braku podpisu.

**Krok 4 — komunikat.** „Sprawdziliśmy trzy z czterech kart. Na dwóch jest podpis, na jednej potwierdzono jego brak. O czwartej brak informacji.” Jest to zdanie bardziej precyzyjne niż „część kart jest wadliwa”, które łączy fakt o jednym polu z ogólną oceną dokumentu. Nie stwierdzamy też, że osoba odpowiedzialna zapomniała podpisać kartę, ponieważ nie znamy przyczyny.

**Krok 5 — zmiana stanu.** Jeśli podpis zostanie dodany później, raport z poprzedniej chwili nie staje się automatycznie kłamstwem. Zdania o faktach mogą odnosić się do określonego czasu. Należy odnotować chwilę obserwacji i późniejszą aktualizację, zamiast usuwać rozróżnienie między historycznym stanem a bieżącym.

## 5. Kolejność kwantyfikatorów: każdy ma kogoś a ktoś obsługuje wszystkich

Rozważmy fikcyjne zadania T1, T2 i T3 oraz osoby A i B. Relacja R(x,y) oznacza, że osoba y może przejrzeć zadanie x w ramach umownie określonych kompetencji. Nie oznacza uprawnienia prawnego ani rzeczywistej decyzji organizacyjnej.

| Zadanie | Osoba A | Osoba B |
|---|---|---|
| T1 | Tak | Nie |
| T2 | Nie | Tak |
| T3 | Tak | Nie |

Zdanie ∀x ∃y R(x,y) jest prawdziwe w tej tabeli: dla każdego zadania istnieje przynajmniej jedna osoba, która może je przejrzeć. Natomiast zdanie ∃y ∀x R(x,y) jest fałszywe: nie ma jednej osoby, która może przejrzeć wszystkie zadania. To konkretna, użyteczna różnica między zapewnieniem dostępności jakiejś osoby dla każdego zadania a zapewnieniem jednej osoby odpowiedzialnej za cały zbiór.

Jeśli raport brzmi „dla każdego zadania znaleziono recenzenta”, nie należy go skracać do „jeden recenzent może sprawdzić wszystko”. Jeżeli natomiast potwierdzono, że jedna określona osoba spełnia warunek dla wszystkich zadań, w tym modelu wynika stąd, że dla każdego z nich istnieje taka osoba. Wnioskowanie jest możliwe tylko w jednym kierunku dla odpowiednio zdefiniowanych zbiorów.

Kolejność kwantyfikatorów zmienia również zakres zaprzeczenia. Zaprzeczenie zdania „dla każdego zadania istnieje recenzent” mówi, że istnieje zadanie, dla którego nie ma żadnego recenzenta. Zaprzeczenie zdania „istnieje recenzent wszystkich zadań” mówi, że każdy recenzent ma przynajmniej jedno zadanie, którego nie może sprawdzić. W tabeli może zatem być za mało osób do obsługi całości przez jednego człowieka, a jednocześnie wszystkie zadania mogą mieć dostępne wsparcie. To nie jest sprzeczność.

## 6. Prawda, odpowiedzialność i godność

W Katechizmie Kościoła Katolickiego 2468 prawdomówność przedstawiono jako cnotę odnoszącą się do działań i wypowiedzi. Punkty 2488–2489 dotyczą granic udostępniania informacji z uwzględnieniem dobra, bezpieczeństwa i prywatności innych. Jest to oficjalne nauczanie moralne, nie twierdzenie o równoważnościach kwantyfikatorów. Nasze ćwiczenia logiczne stanowią narzędzie autorskie, które uczy stosować rozróżnienia w konkretnym przekazie.

Przykład: fikcyjny organizator oświadcza, że „wszyscy uczestnicy zgodzili się z treścią”. Jeżeli ma tylko dane od obecnych w danym dniu, powinien określić zbiór osób i rodzaj odpowiedzi. Nie musi ujawniać prywatnych deklaracji poszczególnych uczestników. Warto rozdzielić prawdziwość twierdzenia, zakres dokumentu i uprawniony zakres publicznego przekazu. Nie każda informacja potrzebna do sprawdzenia zdania musi być publikowana. Nie wolno również wnioskować o wartości osób z samego faktu, że nie spełniają jakiegoś predykatu z tabeli.

## 7. 🧭 Diagram kontroli twierdzeń

~~~mermaid
flowchart TD
 A["Ustal badaną dziedzinę i czas"] --> B["Rozpoznaj warunek oraz kwantyfikatory"]
 B --> C["Sprawdź zakres zaprzeczenia"]
 C --> D["Szukaj kontrprzykładu lub świadka istnienia"]
 D --> E["Oddziel brak danych od zaobserwowanego wyjątku"]
 E --> F["W relacji sprawdź kolejność kwantyfikatorów"]
 F --> G["Zapisz wniosek bez nieuzasadnionych uogólnień"]
~~~

**Alternatywa tekstowa:** Zdefiniować dziedzinę, badaną własność i czas. Rozpoznać, czy twierdzenie dotyczy wszystkich czy co najmniej jednego elementu. Sprawdzić zaprzeczenie. Odróżnić kontrprzykład od niewiedzy, a w relacjach zbadać kolejność zakresów. Sformułować tylko wniosek uzasadniony przez fakty.

## 8. ✍️ Praca własna i klucz

1. Napisz dokładne zaprzeczenie zdania „wszystkie fikcyjne książki mają katalogową sygnaturę”. Wyjaśnij, dlaczego „żadna książka nie ma sygnatury” nie jest jego dokładnym zaprzeczeniem.
2. W zbiorze pięciu kart trzy mają potwierdzony podpis, jedna nie ma podpisu, jednej nie sprawdzono. Oceń oba zdania ogólne „wszystkie” i „żadna”.
3. W zmienionej tabeli trzy karty mają potwierdzony podpis, a dwóch nie sprawdzono. Czy można potwierdzić istnienie karty podpisanej? Czy można potwierdzić, że wszystkie są podpisane?
4. Rozpoznaj różnicę między „każde zadanie ma jakiegoś opiekuna” i „jest opiekun wszystkich zadań”. Stwórz dwuwierszowy kontrprzykład dla wnioskowania od pierwszego do drugiego.
5. Zapisz po jednym zdaniu z kwantyfikatorem ogólnym i szczegółowym, ograniczając dziedzinę do fikcyjnego wydania Z. Wskaż spójnik właściwy dla obu zapisów.
6. Zredaguj komunikat o czterech kartach z przykładu, zaznaczając zakres kontroli, brak danych oraz to, że podpis nie przesądza poprawności całej treści.

**Klucz:** 1. „Co najmniej jedna książka nie ma katalogowej sygnatury”. Żadna znaczy, że każdy element nie spełnia warunku, jest więc silniejszym twierdzeniem dla niepustej dziedziny. 2. Oba zdania ogólne są fałszywe: karta bez podpisu obala pierwsze, podpisana obala drugie. 3. Istnienie podpisanej potwierdzono; ogólnego twierdzenia o wszystkich nie potwierdzono. 4. Zadanie T1 obsługuje wyłącznie A, T2 wyłącznie B. Każde ma opiekuna, ale żadna osoba nie obsługuje obu. 5. ∀x (Z(x) → P(x)) oraz ∃x (Z(x) ∧ P(x)). 6. „Sprawdziono trzy z czterech kart: na dwóch potwierdzono podpis, na jednej brak podpisu; czwartej nie sprawdzono. Kontrola dotyczy wyłącznie podpisu.”

**Rubryka (12 pkt):** 0–2 za każde zadanie. 0 — brak rozróżnienia lub błąd zakresu, 1 — częściowo trafna odpowiedź bez uzasadnienia, 2 — poprawność zapisu i uzasadnienie wraz ze wskazaniem granic danych. Rubryka służy wyłącznie samokontroli i informacji zwrotnej, nie zmienia systemu oceny kursu.

## 9. 🌍 Źródła i materiały wielojęzyczne

- Arystoteles, [O interpretacji, rozdziały 6–7](https://classics.mit.edu/Aristotle/interpretation.1.1.html), klasyczne źródło w przekładzie angielskim, odróżnić historyczne założenia od współczesnej formalizacji.
- [forall x: Calgary, rozdz. 23](https://forallx.openlogicproject.org/bookml/Ch23.html), podręcznik Open Logic Project, współczesna logika pierwszego rzędu.
- Politechnika Warszawska, [Logika matematyczna II](https://pages.mini.pw.edu.pl/~pietrzkowskig/algi/lecture-notes/lecture-notes-02.html), polskie materiały akademickie; Uniwersytet Masaryka, [Predikátová logika CZ](https://www.phil.muni.cz/~raclavsky/teaching/logic/handout_pl.pdf), i Uniwersytet Komeńskiego, [Predikáty, rozdz. 6 SK](https://zona.fmph.uniba.sk/fileadmin/fmfi/sluzby/elektronicke_studijne_materialy/deklarativne_programovanie_CL.pdf), materiały porównawcze dotyczące zapisu logicznego.
- Shanghai Jiao Tong University, [First-order Logic I, ZH](https://basics.sjtu.edu.cn/~yangqizhe/pdf/dm2023w/slides/DMLec4-handout-zh.pdf), materiał uczelniany o kwantyfikatorach.
- [KKK 2468](https://www.vatican.va/content/catechism/en/part_three/section_two/chapter_two/article_8/i_living_in_the_truth.index.html) i [2488–2489](https://www.vatican.va/content/catechism/en/part_three/section_two/chapter_two/article_8/iv_respect_for_the_truth.html), oficjalne nauczanie moralne, nie dowód logiczny.
- [TrevTutor, Semantics: Predicate Logic, YouTube, 26.01.2023](https://www.youtube.com/watch?v=X8natBCRgAg). Materiał edukacyjny, publiczne metadane potwierdzają temat kwantyfikacji i zakresu. Nie odtwarzano filmu, nie potwierdzono praw do powielania; wszystkie zadania można rozwiązać z pomocą tekstowych źródeł.

Temat i dostępność publicznych odsyłaczy sprawdzono 25 grudnia 2026 r. W tym zestawie potwierdzono materiały PL, EN, CZ, SK i ZH; nie potwierdzono publikacji rosyjskojęzycznej. Nie reprodukujemy chronionych przekładów, nagrań ani muzyki. **Synteza:** rzetelny sąd wymaga nie tylko poprawnego pojęcia, lecz także właściwego zakresu i zaprzeczenia. Uznanie kontrprzykładu lub niewiedzy nie jest relatywizmem. Jest częścią odpowiedzialnego odnoszenia wypowiedzi do rzeczywistości.


## 10. 🧩 Pracownia rozszerzona: co najmniej jeden, co najwyżej jeden i dokładnie jeden

W poprzednim rozdziale omawialiśmy kwantyfikator egzystencjalny i ogólny oraz kolejność ich występowania. Teraz uczymy się odróżniać istnienie obiektu od jego jednoznaczności. Zdanie „istnieje karta spełniająca warunek” mówi jedynie, że jest co najmniej jedna. Aby powiedzieć, że karta jest jedyna, trzeba wykazać dodatkową własność: żadna inna odrębna karta nie spełnia tego samego warunku. W praktyce błąd często powstaje wtedy, gdy znalazłszy jeden egzemplarz, autor komunikatu przestaje badać, czy istnieje drugi. Odmienne zadanie polega na zliczaniu wielu wierszy ewidencji, które mogą odnosić się do jednego przedmiotu. W obu przypadkach potrzebne jest właściwe określenie jednostki i zakresu weryfikacji.

W klasycznym rachunku predykatów z identycznością zapis x = y wyraża relację tożsamości przedmiotów. Nie znaczy jedynie, że mają podobne cechy lub taką samą nazwę. Dwa identycznie wyglądające katalogi mogą być dwoma egzemplarzami; ten sam egzemplarz może występować pod kilkoma opisami. W materiałach *forall x: Calgary*, rozdział 26, przedstawiono wykorzystanie identyczności do formalizacji twierdzeń o liczbie rzeczy. To współczesna metoda logiczna, a nie twierdzenie o tym, że człowiek posiada wartość tylko wtedy, gdy jest jedyny w określonym rodzaju. Godność osoby nie jest predykatem do zliczania przydatności ani podstawą rankingu. Wszystkie przykłady poniżej dotyczą fikcyjnych materiałów bibliotecznych, nie realnych dokumentów lub tytułów prawnych.

### 10.1. Trzy warunki i ich zaprzeczenia

Niech P(x) oznacza, że egzemplarz x ma symbol M. Przyjmujemy jednoznacznie ustaloną dziedzinę przedmiotów i zwykłą klasyczną logikę pierwszego rzędu z identycznością.

| Twierdzenie | Zapis | Co wystarczy do potwierdzenia? |
|---|---|---|
| Co najmniej jeden | ∃x P(x) | Jeden rzeczywisty świadek |
| Co najwyżej jeden | ∀x∀y ((P(x) ∧ P(y)) → x = y) | Brak dwóch różnych świadków w ustalonej dziedzinie |
| Dokładnie jeden | ∃x (P(x) ∧ ∀y (P(y) → y = x)) | Istnienie świadka i wykluczenie odrębnego drugiego |

W pierwszym wierszu warunek P może zachodzić dla więcej niż jednego przedmiotu. W drugim może zachodzić dla żadnego. Dlatego nie wolno utożsamiać co najwyżej jednego z istnieniem dokładnie jednego. Ostatni zapis łączy oba wymagania. W skończonym modelu z pełną ewidencją można sprawdzić je przez zliczenie odrębnych obiektów. W szerszej nieznanej dziedzinie zliczenie dotychczas znalezionych przedmiotów nie gwarantuje wyczerpania możliwości.

Zaprzeczenie twierdzenia „dokładnie jeden” obejmuje dwie odrębne możliwości: nie istnieje żaden lub istnieją co najmniej dwa różne spełniające P. Zaprzeczenie nie oznacza zatem wyłącznie braku egzemplarza. Na przykład jeśli odnaleziono dwa różne egzemplarze z symbolem M, to obalono jednoznaczność już teraz, nawet jeżeli zbiór jeszcze nie został sprawdzony w całości. Natomiast przy jednym odnalezionym egzemplarzu i brakujących danych potwierdzono istnienie, nie wyłączność.

### 10.2. 🧪 Przykład rozwiązany: katalog sześciu kart

Pracownia przygotowała fikcyjne etykiety sześciu zapisów o pięciu odrębnych broszurach. Identyfikatory O1–O5 są w tym zadaniu jawnie ustalone. Opis D jest kopią opisu A, nie osobnym egzemplarzem. Warunek P oznacza obecność symbolu M na konkretnym egzemplarzu.

| Karta | ID obiektu | Stan symbolu |
|---|---|---|
| A | O1 | M obecny |
| B | O2 | brak M |
| C | O3 | brak M |
| D | O1 | kopia A |
| E | O4 | brak M |
| F | O5 | nie sprawdzono |

Przeanalizuj oddzielnie dokumenty i obiekty. Na karcie A i jej kopii D widnieje symbol M. Dwa zapisy nie tworzą dwóch przedmiotów. Mamy zatem jednego potwierdzonego świadka O1 oraz jedno odrębne potencjalne miejsce brakującej informacji: O5. Pozostałe trzy obiekty mają potwierdzony brak symbolu.

Wynik: z pewnością istnieje co najmniej jeden egzemplarz z M. Nie wolno jeszcze potwierdzić, że istnieje dokładnie jeden. Jeżeli O5 nie ma symbolu, O1 jest rzeczywiście jedynym w tej dziedzinie. Jeżeli O5 ma symbol, istnieją przynajmniej dwa, a twierdzenie o dokładnie jednym jest fałszywe. Oba warianty są zgodne z początkowym stanem informacji. Nie możemy rozstrzygnąć pomiędzy nimi tylko przez ponowne policzenie kart A–F.

Właściwy komunikat brzmi: „Sprawdzono cztery z pięciu egzemplarzy. Jeden ma potwierdzony symbol M, trzy go nie mają, o jednym brak informacji. Dwa zapisy dotyczą tego samego egzemplarza O1”. Nie pisz „w bibliotece jest jeden dokument tego rodzaju”, skoro dziedzina dotyczy konkretnego zestawu i brak sprawdzenia O5. Nie przypisuj też przyczyny powstania kopii D osobie, która nie została wskazana w opisie.

[Autorska infografika statyczna SVG — istnienie i jednoznaczność](kwantyfikatory-dokladnie-jeden.svg) przedstawia trzy przypadki: zero, jeden lub dwa potwierdzone obiekty, a następnie odrębność sytuacji niepełnych danych. Tekstową alternatywą jest tabela i opis.

### 10.3. Rozwiązanie dodatkowe: identyczność opisu a identyczność rzeczy

Katalog otrzymał dwa zapisy G i H, na których znajduje się taki sam tytuł oraz format broszury. Nie wpisano numeru egzemplarza. Autor twierdzi, że jeden jest kopią drugiego, ponieważ tytuł się powtarza. Taka informacja nie rozstrzyga tożsamości. Możliwe jest, że mamy dwie notatki o jednym egzemplarzu, ale równie możliwe, że mamy dwa egzemplarze tego samego wydania. W odróżnieniu od A i D nie podano wprost wspólnego identyfikatora. Nie wolno liczyć G i H jako jednego albo dwóch przedmiotów bez zaznaczenia nieustalonego powiązania.

To ważna granica praktycznego wnioskowania: równość wartości danej cechy, np. tytułu, nie jest automatycznie tożsamością obiektów. W przyjętej logice, jeśli x = y, oba wyrażenia odnoszą się do tego samego obiektu; jeżeli P(x) i P(y), nie wynika jeszcze x = y. Rozpoznanie właściwego zakresu wypowiedzi jest częścią prawdomówności w komunikacji, nie formalnym przepisem prawa. KKK 2468 omawia prawdomówność w ramach nauczania katolickiego; źródło to nie definiuje relacji matematycznej identyczności.

~~~mermaid
flowchart TD
 A["Ustal dziedzinę i predykat"] --> B["Sprawdź ID rzeczy, nie liczbę zapisów"]
 B --> C{"Ile różnych świadków potwierdzono?"}
 C -->|Dwa lub więcej| D["Dokładnie jeden jest fałszywe"]
 C -->|Jeden| E{"Czy sprawdzono wszystkie obiekty?"}
 E -->|Tak| F["Dokładnie jeden jest prawdziwe"]
 E -->|Nie| G["Istnienie potwierdzone, jednoznaczność nieustalona"]
 C -->|Zero| H{"Czy sprawdzono wszystkie obiekty?"}
 H -->|Tak| I["Dokładnie jeden jest fałszywe"]
 H -->|Nie| J["Istnienie i jednoznaczność nieustalone"]
~~~

**Tekst alternatywny:** sprawdź tożsamość obiektów i świadków warunku. Dwa różne świadki wykluczają dokładnie jeden. Jeden świadek potwierdza jednoznaczność tylko przy pełnym sprawdzeniu dziedziny; przy braku danych potwierdza wyłącznie istnienie. Zero potwierdzonych świadków wyklucza istnienie tylko przy pełnym sprawdzeniu dziedziny.

### 10.4. 📝 Praktyka samodzielna

A. Pięć odrębnych obiektów ma sprawdzony brak symbolu M. Oceń twierdzenia „co najmniej jeden”, „co najwyżej jeden” i „dokładnie jeden”. Wyjaśnij drugie z nich.
B. Dwa różne egzemplarze mają M, trzy nie zostały sprawdzone. Które twierdzenie zostało obalone mimo niepełnej kontroli? Jak opisać liczbę potwierdzonych obiektów?
C. Trzy karty wskazują ten sam obiekt O9. Na każdej potwierdzono M. Nie sprawdzono innych obiektów w dziedzinie. Czy są trzy różne świadki? Zapisz poprawny raport.
D. Wszystkie cztery obiekty mają zweryfikowany status, jedynie O2 spełnia P. Zapisz wniosek w języku potocznym i formalną postać dokładnie jednego.

**Klucz:** A: fałsz, prawda, fałsz. Nie ma dwóch różnych świadków, dlatego co najwyżej jeden jest prawdziwe. B: dokładnie jeden oraz co najwyżej jeden są fałszywe; istnieją co najmniej dwa, ale liczba pełna jest nieznana. C: jeden potwierdzony obiekt, trzy opisy; istnienie potwierdzone, pełna liczebność nieustalona. D: dokładnie jeden obiekt spełnia P, formalnie ∃x (P(x) ∧ ∀y(P(y) → y = x)). Rubryka: 12 pkt, po trzy za rozpoznanie twierdzenia, uzasadnienie i granice danych; orientacyjny cel 10/12. Nie zmieniono systemu ocen.

### 10.5. 🎨 H5P — storyboard interaktywny, nieoperacyjny

Nie odnotowano zweryfikowanego zgodnego bogatego formatu H5P z animacją w sekcji 01. Obecny lokalny QuestionSet/MultiChoice pozwala na samokontrolę tekstową; nie potwierdza obsługi osadzonych animowanych grafik. Planowane Course Presentation lub interaktywny obraz wymagają odrębnej weryfikacji bibliotek. Statyczny SVG istnieje; nie udajemy działającej animacji.

| Ekran / akcja | Progresywne odsłonięcie | Feedback |
|---|---|---|
| 1. Wskaż dziedzinę „obiekty” | Odsłonięcie ID O1–O5 i strzałki kopii D→O1 | „Sześć zapisów, pięć obiektów”. |
| 2. Wybierz „co najmniej jeden” | Odsłonięcie O1 z etykietą M | „Istnienie potwierdzono, ale nie jednoznaczność”. |
| 3. Wybierz status O5 „brak danych” | Pojawia się znak ? i dwa możliwe warianty | „Nie dopisuj faktu bez źródła”. |
| 4. Wybierz wariant O5 bez M albo z M | Odsłonięcie odpowiednio jednej lub dwóch kart M | „Bez M — dokładnie jeden; z M — co najmniej dwa”. |
| 5. Wskaż właściwy komunikat dla danych początkowych | Odsłonięcie pełnego opisu i symbolicznego zapisu | „Jeden potwierdzony, pełna liczba nieustalona”. |

Pięć działań użytkownika, 5 pkt maksimum, cel samokontroli 4/5. Każdy ekran ma tekstowy nagłówek, podpis i komunikat błędu oparty na odpowiednim wierszu tabeli; można wrócić i ponowić próbę. Odsłanianie ma być sterowane przez użytkownika, bez dźwięku, migotania, limitu czasu oraz automatycznego przesuwania. Etykiety nie zależą od koloru. Wersja papierowa: zakryć feedback i przejść po kolei pięć wierszy. Przed realizacją sprawdzić manifest, bibliotekę, klawiaturę, czytnik, tryb ograniczonego ruchu, mobilne zawijanie treści, wynik i reset. Brak importu i testu w Moodle.

### 10.6. 🌍 Źródła i materiały

- [Open Logic Project, forall x: Calgary, Identity](https://forallx.openlogicproject.org/html/Ch26.html), podręcznik akademicki EN.
- [Identity Statements in Predicate Logic, week 15](https://www.zacharyfruhling.com/philosophy-blog/introduction-to-logic-online-course-week-15-identity-statements-in-predicate-logic), Zachary Fruhling, College of Eastern Idaho, 2020 według indeksu, EN, wykłady wideo z logiki.
- [Predicate Logic: Introduction to Identity](https://www.youtube.com/watch?v=j9mXCL5ocIg), 2018 według metadanych, EN; autor niepotwierdzony. Materiał pomocniczy, sprawdzaj logikę z podręcznikiem.
- [Teoria poznania i logika według Arystotelesa — film](https://zpe.gov.pl/a/film-edukacyjny/D15ECW6lD), ZPE, PL, data publikacji nieustalona; kontekst klasycznego rozumowania, nie wykład współczesnej identyczności.
- [Kurs logiki: Krótka historia logiki](https://zpe.gov.pl/a/film-edukacyjny/D1HtyGBjl), prof. Wojciech Sady, ZPE, PL, data publikacji nieustalona; kontekst rozwoju logiki.

Publiczne strony i dostępne metadane zweryfikowano 26.12.2026. Nie odtworzono treści, nie potwierdzono napisów, języka mówionego ani licencji do kopiowania. Nie dołączamy cudzych grafik, filmów, muzyki ani dźwięku. Brak trafnych zweryfikowanych nagrań CZ/SK/RU/ZH nie został zastąpiony fikcją; dodatkowe źródła uczelniane w tych językach znajdują się w sekcji 9. Diagram, infografika i ćwiczenia są autorskie.


## 11. 🔁 Pracownia filozoficzna: konwersja zdań kategorycznych nie jest dowolną zamianą nazw

### 11.1. Dwie operacje, różne warunki

W *Analitykach pierwszych*, I.2 (25a), Arystoteles bada, które zdania zachowują prawdziwość po zamianie dwóch terminów. Rozdział ten poprzedza systematyczny wykład figur sylogizmu. Nie chodzi tu o zaprzeczenie zdania, o zmianę kolejności dwóch zależnych kwantyfikatorów ani o ustalanie znaczenia wyrazu. Chodzi o konkretne przekształcenie twierdzenia kategorycznego: czy z wypowiedzi o klasie S względem klasy P wynika odpowiednia wypowiedź o P względem S?

W historycznej teorii Arystotelesa zdanie ogólne przeczące dopuszcza zamianę terminów w tej samej formie, podobnie zdanie szczegółowe twierdzące. Zdanie ogólne twierdzące można w rozważanym tradycyjnym ujęciu przekształcić w szczegółowe twierdzące z zamienionymi terminami. Szczegółowe przeczące nie ma takiej ogólnej reguły. Rozdział obejmuje także różnice związane z modalnością; tu ograniczamy się do zwykłych wypowiedzi o tym, co zachodzi, bez przypisywania im konieczności lub możliwości.

Zaznaczamy przy tym istotną różnicę między dawną logiką terminów a współczesnym modelem zbiorowym. Jeżeli dopuszczamy pustą klasę S, współczesne zdanie ogólne „Każde S jest P” może być prawdziwe nawet wtedy, gdy żadnego S nie ma. Aby z niego wyprowadzić „Niektóre P są S”, trzeba jawnie ustalić istnienie co najmniej jednego S. Odpowiednie rozważania o założeniach egzystencjalnych w historycznej sylogistyce omawia Stanford Encyclopedia of Philosophy. Przyjęta niżej semantyka skończonych katalogów jest autorskim modelem, nie analizą wszystkich problemów historycznego tekstu.

| Symbol tradycyjny | Pierwotne zdanie o S i P | Próba zamiany |
|---|---|---|
| A | Każde S jest P. | Niektóre P są S — jeśli istnieje S; nie każde P musi być S. |
| E | Żadne S nie jest P. | Żadne P nie jest S — zachowuje prawdziwość. |
| I | Niektóre S są P. | Niektóre P są S — zachowuje prawdziwość. |
| O | Niektóre S nie są P. | Niektóre P nie są S — nie wynika ogólnie. |

Nie będziemy podstawiać do tej tabeli przekonań, grup ludzi, ich godności, praw lub ocen moralnych. KKK 1803–1804 o cnocie odnosi się do innego porządku, a nauczanie Kościoła o osobowej wartości człowieka nie jest wnioskiem z powyższych czterech form. Wszystkie przykłady to zamknięte katalogi symbolicznych papierowych kart.

![Cztery miniaturowe diagramy: A obejmowanie klasy S przez P, E rozłączność, I część wspólna, O element tylko w S; symetria E i I, asymetria A i O.](konwersja-zdan-kategorycznych.svg)

```mermaid
flowchart TD
 Z["📝 Zdanie o S i P"] --> E["E: brak części wspólnej"]
 Z --> I["I: istnieje wspólna karta"]
 Z --> A["A: S zawarte w P"]
 Z --> O["O: istnieje karta tylko w S"]
 E --> R["🔁 Zamiana zachowuje formę"]
 I --> R
 A --> N["Sprawdź istnienie S, wniosek I"]
 O --> K["❌ Brak ogólnej konwersji"]
```

Alternatywa: E i I zachowują formę po zamianie. Przy A jawnie potrzebny jest warunek istnienia S do wniosku szczegółowego; przy O potrzebna byłaby nowa informacja o P poza S.

### 11.2. 🧪 Rozwiązany przykład W — dwie koperty

Zamknięty katalog zawiera cztery karty a, b, c, d. W wersji W1 S = {a}, P = {a,b}; obie pozostałe karty nie należą do żadnej klasy. A jest prawdziwe, ponieważ jedyna karta S należy do P. Zamienione A jest fałszywe, bo b należy wyłącznie do P. Zamienione I jest prawdziwe dzięki wspólnej karcie a. Ten sam katalog dostarcza świadectwa istnienia S, bez którego nie moglibyśmy użyć tej słabszej konwersji A.

W wersji W2 S = {a,b}, P = {a}. O jest prawdziwe dzięki b. Zamienione O jest fałszywe: nie istnieje karta P poza S. To wystarcza do obalenia ogólnej reguły konwersji O. Nie dowodzi jednak, że obydwa zdania O w przeciwnych kierunkach zawsze muszą mieć odmienne wartości. Mogą być oba prawdziwe, jeżeli istnieje osobna karta tylko w każdej klasie. Kontrprzykład wykazuje brak wynikania, a nie powszechną fałszywość wniosku.

Warto zauważyć trzy różne pytania. Czy dany katalog potwierdza twierdzenie? Czy inny katalog z tą samą przesłanką mógłby mu przeczyć? Czy dodatkowa informacja pozwala ograniczyć katalogi do tych, w których wniosek zachodzi? Odpowiedzi wymagają odrębnych racji. Trafienie prawdziwego zdania w konkretnym katalogu nie zmienia jeszcze nieważnej reguły w regułę logiczną.

### 11.3. ✍️ Sześć stacji papierowych

Stosuj zawsze ten sam zamknięty zbiór kart a,b,c,d, chyba że podano inną dziedzinę. Symbol „∅” oznacza jawnie pustą klasę, nie brak danych.

**A. Rozłączność.** S = {a,c}, P = {b}. (1) Ustal E w obu kierunkach. (2) Dodaj d do S; czy zmienia się wniosek? (3) Dodaj a do P; wyjaśnij zmianę wartości pierwotnego i zamienionego E. Nie trzeba liczyć kart poza obiema klasami.

**B. Świadek wspólnej części.** S = {a,b}, P = {b,c}. (1) Podaj jedną kartę będącą świadkiem I. (2) Czy do zamiany terminu trzeba znaleźć drugą kartę? (3) Usuń b z P i sprawdź oba I. Zapisz różnicę między zamianą nazw i zmianą katalogu.

**C. Dwa przypadki A.** S = {a}, P = {a,c}; w innym modelu S = {a}, P = {a}. (1) Sprawdź pierwotne A w obu. (2) Ustal zamienione A i I w obu. (3) Wyjaśnij, dlaczego prawdziwość zamienionego A w drugim modelu nie stanowi dowodu, że konwersja A na A jest ogólnie ważna.

**D. Pusta klasa.** S = ∅, P = {a,b}. (1) Ustal A według współczesnego modelu zbiorowego. (2) Sprawdź zamienione I. (3) Wypisz dodatkową przesłankę potrzebną, aby wnioskowanie A na I było poprawne. Nie traktuj jej jako ukrytego faktu o każdym katalogu.

**E. Brak konwersji O.** S = {a,b}, P = {b}. (1) Wskaż kartę potwierdzającą O. (2) Sprawdź zamienione O. (3) Zmień tylko P tak, by pierwotne i zamienione O były oba prawdziwe; uzasadnij wynik wskazaniem dwóch kart.

**F. Nieznana kolumna.** Redakcja otrzymała pełny katalog S = {a}, lecz zapis P jest niekompletny. Opublikowano zdanie, że a należy do P. (1) Czy to wystarczy do I po zamianie? (2) Czy można z tego ustalić zamienione A? Podaj dwie zgodne kompletne wersje P, o odmiennym wyniku. (3) Co trzeba byłoby jeszcze sprawdzić, aby ocenić zamienione A? Nie dopisuj nazwy brakującej karty do źródła.

### 11.4. ✅ Klucz i samokontrola

A: E/E jest prawdziwe, dodanie d do S niczego nie zmienia, dodanie a do P powoduje fałsz w obu kierunkach. B: wspólna b, ten sam świadek obu I, po usunięciu b z P oba są fałszywe. C: pierwotne A prawdziwe w obu; zamienione A fałszywe w pierwszym i prawdziwe w drugim; I prawdziwe w obu przez a. D: A prawdziwe w przyjętej współczesnej semantyce, I fałszywe; potrzeba niepustości S. E: a świadczy o O, brak karty wyłącznie w P, więc zamienione O fałszywe; P = {b,c} daje w obu kierunkach świadków a i c. F: a jest świadkiem I w obu kierunkach; P = {a} oraz P = {a,b} są zgodne z podaną informacją, ale tylko pierwsze spełnia zamienione A. Potrzeba ustalenia, czy wszystkie karty P należą do S.

Kryterium formacyjne: rozpoznaję formę i kierunek, odróżniam świadka od kontrmodelu, jawnie oznaczam niepustość i nie mylę braku danych z pustą klasą. Przy niepełnym rozwiązaniu wracam do W2 albo stacji D. Nie oceniamy ludzi, ich godności, przekonań ani właściwości psychologicznych.

### 11.5. 🌍 Źródła i interaktywność

- [Arystoteles, Prior Analytics I, rozdz. 2](https://classics.mit.edu/Aristotle/prior.1.i.html), tłum. A.J. Jenkinson, wydanie historyczne, EN, publiczny odczyt. Wersja [SUNY Create, rozdz. 1–7](https://philosophy.pressbooks.sunycreate.cloud/chapter/prior-analytics-book-1-chapters-1-7/). Czytamy reguły konwersji zwykłych zdań.
- [Stanford Encyclopedia of Philosophy: Aristotle's Logic](https://plato.stanford.edu/entries/aristotle-logic/), EN, opracowanie akademickie; kontekst sylogistyki, historyczne założenia i współczesna interpretacja.
- [KKK 1803–1804](https://www.vatican.va/content/catechism/en/part_three/section_one/chapter_one/article_7/i_the_human_virtues.html), oficjalna publikacja, odrębny kontekst moralny.
- [Elliot Polsky, Syllogisms, Premises, and Conversion Rules](https://www.youtube.com/watch?v=0mRL-pa7WUU), Thomistic Philosophy Lectures, EN, około 2020, komentarz do I.1–3.
- [Brad Musil, Logic and Critical Thinking — Lecture 4: Categorical Logic](https://www.youtube.com/watch?v=wOiVFSIXMWI), EN, około 2021, odcinek o konwersji.
- [PHILO-notes, Eduction (Conversion of Propositions)](https://www.youtube.com/watch?v=2U7X_A_VaxU), EN, 22.01.2019, ilustracja tematu.

Publiczne metadane odsyłaczy sprawdzone; licencje, pełne odtwarzanie i prawo do kopii niepotwierdzone. Nie skopiowano żadnego nagrania. [Interaktywna mapa H5P](h5p-01/konwersja-zdan-kategorycznych.h5p) zawiera cztery punkty odkrywania, cztery ręcznie przełączane plansze, autorską niemą animację czterech faz i trzy pytania z feedbackiem. Alternatywa: tabela i rozwiązania. Pakiet sprawdzony statycznie, bez importu do Moodle lub potwierdzenia renderu.


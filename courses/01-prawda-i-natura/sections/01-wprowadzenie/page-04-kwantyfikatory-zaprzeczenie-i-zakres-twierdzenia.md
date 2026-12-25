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

# 5.4. Praktyka formująca: dwie kolejności operacji na zbiorze — otwarcie i domknięcie

🧩 **Moduł 5, powiązanie programowe 5.4.** Niezależne ćwiczenie matematyczne, nieoceniane, bez progu zaliczenia, do samodzielnej pracy. Nie jest to instrukcja przetwarzania obrazów medycznych, przygotowania lub wykonywania badań, użycia urządzeń, wyboru ustawień, analizy rzeczywistych danych czy wnioskowania klinicznego. Nie ma żadnego obrazu medycznego, parametrów urządzenia, danych o osobach ani modelu ciała. Zamiast tego używamy wyłącznie papierowych pasków z fikcyjnymi pozycjami oznaczonymi liczbami całkowitymi. Rozpatrujemy abstrakcyjne działania na zbiorach oraz ich kolejność, nie sposób działania jakiejkolwiek aparatury lub oprogramowania.

**Czas orientacyjny 150 minut**, w tym 105 minut pięciu stacji. Pracuj na jawnych tabelach i listach. Wszystkie umowy są podane w tekście; nie potrzeba żadnych danych zewnętrznych. Skorzystaj następnie z [osobnego klucza](5_4_praktyka_otwarcie_domkniecie_klucz.md) i [12 pytań samosprawdzenia](5_4_praktyka_otwarcie_domkniecie.gift).

## 🎯 Oczekiwane efekty
- Rozumiem, że dwa działania określone na tym samym zbiorze mogą dawać różne rezultaty w zależności od kolejności zastosowania.
- Rozróżniam erozję i dylatację w jawnym modelu zbiorów oraz złożone działania zwane otwarciem i domknięciem.
- Wykazuję na kontrprzykładach, że wynik otwarcia lub domknięcia nie musi określać jedynego wejścia.
- Sprawdzam idempotencję jako własność ponowienia całego działania z tym samym wzorcem, a nie każdej pojedynczej operacji.
- Zachowuję zakres przyjętej dziedziny i informację o granicach widocznego wydruku.

## 1. Umowa matematyczna: pasek liczb całkowitych
W morfologii matematycznej kształt i relacje przestrzenne można analizować metodami teorii zbiorów. Podstawowe działania bywają nazywane erozją i dylatacją. Ich złożenia w dwóch różnych porządkach określa się jako otwarcie i domknięcie. W rzeczywistej analizie obrazów istnieje wiele dalszych definicji, konwencji dotyczących brzegu i rozmaitych reprezentacji. W tym ćwiczeniu nie dobieramy ich do danych, urządzeń ani celu medycznego. Zamiast tego przyjmujemy raz na zawsze prosty model matematyczny z jednowymiarową nieskończoną dziedziną liczb całkowitych. Skończone listy zaznaczonych pozycji są autorskimi papierowymi figurami. Nie ma skali fizycznej ani jednostki pomiarowej.

Niech A będzie zbiorem zaznaczonych pozycji, a B umownym symetrycznym zbiorem przesunięć {-1, 0, 1}. Ustalamy B przed wszystkimi zadaniami i nie odnosimy go do żadnych rzeczywistych wielkości. Dla każdej liczby całkowitej x jej trójka sąsiedzka to x−1, x, x+1. Zapis E(A) oznacza zbiór tych x, dla których wszystkie trzy pozycje należą do A. Zapis D(A) oznacza zbiór tych x, dla których przynajmniej jedna z trójki należy do A. D włącza więc sąsiednie pozycje, E pozostawia jedynie pozycje wraz z całym określonym sąsiedztwem. Ponieważ B obejmuje zero, E(A) jest podzbiorem A, a A jest podzbiorem D(A).

Z tych dwóch działań definiujemy:
- O(A) = D(E(A)), czyli otwarcie: najpierw E, następnie D.
- C(A) = E(D(A)), czyli domknięcie: najpierw D, następnie E.

Zapis funkcji czytamy od wewnątrz: D(E(A)) nie oznacza D wykonywanego jako pierwsze. W tak przyjętej dziedzinie O(A) zawiera się w A, a C(A) zawiera A. Nie należy rozumieć tego jako oceny jakości: w przypadku papierowych ornamentów utrata lub pojawienie się zaznaczonej pozycji jest wyłącznie skutkiem jawnej reguły. Nie da się na tej podstawie rozstrzygać wartości prawdziwego obrazu, wierności rekonstrukcji ani prawdziwości obrazu medycznego.

Właściwość idempotencji oznacza, że powtórzenie całego O na otrzymanym O(A), z tym samym B i dziedziną, nie zmienia już tego zbioru. Analogicznie C(C(A))=C(A). Pojedyncze E i D nie muszą mieć tej właściwości, nie wolno więc zamieniać idempotencji złożenia na twierdzenie o dowolnych powtórzeniach działań składowych. Nie znaczy to też, że kolejne O i C w naprzemiennej kolejności zawsze są równoważne.

| Symbol | Znaczenie w tym ćwiczeniu | Kontrola |
|---|---|---|
| A | zaznaczone pozycje wejściowe | zachowaj pełną listę |
| E | każda z trzech pozycji należy do A | wynik zawiera się w A |
| D | co najmniej jedna z trzech należy do A | A zawiera się w wyniku |
| O | E, a następnie D | O zawiera się w A |
| C | D, a następnie E | C zawiera A |

Utworzenie figury przez O lub C nie oznacza, że jej wygląd jest identyczny z wyglądem innej figury wejściowej. Własności zawierania nie informują samodzielnie o liczbie usuniętych albo dołączonych pozycji. Aby to rozstrzygnąć, zachowujemy pozycje i listy wynikowe. Nie sprowadzamy zadania do miary pokrycia dwóch wcześniej zdefiniowanych masek. Działania budują nowe zbiory z jednego wejścia według jawnie podanej reguły, która nie ma nic wspólnego z oceną kształtu ciała ani rzeczywistym wnioskowaniem diagnostycznym.

## 2. Rozwiązany przykład
A={0,1,2,4,5,7}. Zaznaczone pozycje tworzą ciąg 0,1,2, drugi ciąg 4,5 oraz osobną pozycję 7. E(A) zawiera pozycję 1, ponieważ 0,1,2 wszystkie należą do A. Pozycja 0 nie spełnia warunku, ponieważ −1 nie jest w A; pozycja 2 nie spełnia, bo 3 nie jest w A. Pozycje 4 i 5 nie mają pełnej zaznaczonej trójki. Pozycja 7 także nie. Zatem E(A)={1}. D(E(A))={0,1,2}, czyli O(A) zachowało pierwszy ciąg, nie odtwarza drugiego i osobnej pozycji.

D(A) zawiera wszystkie pozycje od −1 do 8 włącznie. Każda należy do pewnej trójki wokół zaznaczonej pozycji A. Teraz E(D(A)) zawiera 0,1,2,3,4,5,6,7; krańcowe −1 oraz 8 nie mają pełnego sąsiedztwa w D(A). To C(A), które zachowuje wszystkie wejściowe pozycje i dołącza 3 oraz 6.

Druga aplikacja O na O(A): E({0,1,2})={1}, a D({1})={0,1,2}. Wynik bez zmian. Druga aplikacja C na C(A): D({0,...,7})={−1,...,8}, a następnie E daje {0,...,7}. Wynik również bez zmian. Pojedyncze E wykonane na {1} dałoby natomiast zbiór pusty, a nie {1}; jest to konkretny kontrprzykład do błędnego rozszerzenia idempotencji na E.

![Pasek pozycji i oba złożenia](../assets/5_4_praktyka_otwarcie_domkniecie.svg)

Rysunek autorski, matematyczny. Alternatywa tekstowa: wejście 0,1,2,4,5,7; po E jedynie 1, po O 0,1,2; po D wszystkie −1 do 8, po C wszystkie 0 do 7. Górna i dolna ścieżka używają tej samej umowy sąsiedztwa. Żaden wynik nie opisuje rzeczywistego obrazu.

```mermaid
flowchart TD
 A["🔲 Zbiór A"] --> E["E: cała trójka"]
 E --> O["D: O(A)"]
 A --> D["D: co najmniej jedna"]
 D --> C["E: C(A)"]
 O --> OO["Ponów O: ten sam wynik"]
 C --> CC["Ponów C: ten sam wynik"]
```
Alternatywa: obie ścieżki rozpoczynają się tym samym zbiorem, różnią się kolejnością E i D; ponowienie danego złożenia przy niezmiennej umowie zachowuje wynik.

## 🧩 3. Pięć stacji praktycznych

### A. To samo wejście, dwa złożenia (20 minut)
| Karta | Zbiór |
|---|---|
| A1 | {0,1,2,6} |
| A2 | {0,2,4} |
| A3 | {0,1,2,5,6,7} |
| A4 | {0,1,2,6,7,8} |

Dla każdej karty wypisz najpierw E, następnie O; osobno D, następnie C. Przy D zapisuj wszystkie pozycje należące do rozszerzonego zbioru, a nie jedynie nowe pozycje; przy E zapisuj wszystkie pozycje spełniające warunek, nie jedynie usunięte. Zaznacz różnicę między A3 i A4: oba wejścia mają po dwa trzyelementowe ciągi, ale odmienną lukę. Ustal, czy Twoje C uzupełniło lukę, i które pozycje zostały dołączone. Wyjaśnij wynik z definicji E i D, nie przez domysł o kształcie papierowej figury.

Dla A1 pokaż, dlaczego O usuwa osobną pozycję 6, lecz C zachowuje ją. Dla A2 wykaż, że O jest zbiorem pustym, a C może być niepuste. Podaj konkretnie, które elementy nie należały do wejścia, ale należą do C. Dla A4 sprawdź, czy O oraz C są równe wejściu. Odpowiedź powinna zawierać obie operacje pośrednie. Nie interpretuj żadnego wyniku jako wyczyszczenia szumu, polepszenia obrazu albo rzeczywistego działania aparatury. To tylko kombinacje zbiorów całkowitych.

### B. Różne wejścia i identyczny wynik (20 minut)
Wejścia B1={0,1,2,7}, B2={0,1,2,9}, B3={0,2,4}, B4={0,1,2,4}. Oblicz O i C dla wszystkich kart. Porównaj B1 i B2: czy O identyczne? Czy C identyczne? Co to mówi o możliwości odtworzenia wejścia z samego wyniku O? Zaproponuj jeszcze jedną inną kartę z tym samym O, podając jawnie pozycję, której działanie O nie zachowa. Kontrprzykład jest wystarczający do wykazania, że wynik nie identyfikuje w ogólności jednego wejścia, ale nie rozstrzyga właściwości każdego możliwego wejścia.

Następnie porównaj B3 i B4. Sprawdź, czy ich C daje ten sam zbiór, mimo odmiennego O. Wytłumacz, dlaczego znajomość obu wyników dla konkretnej pary może rozróżnić karty, ale nie stanowi dowodu, że para (O, C) w ogólności wystarcza do odtworzenia dowolnego wejścia. Nie rozwiązuj niepostawionego problemu pełnej odwracalności; podaj wyłącznie wniosek wspierany przez konkretne przykłady. Zapisz, jakie informacje warto zachować w papierowej kartotece: wejście, definicję B, kolejność i obie listy pośrednie. Nie usuwaj informacji o odrzuconych pozycjach z pierwotnego zapisu.

### C. Ponowienie i zmiana porządku (20 minut)
Niech C1={0,2,4}. Oblicz O(C1), następnie O(O(C1)). Oblicz C(C1), następnie C(C(C1)). Uważaj na zbieżne oznaczenia: C1 to nazwa wejścia, C(A) to działanie domknięcia. Zapisz obie równości idempotencji dla tej konkretnej karty.

Teraz policz O(C(C1)) oraz C(O(C1)). Kolejność różni się tym razem między całymi działaniami O i C, a nie tylko między E i D. Czy te dwa rezultaty są identyczne? Wyjaśnij na podstawie list, dlaczego idempotencja O i C oddzielnie nie dowodzi ich przemienności. Dla A={0,1,2} porównaj E(A) z E(E(A)), D(A) z D(D(A)). Wskaż jawne różnice i zredaguj samodzielny kontrprzykład do twierdzenia, że każde działanie staje się niezmienne po pierwszym zastosowaniu.

Zaproponuj również niepusty zbiór, dla którego O i C są identyczne z wejściem. Wykaż to, wykonując definicje. Własny rezultat dotyczy ustalonego B, nie wszystkich możliwych umów ani dowolnych danych.

### D. Inny zbiór większy, inna lista (20 minut)
A={1,2}, B0={0,1,2,4}. B0 jest nazwą większego wejścia, nie szablonu B. Wypisz oba działania złożone dla A i B0. Sprawdź, czy O(A) zawiera się w O(B0) i C(A) zawiera się w C(B0). Zaznacz, że zawieranie oznacza tu rzeczywistą relację list pozycji, nie tylko porównanie ich długości.

Dla E i D wyjaśnij jawnie, dlaczego dodanie pozycji do zbioru wejściowego nie odbiera wcześniej spełnionego warunku „cała trójka” ani „co najmniej jedna”. Na tej podstawie uzasadnij, dlaczego złożenie dwóch takich monotonicznych działań zachowuje zawieranie. Nie używaj stwierdzenia, że wszystkie wejścia o większej liczności koniecznie zawierają mniejsze wejście; na przykład {0,1} i {7,8,9} mają różną liczność bez relacji zawierania. Uzasadnienie monotoniczności dotyczy zbiorów rzeczywiście zawartych, nie sortowania według liczebności.

Na końcu rozpatrz dwie listy o jednakowym rozmiarze trzy: {0,1,2} oraz {0,2,4}. Wskaż ich odmienne O i C. Wyprowadź z tego osobny wniosek o różnicy między licznością a rozmieszczeniem. Nie stosuj żadnych progów liczności do klasyfikacji rzeczywistych obrazów.

### E. Widoczny fragment i pełna dziedzina (25 minut)
Wejście A={0,1,2} jest pełnym zbiorem w Z; oglądany wydruk pokazuje tylko pozycje 0,1,2,3. Najpierw oblicz poprawne C(A) w całej dziedzinie, zachowując pozycję −1 w liście pośredniej D(A). Następnie rozpatrz błędny zapis papierowy: po pierwszej operacji przepisano wyłącznie widoczne na wydruku pozycje 0..3 i tę skróconą listę potraktowano jako kompletny zbiór. Oblicz E dla skróconej listy. Zaznacz, który wynik odpowiada pierwotnej definicji, a który innemu ograniczonemu zadaniu.

Czy brak −1 na fizycznym wydruku oznacza, że nie należała do zbioru po D? W naszym modelu nie: to rozróżnienie między zbiorem matematycznym a fragmentem przedstawienia. Nie jest to zalecenie dotyczące żadnego rzeczywistego obrazu. Jeżeli w innym modelu umowa od początku ogranicza dziedzinę, trzeba podać osobną definicję relacji na granicy; nie przenosimy automatycznie uzyskanych tu własności na zmienione warunki.

Na zakończenie przedstaw krótkie uzasadnienie idempotencji O w ustalonym modelu. Podpowiedź: O(A) jest sumą wszystkich trójek sąsiednich, które w całości mieszczą się w A. Każda taka trójka jest również cała w O(A). Ponowne otwarcie nie usuwa żadnej z nich; ponieważ O(O(A)) zawiera się w O(A), uzyskujemy równość. Zapisz dwa kierunki zawierania w pełnych zdaniach. Możesz skorzystać z analogicznego rozumowania przez dopełnienie dla C, ale nie twórz dodatkowej reguły na rzeczywistych danych. Wniosek jest prawdziwy przy przyjętej symetrii B i dziedzinie.

## 4. 📚 Lektury i media
Źródła matematyczne, bez używania ich obrazów lub przykładów aplikacyjnych: [Haralick, Sternberg, Zhuang, Image analysis using mathematical morphology, 1987](https://pubmed.ncbi.nlm.nih.gov/21869411/), artykuł przeglądowy; [University of Auckland, Morphological Image Processing](https://www.cs.auckland.ac.nz/courses/compsci773s1c/lectures/ImageProcessing-html/topic4.htm), definicje złożeń i idempotencja; [TU Delft / ČVUT, Morphology-based Operations](https://cmp.felk.cvut.cz/cmp/courses/dzo/resources/course_ip_tudelft/course/fip-Morpholo.html), formalne własności zbiorowe. Ćwiczenia, symbole i grafiki są wyłącznie autorskie.

Metadane multimediów z wyszukiwania 27.12.2026, bez odtwarzania i bez kopiowania:
- 🇨🇱 [Procesamiento de Imágenes: Operaciones Morfológicas](https://www.youtube.com/watch?v=fn55sMt9vkI), Domingo Mery, Pontificia Universidad Católica de Chile, ok. 2021, ES; data dzienna i licencja niepotwierdzone. Korzystaj wyłącznie z ogólnych definicji matematycznych.
- 🇨🇭 [Image Processing I: Morphological Filtering and Operators](https://graphsearch.epfl.ch/en/lecture/0_9m2terkc), EPFL, materiały wykładowe EN, dokładna data, autorstwo lektora i licencja niepotwierdzone.
- 🇮🇳 [Mathematical Morphology – I](https://www.nptel.ac.in/courses/117105079/lesson/106722), NPTEL, cykl Digital Image Processing, wykład 56:53, EN; dokładna data, autorstwo lektora i licencja niepotwierdzone. Traktuj jako link do definicji, nie instrukcję zastosowania.

[H5P: dwa złożenia działań](../h5p/5_4_praktyka_otwarcie_domkniecie.h5p) zawiera cztery hotspoty, cztery fazy suwaka, opcjonalny jednokrotny autorski GIF, pełny tekst i trzy pytania z feedback. Nie potrzeba animacji do rozwiązania. Pakiet sprawdzony statycznie na lokalnym wzorcu, bez potwierdzenia renderu lub importu w Moodle.

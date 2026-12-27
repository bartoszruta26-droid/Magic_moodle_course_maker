# 3.3 — Zadanie oceniane: charakterystyka Eulera papierowej figury

**Powiązanie z [tematem 3.3](../../3_3_badanie_skory_i_blon_sluzowych.md):** precyzyjne rozróżnianie informacji o kształcie od nieuprawnionego wnioskowania o jego tożsamości. Cel zadania jest wyłącznie matematyczny: liczba połączonych części, liczba zamkniętych pustych obszarów i ich różnica. Wszystkie figury są oryginalnymi papierowymi znakami, nie obrazami medycznymi, skóry ani części ciała. Nie ma badania osoby, rozpoznawania jakiegokolwiek stanu, rzeczywistych pomiarów, progów klinicznych, terapii ani czynności medycznych. Żadna wartość liczbowa nie oznacza korzyści, ryzyka ani oceny zdrowia.

## 🔍 Ustalona konwencja, a nowy cel

Na papierowej kratce wpisujemy X w polach należących do figury i kropkę w polach tła. Konwencja jest narzucona: pola X należą do jednej składowej, gdy można przejść między nimi przez wspólne boki, bez przechodzenia przez tło. Tło ma umownie dostępne również przejścia przez rogi. Nie porównujemy innych konwencji; nie jest to zadanie o doborze sąsiedztwa. Przy kompletnych figurach otoczonych znanym pustym marginesem za otwór uznajemy składową tła, która nie ma połączenia z zewnętrznym tłem przy ustalonej regule.

Niech C oznacza liczbę składowych X, H liczbę otworów, a χ charakterystykę Eulera rozpatrywanej figury na tej papierowej siatce. W tym modelu dwuwymiarowym przy podanych założeniach

**χ = C − H.**

Pusta plansza ma C=0, H=0 i χ=0. Figura połączona i bez otworów ma χ=1. Pierścień z jednym otworem oraz jedną składową ma χ=0. Figura z dwiema składowymi i jednym otworem ma χ=1, tak samo jak figura jednolita bez otworów. Dlatego liczba χ nie zawiera całej informacji ani o C, ani o H, ani tym bardziej o kształcie rysunku. Nie zastępuje jego dokumentacji. Nie jest to skala wielkości, pole, średnica ani jakakolwiek miara stanu obiektu.

W bardziej ogólnym języku topologii charakterystyka Eulera jest obliczana za pomocą naprzemiennej sumy liczności elementów różnych wymiarów odpowiedniej struktury. Nie musimy konstruować tej struktury dla każdej planszy: tutaj posługujemy się różnicą C−H. Warto jednak pamiętać, że wzór i konwencja są częścią modelu. Nie wolno przenosić tej samej formuły bez zmian na dowolny obiekt trójwymiarowy czy niepełne dane. W szczególności nie występuje tu żadna reprezentacja rzeczywistego obiektu medycznego. Pola są abstrakcyjne, wszystkie przykłady przygotowaliśmy jako własne ilustracje.

Operacje na figurze mogą zmienić C i H w odmienny sposób. Jeżeli połączenie dwóch rozłącznych składowych nie tworzy otworu, C maleje o jeden i H pozostaje stałe, więc χ maleje o jeden. Jeżeli usunięcie pola otwiera istniejący otwór ku tłu, ale nie rozdziela figury, C jest stałe, a H maleje o jeden; χ rośnie o jeden. Wypełnienie jednego otworu bez zmian pozostałych składowych również powoduje wzrost χ o jeden, chociaż jest inną zmianą rysunku. Dodanie pola nie ma więc jednego stałego wpływu na χ. Zależnie od położenia może utworzyć składową, połączyć składowe, zamknąć otwór albo nie zmienić żadnej z tych liczności. Usunięcie pola może działać odwrotnie, lecz nie należy automatycznie przypisywać mu znaku zmiany χ.

Jeżeli dwie operacje zmieniają C i H o tę samą wartość, wynikowa χ pozostaje stała. Stała χ nie jest dowodem zachowania obu składowych osobno. Poza tym nawet niezmienione C i H nie dowodzą identyczności figury. Mogliśmy przesunąć jej fragment, zmienić liczbę pól lub zmienić ułożenie otworów bez zmiany ich liczby. Jest to jednak informacja bardziej precyzyjna niż sama różnica.

W każdym zadaniu kompletna plansza ma dodatkowy pusty margines na zewnątrz narysowanego prostokąta. Znak zapytania oznacza brak wiedzy o polu; nie jest automatycznie kropką. Jeżeli plansza jest niepełnym kadrem, nie wolno utożsamiać jego brzegu z zewnętrzem figury. Rozpatrujemy wtedy jawne kompletacje, każdą według tej samej konwencji. Nie podajemy automatycznie zakresu liczbowego dla nieograniczonego nieznanego obszaru.

## Rozwiązany przykład W

Dwie plansze zawierają po osiem pól X. Obie są kompletne i mają pusty margines.

| W1 | W2 |
|---|---|
| XXX | XXXX |
| X.X | XXXX |
| XXX | .... |

W1 ma jedną składową i jeden otwór w środku, więc C=1, H=1, χ=0. W2 ma jedną składową i nie ma otworu, więc C=1, H=0, χ=1. Liczba pól X jest identyczna, ale różnica C−H jest inna. Gdy w W1 zamienimy środkową kropkę na X (wypełnienie), H maleje, C pozostaje, χ rośnie do 1. Gdy zamiast tego zaczniemy od W1 i usuniemy górne środkowe X, otwór zyskuje połączenie z zewnętrzem; C pozostaje 1, H maleje do 0, χ także rośnie do 1. Pierwsza operacja zwiększyła liczbę pól o jeden, druga zmniejszyła ją o jeden. Zgodny skutek dla χ nie oznacza zgodnej figury ani tego samego rodzaju operacji.

W3 to kompletna plansza z W1 oraz jednym osobnym X oddzielonym co najmniej jedną kolumną pustych pól. C=2, H=1, χ=1. Ma tę samą χ co W2, ale różne C, H oraz liczbę pól X. Te dwa kontrprzykłady pokazują, dlaczego nie wolno odtwarzać struktury figury na podstawie pojedynczej liczby. Jeżeli katalog podaje tylko χ, nie można w nim odnaleźć osobno liczności otworów bez dodatkowej informacji.

![Cztery figury papierowe: pierścień, wypełnienie, otwarcie i pierścień z odległym pojedynczym polem](../../materialy/3_3_charakterystyka_eulera.svg)

Alternatywa ilustracji: A ma pierścień XXX/X.X/XXX, C1 H1 χ0; B ma pełny kwadrat 3×3, C1 H0 χ1; C ma otwarty pierścień X.X/X.X/XXX, C1 H0 χ1; D ma pierścień oraz samotne pole X, C2 H1 χ1.

```mermaid
flowchart TD
    A["📝 Pełna plansza i ustalona konwencja"] --> B["Osobno policz C oraz H"]
    B --> C["Oblicz różnicę χ"]
    C --> D["Porównaj przed i po operacji"]
    D --> E{"Czy C i H zachowane?"}
    E -->|Tak| F["χ zachowana, lecz rysunki mogą się różnić"]
    E -->|Nie| G["χ może zmienić się albo pozostać stała"]
```

Alternatywa: najpierw ustalamy zakres i zapisujemy osobno C,H; następnie obliczamy χ i porównujemy zmiany. Równość χ nie gwarantuje równości składowych ani otworów.

## ✍️ Cztery stacje oceniane

Za każdą z 24 odpowiedzi przysługuje jeden punkt; łącznie 24, bez ustalania progu zaliczenia. Każda odpowiedź wymaga zapisania C i H, gdy są potrzebne, oraz wyjaśnienia różnicy między topologią a liczbą pól. Pracuj wyłącznie na podanych wymyślonych kratkach. Znak „/” rozdziela wiersze.

### A — taka sama powierzchnia, odmienna różnica

| Plansza | Wiersze |
|---|---|
| A1 | XXX / X.X / XXX |
| A2 | XXXX / XXXX |
| A3 | XX..XX / XX..XX |
| A4 | XXXXX / X.X.X / XXXXX |
| A5 | .... / .... |

A.1. Policz dla wszystkich pięciu plansz liczbę pól X, C, H i χ. Zrób tabelę. Nie utożsamiaj otworu z dowolnym obszarem tła: zewnętrzne tło nie jest otworem.

A.2. Wskaż parę figur o jednakowej liczbie pól X, lecz różnej χ. Wskaż również takie dwie plansze, których χ są różne, ale obie mają H=0. Uzasadnij każde porównanie przez C i H.

A.3. Znajdź wśród A1–A5 dwie plansze o tej samej χ, ale o odmiennym C i H. Wyjaśnij, dlaczego pusta plansza nie jest równoważna pierścieniowi nawet przy tym samym wyniku różnicy.

A.4. Dla A4 zaznacz na osobnej kartce oba otwory etykietami O1 i O2. Oblicz nową trójkę C,H,χ po wypełnieniu tylko jednego oraz po wypełnieniu obydwu, zawsze zachowując pozostałe X.

A.5. Dla A3 utwórz połączenie X wyłącznie w pierwszym wierszu: wypełnij oba pola między blokami. Oblicz C,H,χ przed i po. Czy powstała figura musi mieć pełny prostokątny kształt?

A.6. Sformułuj własne dwa różne rysunki o tej samej wartości χ=1, lecz różnym H. Podaj dokładne wiersze obu plansz i uzasadnij wynik. Nie wystarczy zmienić orientacji rysunku lub liczbę pól bez zmiany H.

### B — operacje w obrębie jednej figury

Użyj planszy B0 = XXXXX / X.X.X / XXXXX. Każda poniższa modyfikacja jest niezależna od B0, o ile nie podano inaczej. Wiersze i kolumny numerujemy od 1.

B.1. Ustal C,H,χ i liczbę pól X dla B0. Wskaż, które dwa pola są odrębnymi otworami.

B.2. Usuń X w polu (2,3). Jest to separator dwóch otworów. Oblicz C,H,χ po tej operacji. Czy usunięcie pola w tym miejscu tworzy nową składową X? Czy dwa otwory połączyły się z tłem zewnętrznym, czy tylko ze sobą?

B.3. Z B0 usuń pole (1,2), otwierając pierwszy otwór ku pustemu marginesowi. Oblicz C,H,χ. Porównaj skutek z B.2 i wyjaśnij odmienny mechanizm.

B.4. Z B0 wypełnij pole (2,2). Oblicz C,H,χ. Porównaj tę operację z B.3 pod kątem liczby pól oraz χ. Wskaż, która liczność pozwala dostrzec odmienny efekt na samej figurze.

B.5. Z B0 usuń oba pola (1,3) i (3,3) oraz (2,3). Oblicz C,H,χ na nowo. Zapisz jawnie końcowe wiersze; nie zakładaj, że efekt trzech zmian jest trzykrotnością efektu pojedynczej zmiany.

B.6. Wróć do B0 i dodaj jedno osobne pole X poza prostokątem, tak by było oddzielone pustym marginesem. Oblicz C,H,χ. Porównaj z B.4, gdzie również dodano pole; czy zmieniła się ta sama składowa różnicy?

### C — kompensujące zmiany

Plansza C0 to XXX..XX / X.X..XX / XXX...., po jej prawej stronie znajduje się osobny blok 2×2. Pracujemy na pełnym prostokącie z pustym marginesem.

C.1. Policz liczbę pól, C,H,χ w C0. Zaznacz, gdzie występuje otwór i która część jest odrębną składową.

C.2. Z C0 dodaj połączenie: w pierwszym wierszu wypełnij dwie kropki między pierścieniem i blokiem. Oblicz C,H,χ. Wyjaśnij, czemu nie powstał drugi otwór między częściami.

C.3. W C0 wypełnij środkową kropkę pierścienia, nie dodając połączenia do bloku. Oblicz C,H,χ, liczbę pól. Porównaj z C.2.

C.4. Wykonaj obie operacje C.2 i C.3 na C0, kolejno. Oblicz końcowe C,H,χ. Porównaj z C0. Czy niezmieniona χ oznacza, że topologia części i otworów pozostała niezmieniona?

C.5. Odwróć kolejność obydwu operacji. Oblicz wynik po pierwszej i po drugiej. Dlaczego jednakowy wynik końcowy nie oznacza jednakowej ścieżki wartości χ?

C.6. Zbuduj inną fikcyjną parę plansz, w której ΔC=ΔH=+1. Wskaż położenie nowego, oddzielnego pierścienia w układzie pól. Oblicz C,H,χ przed i po. Krótko wyjaśnij, dlaczego dodanie nowej składowej może pozostawić χ bez zmiany.

### D — ograniczenie informacji

| Zapis | Wiersze |
|---|---|
| D1 | XXX / X?X / XXX |
| D2 | X?X / X.X / XXX |
| D3 | XXX / X.X / XXX (brak potwierdzenia pustego marginesu i kompletności) |
| D4 | katalog: χ=1, bez C,H i bez rysunku |

D.1. Dla D1 oblicz C,H,χ osobno przy ?=X i ?=kropka. Zapisz rozstrzygnięte i nierozstrzygnięte liczności.

D.2. Dla D2 zrób analogiczną tabelę. Porównaj z D1: czy brak informacji o położeniu pola daje ten sam rodzaj geometrycznego ograniczenia? Wskazówka: uzupełnienie jednego nieznanego pola może wypełnić otwór, natomiast usunięcie ograniczenia w drugim miejscu może otworzyć go ku tłu.

D.3. W D3 nie znamy kompletności kadru. Wymyśl dwie kompletne plansze rozszerzające widoczny prostokąt, z różnymi C lub H. Uzasadnij, czemu χ całego nieznanego obiektu nie da się ustalić wyłącznie z kadru. Nie zakładaj dodatkowych pól poza swoim jawnym przykładem.

D.4. Dla D4 podaj trzy różne dopuszczalne pary (C,H), które dają χ=1. Do każdej zaproponuj słowny opis papierowej planszy z odpowiednią liczbą oddzielnych pierścieni i ewentualnie wypełnioną wyspą. Zaznacz, że same liczby nie wyznaczają ułożenia.

D.5. Zredaguj krótką notatkę: dla których D1–D4 możemy obliczyć dokładne C,H,χ, dla których tylko warianty, a dla których brak podstaw do ogólnego ograniczenia? Ustal odrębnie zakres pełnej figury i zakres znanych pól.

D.6. Zaproponuj rekord katalogu zawierający identyfikator rysunku, wersję, kompletny/niepełny, liczbę pól, C,H,χ oraz jawne założenie o pustym marginesie. Wyjaśnij, dlaczego przechowywanie tylko χ nie wystarcza do porównania kolejnych wersji. Nie proponuj zastosowania do rzeczywistych obrazów.

## 📱 Interaktywny odpowiednik

[Pakiet H5P](../../h5p/3_3_charakterystyka_eulera.h5p) zawiera cztery hotspoty, cztery fazy odkrywania przykładów, oryginalny czteroklatkowy GIF (po 1,8 sekundy, bez pętli) i trzy pytania z feedbackiem. Pełny odpowiednik tekstowy dostępny jest powyżej, a animację można pominąć. Zgodność pakietu zweryfikowano statycznie, nie testowano renderu w Moodle.

## 📚 Źródła

- L. J. Latecki, [Digital topology – wprowadzenie](https://cis.temple.edu/~latecki/Papers/eck00001.pdf), EN, publikacja matematyczna odsyłająca do dualnych konwencji spójności; data oryginalnej publikacji niepotwierdzona.
- [A novel bit-quad-based Euler number computing algorithm](https://pmc.ncbi.nlm.nih.gov/articles/PMC4659806/), 2015, EN, publikacja naukowa, kontekst charakterystyki Eulera; nie realizujemy opisanych algorytmów.
- Isabel K. Darcy, University of Iowa, [Lecture 1: The Euler characteristic](https://www.youtube.com/watch?v=Q6DLWJX5tbs), USA, EN, 2013-07-27.
- Thomas Carr, University of Washington, [Lecture 16 – Euler characteristic](https://www.youtube.com/watch?v=7qT2yPOEHRI), USA, EN, 2021-02-22. Wykład obejmuje szerszy kontekst matematyczny niż nasze papierowe plansze.
- UNAM, [Homología celular – característica de Euler](https://www.youtube.com/watch?v=iAXbPUpurPg), Meksyk, ES, kurs wiosna 2021; metadane nie potwierdzają dokładnej daty ani autora kanału.

Sprawdzono publiczne metadane i dostępność odsyłaczy 27.12.2026, nie odtwarzano nagrań, nie pobierano chronionych fragmentów; licencje i regionalna dostępność odtwarzania niepotwierdzone. Nie skopiowano żadnych grafik. Wszystkie ilustracje autorskie.

Oddaj cztery tabele i uzasadnienia. Osobny [klucz prowadzącego](klucz-prowadzacego.md) oraz [bank pytań](../../question-bank/3_3.gift) stanowią materiały oceniania.

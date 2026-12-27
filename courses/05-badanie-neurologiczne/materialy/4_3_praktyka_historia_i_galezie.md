# 4.3 — Praktyka formująca: odpowiedź zależna od historii na papierowej planszy

> 🧩 Samodzielny materiał nieoceniany, do nauki rozumienia zależności między wielkościami. W temacie 4.3 wymieniono m.in. różnice między warunkami opisu napięcia mięśniowego. Niniejsza aktywność jest wyłącznie matematycznym modelem porównania dwóch przebiegów na kartach fikcyjnej wystawy. Nie przedstawia modelu mięśnia, próby neurologicznej, działania siłą, ruchu ciała, rozpoznania ani kryteriów diagnostycznych. Nie ma pomiarów, instrukcji klinicznych, parametrów urządzeń, danych pacjentów lub ćwiczeń ruchowych. Wszystkie liczby oznaczają dowolne umowne punkty kartonu.

## 🎯 Cel

Uczestnik potrafi odróżnić wartość przypisaną jedynie do aktualnego argumentu od odpowiedzi opisanej także przez historię przebiegu, rozpoznać odrębne gałęzie na wykresie tej samej wielkości, porównać różnice gałęzi w tym samym punkcie, oddzielić nieliniowość od zależności historycznej, a także wyjaśnić, dlaczego samo pole pomiędzy gałęziami nie wyznacza rodzaju zjawiska. W praktyce ćwiczymy odczytywanie i opisywanie gotowych kart, a nie wykonywanie testów lub manipulacji. 

Przygotuj kartkę z tabelami. Przy każdym zadaniu podpisz argument x jako pozycję papierowej metki, y jako przypisaną jej liczbę punktów, U jako przebieg z rosnącymi numerami i D jako przebieg z malejącymi numerami. Odpowiedź może być tekstowa, bez rysunku. Znak U lub D to etykieta źródłowej kolejności, a nie polecenie poruszania czymkolwiek. Pracuj samodzielnie, a następnie porównaj z osobnym kluczem. 

## 📐 Kiedy jeden argument ma dwie opisane wartości?

Najprostsza kartoteka przypisuje każdej pozycji x jedną wartość y. Jeśli x=2 ma wartość y=4, powtórne sięgnięcie do tej samej pozycji daje ponownie 4, niezależnie od tego, którą kartę oglądano wcześniej. Można taki model przedstawić wzorem y=f(x). Nie wymaga to, żeby wykres był linią prostą. Na przykład y=x² jest nieliniowe, jednak przy danym x wyznacza zawsze jedno y.

Drugi rodzaj kartoteki rozróżnia przebiegi. Wersja U zawiera wartości zapisane dla kolejności 0,1,2,3,4; wersja D dla kolejności 4,3,2,1,0. W tych samych współrzędnych x wartości mogą być różne. W naszych zadaniach przyjmujemy jawnie zdefiniowaną tabelę obu przebiegów, nie odtwarzamy jej na podstawie żadnych fizycznych pomiarów. Jeżeli przy x=2 U ma y=2, a D y=3, sam x nie wystarcza do wyznaczenia y. Potrzebny jest dodatkowy opis przebiegu oraz wersji tabeli. Wzorcowy obraz dwóch różnych gałęzi zależności historycznej przypomina abstrakcyjnie histerezę, opisywaną w matematyce i fizyce. Nie twierdzimy, że każda różnica obserwowanych wartości dowodzi histerezy w świecie rzeczywistym.

Trzy odrębne pojęcia:
- **Zmiana wzdłuż gałęzi**: porównanie y dwóch różnych pozycji w ramach tej samej wersji U lub D.
- **Różnica pomiędzy gałęziami**: porównanie yD−yU przy tym samym x, zachowując pozycję i znak.
- **Różnica między wersjami tabel**: porównanie dwóch opisów sporządzonych według różnych zasad kwalifikowania kartek. Wtedy trzeba zachować informację, która część rozbieżności wynika z reguł zapisu.

Różnica między gałęziami może wynosić zero w punktach zwrotu i być różna od zera pomiędzy nimi. Sama zgodność dwóch punktów końcowych nie dowodzi zgodności przebiegów. Analogicznie pojedyncza para różniących się wpisów nie informuje, co zachodziło na wszystkich pozycjach pośrednich. Rozdzielamy stan tabeli od jej historii, zakres argumentu od zakresu wartości oraz bieżący odczyt od opisu całego przebiegu.

Na potrzeby jednego dodatkowego ćwiczenia przyjmiemy liniowe połączenie kolejnych punktów, ale wyłącznie jako konwencję rysunku. Wtedy pole między dwiema gałęziami na odcinku długości 1 można policzyć jako średnią różnic na końcach tego odcinka. Ten wynik to pole w umownej przestrzeni wykresu; nie jest energią, pracą mechaniczną, siłą, wynikiem pomiarowym ani miarą kliniczną. Bez założenia o interpolacji pole nie jest wyznaczone przez same punkty.

| Zapis | Co porównuje? | Czego sam nie określa? |
|---|---|---|
| yU(2) | wartość przy x=2 dla U | wartości D |
| yD(2)−yU(2) | różnicę gałęzi w jednej pozycji | zmianę wzdłuż przebiegu |
| yU(3)−yU(2) | zmianę w U między pozycjami | różnicę pomiędzy gałęziami w 2 |
| średnia obu gałęzi w x | umowny opis dwóch liczb | która wartość występuje w danej karcie |
| pole na wykresie | przestrzeń między połączonymi liniami | przyczyny różnicy lub energię |

## 🗺️ Infografika

![Na symbolicznym wykresie U i D mają wspólne końce 0 i 4. Przy x=2 wartości U=2 i D=3; strzałki wskazują przeciwną kolejność zapisanych punktów.](4_3_praktyka_historia_i_galezie.svg)

```mermaid
flowchart TD
 A["📄 Numer metki x"] --> B["Sprawdź identyfikator przebiegu"]
 B -->|U| C["Odczytaj wartość yU"]
 B -->|D| D["Odczytaj wartość yD"]
 C --> E["Sprawdź wspólny x"]
 D --> E
 E --> F["Porównaj różnicę gałęzi"]
 F --> G["📝 Zapisz zakres modelu i brakujące dane"]
```

Alternatywa: najpierw ustal numer pozycji. Odczytaj gałąź U oraz D z odpowiednich tabel. Porównuj wartości przy tym samym numerze po zachowaniu identyfikatora. Nazwij różnicę i ograniczenie wiedzy. Nie odtwarzaj nieopisanych przebiegów.

## ✍️ Przykład rozwiązany krok po kroku

| x | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| U | 0 | 1 | 2 | 3 | 4 |
| D | 0 | 2 | 3 | 4 | 4 |
| D−U | 0 | 1 | 1 | 1 | 0 |

Rząd D przedstawiono w kolumnach od x=0 do x=4 dla celów porównania. Rzeczywista kolejność kart przebiegu D jest odwrotna: 4,3,2,1,0. Wartości y w tej kolejności wynoszą 4,4,3,2,0.

1. Przy x=2 U daje 2, D daje 3, zatem różnica D−U wynosi 1. Nie porównujemy y D przy x=3 z y U przy x=2.
2. Przy przejściu od x=1 do x=2 w U wartość zmienia się z 1 na 2. Ta różnica również wynosi 1, lecz opisuje inną relację (dwie pozycje jednej gałęzi).
3. Zgodność końców 0 i 4 oznacza jedynie zgodność w tych pozycjach. W środku są odmienne wpisy. Możemy warunkowo narysować zamknięty przebieg, łącząc punkty zgodnie z konwencją odcinków prostych.
4. Pole pomiędzy gałęziami na czterech przedziałach wynosi 0,5+1+1+0,5=3 jednostki kwadratowe wykresu. Wynik opiera się na założeniu o liniowym łączeniu punktów. Nie wiemy, czy nieopisane wartości pośrednie w innym modelu przebiegałyby w taki sposób.
5. Wpis końcowy: „Ta sama pozycja x=2 ma odrębne wartości U=2, D=3. Różnica gałęzi wynosi 1, a przy ustalonej interpolacji pole między nimi wynosi 3. Zgodne końce nie oznaczają zgodności pośrednich wpisów”. Nie wyciągamy wniosków o stanie organizmu.

## 🛠️ Stacja 1. Porównaj przy tej samej pozycji

Archiwum wystawy przechowuje tabelę P:

| x | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| U | 1 | 2 | 4 | 5 | 7 |
| D | 1 | 4 | 5 | 6 | 7 |

1. Uzupełnij rząd D−U. Wskaż pozycje zgodności i pozycję o największej różnicy.
2. Zapisz ciąg y dla D w kolejności odpowiadającej malejącym x, a następnie porównaj z rzędem tabeli. Wyjaśnij różnicę między kolejnością prezentacji a kolejnością przebiegu.
3. Oblicz zmianę U od x=1 do x=2 i różnicę gałęzi przy x=1. Jeżeli obie liczby są takie same, uzasadnij, dlaczego nie powinny mieć tej samej etykiety.
4. Oblicz pole pomiędzy gałęziami przy liniowym połączeniu punktów. Zapisz cztery składniki oraz ich sumę. Wyjaśnij, dlaczego bez konwencji rysunku pole nie byłoby wyznaczone.

## 🧮 Stacja 2. Krzywa nie musi zależeć od historii

Makieta Q opisuje we wszystkich przebiegach y=x² dla x od 0 do 4. Makieta R ma U(x)=x² i odpowiednie wartości D: 0,3,7,10,16. W obu przypadkach liczby są umownymi ocenami kartonowych pól.

1. Wypisz tabelę U i D dla Q, a potem dla R. Wskaż, czy wartości Q zmieniają się liniowo wzdłuż kolejnych pozycji.
2. Wyjaśnij, czy sama nieliniowość Q oznacza posiadanie odrębnych gałęzi. Podaj konkretne wartości przy x=2 dla obu przebiegów.
3. Oblicz różnice D−U dla R. W których pozycjach różnica jest dodatnia, a w których zerowa?
4. Opracuj kontrprzykład dla twierdzenia „każdy zakrzywiony wykres świadczy o zależności od historii”. Użyj Q i wyjaśnij, co należy porównać, aby odróżnić oba zjawiska.

## 🔄 Stacja 3. Zmiana warunków zapisu a gałąź

Dwie niezależnie opisane wersje papierowej wystawy S mają cztery tabele. Przymiotniki „wersja A” i „wersja B” oznaczają odrębne zestawy zapisane przez autorów, nie tempo ruchu ani manipulator. Obie dotyczą pozycji 0,1,2,3,4.

| Wersja | U | D |
|---|---|---|
| A | 0,1,2,3,4 | 0,2,3,4,4 |
| B | 0,2,3,4,5 | 0,3,4,5,5 |

1. Wyznacz rząd D−U osobno w wersji A i B. Porównaj obie różnice w tym samym x.
2. Przy x=2 porównaj U w B oraz U w A; następnie D w B i D w A. Porównaj także różnicę B-D z A-U (czyli D wersji B minus U wersji A).
3. Wskaż, które porównania są wewnątrz wersji i które mieszają dwa różne zestawy. Dlaczego liczby 1 oraz 2 w punkcie drugim mogą być poprawnymi rachunkami o różnym znaczeniu?
4. Napisz komunikat dla redaktora: z samych czterech tabel nie wynika, co spowodowało zmianę wersji. Podaj, jakie założenie o zgodności zapisu trzeba byłoby potwierdzić, zanim porównano by obie wersje.

## 🔍 Stacja 4. Brak etykiety i niepełny przebieg

Papierowa karta T ma ustaloną tabelę U=(1,3,4,6,8), D=(1,5,7,7,8), dla x=0,1,2,3,4. W osobnym archiwalnym wpisie odnotowano x=2, ale nie wpisano gałęzi ani wartości y. Kolejny wpis podaje x=4 oraz y=8 bez oznaczenia przebiegu. Trzeci opis mówi o zawróceniu już przy x=2 (nie przy 4), ale tabela nie zawiera takiego pośredniego przebiegu.

1. Podaj dwie możliwe wartości y przy pierwszym wpisie, jeśli wiadomo, że pochodzi z jednej z dwóch pełnych gałęzi. Czy można wybrać jedną bez dalszej informacji?
2. Czy drugi wpis identyfikuje przebieg U lub D? Uzasadnij.
3. Czy można odtworzyć odpowiedź po zawróceniu już przy x=2, zakładając wbrew treści karty, że zawsze stosujemy pełną gałąź D? Wyjaśnij potrzebne odrębne dane lub regułę. Nie odtwarzaj niepodanych wartości.
4. Stwórz zwięzły opis archiwalny wskazujący trzy rodzaje pewności: wariant ograniczony do dwóch wartości, zgodność wartości bez identyfikacji gałęzi oraz brak reguły dla nowego przebiegu.

## 🧾 Stacja 5. Zbuduj własną kartotekę

Na potrzeby wystawy zaprojektuj własną tabelę U i D dla sześciu pozycji x od 0 do 5. Przyjmij fikcyjne, nieujemne liczby całkowite. Końce mają być zgodne, co najmniej trzy pozycje pośrednie mają różnić się. Wybierz także, czy D ma być nie mniejsza od U we wszystkich pozycjach. To tylko warunek konstrukcyjny, nie rzeczywisty model zjawiska medycznego.

1. Wpisz obie gałęzie, ich identyfikatory i kierunki kolejności. Wyjaśnij, dlaczego wybrana pozycja pośrednia ma dwie opisane wartości.
2. Oblicz rząd D−U i nazwij największą bezwzględną różnicę. Pokaż osobno zmianę wzdłuż U na dowolnym odcinku. Nie myl obu wielkości.
3. Podaj pole pomiędzy gałęziami przy liniowej interpolacji, jeśli D≥U w każdej pozycji. Jeżeli wybrałeś przykład, w którym gałęzie się krzyżują, zamiast liczyć pole wyjaśnij, dlaczego musisz dodatkowo ustalić miejsca przecięcia. 
4. Zapisz krótką notatkę o ograniczeniach: poza dwiema pełnymi kartami nie znamy innych historii, nie znamy przyczyn różnic i nie przypisujemy im interpretacji fizycznej lub klinicznej. Wskaż, jaki dodatkowy zapis pozwoliłby rozróżnić dwie wartości z tej samej pozycji.

## 🎬 Materiały

[Autorska animacja czterech etapów](4_3_praktyka_historia_i_galezie_etapy.gif) pokazuje odsłonę U, D, porównanie przy x=2 oraz zgodność końców. Bez dźwięku, bez pętli. [Storyboard](4_3_praktyka_historia_i_galezie_storyboard.md) jest **nieoperacyjną specyfikacją H5P**, ponieważ nie potwierdzono zgodnego lokalnego wzorca w kursie. Do pracy wystarcza tabela i przykład; nie trzeba oglądać animacji.

## 📚 Źródła

- [Oregon State University, Hysteresis and monotone operators](https://sites.science.oregonstate.edu/~mpesz/gallery.html) — EN, publiczne objaśnienia i animacje pojęcia zależności historycznej, bez licencji do kopiowania potwierdzonej. Kontekst matematyczny.
- [Henri P. Gavin, Duke University — Dynamic Models for Yielding and Friction Hysteresis](https://people.duke.edu/~hpgavin/StructuralDynamics/DynamicHysteresis.pdf) — EN, 2018, materiał teoretyczny, rozróżnienie historii i zależności od warunków. Nie wykorzystujemy modeli mechanicznych do opisu człowieka.
- [NPTEL, Rajiv Tiwari — Hysteresis Loop](https://www.youtube.com/watch?v=t5ZS7aOczxo) — EN, Indie, 24.08.2010, wykład z mechaniki (wyłącznie pojęcie pętli; nie wykonujemy demonstracji). Licencja konkretnego nagrania niepotwierdzona.
- [Simon Laurette, E-Learning Physique — Hysteresis Loop](https://www.youtube.com/watch?v=OFjn6BH9hs4) — FR, 18.12.2017, kontekst fizyczny; licencja niepotwierdzona.
- [MIT OCW — Lecture 12: Magnetics, part 4](https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/resources/mit6_622s23_lecture_12_mp4/) — EN, 2023, wykład zawierający odrębne pojęcie pętli materiału, nie instrukcja stosowania sprzętu. Łącze do strony wydawcy.

Metadane sprawdzono 27.12.2026, wideo nie odtwarzano. Publiczny link nie oznacza praw do kopiowania. Nie kopiowano treści ani multimediów, własna grafika i animacja są autorskie. Nie znaleziono w tym przebiegu równie trafnych materiałów w pozostałych językach, dlatego nie dodano przypadkowych odnośników. Żadne z tych źródeł nie opisuje wykonywania badania neurologicznego w niniejszym materiale.

[Klucz](4_3_praktyka_historia_i_galezie_klucz.md) · [Samosprawdzenie](4_3_praktyka_historia_i_galezie_samosprawdzenie.md)

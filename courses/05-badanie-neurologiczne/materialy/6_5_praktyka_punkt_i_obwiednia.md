# 6.5 🧭 Praktyka formująca: punkt ważony i obwiednia wypukła na mapie papierowej

**Powiązanie programowe:** [6.5 Ocena równowagi statycznej](../6_5_ocena_rownowagi_statycznej.md). Samodzielne, nieoceniane przygotowanie pojęciowe do rozróżniania położenia reprezentanta zbioru, geometrii obszaru i informacji potrzebnej do ich opisania. Nie jest badaniem równowagi ani jego interpretacją.

Wszystkie liczby odnoszą się do wymyślonych kart w prostym układzie współrzędnych. Nie modelują osób, parametrów ciała, sił, platform pomiarowych, czasu reakcji ani wykonania jakiegokolwiek zadania motorycznego. Nie należy przeprowadzać czynności na uczestnikach ani przeliczać podanych liczb na wartości kliniczne. Zajmujemy się wyłącznie statyczną geometrią rysunku. Zgodność lub niezgodność z obwiednią jest własnością matematyczną, a nie miarą rzeczywistej stabilności, ryzyka ani funkcji człowieka.

## 1. Teoria: punkt reprezentujący rozkład i zbiór punktów odniesienia

Kiedy na mapie zapisujemy położenia kilku znaczników, możemy chcieć przedstawić ich rozmieszczenie przy pomocy jednej pary liczb. Średnia współrzędnych z jednakowymi wagami wyznacza jeden taki reprezentant. Jeżeli znaczniki otrzymały różne wagi, średnia ważona uwzględnia to zróżnicowanie. W pedagogicznym sensie jest to wstęp do zrozumienia, dlaczego położenie reprezentatywnego punktu zależy nie tylko od miejsc, ale również od przypisanych im wkładów.

Dla znaczników o współrzędnych (x_i,y_i) oraz wagach w_i większych od zera, zapisujemy:

- x_P = (suma w_i x_i) / (suma w_i),
- y_P = (suma w_i y_i) / (suma w_i).

Wagi są wyłącznie liczbami żetonów przyporządkowanych papierowym miejscom. Nie są masami rzeczywistych obiektów ani obciążeniami. OpenStax omawia analogiczną matematyczną konstrukcję średniej ważonej położeń w kontekście środka masy. U nas nie wykorzystujemy równań dynamiki, nie opisujemy oddziaływań fizycznych i nie przypisujemy temu punktowi znaczenia zdrowotnego.

Osobną informację stanowi **obwiednia wypukła** zbioru punktów odniesienia. Jest to najmniejszy wypukły zbiór zawierający te punkty. Wypukłość oznacza, że między każdą parą punktów należących do zbioru cały odcinek również zawiera się w tym zbiorze. Na papierze obwiednia może mieć kształt odcinka, trójkąta, prostokąta lub innego wielokąta, w zależności od rozmieszczenia punktów. Nie opisuje ona rozkładu wag, chyba że przyjęto inną, specjalnie uzasadnioną umowę.

Jeżeli reprezentant P jest dodatnio ważoną średnią tych samych punktów, należy do ich obwiedni wypukłej. Jest to właściwość kombinacji wypukłej. Jednak w zadaniach możemy porównywać P z inną mapą odniesienia R. Wówczas automatyczna gwarancja przynależności nie obowiązuje, ponieważ punkty wykorzystane w obliczeniu P nie muszą należeć do zbioru R. Nie wolno mieszać tych dwóch konstrukcji bez jawnego wskazania, jak powstały.

Trzy ważne rozróżnienia:

| Pojęcie | Co opisuje | Czego nie rozstrzyga |
|---|---|---|
| P, punkt ważony | średnią położeń znaczników przy zadanych wagach | ich indywidualnych miejsc i obwiedni innego zbioru |
| R, obwiednia | geometrię punktów odniesienia | liczby żetonów w miejscach |
| Pole R | wielkość obszaru | jego kształtu, kierunku rozciągnięcia i położenia P |
| Punkt na brzegu | relację współrzędnych do konkretnego obszaru | żadnej właściwości biologicznej |

Matematyczne pojęcie brzegu ma znaczenie w dalszych zadaniach. Punkt na brzegu zamkniętego obszaru należy do obszaru, lecz nie należy do jego wnętrza. W notatce rozróżniamy trzy przypadki: wnętrze, brzeg, poza. Jeżeli opis nie zawiera całych współrzędnych lub geometrii odniesienia, mamy czwarty przypadek: nierozstrzygnięte. Niepewność nie jest tym samym co położenie poza obszarem.

![Cztery etapy: znaki i wagi, średnia punktu, dwa obszary o tym samym polu, brakujący wierzchołek.](6_5_praktyka_punkt_i_obwiednia.svg)

```mermaid
flowchart TD
    A["🟦 Miejsca znaczników i liczby żetonów"] --> B["P: średnia ważona"]
    C["Punkty mapy odniesienia"] --> D["R: obwiednia"]
    B --> E["Relacja punktu do obszaru"]
    D --> E
    E --> F["Wnętrze, brzeg, poza lub brak rozstrzygnięcia"]
```

Alternatywa: obliczamy P z miejsca i wagi znaczników; niezależnie wyznaczamy R z punktów odniesienia. Porównanie ma sens tylko dla wspólnego układu współrzędnych i wystarczająco kompletnego opisu. Nie jest to opis badania.

## 2. Rozwiązany przykład W: jedna mapa, dwie warstwy

Na mapie fikcyjnego katalogu występują trzy znaczniki: A=(0,0) o wadze 1, B=(4,0) o wadze 2, C=(0,4) o wadze 1. Współrzędne wyrażone są w umownych polach kratki. Mapa odniesienia R1 ma wierzchołki (0,0), (4,0), (0,4).

Najpierw obliczamy całkowitą wagę: 1+2+1=4. Suma ważona współrzędnej poziomej wynosi 1·0+2·4+1·0=8. Współrzędnej pionowej: 1·0+2·0+1·4=4. Reprezentant P znajduje się w (2,1). Średnia nieważona wyniosłaby (4/3,4/3). Nie jest błędem arytmetycznym, lecz odpowiada innemu modelowi, w którym wszystkie położenia reprezentowane są jednakowo.

Trójkąt R1 obejmuje punkty o x≥0, y≥0 oraz x+y≤4. Dla P suma x+y wynosi 3. Współrzędne są dodatnie, suma jest ściśle mniejsza od 4, więc P jest we wnętrzu. Ta informacja nie wymaga wiedzy o wyglądzie wszystkich elementów, jeżeli posiadamy kompletny opis geometryczny. Inna mapa R2 o wierzchołkach (0,0), (2,0), (0,2) nie zawiera P, ponieważ x+y=3 przekracza umowną granicę 2. To różnica w geometrii odniesienia, nie w położeniu P.

Jeżeli wszystkie wagi zwiększymy trzykrotnie, otrzymamy łączną wagę 12, sumy ważone 24 i 12, nadal P=(2,1). Jeżeli natomiast przeniesiemy jeden żeton z B do C, wagi wyniosą 1,1,2. Reprezentant zmieni się na (1,2), pozostając w tym samym trójkącie R1. Nie zmieniliśmy zbioru miejsc, zmieniliśmy tylko proporcje wkładów. Warto zapisać osobno operację wykonaną na danych i wynik geometryczny. W praktyce pomaga to odróżniać kilka opisów, które słownie brzmią podobnie.

## 3. ✍️ Stacje samodzielne

Przygotuj zeszyt i opcjonalnie kalkulator. Wszystko obliczamy na papierze, nie przemieszczamy żadnych rzeczywistych przedmiotów. Najpierw zapisz tok rozumowania, potem porównaj z kluczem. Współrzędne poszczególnych zadań nie są realnymi danymi.

### A. Wagi a położenie reprezentanta

Cztery miejsca tworzą kwadrat: A=(0,0), B=(6,0), C=(6,6), D=(0,6).

| Wersja | A | B | C | D |
|---|---:|---:|---:|---:|
| A1 | 1 | 1 | 1 | 1 |
| A2 | 3 | 3 | 1 | 1 |
| A3 | 6 | 6 | 2 | 2 |
| A4 | 1 | 3 | 3 | 1 |
| A5 | 2 | 2 | 2 | 2 |

1. Oblicz całkowitą wagę i P dla każdej wersji. Przedstaw pośrednie sumy poziome i pionowe, nie tylko ostateczne liczby.
2. Ustal, które wersje mają to samo P pomimo innego całkowitego wkładu żetonów. Wskaż dokładne mnożenie wag dające tę równość.
3. Porównaj zmianę A1→A2 oraz A1→A4: jaki kierunek zmiany reprezentanta wynika z różnicy proporcji, a jaka wartość pozostaje taka sama?
4. Rozważ mapę odniesienia R o tych samych czterech wierzchołkach niezależnie od wersji. Czy zmiana A1→A4 zmienia obwiednię R? Uzasadnij.
5. Zaproponuj inną listę czterech dodatnich wag z całkowitą sumą 4, która daje P=(3,3), jeśli dopuszczono ułamki. Sprawdź równanie dla obu osi.
6. Przygotuj krótkie zdanie opisujące A2 i A3, które nie utożsamia równości reprezentanta z tożsamością rozkładu albo liczby żetonów. Wskaż pole informacji potrzebne, aby odróżnić wersje.

### B. Równe pola, różne geometrie

Dwa obszary na kratce mają wierzchołki:

| Obszar | Wierzchołki |
|---|---|
| B1 | (0,0), (6,0), (6,2), (0,2) |
| B2 | (0,0), (3,0), (3,4), (0,4) |
| B3 | (0,0), (6,0), (0,4) |

Punkty zapytania to Q1=(5,1), Q2=(1,3), Q3=(3,2), Q4=(2,2).

1. Oblicz pole każdego z trzech obszarów. Wyjaśnij użyty wzór w przypadku trójkąta.
2. Dla B1 i B2 zapisz osobne warunki obejmujące wartości x i y. Następnie rozstrzygnij relację każdego Q do obszaru: wnętrze, brzeg, poza.
3. Dla B3 wyprowadź równanie skośnego boku z punktów (6,0) i (0,4). Sprawdź, czy Q3 jest na tym boku.
4. Porównaj Q1 z B1 i B3. Czy znajomość wspólnego pola pozwalała odpowiedzieć na pytanie o przynależność?
5. Porównaj Q4 z wszystkimi trzema obszarami. Zapisz, gdzie jest na brzegu, a gdzie we wnętrzu. Nie zastępuj tej informacji jedną etykietą „tak”.
6. Zaproponuj przykład innego prostokąta o polu 12, do którego Q1 nie należy, ale Q2 należy do wnętrza. Podaj wierzchołki i warunki. Wyjaśnij, dlaczego w informacji opisowej zachowamy geometrię zamiast wyłącznie pola.

### C. Obwiednia a zestaw widocznych punktów

Mapa C zawiera miejsca A=(0,0), B=(6,0), C=(6,6), D=(0,6), E=(3,3), F=(3,1). Wszystkie miejsca są znane, żadne nie ma wagi.

1. Wskaż wierzchołki obwiedni wypukłej. Wyjaśnij, co stanie się z E i F przy przejściu od pełnej listy do zapisu samej obwiedni.
2. Narysuj lub opisz obwiednię po usunięciu E. Czy zmienią się wierzchołki, pole, czy tylko liczba miejsc?
3. Rozważ wersję bez D, ale z E i F. Czy E leży na obwiedni, we wnętrzu, czy poza nowym trójkątem? Uzasadnij równaniem boku.
4. Zapisz dwa różne pełne zbiory o tej samej kwadratowej obwiedni: jeden z czterema punktami, drugi z sześcioma. Dlaczego same wierzchołki nie wystarczą do odzyskania całego pierwotnego zbioru?
5. Pięć nowych miejsc leży na jednej prostej: (1,2), (2,2), (3,2), (4,2), (5,2). Oblicz pole ich obwiedni i opisz jej kształt. Porównaj z kwadratem.
6. Wyjaśnij, dlaczego liczba punktów w tabeli i liczba wierzchołków obwiedni nie są równoważne. Zapisz notatkę o utracie informacji przy eksporcie tylko obwiedni.

### D. Niepełna mapa i warunkowe wnioski

Mapa D ma trzy potwierdzone wierzchołki (0,0), (4,0), (0,4), a czwarty wpis jest oznaczony jako brakujący. Hipoteza D1 zakłada, że ten wpis to (4,4). Hipoteza D2 zakłada, że to (1,1). Żadnej z nich nie uznajemy za fakt. Punkt P=(3,2) obliczono niezależnie z kompletnej tabeli żetonów.

1. Narysuj obwiednię dla każdego wariantu. W D2 nie dodawaj nowego boku tylko dlatego, że istnieje czwarty wiersz.
2. Oblicz pola dla D1 i D2, a następnie rozstrzygnij przynależność P w obu wariantach.
3. Sprawdź dodatkowy punkt Q=(1,1). Czy przynależność zmienia się między wariantami? Wyjaśnij, dlaczego czasami niepełna informacja nie uniemożliwia konkretnego wniosku warunkowego.
4. Wydruk zawiera tylko pole obszaru 16, bez wierzchołków, i autor oświadcza, że jest to wersja D1. Jakiej dodatkowej ewidencji potrzebujesz, aby przyjąć taki wniosek bez domysłu? Podaj inny prostokąt o polu 16.
5. Kolejna tabela informuje, że P jest na mapie w jednostkach kratki, a wierzchołki zostały zapisane w jednostkach podwojonej kratki, bez legendy przeliczenia. Dlaczego nie wolno bezpośrednio porównać dwóch warstw?
6. Przygotuj notatkę z trzema częściami: fakty wspólne, wnioski zależne od wariantu i brakujące pola. Rozróżnij stwierdzenie „P poza D2” od nieuzasadnionego „P na pewno poza rzeczywistą mapą”.

## 4. 🖼️ Wizualizacja i źródła

[Oryginalna animacja GIF](6_5_praktyka_punkt_i_obwiednia.gif) pokazuje cztery fazy (1,8 sekundy na klatkę, bez pętli). Treść można odczytać z opisu, tabel i nieruchomej grafiki, bez oglądania animacji. [Storyboard H5P](6_5_praktyka_punkt_i_obwiednia_storyboard.md) jest **nieoperacyjną specyfikacją**: na tej gałęzi nie ma potwierdzonego zgodnego pakietu bogatej interakcji. Nie twierdzimy, że plik H5P lub render Moodle istnieje.

- OpenStax, *University Physics Vol. 1*, [9.6 Center of Mass](https://openstax.org/books/university-physics-volume-1/pages/9-6-center-of-mass), 2016, EN; inspiracja matematyczna dla średniej ważonej.
- OpenStax, *Calculus Vol. 2*, [2.6 Moments and Centers of Mass](https://openstax.org/books/calculus-volume-2/pages/2-6-moments-and-centers-of-mass), 2016, EN; obliczanie reprezentanta położenia.
- Eric Weisstein, Wolfram MathWorld, [Convex Hull](https://mathworld.wolfram.com/ConvexHull.html), EN, publikacja aktualizowana; definicja obwiedni i kombinacji wypukłej.
- MIT OpenCourseWare, USA, [17.1 Definition of the Center of Mass](https://www.youtube.com/watch?v=ol1COj0LACs), kurs 8.01 Fall 2016, EN; podstawy pojęciowe ważonego położenia.
- MIT OpenCourseWare, USA, [17.3 Center of Mass of a Continuous System](https://www.youtube.com/watch?v=e548hRYcXlg), kurs 8.01 Fall 2016, EN; rozszerzenie matematyczne, niepotrzebne do rozwiązania stacji.
- NPTEL, prof. Sandeep Sen, IIT Delhi, Indie, [Mod-04 Lec-07 Convex Hull](https://www.youtube.com/watch?v=QnL0LmOO4rc), 23.11.2012, EN; pojęcie obwiedni w geometrii obliczeniowej.

Metadane filmów sprawdzono w publicznej wyszukiwarce, nie odtwarzano nagrań, licencje konkretnych filmów i dostępność napisów niepotwierdzone. Nie skopiowano żadnych grafik ani treści multimedialnych. Wszystkie zadania wykonasz bez mediów. Przejdź do [klucza](6_5_praktyka_punkt_i_obwiednia_klucz.md) i [12 pytań samosprawdzenia](6_5_praktyka_punkt_i_obwiednia_samosprawdzenie.gift). Nie jest to bank oceniania. Wymagana recenzja dydaktyczna przed użyciem.

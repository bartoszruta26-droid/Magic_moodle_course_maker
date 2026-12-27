# 12.9 • Praktyka formująca: losowy przepis, oczekiwany agregat i granice wnioskowania

## Cel zajęć 🎲

Uzupełnienie tematu [12.9 Etyka i prawa pacjenta](../12_9_etyka_i_prawa_pacjenta.md) dotyczy jednej umiejętności: odróżniania informacji o jednym obiekcie od informacji o oczekiwanym zbiorze wyników. Nie jest przewodnikiem anonimizacji, przetwarzania danych, przeprowadzania wywiadów ani stosowania metod statystycznych wobec ludzi. Nie zawiera danych, przypadków, parametrów lub procedur medycznych. Nie wolno używać żadnych rzeczywistych informacji osobowych ani ankiet. Wszystkie karty są abstrakcyjnymi obrazkami i nie reprezentują osób, stanów zdrowia ani cech wrażliwych. Zadania są nieoceniane, służą wyłącznie czytaniu tabeli i rozumieniu ograniczeń modelu. Żaden wynik nie dowodzi ochrony danych. Nie jest to zalecenie techniczne, prawne lub kliniczne.

Cele szczegółowe: odczytasz macierz przejścia między dwoma stanami papierowego symbolu, obliczysz przewidywaną liczbę znaków w dużej serii, rozpoznasz różnicę między rzeczywistą liczbą odcisków i oczekiwaniem matematycznym. Odnajdziesz model, w którym średnia jednoznacznie zależy od udziału początkowych znaków, oraz model, w którym ta zależność zanika. Wyjaśnisz, dlaczego identyfikowalność parametru w modelu nie oznacza odtwarzalności pojedynczego znaku. Umiesz zachować odrębne wyniki wersji, nie nadawać brakującym danym fikcyjnych wartości i nie obiecywać własności, których przykład nie opisuje.

## 1. Dwie strony kartki

W wyobrażonej pracowni grafiki istnieje dwadzieścia kartonowych żetonów. Na spodzie każdego jest kształt S (kwadrat) lub O (okrąg). Na wierzchu powstaje jeden z dwóch abstrakcyjnych odcisków: X albo Y. Nie oglądamy faktycznych kart, nie zbieramy informacji; wszystkie liczby są z góry wymyślone. Mechanizm modelowy został opisany tabelą prawdopodobieństw. Ten sam spód w modelu może skończyć się różnymi odciskami, natomiast oba spody mogą dać identyczny odcisk. Nie jest to szyfr lub projekt zabezpieczenia danych.

| Stan spodniej strony | Odcisk X | Odcisk Y |
|---|---:|---:|
| S | 3/4 | 1/4 |
| O | 1/4 | 3/4 |

W każdym wierszu sumujemy do jedności. Wiersz oznacza jeden stan początkowy, kolumna jeden możliwy wynik. Liczby mówią o idealnym przepisie losowym, nie o dokładnym odsetku w każdej skończonej serii. W wymyślonych seriach przyjmujemy niezależność odcisków przy ustalonych spodach. Jednorazowy odcisk X jest zgodny zarówno z S, jak i O, ponieważ od obu stanów prowadzi dodatnia możliwość do X. Porównanie dwóch dróg jest inne niż stwierdzenie, którą drogę przebył konkretny przedmiot.

Jeżeli udział spodów S wynosi p, udział O wynosi 1−p, oczekiwana proporcja X w modelu wynosi q=(3/4)p+(1/4)(1−p), czyli q=1/4+p/2. To zastosowanie ważenia prawdopodobieństw po dwóch rozłącznych kategoriach. Przy N kartach przewidywana liczba X wynosi Nq. Przy skończonej serii może być inna i zawsze jest całkowita. Wartość oczekiwana może być ułamkowa, bo nie jest obietnicą zrealizowanej liczby.

Jeśli znamy q jako **wartość oczekiwaną z modelu**, możemy w tym konkretnym przepisie odzyskać p=2(q−1/4). Zauważ różnicę: p jest udziałem, a nie listą pozycji z kwadratami. Ta algebra nie odtwarza spodu żadnego pojedynczego żetonu. Gdy znamy jedynie faktyczny udział odczytów, podstawienie go do wzoru daje wynik zależny od losowej realizacji, a nie automatycznie dokładny udział spodów. Nie nazywaj go potwierdzoną obserwacją.

W literaturze statystycznej historyczny randomized response wykorzystywał przekształcenia losowe w celu ograniczenia bezpośredniości informacji przy estymacji proporcji. Nasz fikcyjny model nie jest jego instrukcją wdrożeniową, nie ma przedmiotu w postaci odpowiedzi człowieka i nie służy obliczaniu jakiegokolwiek poziomu ochrony. Pokazuje wyłącznie algebraiczną różnicę między parametrem zbioru i jednostkową informacją. Pojedyncza tabela nie opisuje wszystkich potencjalnych powiązań informacji, metadanych i dodatkowej wiedzy, więc z matematyki tej lekcji nie wolno wyprowadzać gwarancji poufności.

### 2. Przepis rozróżniający a nierozróżniający

W ogólnym papierowym modelu oznaczmy a jako możliwość X ze spodu S i b jako możliwość X ze spodu O. Model mówi q=b+(a−b)p. Gdy oba wiersze mają ten sam udział X, a=b, niezależnie od p otrzymujemy q=a. Nie da się wtedy obliczyć p z q nawet wtedy, gdy oczekiwanie q znamy bez błędu. Większa liczba kart nie usuwa tej strukturalnej niejednoznaczności. Gdy a jest różne od b, oczekiwany udział zależy od p, ale odczyt liczbowy skończonej serii nadal nie daje pewności co do p. Mała różnica a−b oznacza, że nawet niewielka zmiana podstawianej wartości q może mocno zmienić wynik rachunku. To własność wzoru, nie instrukcja doboru mechanizmu dla prawdziwych informacji.

| Co jest dane? | Co wynika? |
| --- | --- |
| Jeden odcisk X, oba wiersze dopuszczają X | Dwa możliwe początki |
| Znane oczekiwanie q i a różne od b | W modelu istnieje jedno p |
| Obserwacja w skończonej serii | Wartość zależna od realizacji |
| a oraz b równe | Wszystkie p mają to samo oczekiwanie q |

![Mapa przepisu: dwa spody mogą dać X; oczekiwanie zależy od różnicy wierszy; obserwacja może od niego odbiegać; równe wiersze nie odróżniają udziałów.](12_9_praktyka_losowy_przepis_i_agregat.svg)

```mermaid
flowchart TD
 S["◼️ Spód S"] --> X["X"]
 O["◯ Spód O"] --> X
 S --> Y["Y"]
 O --> Y
 X --> Q["📦 Agregat X"]
 Y --> Q
 Q --> D{"Czy wiersze różne?"}
 D -->|Tak| E["📐 Zależność oczekiwania od udziału"]
 D -->|Nie| F["❓ Oczekiwanie nie odróżnia udziałów"]
```
Alternatywa: obie spodnie kategorie mogą prowadzić do obu odcisków. Agregat zależy od przepisu i proporcji wejścia. Jeżeli wiersze przepisu są równe, oczekiwanie nie pozwala różnicować wejściowych proporcji nawet na poziomie całego zbioru.

## Rozwiązany przykład W 🔍

Model ma 40 kart: w opisie wejściowym 24 S i 16 O. Stosujemy wyłącznie tabelę idealnych możliwości, bez losowania rzeczywistych kart. Spośród 24 S oczekujemy 18 X oraz 6 Y, a spośród 16 O oczekujemy 4 X oraz 12 Y. W sumie to 22 X i 18 Y jako oczekiwane liczby. Można to też wyliczyć z p=24/40=3/5. Wtedy q=1/4+(1/2)(3/5)=11/20. To samo oczekiwanie 22/40.

Wyobraźmy sobie odrębną zapisaną realizację tego modelu: 21 X i 19 Y. Na podstawie wzoru otrzymujemy 2(21/40−1/4)=11/20. To liczba uzyskana z odczytów, nie prawdziwy udział spodów, który w tym fikcyjnym przykładzie jawnie podano jako 3/5. Widzimy, że odchylenie udziału od oczekiwania o 1/40 przekłada się na odchylenie rachunku p o 1/20. Przykład nie pokazuje systematycznego błędu, bo wybraliśmy jedną możliwą realizację. Mógł powstać także odczyt 23 X i 17 Y, wtedy podstawienie dałoby 13/20.

Czy podając jedynie „odcisk numer 7 to X” można uznać spód za rozpoznany? Nie. Obie drogi są możliwe. Tak samo znajomość liczby wszystkich spodów S nie ustala ich kolejności. Dwie listy wejściowe mogą zawierać identyczną liczbę S, a różnić się dowolną zamianą ich pozycji z O. To rozumowanie dotyczy ograniczeń podanej informacji, a nie absolutnej nieodtwarzalności w każdym innym kontekście.

## 3. Cztery stacje samodzielne ✏️

Wszystkie stacje są rachunkami na opisach kart. Nie wykonuj rzeczywistych losowań, nie wprowadzaj żadnych danych poza wymyślonymi liczbami. Użyj kartki, zapisuj na początku a, b, p i N, a na końcu podpisz, czy wynik jest oczekiwaniem, realizacją, udziałem czy hipotezą. Po samodzielnej pracy przeczytaj [klucz](12_9_praktyka_losowy_przepis_i_agregat_klucz.md).

### A. Oczekiwane odciski

Przepis jak na pierwszej planszy: a=3/4, b=1/4. Opis wejściowy obejmuje 12 S i 8 O.

A1. Oblicz oczekiwane liczby X i Y osobno dla obu spodnich kategorii. Zapisz tabelę czterech komórek i sumy wierszy. Sprawdź, czy żadna spodnia karta nie została doliczona do dwóch kategorii wejściowych.

A2. Oblicz p, q i liczbę X w całym zbiorze. Porównaj wynik wyprowadzony ze wzoru z sumą oczekiwanych odcisków X po wierszach. Wyjaśnij zgodność obu sposobów.

A3. Nowy opis wejściowy obejmuje 8 S i 12 O, przepis bez zmian. Wylicz q i oczekiwaną liczbę X. Ile zmienia się p, a ile q między pierwszym i drugim opisem? Czy kierunek zmian jest zgodny?

A4. Przy 20 kartach i dokładnym oczekiwaniu 10 X wyznacz p. Podaj dwa różne uporządkowania dwudziestu spodów zgodne z tym p, nie wskazując rzeczywistej listy. Wyjaśnij, czemu oczekiwanie nie zawiera kolejności.

A5. Dla 3 S i 2 O oblicz oczekiwaną liczbę X. Czy możliwa jest realizacja dokładnie takiej liczby? Podaj dwie całkowite wartości odczytów zgodne z dodatnimi możliwościami przepisu, nie twierdząc, że są równie prawdopodobne.

A6. Napisz krótki podpis do diagramu, który wyraźnie odróżni dwa stany spodów, możliwe odciski i oczekiwaną liczbę.

### B. Realizacja nie jest oczekiwaniem

Przepis bez zmian. Opis wejściowy modelu B zawiera 20 S i 20 O. Cztery osobne fikcyjne realizacje, każda dla 40 kart o tym samym opisie wejściowym, mają odpowiednio 18, 19, 20, 23 odciski X.

B1. Wylicz oczekiwany udział q i liczbę X dla każdej serii. Następnie dla każdej z czterech zapisanych realizacji wylicz udział faktycznie zapisanych X i odejmij oczekiwanie q.

B2. Podstaw cztery odczytane udziały do wzoru na p. Uporządkuj otrzymane wyniki. Który jest równy jawnie podanemu udziałowi spodów, które są niższe i które wyższe? Nie zastępuj jawnego opisu wejścia wynikiem z realizacji.

B3. Zsumuj liczbę X i mianowniki czterech osobnych zbiorów, uzyskując jeden udział łączny. Oblicz odpowiadający mu rachunek p. Czy arbitralnie wybrane cztery odczyty udowadniają, że przy większej liczbie kart każdy wynik będzie równy oczekiwaniu?

B4. Osobny skrajny odczyt to 8 X na 40 kart. Oblicz, co daje proste podstawienie. Wyjaśnij, dlaczego wynik poza zakresem udziałów nie może być uznany za prawdziwy udział, choć sam odczyt jest możliwy w modelu. Nie wprowadzaj korekty ani nowej metody estymacji.

B5. Krótka notatka z jednej karty mówi: „X”. Podaj dwa zgodne z tym zapisem stany spodnie, korzystając z wierszy tabeli, a nie z rankingu prawdopodobieństwa. Wyjaśnij, czego nie wnosi średni udział wszystkich spodów do ustalenia konkretnej pozycji.

B6. Rozróżnij w trzech zdaniach odczyt, oczekiwanie i wynik podstawienia: do każdego przypisz konkretną liczbę z pierwszej realizacji B. Uzasadnij zakres każdego zdania.

### C. Równe wiersze, słabe rozróżnienie

Rozważ tylko trzy hipotetyczne tabele, w których zapisano a i b jako możliwości X:

| Model | a | b |
| --- | ---: | ---: |
| R | 3/4 | 1/4 |
| T | 1/2 | 1/2 |
| U | 3/5 | 2/5 |

C1. Oblicz q dla p=1/4 i p=3/4 w każdym modelu. Porównaj wyniki wewnątrz modelu, a nie między wierszami o różnych p. Który ma takie samo oczekiwanie?

C2. Ustal p dla q=1/2 w R i U. W T podaj wszystkie dopuszczalne p zgodne z q=1/2, zamiast dzielić przez zero. Opisz różnicę między jednoznaczną zależnością wzoru a nieodróżnianiem udziałów.

C3. W R i U zwiększ q z 1/2 do 11/20 (traktuj oba jako dokładnie podane oczekiwania, nie odczyty). Wylicz zmianę p w obu modelach. Wyjaśnij wpływ współczynnika a−b, bez wybierania przepisu dla żadnego realnego zastosowania.

C4. Podaj dwa fantazyjne opisy zbiorów 20 kart, z różnymi liczbami S, które dają w T oczekiwanie 10 X. Dlaczego nawet doskonale znane oczekiwanie nie wystarcza do ustalenia jednego p?

C5. Odwróć nazwy spodów w R: nowy S oznacza dawny O i odwrotnie. Jak zmienią się a, b oraz p dla dawnego p=1/4? Sprawdź, że oczekiwany udział X nie zmienia się. Nie zamieniaj jednocześnie nazw odcisków.

C6. Popraw zdanie „w T brak możliwości odzyskania udziału dowodzi absolutnej ochrony każdej karty”. Wyjaśnij, jakiego twierdzenia dotyczy rachunek i jakiej informacji o świecie nie uwzględnia.

### D. Dwa przepisy i utracona metryka

Drukarnia fikcyjnych znaków przedstawia dwa zbiory o jawnych opisach:

| Zbiór | N | p | a | b |
| --- |---:|---:|---:|---:|
| V | 40 | 3/4 | 3/4 | 1/4 |
| Z | 20 | 1/4 | 1/2 | 1/2 |

D1. Wylicz oczekiwane q i liczbę X osobno dla V i Z. Podaj, jak rozkłada się wrażliwość tych oczekiwań na zmianę p w danym zbiorze.

D2. Wylicz oczekiwany udział X w całej dostawie oraz prawdziwy udział S w całym jawnie opisanym modelu. Czy są tą samą liczbą? Wykaż, czemu nie wolno stosować odwrotności przepisu V bezpośrednio do połączonego oczekiwania.

D3. W nowej wersji raportu zabrakło p dla Z, ale N i przepis Z oraz wszystkie dane V pozostały znane. Wypisz najmniejszy i największy możliwy łączny udział S. Czy oczekiwanie X w całej dostawie zmienia się przy tych dwóch możliwościach?

D4. W osobnym scenariuszu zabrakło także przepisu Z, a jedyną podaną informacją o wyniku Z jest oczekiwanie 10 X na 20 kart. Podaj dwa różne pary a,b z różnymi p, dające ten wynik. Wskaż, której metryki nie da się zastąpić samą liczbą X.

D5. Powstała trzecia kartka z kopią tabeli V, oznaczona tym samym identyfikatorem. Wyjaśnij, czemu nie należy dodawać jej jak nowej serii. Oblicz błędny oczekiwany udział X po takim podwojeniu V i porównaj z poprawnym.

D6. Napisz notatkę o zachowaniu trzech odrębnych informacji: przepisu, rozmiaru zbioru i rodzaju wyniku. Dodaj ograniczenie dotyczące pojedynczych kart i zakaz wnioskowania o ochronie informacji rzeczywistych.

## Interaktywna powtórka oraz źródła

[Pakiet H5P](../h5p/12_9_praktyka_losowy_przepis_i_agregat.h5p) zawiera cztery hotspoty, cztery plansze, oryginalną animację czterech faz w GIF bez pętli, alternatywę tekstową i trzy pytania z feedback. Wszystkie wizualizacje są własne, bez materiału chronionego. Można przejść przez tekst bez animacji; nie jest to narzędzie do losowania lub przetwarzania informacji. Struktura według lokalnego wzorca, statyczna kontrola manifestu, ZIP/CRC, plików i klatek. Nie przeprowadzono importu lub testu renderowania Moodle. [12 pytań samosprawdzenia](12_9_praktyka_losowy_przepis_i_agregat_samosprawdzenie.gift) stanowi odrębny nieoceniany zestaw formujący, statyczny format GIFT.

Źródła: [S. L. Warner, Randomized Response, JASA 1965](https://pubmed.ncbi.nlm.nih.gov/12261830/) (angielski, publiczny abstrakt, historyczne źródło pojęcia); [US Census Bureau, Theory of Randomized Response Techniques, working paper 2016](https://www.census.gov/content/dam/Census/library/working-papers/2016/adrm/cdar2016-03-theory-randomized-response-techniques.pdf) (angielski USA, publiczny PDF, rozdziela wnioskowanie i ochronę). Wspomniane źródła opisują metody badawcze, ale nasz kurs nie stosuje ich do ludzi ani nie przenosi wniosków o prywatności.

Publiczne multimedia do dobrowolnej lektury matematycznej: [Methods 101: Random Sampling, Pew Research Center, ok. 2017](https://www.youtube.com/watch?v=sonXfzE1hvo), angielski USA, wprowadzenie do pojęcia losowania, nie o samym przepisie; [Teorema de la Probabilidad Total. Teorema de Bayes, Universidad Politècnica de València, 2019](https://www.youtube.com/watch?v=62HPZfs5uP0), hiszpański Hiszpania; [Teorema de la probabilidad total, Universidad Carlos III de Madrid, 09.09.2008](https://media.uc3m.es/video/5b3012d98f420863d08b8961), hiszpański Hiszpania. Sprawdzono publiczne adresy i opisy 27.12.2026, nie odtwarzano materiałów. Brak potwierdzenia licencji do powielania lub modyfikacji; tylko linki. Nie użyto cudzych obrazów, muzyki ani fragmentów nagrań.

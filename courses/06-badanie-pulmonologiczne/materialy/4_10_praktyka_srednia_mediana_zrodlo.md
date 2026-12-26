# 4.10 — Ćwiczenie formujące: średnia, mediana i ślad wartości wyjątkowej

**Moduł 4, temat 4.10: kontrola jakości i interpretacja badań.** Samodzielna praktyka logiczno-statystyczna w kontekście umiejętności czytania zestawień, nieoceniana, 60–80 min. Wszystkie dane to fikcyjne liczby papierowych elementów w pudełkach pracowni plastycznej. Nie oznaczają ludzi, badań, urządzeń medycznych, parametrów fizjologicznych, rozpoznań, pomiarów klinicznych ani zaleceń. Nie odkładamy żadnego rzeczywistego postępowania medycznego na podstawie tych ćwiczeń. Materiał wymaga recenzji dydaktycznej przed wykorzystaniem w kursie.

## 🎯 Cztery pola czytania zestawienia

Kontrola jakości informacji wymaga między innymi odróżniania tego, co zapisano, od tego, co obliczono. W kursie 4.10 pojawia się temat jakości i interpretacji; tutaj zajmujemy się wyłącznie statystyką opisową neutralnych fikcyjnych danych. Uczymy się obliczać średnią i medianę dla zbiorów o różnej liczebności, analizować wrażliwość tych miar na jeden skrajny wpis i wyjaśniać, dlaczego jego obecność nie stanowi dowodu pomyłki. Nie wyznaczamy żadnych progów, reguł odrzucania wyników medycznych, kryteriów diagnostycznych ani właściwej metody klinicznej.

NIST w Engineering Statistics Handbook oraz podręczniki OpenStax omawiają różne miary położenia. Średnia arytmetyczna uwzględnia wartość każdego elementu w sumie i liczbę elementów w mianowniku. Mediana jest określana na podstawie uporządkowanych wartości. Dla parzystej liczby wpisów w tym ćwiczeniu przyjmujemy standardową konwencję średniej dwóch środkowych wartości. Zależnie od kształtu rozkładu obie miary mogą odpowiadać na różne pytania. Nie wybieramy uniwersalnej miary, która zawsze jest lepsza.

| Symbol | Pole | Pytanie |
|---|---|---|
| S | suma | Ile papierowych elementów uwzględniono łącznie? |
| N | liczebność | Ile różnych pudełek opisano? |
| M | mediana | Jaka jest środkowa wartość po uporządkowaniu? |
| Ź | źródło | Czy odmienna liczba ma potwierdzenie w karcie źródłowej? |

Jeżeli liczby mają tę samą jednostkę i dotyczą odrębnych pudełek, średnia to S/N. Nie mieszamy jej z medianą ani nie liczymy ponownie tego samego pudełka po skopiowaniu tabeli. Mediana może przyjąć wartość, której nie ma w żadnym pudełku; np. w zestawie 3, 5, 6, 8 środkowe wartości to 5 i 6, zatem mediana to 5,5. Nie oznacza to, że istnieje pudełko z połową kwadratu papieru. Jest to opis położenia zestawu.

Zapis wyjątkowo duży lub mały względem innych wartości jest sygnałem do sprawdzenia źródła, ale sam nie rozstrzyga przyczyny. Może być prawdziwym wynikiem z innego zestawu, może wynikać z pomylenia jednostki albo z błędu przepisywania. W ćwiczeniach niczego nie usuwamy wyłącznie z powodu różnicy. Jeśli obliczamy wersję bez wybranej karty jako eksperyment matematyczny, nazywamy ją warunkowym porównaniem i zachowujemy źródłowy zapis. To zasady rozumienia zestawień, nie procedura postępowania z rzeczywistymi wynikami medycznymi.

![Suma, liczebność, mediana i źródło — cztery pola neutralnego zestawienia](../assets/4_10_praktyka_mapa_srodka.svg)

[H5P: cztery pola S/N/M/Ź](../h5p/4_10_praktyka_mapa_srodka.h5p) — cztery hotspoty, cztery fazy do nawigowania, oryginalny GIF jednokrotny, trzy pytania z feedbackiem. Wariant tekstowy niezależny od animacji: przeczytaj tabelę, przykład rozwiązany i instrukcje stanowisk. Pakiet zapisano oraz sprawdzono statycznie, nie potwierdzono renderu czy importu do Moodle.

## ✍️ Przykład rozwiązany: czy obie miary zmieniają się jednakowo?

Na stole fikcyjnej pracowni umieszczono pięć kart pudełek. Każda liczba oznacza liczbę papierowych kwadratów zgodnie z podpisem, a ID pozwala rozpoznać, czy chodzi o to samo pudełko.

| Karta | K1 | K2 | K3 | K4 | K5 |
|---|---:|---:|---:|---:|---:|
| zapis A | 4 | 5 | 6 | 7 | 8 |
| wariant B | 4 | 5 | 6 | 7 | 28 |

W A suma to 30, liczebność 5, średnia 6. Wartości są już uporządkowane, środkowa to 6. Mediana także wynosi 6. W B suma wzrosła o 20, czyli wynosi 50. Liczebność pozostała 5, średnia wynosi 10. Trzecia wartość w uporządkowanym zbiorze nadal ma wartość 6, więc mediana nie zmieniła się. Różnica średnich to 4, dokładnie 20/5. W tej konkretnej konstrukcji mediana jest niewrażliwa na zmianę najwyższej karty, dopóki pozostaje ona najwyższa. Nie oznacza to, że mediana nigdy się nie zmienia.

Gdyby najwyższa wartość z B była autentycznie potwierdzona, to suma 50 i średnia 10 poprawnie opisywałyby ten zestaw. Mediana 6 poprawnie opisywałaby jego środkową pozycję. Gdyby natomiast autor kart potwierdził omyłkę w przepisywaniu, zmieniłoby się źródłowe ustalenie i wtedy należałoby oddzielnie opisać poprzedni i skorygowany zestaw. Sama obserwacja różnicy między 10 i 6 nie dowodzi żadnego z tych wyjaśnień.

```mermaid
flowchart TD
 A[Odczytaj 5 kart] --> B[Sumuj wartości i podaj N]
 A --> C[Uporządkuj wartości]
 B --> D[Średnia S podzielone przez N]
 C --> E[Mediana ze środka szeregu]
 D --> F[Porównaj miary i zapisz zakres]
 E --> F
 F --> G[Sprawdź źródło odmiennych wpisów]
```

Alternatywa: najpierw ustal identyfikatory i jednostkę; następnie oblicz sumę podzieloną przez liczebność oraz medianę po uporządkowaniu; porównaj te miary, podaj zakres i zweryfikuj źródło wartości wyjątkowej, jeśli jest to pytanie zadania.

W komunikacie opisz obie miary: „Wariant B, pięć kart: suma 50 kwadratów, średnia 10 kwadratów na pudełko, mediana 6. Zmiana karty K5 odpowiada za zmianę sumy o 20; nie ustalono powodu zmiany samego zapisu”. To precyzyjne zdanie nie ukrywa żadnej wartości i nie przypisuje przyczyny bez podstawy.

## 🧩 Pięć stanowisk

### 1. Środek przy liczebności parzystej i nieparzystej

Otrzymujesz karty A z liczbami 12, 3, 7, 5, 8, 1, oraz karty B z liczbami 12, 3, 7, 5, 8. Wszystkie wartości wyrażają liczbę abstrakcyjnych kwadratów papieru w odrębnych pudełkach. Uporządkuj każdy zestaw rosnąco; oblicz S, N, średnią i medianę. Zaznacz dwie środkowe pozycje w A i środkową w B. Podaj wyniki z jednostką.

Następnie w zestawie A zamień tylko 12 na 42, zachowując ID tego pudełka na kartce. Oblicz nową średnią i medianę; nie dodawaj nowej pozycji. Porównaj z wynikiem B przy zachowaniu oryginalnej listy. Czy różnica po usunięciu elementu jest równoważna różnicy po zmianie wartości? Wyjaśnij, gdzie zmienił się mianownik, a gdzie pozostał stały. Zaproponuj etykietę, która nie myli wariantów A, B i A2. Dodatkowo sprawdź rachunek dla A2 poprzez dodanie różnicy do wcześniej obliczonej sumy, nie przez ponowne sumowanie wszystkich wartości.

### 2. Ta sama średnia, trzy różne zestawy

| zestaw | wartości kart |
|---|---|
| C | 6, 6, 6, 6, 6 |
| D | 1, 2, 6, 9, 12 |
| E | 2, 3, 4, 5, 16 |

Policz sumę, średnią, medianę, minimum i maksimum każdego zestawu. Następnie oblicz prosty rozstęp jako maksimum minus minimum. Nie stosuj żadnych progów ani reguł wartości odstających. Napisz, czy wszystkie zestawy mają tę samą średnią i czy to oznacza, że mają identyczne wartości. Które zestawy mają także tę samą medianę? Czy C i D są równoważne dla osoby, która pyta o rozkład kwadratów między pudełkami? Uzasadnij odpowiedź co najmniej dwoma faktycznymi obliczeniami.

Własna próba: stwórz pięć nieujemnych liczb całkowitych o sumie 30 i medianie 5. Wypisz je w kolejności rosnącej i sprawdź, czy spełniasz oba warunki. Czy da się wskazać więcej niż jedno rozwiązanie? Podaj drugi przykład, który różni się rozstępem. Zobacz, że jeden zestaw miar nie pozwala zawsze odtworzyć pełnego zestawu kart.

### 3. Wrażliwość na liczbę i pozycję zmienianego wpisu

Zestaw F to 2, 4, 6, 8, 10. W kopii F1 zmień wyłącznie 10 na 40. W kopii F2 zmień wyłącznie 6 na 40. Obie kopie porównuj niezależnie z oryginalnym F. Dla każdej oblicz sumę, N, średnią i medianę. Która kopia daje zmianę średniej o 6, a która o 6,8? Która zmienia medianę? Dlaczego sama informacja „zamieniono jeden wpis na 40” nie wystarcza do ustalenia zmiany mediany?

Dodatkowe zadanie: w oryginalnym F zmień dwa wpisy 4→3 i 8→9. Czy suma i średnia zmieniają się? Czy zmieniła się mediana? Podaj jedno zdanie, które będzie odróżniało niezmienność wszystkich trzech miar od niezmienności pełnego zestawu. Nie wyciągaj przyczynowych wniosków z wartości, ponieważ te kopie to tylko konstrukcje arytmetyczne.

### 4. Wartość wyjątkowa, źródło i warunkowa analiza

Fikcyjny dziennik pudełek G1 ma sześć pozycji, a piąta liczba zaskakuje opiekuna wystawy:

| karta | K21 | K22 | K23 | K24 | K25 | K26 |
|---|---:|---:|---:|---:|---:|---:|
| G1 | 3 | 4 | 5 | 6 | 32 | 7 |

Oblicz średnią i medianę pełnego zbioru. Oblicz wariant G1-P bez K25 jako jawne porównanie matematyczne, nie usunięcie dokumentu. Następnie rozważ dwa niezależne pisemne świadectwa od autora fikcyjnych kart: G2 potwierdza 32; G3 potwierdza, że przepisano złą liczbę i źródłowy zapis to 8. Oblicz średnią i medianę G2 i G3, zachowując sześć ID. Co powiedziałbyś odbiorcy, który chciałby po prostu wymazać 32 dlatego, że różni się od pozostałych liczb? Wymień, w którym wariancie zmienia się liczebność, a w którym treść jednej karty.

Wypełnij cztery wiersze raportu: pełny G1, hipotetyczny G1-P, potwierdzony G2, skorygowany G3. Pisz jawnie, jaki status wynika z treści zadania. Nie ma tu żadnej reguły automatycznego wykrywania błędów; zamiast tego porównujemy dokładne źródła.

### 5. Brak, duplikat i uczciwy podpis

| ID | wartość | status |
|---|---:|---|
| H1 | 0 | potwierdzona |
| H2 | 4 | potwierdzona |
| H3 | 6 | potwierdzona |
| H4 | — | brak informacji |
| H5 | 8 | potwierdzona |
| H5 | 8 | kopia tego samego ID |
| H6 | 10 | potwierdzona |

Wypisz wszystkie różne zaplanowane ID, następnie tylko potwierdzone różne ID. Oblicz S, N, średnią i medianę potwierdzonej części. Co powstanie, jeśli bezmyślnie potraktujemy brak H4 jako zero i skopiowane H5 jako dodatkowe pudełko? Policz ten błędny wariant i zapisz, dlaczego wynik obliczeniowy nie jest poprawnym opisem danych. Porównaj z prawidłowym odczytem. Czy potwierdzone zero H1 wolno odrzucić tylko dlatego, że ma wartość 0?

Na koniec rozważ informację, że H4 otrzymało potwierdzoną wartość 12. Oblicz nowy zestaw sześciu różnych ID. Przygotuj podpis z dwiema wersjami, wyjaśniający, jak zmieniła się kompletność i czy średnia albo mediana zmieniły się z powodu dołączenia nowej informacji. Nie stwierdzaj, że miary opisują zmianę stanu pudełek w czasie; zadanie dotyczy zmiany wiedzy o tym samym katalogu. Zadaj autorowi neutralne pytanie o ewentualny następny nieczytelny wpis.

## 🔗 Źródła i multimedia

- [NIST/SEMATECH Engineering Statistics Handbook — Measures of Location](https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm), EN, różne definicje miar położenia i ich wrażliwość.
- [OpenStax — Introductory Statistics: Measures of the Center of the Data](https://openstax.org/books/introductory-statistics/pages/2-5-measures-of-the-center-of-the-data), EN; średnia i mediana, przykłady statystyczne.
- [Khan Academy — Impact on median and mean when removing lowest value example](https://www.youtube.com/watch?v=-2OOBEBq9-4), Sal Khan/Khan Academy, 04.08.2015, EN.
- [KhanAcademyRussian — The Impact of Outliers on the Median and Mean (Video 16)](https://www.youtube.com/watch?v=SJ5VkDfSFD8), 11.04.2019, RU (dubbing), językowy materiał porównawczy tego samego dostawcy edukacyjnego.
- [A Ciência da Estatística — What are the differences between AVERAGE and MEDIAN?](https://www.youtube.com/watch?v=1JJK8o6AELQ), publikacja 19.10.2020, kanał portugalskojęzyczny, opis dostępny po angielsku. Język audio niepotwierdzony.

Sprawdzono metadane 26.12.2026. Nie potwierdzono odtworzenia, kompletności napisów ani licencji na ponowne wykorzystanie nagrań. Podano tylko linki; ilustracja i animacja w tym pakiecie są autorskie. Nie kopiujemy zasobów z filmów. Dwa materiały Khan Academy nie są niezależnymi źródłami naukowymi, służą wyłącznie ćwiczeniu obliczeń. Całość można wykonać bez filmów.

Po własnej pracy przejdź do [klucza](4_10_praktyka_srednia_mediana_zrodlo_klucz.md) i [samotestu](4_10_praktyka_srednia_mediana_zrodlo_samotest.md). Brak punktacji, oceny i progu zaliczenia.

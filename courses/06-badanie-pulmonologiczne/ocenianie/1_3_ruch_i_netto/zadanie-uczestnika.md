# 1.3 — Zaliczana pracownia: ruch w obu kierunkach i zmiana netto

**Powiązanie:** [1.3 Fizjologia oddychania](../../1_3_fizjologia_oddychania.md), części 2–5, w szczególności rozróżnienie przemieszczania powietrza, przepływu krwi i dyfuzji oraz wpływ powierzchni i różnicy potencjału wymiany. To niezależne zadanie sprawdzające, a nie zmiana lekcji. Wszystkie wartości, jednostki, karty i zdarzenia są abstrakcyjnym modelem papierowym. Nie używamy pomiarów fizjologicznych, danych osób, wzorców klinicznych ani sprzętu. Model nie oblicza rzeczywistej wentylacji, transferu gazów, saturacji, stanu tkanek lub potrzeb leczniczych.

## 🎯 Oczekiwane efekty

Uczestnik odróżnia ruch pojedynczych elementów od zmiany netto zbioru; rozpoznaje różnicę między stanem magazynu a liczbą przejść w określonym przedziale. Rozumie, dlaczego podobny wynik netto może powstać z odmiennych przepływów w obu kierunkach i dlaczego suma ruchów nie jest tym samym co wynik netto. Potrafi sprawdzić zachowanie całkowitej liczby znaczników w układzie zamkniętym, rozpoznać otwarcie granicy modelu, odróżnić pole powierzchni od liczby aktywnych połączeń oraz wskazać warunki używania uproszczonego wskaźnika. Odróżnia nazwę procesu fizjologicznego od liczby w ćwiczeniu, i nie przenosi umownych wartości do rzeczywistych badań.

Przygotuj dwie kartki podpisane A i B, dwadzieścia małych kartoników bez związku z rzeczywistymi obiektami, ołówek i arkusz odpowiedzi. Jeśli nie masz kartoników, narysuj kreski w dwóch kolumnach. Zamiast koloru stosuj również literę i symbol kierunku. Możesz wykonać zadanie bez animacji i bez korzystania z programów. Nie wykonuj rzeczywistych ćwiczeń oddechowych ani prób z substancjami, cieczami czy gazami. Prowadzący ocenia wyjaśnienie zależności w fikcyjnym modelu, a nie sprawność fizyczną czy jakikolwiek parametr zdrowia.

## 📘 Słownik

W fizjologii wentylacja oznacza przemieszczanie powietrza, perfuzja przepływ krwi przez obszar naczyniowy, a dyfuzja jest procesem transportu wynikającym z ruchu cząsteczek i różnic warunków między obszarami. Są to powiązane, ale nie identyczne pojęcia. W rzeczywistej wymianie gazowej znaczenie mają m.in. różnice ciśnień parcjalnych, własności gazu, powierzchnia i geometria bariery. Nie utożsamiamy ich z umowną liczbą papierowych znaczników. Źródło teoretyczne do lektury: [OpenStax, Anatomy and Physiology 2e, §22.4 Gas Exchange](https://openstax.org/books/anatomy-and-physiology-2e/pages/22-4-gas-exchange).

W naszym modelu znacznik jest pojedynczym obiektem zachowywanym podczas przejścia między dwiema kartkami. Stan opisuje liczbę znaczników na kartce w danej chwili. Zdarzenie opisuje pojedyncze przejście. Sumę zdarzeń określamy jako liczbę wszystkich przejść w obu kierunkach. Zmiana netto A→B to liczba przejść A→B minus liczba przejść B→A. Zmiana netto może wynosić zero pomimo wystąpienia zdarzeń w obu kierunkach. Liczba zdarzeń może przekraczać liczbę obiektów, gdy ten sam obiekt przechodzi więcej niż raz.

Nie mylmy znaczenia znaku z wartością: dodatnia zmiana netto A→B oznacza przewagę tego kierunku, ujemna przewagę kierunku przeciwnego. To wyłącznie konwencja rachunkowa pracowni. W fizyce różnica stężeń lub ciśnień nie jest liczbą znaczników, a model papierowy nie opisuje rzeczywistej losowości ruchu cząsteczek ani dynamiki dyfuzji. W zadaniu liczby zdarzeń podano z góry; nie przewidujemy ich na podstawie samego stanu początkowego.

![Dwa pola modelu, strzałki w obu kierunkach i różnica netto](../../materialy/1_3_ocena_ruch_i_netto.svg)

~~~mermaid
flowchart LR
 A["Kartka A: stan początkowy"] -->|"Przejścia A do B"| B["Kartka B: stan początkowy"]
 B -->|"Przejścia B do A"| A
 A --> C["Bilans całkowity"]
 B --> C
 C --> D["Różnica netto i zakres wniosku"]
~~~

Alternatywa: liczymy osobno przejścia A→B i B→A, sumę zdarzeń oraz różnicę obu kierunków. W modelu zamkniętym suma znaczników A i B przed oraz po przejściach pozostaje równa. Brak zmiany netto nie musi oznaczać braku przejść.

## 🧩 Stacja 1. Stan początkowy i dwa kierunki

Każdy wiersz jest niezależnym przebiegiem. Wszystkie zdarzenia dotyczą wyłącznie kartek A i B, nie ma wejścia ani wyjścia poza model.

| Karta | Początkowo A | Początkowo B | Przejścia A→B | Przejścia B→A |
|---|---:|---:|---:|---:|
| A1 | 12 | 8 | 5 | 2 |
| A2 | 10 | 10 | 4 | 4 |
| A3 | 8 | 12 | 1 | 4 |
| A4 | 10 | 10 | 0 | 0 |

### Zadanie 1

Oblicz końcowe stany A i B, sumę znaczników przed i po, liczbę wszystkich przejść oraz zmianę netto A→B. Wskaż parę wierszy, której końcowy stan jest taki sam pomimo różnych liczb zdarzeń. Wyjaśnij różnicę między A2 i A4 przy interpretacji samego wyniku netto. Porównaj znaczenie zmian dodatniej i ujemnej. Użyj słów „przejścia odnotowane” i „zmiana netto”; nie zastępuj ich ścisłym wnioskiem o rzeczywistym ruchu cząsteczek.

## 🔁 Stacja 2. Ta sama zmiana netto, różne historie

Wszystkie przebiegi rozpoczynają się od 14 kartoników na A i 6 na B. Są niezależne, z tą samą konwencją liczenia.

| Karta | A→B | B→A |
|---|---:|---:|
| B1 | 4 | 1 |
| B2 | 8 | 5 |
| B3 | 3 | 0 |
| B4 | 5 | 5 |

### Zadanie 2

Rozpisz końcowe stany i liczby przejść łącznie dla każdego wiersza. Znajdź przebiegi o identycznym wyniku netto. Czy z identycznego końcowego stanu można rozpoznać, czy ruch odbywał się w obu kierunkach? Podaj konkretny kontrprzykład z tabeli. Czy większa liczba wszystkich przejść zawsze daje większą zmianę netto? Zapisz przykład i wyjaśnienie. W modelu nie podano identyfikatorów znaczników, dlatego nie wiadomo, ile różnych obiektów wykonało przejście. Zaproponuj dopisek do rejestru, który pozwoliłby rozróżnić liczbę zdarzeń i liczbę odrębnych obiektów.

## 📦 Stacja 3. Granica układu

Przyjmij, że wejście oznacza wyłącznie dodanie znacznika z osobnego pudełka do kartki A, a wyjście wyłącznie usunięcie z kartki B do tego pudełka. To fikcyjny model zewnętrznego magazynu, nie układ oddechowy.

| Karta | Start A/B | A→B | B→A | Wejście do A | Wyjście z B |
|---|---|---:|---:|---:|---:|
| C1 | 10/10 | 3 | 1 | 0 | 0 |
| C2 | 10/10 | 3 | 1 | 4 | 0 |
| C3 | 10/10 | 3 | 1 | 0 | 4 |
| C4 | 10/10 | 3 | 1 | 4 | 4 |

### Zadanie 3

Oblicz końcowy stan A i B oraz łączny stan układu. Dla każdej karty podaj osobno zmianę netto transgraniczną A→B oraz zmianę całkowitej liczby znaczników A+B. Wyjaśnij, dlaczego wszystkie cztery mają tę samą różnicę przejść A→B, ale nie ten sam stan całkowity. Porównaj C1 i C4: czy zachowanie sumy stanu dowodzi, że układ był zamknięty? Wskaż jawne wejście i wyjście w C4. Zapisz bilans słowny dla C2. Nie przypisuj wejściu i wyjściu znaczeń niepodanych w modelu.

## 📐 Stacja 4. Powierzchnia, odcinek i umowny wskaźnik

Odcinki i pola przedstawiono jako zwykłe prostokąty na papierze. W pracowni zdefiniowano w pełni abstrakcyjny wskaźnik W równy A razy G podzielone przez L. A oznacza liczbę jednakowych pól wzoru graficznego, G ustaloną różnicę liczbową między kartkami, a L liczbę odcinków drogi w schemacie. Nie są to wartości fizjologiczne ani jednostki fizyczne; W nie przedstawia rzeczywistej szybkości wymiany gazów.

| Karta | A | G | L |
|---|---:|---:|---:|
| D1 | 2 | 6 | 3 |
| D2 | 4 | 6 | 3 |
| D3 | 2 | 12 | 3 |
| D4 | 2 | 6 | 6 |
| D5 | 4 | 6 | 6 |

### Zadanie 4

Policz W dla każdej karty według jawnej definicji. Porównaj D1 i D2, D1 i D3 oraz D1 i D4. Wskaż, które składniki zostały zmienione i jak zmienił się wynik. Znajdź różne zestawy parametrów o tej samej wartości W. Co wynika z ich równości, a czego nie można z niej ustalić? Wskaż przynajmniej trzy cechy rzeczywistego procesu fizycznego pominięte w tym modelu, korzystając z części teoretycznej. Wyjaśnij, dlaczego nie wolno interpretować W jako rzeczywistej wartości dyfuzji lub kryterium klinicznego.

## 🕰️ Stacja 5. Równe stany, inne czasy obserwacji

W rejestrze papierowego modelu stosujemy fikcyjne jednostki czasu T; tylko zdarzenia przejść są zliczane. W każdym przebiegu początek A/B wynosi 10/10.

| Karta | Długość przedziału T | A→B | B→A |
|---|---:|---:|---:|
| E1 | 2 | 4 | 2 |
| E2 | 4 | 4 | 2 |
| E3 | 2 | 7 | 5 |
| E4 | 4 | 7 | 5 |

### Zadanie 5

Oblicz sumę przejść, zmianę netto oraz obie liczby odniesione do długości danego przedziału. Wskaż, które karty mają identyczne końcowe stany. Porównaj E1 z E2 i E3 z E4, zachowując nazwy mierników. Czy znajomość wyniku w pełnym przedziale wystarcza do ustalenia liczby przejść w każdej jego połowie? Jeżeli nie, opisz dwie możliwe różne historie E2 zgodne z łącznym zestawieniem. Nie zakładaj stałej liczby zdarzeń w czasie tylko dlatego, że można obliczyć średnią.

## 🧭 Stacja 6. Raport z granicami

W szkoleniowym rejestrze F zebrano następujące dane. Kartki A i B są dwoma obszarami modelu, trzeci obszar C to pudełko zewnętrzne. Nie ma połączeń innych niż wymienione.

| Karta | Początek A/B | A→B | B→A | C→A | B→C |
|---|---|---:|---:|---:|---:|
| F1 | 9/11 | 4 | 3 | 0 | 0 |
| F2 | 9/11 | 7 | 6 | 0 | 0 |
| F3 | 9/11 | 4 | 3 | 2 | 2 |
| F4 | 9/11 | 0 | 0 | 0 | 0 |

### Zadanie 6

Utwórz raport w czterech polach: granica modelu, bilans stanów, zdarzenia wewnętrzne i zewnętrzne, ograniczenia wniosku. Policz stan końcowy A i B, sumę wewnętrznych przejść i zmianę netto A→B. Wskaż, które przebiegi mają taki sam wynik netto, ale różne historie. Wyjaśnij, dlaczego F3 i F1 mogą mieć tę samą łączną liczbę znaczników A+B, lecz odmienne stany każdej kartki i odmienny charakter granicy. Nie dodawaj brakujących zdarzeń ani nie próbuj odtwarzać modelu rzeczywistego transportu gazów.

## 📦 Oddanie

Oddaj sześć samodzielnych rozwiązań i raport. Po otrzymaniu klucza przejdź do [banku GIFT](../../question-bank/1_3.gift) z dwunastoma pytaniami. [H5P: cztery pola bilansu](../../h5p/1_3_ocena_ruch_i_netto.h5p) jest odrębnym materiałem wizualnym; równoważny wariant bez aplikacji to powyższy diagram i pełny opis słowny. Zadanie nie mierzy zdolności do wykonania jakiejkolwiek procedury.

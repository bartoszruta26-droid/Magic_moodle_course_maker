# 65.1 — Dodatkowa informacja znaku: zgodność, przewidywanie i redundancja

🧩 Nieoceniane ćwiczenie formujące do [psychologii ogólnej, rozwojowej i klinicznej](../65_1_psychologia_ogolna_rozwojowa_i_kliniczna.md), semestr VI czteroletniego kursu. Wszystkie karty stanowią fikcyjny, z góry wydrukowany zbiór symboli dla katalogu wystawy. Nie są opisami osób, organizmów, bodźców, reakcji, doświadczeń, zachowań ani stanu zdrowia. Nie prowadzimy warunkowania, eksperymentów lub terapii. Zadań nie stosujemy wobec ludzi ani zwierząt. Pojęcia historyczne służą wyłącznie lekturze literatury; rachunek jest autorskim modelem formalnym.

## 🎯 Co będziesz umieć?

- Odróżniać fakt wspólnego wystąpienia dwóch znaczników od dodatkowej informacji dostarczanej przez jeden przy ustalonej regule drugiego.
- Sprawdzać zakres konkurencyjnych opisów na tej samej tabeli, a nie przypisywać znakowi własność na podstawie pojedynczego zgodnego wiersza.
- Oddzielać zaobserwowany wynik, wynik modelu oraz brak danych. Wskazywać kontrprzykłady rozstrzygające między regułami.
- Rozpoznawać, kiedy jedna reguła wystarcza do wyjaśnienia obecnych kart, lecz nie określa wszystkich możliwych kart. Unikać nieuprawnionego wniosku, że znak jest zawsze zbędny.

## 1. Teoria wąskiego modelu papierowego

W historycznej psychologii uczenia problem redundantnego predyktora jest kojarzony z badaniami nad tzw. blokowaniem (Kamin, 1969). Istotne poznawczo pytanie brzmi, czy współwystąpienie elementów wystarcza, aby każdemu z nich przypisać niezależną wartość informacyjną. Opracowanie terminologii historycznej wykazuje, że nie jest to prosta tożsamość. Nie odtwarzamy empirycznych procedur z tej historii, nie analizujemy rzeczywistego nabywania zachowania, nie przenosimy wniosków na skuteczność terapii. Formalna plansza, którą wykorzystujemy niżej, nie jest modelem biologicznym ani psychometrycznym.

W katalogu wyobrażonej galerii na karcie widnieją dwie rubryki A i X oraz rubryka wynikowa Y. Wartości A oraz X to 0 albo 1 i mówią wyłącznie o obecności umownego znaku graficznego na arkuszu. Y wynosi 0, 1 lub 2 i oznacza liczbę piktogramów na tej samej kartce. Rubryka może również pozostawać nieczytelna, co oznaczamy pytajnikiem. Zero jest odczytaną liczbą, natomiast pytajnik nie jest liczbą.

Wersja P przewiduje Y = A. Wersja Q przewiduje Y = A + X. Wersja R przewiduje Y = maks(A,X), a wersja S przewiduje Y = A·X. Wszystkie są definicjami hipotetycznych reguł zapisu, a nie mechanizmami psychologicznymi. Nie modyfikujemy reguł podczas porównywania ich z kartami. Przewidywanie F(A,X) obliczamy tylko w zadeklarowanej wersji F. Następnie dla kompletnego wiersza wyznaczamy resztę Y − F(A,X). Reszta zero oznacza zgodność liczbową tego wiersza z oznaczonym modelem. Nie świadczy automatycznie o prawdziwości modelu w całej przestrzeni kart.

| A | X | P | Q | R | S |
|---:|---:|---:|---:|---:|---:|
|0|0|0|0|0|0|
|0|1|0|1|1|0|
|1|0|1|1|1|0|
|1|1|1|2|1|1|

W kolumnach P i R przy A=1 brak różnicy we wszystkich dwóch możliwościach X. Przy A=0 sytuacja jest inna. R zależy od X tylko gdy A=0; Q zależy od niego w obu położeniach A. S zależy od X tylko gdy A=1. Ta różnica jest treścią porównania, nie wartością moralną znaku. Wniosek o redundancji zawsze wymaga podania tła i konkretnej reguły.

Dodatkową informację opisujemy przez kontrast D(A)=F(A,1)−F(A,0). D(P) jest zero dla obu rzędów. D(Q) jest jeden dla obu rzędów. D(R) to (1,0) przy kolejności rzędów A=0, A=1. D(S) to (0,1). Zapis jednej liczby D bez A traci ważną własność kontekstu. Zapis dwóch liczb nie dowodzi mechanizmu powstania kart. Jeżeli dysponujemy tylko wierszem A=1,X=1, nie możemy policzyć kontrastu empirycznego nawet w pierwszym z tych kontekstów: wiersz X=0 jest odrębnym niezbędnym składnikiem.

Wiele zgodnych kart może pochodzić z tej samej rubryki. Jeżeli dziesięć arkuszy zawiera wyłącznie kombinację (1,1,1), wszystkie trzy modele P,R,S są zgodne z każdym arkuszem, a Q jest niezgodny. Powielenie takiego wiersza nie zwiększa liczby sprawdzonych kombinacji. Liczba zgodnych kart i liczba rozróżnionych konkurencyjnych reguł są różnymi cechami dokumentacji.

Ważna jest też różnica między niezależnością efektu od tła i brakiem efektu. Q ma kontrast identyczny w obu rzędach, lecz nie jest zerowy. P ma również kontrast identyczny, ale zerowy. R i S zmieniają kontrast między rzędami, ale w przeciwnych kierunkach. Czysto formalna różnica kontrastów opisuje własność reguły, nie dowód przyczyny. Nie wyprowadzamy jej z samej częstości wystąpień.

![Cztery plansze: P i R zgodne w wierszach A=1; Q daje dwa znaki przy AX; rozstrzygnięcie P/R na wierszu A=0 X=1; brak wiersza pozostawia dwie możliwości.](65_1_praktyka_dodatkowa_informacja_znaku.svg)

```mermaid
flowchart TD
  A["🗂️ Odczyt A, X, Y"] --> B["Reguła P, Q, R albo S"]
  B --> C["Oblicz wartość F i resztę"]
  C --> D{"Czy modele różnią się na tej karcie?"}
  D -->|Tak| E["Porównaj z odczytanym Y"]
  D -->|Nie| F["Zachowaj obie możliwości"]
  E --> G["Zapisz zakres: konkretny wiersz"]
  F --> G
```

Alternatywa: najpierw ustalamy odczyt i wersję modelu. Potem porównujemy wartości. Jeśli oba modele przewidują to samo, karta nie rozstrzyga między nimi. Jeśli przewidują inaczej, znany wynik może wykluczyć jeden z nich w tym wierszu. Pytajnik nie wyklucza żadnego modelu tylko dlatego, że pole jest nieczytelne.

## 2. Rozwiązany przykład W

Katalog W ma wpisy W1 (1,0,1), W2 (1,1,1), W3 (0,0,0). Zakładając, że wszystkie należą do jednej wersji zapisu, dla P otrzymujemy przewidywania 1,1,0, dla Q 1,2,0, dla R 1,1,0, dla S 0,1,0. P i R pasują do wszystkich trzech. Q odrzucamy przez W2; S odrzucamy przez W1. Nie wybieramy P tylko dlatego, że zapis P jest krótszy. Krótkość nie jest obserwacją brakującego pola. Nie wybieramy też R dlatego, że uwzględnia dwa znaki. Oba pozostają w grze na sprawdzonym zakresie.

Widzimy, że dla A=1 wynik przy X=0 i X=1 jest taki sam. W tym kontekście empiryczny kontrast wynosi zero. Brak W4 (0,1,Y) oznacza brak podstaw do wyznaczenia drugiego kontrastu. Gdyby dodatkowy z góry wydrukowany wiersz W4 zawierał Y=0, pasowałby do P, przecząc R. Gdyby zawierał Y=1, pasowałby do R, przecząc P. Gdyby zawierał Y=2, oba pozostałe modele miałyby niezgodność, a nie powód do cichej zmiany definicji. To trzy hipotetyczne wersje tabeli, nie zalecenie przeprowadzania eksperymentu.

Gotowy uczciwy opis: „W na trzech kompletnych wierszach zgadza się z P i R. Wiersz (0,1) nie jest dostępny. Dodatkowa wartość X przy A=1 wynosi zero w tej tabeli. Nie ustalono dodatkowej wartości X przy A=0. Wynik nie dowodzi mechanizmu tworzenia arkuszy”. Porównaj to z błędnym zdaniem „X nie ma znaczenia”. To drugie zdanie gubi warunek tła i rozciąga wniosek na niesprawdzone kombinacje.

## 3. Pracownia na papierze: cztery stacje

Przygotuj pustą tabelę odpowiedzi z kolumnami ID, odczyt, F, reszta, wniosek i warunek. Wszystkie dane są już wydrukowane poniżej. Nie trzeba obserwować, próbować ani testować niczego na innych osobach. Czas pozostaje dowolny. Zapis `?` oznacza nieznaną wartość. Można korzystać z tablicy teoretycznej, a następnie porównać rozumowanie z kluczem.

### 🟦 Stacja A — liczba kart nie zastępuje zakresu

| ID | A | X | Y |
|---|---:|---:|---:|
|A1|1|1|1|
|A2|1|1|1|
|A3|0|0|0|
|A4|1|0|1|
|A5|0|1|?|

1. Oblicz pełne wektory czterech przewidywań dla A1–A4. Zapisz kolejność, ponieważ A1 i A2 są osobnymi egzemplarzami tej samej kombinacji.
2. Dla każdej reguły policz liczbę zgodnych wierszy spośród czterech kompletnych. Powiedz, czy ta liczba określa zgodność na wszystkich czterech kombinacjach A,X.
3. Wykaż konkretnym wierszem, dlaczego S nie przechodzi tego zestawu. Wskaż analogicznie, gdzie odpada Q, nie używając ogólnego określenia „gorszy”.
4. Zapisz przewidywania dwóch pozostałych reguł dla A5. Nie wpisuj żadnej z nich jako odczytanej wartości. Wyjaśnij różnicę między takim przewidywaniem a uzupełnieniem danych.
5. Rozważ dwie niezależne podane wersje papieru: A5 ma nadruk Y=0 albo Y=1. W każdej wskaż, która z pozostałych hipotez zachowuje zgodność ze wszystkimi wierszami.
6. Wyobrażona korekta katalogu dodaje sześć kopii A1. Ile będzie kompletnych wierszy, a ile różnych par A,X wśród nich? Czy nowa liczba kopii rozstrzyga P/R? Uzasadnij bez porównywania osób.

### 🟨 Stacja B — znaczenie znaku zależy od tła

Każdy zestaw jest całkowicie wydrukowany i opisuje inną fikcyjną regułę. Oto wartości Y dla kolejności par (0,0), (0,1), (1,0), (1,1):

| Zestaw | 00 | 01 | 10 | 11 |
|---|---:|---:|---:|---:|
|B1|0|1|1|1|
|B2|0|1|1|2|
|B3|0|0|0|1|
|B4|0|0|1|1|

1. Dopasuj kolejno P,Q,R,S do zestawów. Każde dopasowanie sprawdź na czterech wierszach, nie wyłącznie na wartości 11.
2. Wyznacz D(0) oraz D(1) dla każdego zestawu. Zapisz obie wartości jako uporządkowaną parę, zamiast sumować je przed porównaniem.
3. Które zestawy mają taki sam kontrast w obu warunkach? Który z nich nie zależy od X przy żadnym A? Wyjaśnij, dlaczego te twierdzenia nie są tożsame.
4. Odwróć rolę rubryk: teraz kontrast E(X)=Y(1,X)−Y(0,X) opisuje dodatkową wartość A przy X. Policz pary E dla B1 oraz B4 i wykaż, w którym przypadku zamiana ról daje różny rezultat.
5. Oblicz D(1)−D(0) dla B1–B4. Porównaj znak tej różnicy, nie nazywając go dobrym lub złym efektem. Co oznacza zero przy B2 wobec niezerowych pojedynczych kontrastów?
6. Kartę B1 drukuje drugie wydanie z identycznym Y dla 00 i 11, lecz Y=0 dla 01 i 10. Ustal, czy zmieniła się reguła względem B1 i z którym innym kompletnym zestawem teraz zgadza się wydanie. Wyjaśnij, dlaczego sprawdzenie jedynie dwóch skrajnych kombinacji tego nie ujawni.

### 🟩 Stacja C — wspólna informacja, odmienny model

| ID | A | X | Y | Opis edycji |
|---|---:|---:|---:|---|
|C1|1|1|1|J|
|C2|0|0|0|J|
|C3|1|0|1|K|
|C4|0|1|1|K|
|C5|0|1|0|J|
|C6|1|1|2|K|

1. Dla edycji J znajdź wszystkie zgodne modele z listy P,Q,R,S. Nie dołączaj wierszy K.
2. Dla edycji K wykonaj taki sam rachunek. Wykaż wierszem, który odróżnia jej zgodny model od R.
3. Zapisz pełny czterowierszowy wynik predykcji każdego ustalonego modelu. Wskaż kombinacje brakujące w odpowiedniej edycji i oznacz przewidywanie jako przewidywanie, nawet jeśli model jest jednoznaczny wśród czterech kandydatów.
4. Rozważ ignorujące edycję połączenie C1 i C6. Czy jedna deterministyczna funkcja A,X może dać oba nadruki? Uzasadnij, porównując identyczne argumenty i odmienne wyniki, bez oskarżania autorów kartek.
5. Czy porównanie częstości Y=1 w edycjach J i K zastępuje porównanie D(0),D(1)? Wylicz częstości i opisz, które kombinacje nie występują w każdym zbiorze. 
6. Zaproponuj neutralne zdanie archiwalne, które zachowuje różnicę między etykietą edycji, zgodnością z modelem i powodem zmiany. Nie przypisuj przyczyny, której nie ma w tabeli.

### 🟪 Stacja D — modele spoza listy i puste pole

Zbiór D zawiera (0,0,0),(1,0,1),(1,1,1), ale brak pary (0,1). Oprócz P i R rozważmy T, którego tablica wartości to 0,2,1,1 dla kolejności 00,01,10,11. T nie jest żadną z wcześniejszych czterech reguł, ale jest dobrze określoną hipotetyczną funkcją na czterech parach.

1. Porównaj przewidywania P,R,T na trzech znanych kartach. Czy da się wskazać jedną regułę bez dodatkowego założenia ograniczającego listę modeli?
2. Oblicz D(0) i D(1) dla T. Czy zerowy drugi kontrast wystarcza do odróżnienia jej od pozostałych?
3. Podaj wszystkie trzy możliwe wyniki Y na brakującym wierszu, jeśli dopuścimy tylko P,R,T. Oznacz każdy jako wynik modelowy i nie wybieraj go według własnych preferencji.
4. Załóż teraz kompletny nadruk 0,1,1,1. Który model spośród P,R,T pozostaje zgodny? Czy oznacza to, że każda reguła, która na tej czteroelementowej dziedzinie daje te same wartości, musi mieć taki sam opis słowny? Podaj alternatywną definicję.
5. W innym fragmencie D rubryka A jest nieczytelna, X=1 i Y=1. Rozważ oddzielnie możliwe A=0 i A=1. Czy przy tym odczycie sam wynik Y wystarczy do ustalenia A bez wiedzy o modelu?
6. Przygotuj krótką notę ograniczeń składającą się z trzech zdań: co wiadomo, co jest hipotezą oraz czego nie można powiedzieć o zjawiskach psychologicznych. Wskaż konkretnie warunek, który utrzymuje odrębność modelu i rzeczywistości.

## 4. 🔄 Samodzielna aktywność i materiały

Po pracy przejdź do [klucza i samooceny](65_1_praktyka_dodatkowa_informacja_znaku_klucz.md) i [12 pytań samosprawdzenia](65_1_praktyka_dodatkowa_informacja_znaku_samosprawdzenie.gift). Nie ma punktów ani klasyfikacji osoby. [Pakiet H5P](../h5p/65_1_praktyka_dodatkowa_informacja_znaku.h5p) zawiera mapę z czterema hotspotami, cztery ręcznie przełączane plansze, autorską czteroklatkową animację GIF oraz trzy pytania z feedbackiem. Jest alternatywa tekstowa. Animacja nie jest potrzebna do rozwiązania zadań; statyczne SVG i powyższe tablice pokazują identyczny sens. Pakiet został przygotowany zgodnie ze sprawdzonym miejscowym schematem, zwalidowany statycznie, nie importowany ani uruchamiany w Moodle.

## 5. 📚 Źródła i materiały kontekstowe

- L. J. Kamin (1969), *Predictability, surprise, attention, and conditioning*, historyczna publikacja wymieniona w [bibliografii Cambridge University Press](https://www.cambridge.org/core/books/mechanisms-in-classical-conditioning/F6B783AB42AB8F28C808D919283935AE). Nie odtwarzamy procedur i nie cytujemy treści rozdziału.
- [Kamin blocking, Scholarpedia](https://www.scholarpedia.org/article/Kamin_blocking), opracowanie pojęcia i różnych interpretacji. Uwaga: źródło opisuje historyczne doświadczenia, które nie stanowią zadań kursu ani wzorca działania.
- [Transfer and blocking, Ohio State University – archiwum publikacji](https://cpb-us-w2.wpmucdn.com/u.osu.edu/dist/1/56827/files/2018/06/Blocking-published-wxsfe7.pdf), kontekst badań nad konkurencją wskazówek; nie stosujemy metod do osób.

Materiały multimedialne, odnośniki informacyjne, bez pobierania lub odtwarzania na potrzeby zadania. Sprawdzono publiczne metadane 28.12.2026; nie potwierdzono licencji ponownego użycia nagrań. Zawierają historyczny lub teoretyczny kontekst, nie instrukcje kursowe.

| Materiał | Autor/instytucja, język, data | Zakres i uwaga |
|---|---|---|
|[Learning, Lecture 9](https://ocw.mit.edu/courses/9-00sc-introduction-to-psychology-fall-2011/resources/lecture-9-learning/)|MIT OpenCourseWare, EN, 2011, USA|Kontekst terminologii psychologii; publiczna strona wykładu, odtwarzanie zależne od przeglądarki.|
|[Prediction Error and Memory Updating](https://www.youtube.com/watch?v=O6oDUC9Z3vM)|Jeffrey Zacks, WashU, LEARNMEM2023, EN, USA|Odrębne zagadnienie aktualizacji pamięci; nie jest dowodem dla autorskiej tabeli ani zaleceniem. Dostęp na YouTube.|
|[Associative learning II: Garcia and Koelling’s Experiment, Kamin’s Blocking Experiment](https://www.youtube.com/watch?v=ujG4wexJ1Ic)|NPTEL – Indian Institute of Science, Bengaluru, EN, 11.01.2019, Indie|Kontekst historyczny, metadane; nie odtwarzamy opisanych metod.|
|[Mecanismos asociativos y teorías de condicionamiento clásico](https://www.youtube.com/watch?v=-KBalC6Rs1I)|PsicoUNED -Ser-, ES, 30.03.2021, niezależny kanał edukacyjny, nie potwierdzono publikacji oficjalnej UNED|Słownictwo hiszpańskie do porównania terminologii ze źródłami akademickimi; nie przyjmujemy filmu jako dowodu empirycznego.|

Materiały własne: SVG, cztery plansze, GIF, diagram Mermaid i papierowe tabele. Bez reprodukowania cudzych obrazów, tekstów, muzyki lub nagrań. Treść wymaga recenzji dydaktycznej; nie jest materiałem klinicznym.

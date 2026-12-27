# 🧩 9.4 — Rozpoznanie wybiórcze: wzorzec nie jest skutkiem

## Zadanie uczestnika — wyłącznie model papierowy

Powiązanie programowe: moduł 9, temat 9.4 Leki przeciwzapalne i terapie celowane. Ćwiczenie ocenia rozumowanie na temat wybiórczości w ogólnym znaczeniu, bez modelowania działania jakichkolwiek leków ani procesów organizmu. Nie ma substancji, receptorów, dawek, wskazań, procedur, terapii, osób, obrazów lub rzeczywistych danych. Wszystkie karty stanowią fikcyjne elementy wystawy „Splot”. Znaki i pola są wymyślonymi oznaczeniami, nie odpowiednikami żadnej jednostki biologicznej. Nie wyciągamy z nich wniosków o zdrowiu. Nie uczymy wyboru leczenia ani przeprowadzania badań. Zadanie nie jest oficjalnym egzaminem. Przed włączeniem do rzeczywistych zajęć wymaga przeglądu merytorycznego prowadzącego.

Czas orientacyjny 155 minut: 25 minut lektury i przykładu, 115 minut ćwiczeń, 15 minut samodzielnej kontroli. Każdy etap można wykonać na papierze. Oceniane są odpowiedzi oraz krótkie uzasadnienia zgodnie z osobną [rubryką i kluczem](klucz-prowadzacego.md), nie osobiste przekonania uczestnika. Potrzebne materiały: kartka, ołówek, załączone tabele i grafika.

## Cele kształcenia

Po zakończeniu uczestnik potrafi:
- oddzielić tożsamość obiektu od jego cech oraz kryterium dopasowania od nazwy oczekiwanego zbioru;
- odczytać z karty, czy dany wzorzec rozpoznaje wyłącznie wyznaczony typ, typ oraz obiekt uboczny, czy pomija część oczekiwanej rodziny;
- porównać dwie reguły rozpoznawania przy zmianie jednej jawnej cechy, bez wnioskowania poza określony katalog;
- odróżnić potwierdzenie rozpoznania od odrębnego zapisu o wyniku w modelu;
- wykazać na kontrprzykładach, że zawężenie wzorca i uzyskanie określonego skutku nie są synonimami;
- przygotować ograniczone do dostępnych kartek i kryteriów uzasadnienie, wykorzystując poprawną terminologię.

## Teoria: rozpoznanie nie kończy opisu

Słowo „celowany” w języku potocznym może sugerować, że jakaś czynność odnosi się do określonego celu. Nie oznacza samo przez się, że nie może istnieć inny obiekt podobny do niego. Odróżnienie celu od sposobu rozpoznania jest ważnym nawykiem poznawczym. Na tym etapie nie odwołujemy się do żadnej rzeczywistej terapii. Posługujemy się wyłącznie wzorcami trzech literowych cech w kartotece.

IUPAC Gold Book omawia wybiórczość w kontekście rozróżniania i wpływu innych elementów w określonym systemie. Termin zależy od kontekstu i dlatego nie należy traktować ogólnej definicji jako opisu wszystkich zastosowań. W naszej pracowni termin wybiórczość ma odrębną, jawną definicję dydaktyczną: porównujemy dokładnie zbiór kart, które spełniają regułę, z wyznaczoną rodziną. Nie wykorzystujemy terminów IUPAC do obliczeń chemicznych ani wniosków klinicznych.

W modelu A zawsze oznacza identyfikator pierwszej cechy, B drugiej, C trzeciej. Każda cecha może mieć jedną z dwóch umownych wartości: 0 lub 1. Nie interpretujemy ich jako wielkości fizycznych. Rodzina docelowa F jest podana przez niezależną listę identyfikatorów kart, nie przez regułę wzorca. Reguła R mówi, jakie wartości cech musi mieć karta, aby została rozpoznana. Zatem nie wolno najpierw użyć reguły i dopiero potem nazwać wszystkich dopasowanych kart rodziną docelową. W ten sposób zatarłoby się różnicę między celem a rozpoznaniem.

| Pojęcie | Rola w modelu | Pytanie |
|---|---|---|
| F — rodzina docelowa | Zbiór kart do odróżnienia od pozostałych | Jakie identyfikatory wymieniono na liście? |
| R — reguła | Określa wymagane wartości poszczególnych cech | Co dokładnie sprawdzono na kartce? |
| D — dopasowanie | Zbiór kart spełniających regułę | Czy obiekt należy do F, czy jest spoza F? |
| S — zapis skutku | Osobne pole ze zdarzenia w wystawie | Co potwierdzono niezależnie od dopasowania? |

Jeżeli F zawiera dwie karty, a D trzy, w tym obie z F, nie możemy utożsamiać D i F. Reguła rozpoznaje całą rodzinę, a dodatkowo kartę spoza listy. Zawężenie reguły może usunąć rozpoznanie uboczne i jednocześnie pominąć część F. Dlatego nie wystarcza hasło „bardziej szczegółowa reguła jest lepsza”. Dla celu dydaktycznego sprawdzamy dwa pytania: czy wszystkie karty z F są dopasowane i czy jakaś karta spoza F również jest dopasowana. Nie obliczamy parametrów diagnostycznych, prawdopodobieństw ani wartości oceniających człowieka.

Nawet idealna zgodność dwóch zbiorów w skończonym katalogu nie oznacza uniwersalnej właściwości poza nim. Nowa karta o tych samych cechach może być spoza F, a mimo to spełniać R. Jawne określenie zakresu stanowi część odpowiedzi. Porównanie ma zatem sens tylko w podanej wersji kartoteki i przy niezmienionej definicji rodziny. Nie jest ono dowodem skuteczności czegokolwiek poza ćwiczeniem.

Osobną zmienną stanowi S. Wystawca oznaczył dla każdego obiektu wynik umownego zdarzenia jako S+, S− lub S?. Znak plus potwierdza wpis wystawcy, minus wpis o braku wyniku w granicach opisanego zdarzenia, pytajnik brak informacji. To nie jest skala jakości ani ocena skuteczności rzeczywistego działania. Nie wolno przypisywać znakowi D znaczenia S+: dopasowanie jest wynikiem ustalonej reguły cech, S informacją z odrębnego pola. Można mieć dopasowanie i brak skutku; można mieć dopasowanie i brak informacji o skutku; można mieć zapis skutku także przy niedopasowaniu. Opis współwystąpienia nie dowodzi związku przyczynowego.

![Rodzina, wzorzec, dopasowanie i skutek](../../assets/9_4_wzorzec_rozpoznanie_skutek.svg)

*Autorski diagram. Docelowy zbiór F, reguła wzorca R, zbiór dopasowań D i osobny zapis S. Alternatywa: najpierw ustalamy niezależną F i R, potem porównujemy D z F, a na końcu odczytujemy S jako odrębną informację.*

~~~mermaid
flowchart TD
    F["🎯 F: rodzina kart"] --> P["Porównanie F i D"]
    R["🧩 R: wymagane cechy"] --> D["D: dopasowane karty"]
    D --> P
    S["📝 S: osobny zapis skutku"] --> U["Ograniczone uzasadnienie"]
    P --> U
~~~

## Rozwiązany przykład

Katalog zawiera identyfikatory p1, p2, p3, p4. F obejmuje p1 i p2. R1 wymaga A=1. Podana tabela:

| Karta | A | B | S |
|---|---:|---:|---|
| p1 | 1 | 0 | + |
| p2 | 1 | 1 | − |
| p3 | 1 | 1 | ? |
| p4 | 0 | 0 | + |

D1 obejmuje p1, p2 oraz p3. Rozpoznano obie karty docelowe i kartę uboczną p3. R2 wymaga A=1 i B=0. D2 obejmuje wyłącznie p1. Karta spoza rodziny p3 nie spełnia nowego wzorca, lecz p2 także nie spełnia. Nie jest to dowód, że p2 przestała należeć do rodziny. Niezależna lista F nie zmieniła się. Porównanie S pokazuje dodatkowo, że p1 i p2 mają odmienne wpisy mimo wspólnego dopasowania do R1. P3 ma wpis nieustalony. P4 ma zapis plus pomimo niedopasowania. Żadna z tych obserwacji nie stanowi dowodu, że reguła była przyczyną wpisu S.

## Pracownie oceniane — zapisz rozwiązania oddzielnie

### 1. Dopasowanie i rodzina nie są tym samym (20 min)

Odczytaj katalog K1. Rodzina F obejmuje karty a1, a2 i a3. Reguła R1 wymaga A=1 oraz B=1; reguła R2 wymaga A=1, B=1 i C=0.

| ID | A | B | C |
|---|---:|---:|---:|
| a1 | 1 | 1 | 0 |
| a2 | 1 | 1 | 1 |
| a3 | 1 | 0 | 0 |
| a4 | 1 | 1 | 0 |
| a5 | 0 | 1 | 0 |
| a6 | 1 | 0 | 1 |

a) Wyznacz D1 i D2, bez zmieniania rodziny F. b) Dla obu reguł wskaż identyfikatory z F, które rozpoznano, karty uboczne i pominięte karty z F. c) Odpowiedz, czy R2 usunęła rozpoznanie a4. Uzasadnij na podstawie jej cech. d) Wskaż parę kart o takim samym wzorcu wszystkich cech, ale odmiennej przynależności do F. Co to mówi o możliwości odróżnienia ich na podstawie samych trzech cech? Zapisz krótki wniosek, nie projektuj nowego systemu rozpoznawania.

### 2. Zmiana cechy czy zmiana celu? (25 min)

Katalog K2 ma karty b1 (1,0,1), b2 (1,1,1), b3 (0,0,1), b4 (1,0,0), b5 (0,1,1). F2 = {b1,b2}. R3 wymagane A=1 i C=1, R4 wymagane C=1. Uzupełnij tabelę D dla każdej reguły.

a) Wyznacz identyfikatory dopasowane. b) Podaj rozpoznania uboczne i pominięcia. c) Załóż teraz potwierdzoną zmianę jednej cechy b2: wartość A zmieniono z 1 na 0, bez zmiany F2. Przelicz D3 i D4. d) W innym wariancie powróć do początkowej wersji cech, ale usuń b2 z rodziny F2. Czy zmieniają się wyniki dopasowania? Czy zmienia się ich interpretacja jako docelowa lub uboczna? e) Wyjaśnij różnicę między zmianą cechy obiektu w katalogu a zmianą definicji badanego zbioru. Obie zmiany mogą wpłynąć na opis porównania, ale nie są identycznym zdarzeniem.

### 3. Zgodność w katalogu i nowa karta (25 min)

Rodzina w K3 zawiera c1 i c2. Cecha A dla c1 i c2 ma wartość 1, cecha B ma wartość 0. Karty c3 oraz c4 mają odpowiednio cechy (0,0) i (1,1). R5 wymaga A=1 oraz B=0. 

a) Sprawdź, czy w K3 zachodzi równość F3 i D5. b) W nowej wersji K3b dodano c5 o cechach (1,0). Organizator potwierdził, że c5 nie należy do F3. Wyznacz D5 i opisz, czy wciąż można mówić o pełnej zgodności zbiorów. c) Czy wcześniejsze stwierdzenie o pierwszym katalogu stało się błędne? Uzasadnij z wyraźnym oznaczeniem wersji. d) Otrzymujesz kartę c6 z A=1, B nieznane, potwierdzono jej przynależność do F3. Zapisz warunkowe rozwiązania dla obydwu wartości B. e) Zamiast c6 z brakującym B wyobraź sobie c6 z B=0 i nieustaloną przynależnością do F3. Co można potwierdzić, a czego nie? Nie dopowiadaj B ani F na podstawie wygody.

### 4. Dopasowanie i osobny skutek (25 min)

Katalog K4 informuje o czterech kartach. F4 = {d1,d2}, R6 wymaga A=1 i B=1.

| ID | A | B | S |
|---|---:|---:|---|
| d1 | 1 | 1 | + |
| d2 | 1 | 1 | − |
| d3 | 1 | 0 | + |
| d4 | 1 | 1 | ? |

a) Wyznacz D6 i sklasyfikuj każdą kartę względem F4. b) Wskaż osobno znak S, nie zmieniając go na podstawie dopasowania. c) Podaj kontrprzykład dla zdania „każdy dopasowany obiekt ma S+” i dla zdania „każdy obiekt z S+ jest dopasowany”. d) Dlaczego d4 nie wolno uznać ani za S+, ani za S−? e) W dodatkowej karcie potwierdzono S+ dla d4. Co uległo aktualizacji? Czy zmienia się reguła R6, czy członkostwo w F4? Czy dopisek pozwala rozstrzygnąć przyczynę wyniku? Napisz dwa zdania oddzielające informację o wyniku od interpretacji wybiórczości.

### 5. Pełny opis bez nadinterpretacji (20 min)

Wybierz K1 lub K4. Przygotuj krótką kartę opisową w czterech polach F, R, D, S. W miejscu S użyj tylko wartości rzeczywiście podanych. Jeżeli wybierzesz K1, wskaż, że nie podano znaków skutku. Następnie popraw trzy błędne wypowiedzi:
- „a4 ma wszystkie cechy a1, więc musi należeć do F”.
- „R2 jest węższa, dlatego rozpoznaje całą rodzinę dokładniej”.
- „Skoro d1 ma dopasowanie i S+, udowodniono przyczynę wyniku”.

W każdym przypadku podaj jedną konkretną kartę i uzasadnij korektę. Zbuduj nowe, fikcyjne zestawienie dwóch kart o takich samych cechach i różnej przynależności do rodziny. Dodaj im odmienne wpisy S. Zaznacz, że są to niezależne oznaczenia w grze, nie efekty działania reguły. Na końcu napisz zdanie ograniczające zakres wnioskowania. Nie wyciągaj wniosków o terapii, skuteczności, bezpieczeństwie ani rzeczywistej klasyfikacji.

## H5P i źródła

[H5P: cztery pola wyboru](../../h5p/9_4_wzorzec_rozpoznanie_skutek.h5p). Cztery hotspoty, cztery plansze, oryginalny jednokrotny GIF, trzy pytania z feedbackiem. Alternatywa tekstowa: F jest niezależnie określoną rodziną, R regułą cech, D zbiorem spełniającym regułę, S odrębnym zapisem skutku. Nie trzeba oglądać animacji. Weryfikacja statyczna pakietu, bez importu i testu Moodle.

- [IUPAC Gold Book: selectivity](https://goldbook.iupac.org/terms/view/S05564), EN, terminologia ogólna (nie kliniczna).
- [IUPAC Gold Book: specific](https://goldbook.iupac.org/terms/view/S05788), EN, kontekst odróżnienia terminów.
- [Pattern Recognition Basics](https://www.youtube.com/watch?v=02DdWnSkbLc), ECE_Gauhati University, Indie, 2020-11-10, EN opis.
- [Pattern Recognition — Feature Selection](https://www.youtube.com/watch?v=QwS20ytvThE), NPTEL, IIT Madras, Indie, 2014-10-08, EN opis; tylko słownictwo cech, bez wykonywania algorytmów.
- [Pattern Recognition Episode 1](https://www.youtube.com/watch?v=8cZ-ljrSaEw), Andreas Maier, FAU, Niemcy, 2020-11-02, EN opis, deklaracja CC BY 4.0 w metadanych, wyłącznie link; nie kopiujemy zawartości ani muzyki.
- [Lecture 01, part 1, Pattern Recognition](https://www.youtube.com/watch?v=ZGUlaomeJ-k), UniHeidelberg, Fred Hamprecht, Niemcy, 2011-11-09, EN opis.

Metadane sprawdzono 27.12.2026, bez odtwarzania i bez potwierdzania licencji do kopiowania innych nagrań. Źródła służą wyłącznie nauce terminologii, nie wskazaniom do terapii. Grafika i animacja własne.

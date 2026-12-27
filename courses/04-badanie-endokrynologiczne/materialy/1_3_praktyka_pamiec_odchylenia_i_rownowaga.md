# 1.3. Pamięć odchylenia i punkt stały 🧾

**Samodzielny materiał formujący, nieoceniany**, powiązany z tematem [1.3 Mechanizmy regulacji hormonalnej](../1_3_mechanizmy_regulacji_hormonalnej.md) wyłącznie w zakresie rozumienia idei pamięci stanu i warunków wnioskowania z papierowych modeli. Wszystkie liczby, indeksy i reguły są wymyślone na potrzeby łamigłówek arytmetycznych. Nie reprezentują wielkości fizjologicznych, pacjentów, hormonów, rzeczywistych urządzeń, pomiarów, regulatorów ani parametrów zastosowań. Nie jest to instrukcja projektowania, strojenia lub stosowania jakiegokolwiek systemu sterowania ani poradnik medyczny.

## 1. Cel i organizacja

Po warsztacie potrafisz odróżnić liczbę wyznaczoną przez jedną aktualną różnicę od liczby przechowującej sumę wcześniejszych różnic z własną wartością początkową. Rozpoznasz, dlaczego bieżąca różnica równa zero nie musi oznaczać wyzerowania pamięci. Wyjaśnisz odrębność trzech pytań: czy punkt stały istnieje, jaka różnica występuje w tym punkcie oraz czy zadana sekwencja z konkretnego początku rzeczywiście do niego dochodzi. Potrafisz też odtworzyć część sumy z niepełnej notatki bez wymyślania brakujących wartości jednostkowych.

Pracuj wyłącznie na wydrukowanych tabelach. Wszystkie reguły rachunkowe podano z góry; nie dobieraj ani nie zmieniaj współczynników, nie przenoś ich na realne układy. Zapisuj kolejno: stan przed krokiem, różnicę odczytaną w kroku i stan po dodaniu. W modelach, które składają się z dwóch warstw, zaznacz, która wartość jest bezpośrednio zapisana na karcie, która jest obliczona, a która stanowi dopiero hipotetyczny punkt stały. Przeczytaj rozwiązany przykład, zakryj klucz, rozwiąż cztery stacje. W podsumowaniu oddziel równanie algebraiczne od rzeczywistej listy wypisanych kroków.

## 2. Teoria w czterech krokach

### 2.1. Bieżące pole i pamięć poprzednich pól

Na papierze widzimy ciąg liczb e₀,e₁,e₂,..., które mogą być dodatnie, ujemne lub zerowe. Nie oznaczają w tej pracowni żadnych pomiarów; nazywamy je wyłącznie różnicami symbolicznego zadania. Autor definiuje dwie różne liczby:

- pole P w kroku n to po prostu Pₙ=eₙ;
- pole M przechowuje pamięć. Ma jawny stan początkowy M₀, a w kroku n wpisujemy obok wartość Mₙ i obliczamy Mₙ₊₁=Mₙ+eₙ.

W pierwszej regule niczego nie trzeba wiedzieć o historii, aby odczytać P z bieżącego e. W drugiej wartość po kroku jest sumą poprzedniego stanu i bieżącej liczby. Można ją także zapisać jako M₀+e₀+...+eₙ, gdy obliczamy Mₙ₊₁. Zatem Mₙ przed krokiem n nie obejmuje jeszcze eₙ. Niewłaściwe odczytywanie numerów indeksów może prowadzić do zamiany stanu przed krokiem i po nim, mimo że wszystkie działania arytmetyczne są poprawne.

Jeżeli eₙ=0, to Pₙ=0, natomiast Mₙ₊₁=Mₙ. Pamięć zostaje zachowana, nie wyzerowana. Jeżeli dwie historie mają tę samą ostatnią liczbę, lecz inną sumę poprzednich, stan M może być w nich inny. Odwrotnie, różne historie mogą mieć tę samą sumę i taki sam stan M; sam stan końcowy nie rekonstruuje porządku poszczególnych różnic. Oprócz sumy może potrzebować opisu początku, przerw i zakresu zapisu. Nie wolno dopisywać nieznanego e jako zera tylko po to, aby dokończyć tabelę.

| Kolumna | Znaczenie |
|---|---|
| eₙ | zadana liczba w kroku n |
| Pₙ | liczba równa bieżącemu eₙ |
| Mₙ | stan przed krokiem n |
| Mₙ₊₁ | stan po dodaniu eₙ |

To rozróżnienie jest dyskretną analogią matematycznego pojęcia działania proporcjonalnego i całkowego. Nie opisuje fizycznych układów. Stosujemy tylko podane wyrażenia, bez przenoszenia do innych warunków.

### 2.2. Dwie odmienne karty równowagi

Do dalszej pracowni autor definiuje liczbową kartę z trzema polami r,d,y. Wartości r i d są jawne i stałe w obrębie pojedynczego zadania, a e=r−y. Tym razem e nie jest samodzielnie podaną listą: obliczamy je z dwóch pól.

Karta P ma jednoczesne równania y=d+P oraz P=e=r−y. Jest to **zadanie algebraiczne bez sekwencji kroków**. Aby wszystkie zależności były zgodne jednocześnie, podstawiam P=e i otrzymuję y=d+r−y. Zatem y=(d+r)/2, a e=(r−d)/2. Dla dowolnych stałych r,d równanie ma jedno rozwiązanie w liczbach rzeczywistych. Jeżeli r≠d, pozostaje niezerowa różnica, mimo że karta spełnia wszystkie swoje równania. Nie rozstrzygamy, jak miałoby nastąpić dochodzenie do tego rozwiązania: P nie zawiera reguły iteracji.

Karta M ma zaś stan przed krokiem, yₙ=d+Mₙ, eₙ=r−yₙ, i jawne przejście Mₙ₊₁=Mₙ+eₙ. Pytamy najpierw, czy istnieje wartość M*, która sama się zachowuje przy niezmienionych r,d. Dla punktu stałego Mₙ₊₁=Mₙ=M*, więc z ostatniej równości wynika e*=0. Z pierwszych dwóch równań dostajemy y*=r oraz M*=r−d. Pamięci nie trzeba wyzerować: może zawierać niezerową liczbę, mimo że w tym punkcie brak różnicy. To dokładne stwierdzenie o zadanej konstrukcji papierowej.

### 2.3. Punkt stały to nie opis całej drogi

Równanie F(M*)=M* określa punkt stały funkcji przejścia F. Jest to wartość, która po jednym zastosowaniu tej samej funkcji pozostaje niezmieniona. Samo znalezienie rozwiązania tego równania nie mówi jeszcze, czy dowolna początkowa wartość po wielokrotnym użyciu funkcji zbliży się do tego punktu, od niego odsunie, czy będzie przyjmować naprzemiennie różne wartości.

Przykładowo w zamkniętej łamigłówce M reguły algebraiczne pozwalają zapisać Mₙ₊₁=Mₙ+(r−d−Mₙ)=r−d. Przy stałych r,d każdy początek daje po jednym przejściu tę samą wartość. Ten wniosek uzasadniamy redukcją konkretnego równania. Nie wypływa on z samego istnienia pamięci.

W innym gotowym zadaniu J autor zdefiniował Mₙ₊₁=Mₙ+eₙ+eₙ, z identycznym yₙ=d+Mₙ i eₙ=r−yₙ. Przy stałych r,d punkt stały nadal spełnia e*=0. Jednak przekształcenie daje Mₙ₊₁=2(r−d)−Mₙ. Po dwóch krokach powraca poprzednia wartość. Jeżeli początek nie jest równy punktowi stałemu, kolejne stany zmieniają się naprzemiennie po obu jego stronach i nie zbliżają się do niego. Mimo tego punkt stały istnieje. Nie nazywamy J rozwiązaniem dla realnego układu ani nie wybieramy jej reguły jako alternatywnej metody działania.

### 2.4. Granica interpretacji i zmienna karta

Warunek „jeżeli M się nie zmienia, to e=0” dotyczy dokładnie reguły Mₙ₊₁=Mₙ+eₙ albo podanej J, bez zaokrąglania, obcinania wartości lub innych niejawnych operacji. Jeżeli autor dodaje jawny zerujący znacznik pamięci albo zmienia r lub d między krokami, należy opisać nowy przypadek zamiast używać dowodu bez zmian. Przy zmiennych r,d równanie obliczone dla jednej pary nie jest wspólnym punktem stałym całej zmiennej sekwencji, chyba że udowodnimy dodatkowe warunki. W notatce można odróżnić punkt stały karty przy niezmienionej parze od stanu faktycznie zapisującego się w następnym kroku. Jest to ćwiczenie o zależności wyniku od przesłanek, nie o biologicznej adaptacji.

![Dwie karty bieżącego odczytu i pamięci, równowaga z niezerową pamięcią oraz punkt stały odróżniony od naprzemiennej sekwencji](1_3_praktyka_pamiec_odchylenia_i_rownowaga.svg)

```mermaid
flowchart TD
 E["📄 bieżące e w kroku n"] --> P["P: bieżąca liczba"]
 E --> M["M: dodaj do poprzedniego stanu"]
 H["M przed krokiem"] --> M
 M --> N["M po kroku"]
 R["Jawne stałe r,d"] --> F["Równanie punktu stałego"]
 N --> S["Wypisane stany"]
 F --> B["Punkt stały ≠ dowód dojścia"]
 S --> B
```

Alternatywa: P zapisuje samo bieżące e, M zachowuje sumę z wcześniejszym stanem. Przy stałych kartach r,d możemy rozwiązać równanie punktu stałego, ale osobno trzeba ustalić własności sekwencji stanów według konkretnej zadanej reguły.

## 3. Rozwiązany przykład W

Dwie pierwsze papierowe listy mają M₀=0 i różnice (3,−1,0) oraz (1,−1,0). W pierwszej M przed krokami wynosi 0,3,2 i po ostatnim kroku pozostaje 2; w drugiej 0,1,0 i na końcu 0. W obu P ostatniego kroku wynosi 0. Ten sam bieżący odczyt nie określa poprzedniej pamięci.

Następnie autor podaje stałe karty r=8,d=2. W P równania wymagają y=(8+2)/2=5, e=3 i P=3. Sprawdzam y=d+P, więc 2+3=5, a r−y=8−5=3. Jest to zgodne rozwiązanie algebraiczne. W M punkt stały daje M*=6, y*=8, e*=0. Start M₀=2 daje kolejno y₀=4,e₀=4,M₁=6, a potem y₁=8,e₁=0,M₂=6. W J przy tym samym początku dostaję M₁=10, y₁=12,e₁=−4, następnie M₂=2. Sekwencja J powtarza 2,10,2,10, mimo że ma punkt stały 6. Zatem istnienie punktu stałego nie pozwala zastąpić sprawdzenia konkretnej reguły przejścia.

## 4. Stacje praktyczne 📝

### A. Historia i ostatnia liczba

Trzy gotowe listy mają cztery indeksy n=0,1,2,3. L1 ma e=(4,−1,−2,0), L2 ma e=(2,2,1,0), L3 ma e=(−2,1,2,0). Każda ma M₀=0. L4 ma taką samą listę e jak L1, ale jawnie inny stan początkowy M₀=3.

1. Dla każdej listy narysuj tabelę czterech wierszy: eₙ, Pₙ, M przed i M po kroku. Nie pomijaj wiersza zawierającego zero; sprawdź jawnie, czy stan M zmienił się w tym wierszu.
2. Porównaj P ostatniego kroku i M po ostatnim kroku. Które listy mają identyczne P, lecz różne M? Wskaż jedną parę o takim samym końcowym M, ale różnej historii.
3. Dla L1 i L4 wykaż różnicę między stanami pamięci w każdym przedziale. Czy identyczne e wystarczają do identycznego stanu, jeśli początek jest inny? Uzasadnij przez sumy z M₀.
4. Odwróć trzy pierwsze liczby listy L1, pozostawiając końcowe zero. Oblicz nowy ciąg M i porównaj stan końcowy. Co zachowała suma, a co zniknęło z samego opisu końcowego?
5. Podaj własną listę trzech e o sumie 0, zawierającą niezerowe liczby zarówno dodatnie, jak i ujemne. Wykaż, że końcowe M przy M₀=0 może być równe zero mimo zmian po drodze.
6. Zapisz podpis do dwóch tabel: „bieżące e=0” i „pamięć M=0”. Wyjaśnij, dlaczego oba napisy nie są równoważne bez dodatkowego warunku historii. Wykorzystaj konkretne wiersze z L1/L2.

### B. Karta równowagi bez drogi

Dane są trzy osobne pary stałych: B1 r=10,d=4; B2 r=6,d=6; B3 r=4,d=8. Nie są zmieniającymi się krokami jednej planszy. Rozpatruj osobno równania algebraiczne P oraz punkt stały reguły M.

1. Dla każdej pary rozwiąż równania P i wpisz y,e,P. Sprawdź obie zależności y=d+P oraz P=r−y w każdej z trzech kart.
2. Dla każdej pary wyznacz M*, y* i e* według reguły M. Podaj osobno warunek punktu stałego i konsekwencję tego warunku dla e.
3. Porównaj B1–B3: w której karcie P różnica e jest zerowa, dodatnia i ujemna? Czy pamięć punktu stałego M może mieć ujemną wartość, mimo zerowej różnicy? Nie interpretuj znaku jako właściwości biologicznej, to dowolne liczby zabawy.
4. W B1 zacznij od M₀=0, w B2 od M₀=3, w B3 od M₀=0. Dla każdego przypadku wypisz y₀,e₀,M₁ oraz y₁,e₁,M₂. Czy wszystkie trzy sekwencje zachowują później wartość M₁ przy niezmienionych r,d?
5. Ktoś oznaczył algebraiczną odpowiedź P słowem „stan po drugim kroku”. Dlaczego karta P nie uzasadnia takiego numeru kroku? Jaka dodatkowa reguła byłaby potrzebna, by mówić o kolejnych wartościach?
6. Własnymi słowami odróżnij równowagę karty P z niezerową różnicą od punktu stałego M z niezerową pamięcią. Przytocz liczby B1 zamiast podawać ogólny aforyzm.

### C. Punkt stały i sekwencja naprzemienna

W tej stacji r=7,d=3. Dwie gotowe reguły M i J określono w teorii. W pierwszej wersji start M₀=1, w drugiej start M₀=4. Nie dobieraj innych reguł ani współczynników.

1. Znajdź punkt stały M* każdej reguły. Osobno wykaż, że warunek M po kroku równy M przed krokiem daje e*=0, zarówno w M, jak i w J.
2. Oblicz pierwsze cztery przejścia w M dla startu 1, wypisując stan, y, e oraz stan następny. Sprawdź, kiedy po raz pierwszy pojawia się punkt stały i czy zostaje zachowany.
3. Zrób analogiczną tabelę J dla startu 1. Rozpoznaj występujące dwie naprzemienne wartości i sprawdź, czy którakolwiek jest punktem stałym.
4. Dla startu 4 obie reguły dają ten sam stały ciąg. Czy pojedyncza taka obserwacja dowodzi, że obie reguły generują identyczne ciągi z każdego początku? Wykorzystaj odpowiedź C2 i C3 jako kontrprzykład.
5. Uzasadnij algebraicznie, że dwa przejścia J zwracają początkowy stan przy stałych r,d, bez względu na początkową liczbę. Wskaż wyjątek od naprzemienności dwóch różnych wartości, wynikający z początku równego punktowi stałemu.
6. Sporządź podpis „punkt stały istnieje” oraz osobny podpis „sekwencja dochodzi do punktu stałego”. Wyjaśnij, dlaczego pierwsze zdanie jest prawdziwe dla obu reguł, a drugie nie jest prawdziwe dla obu w przypadku startu 1.

### D. Niepełna pamięć i zmiana karty

W D1 M₀=2, e₀=1, e₁=?, e₂=−1 i wiadomo, że M₃=5. W D2 M₀=2, e₀=?, e₁=2, e₂=? i M₃=5. Symbol „?” oznacza brak odczytu. W osobnej planszy D3 z regułą M r=8, M₀=0 i wydrukowano kolejno d₀=2,d₁=5,d₂=5,d₃=2; to zmienne karty, nie cztery oddzielne równania algebraiczne.

1. Dla D1 odtwórz brakującą liczbę e₁ z narzuconej sumy, jeśli nie było żadnych dodatkowych operacji. Sprawdź wszystkie stany przed i po kroku.
2. Dla D2 oblicz jedynie sumę brakujących e₀ i e₂. Podaj dwie różne listy zgodne z tym ograniczeniem, odróżniające stan po pierwszym kroku, ale dające ten sam stan końcowy.
3. Gdy w D1 autor dopisze, że po kroku 0 został wyzerowany stan M, policz ponownie e₁ przy tych samych pozostałych danych końcowych. Wyjaśnij, dlaczego trzeba uwzględnić dodatkową operację, która zmienia dotychczasowe rozumowanie.
4. Dla D3 wypisz cztery kolejne wiersze n,dₙ,Mₙ,yₙ,eₙ,Mₙ₊₁. Przypominamy, że yₙ obliczamy ze stanu jeszcze przed dodaniem eₙ. Porównaj wiersze, w których d jest takie samo, ale M inne.
5. Dla każdej pary r,d z D3 oblicz hipotetyczny punkt stały M* karty utrzymanej bez zmian. Zaznacz, że nie jest to obserwacja tego, co zapisano w danym wierszu. Czy istnieje jedna wspólna wartość M*, która spełnia wszystkie cztery karty? Podaj uzasadnienie.
6. Zapisz notę z trzema odrębnymi ograniczeniami: brakujący składnik sumy, jednoznaczność odtworzenia zależna od podanej reguły i zmienność kart w D3. Wyjaśnij, dlaczego odtworzenie sumy nie jest tożsame z odtworzeniem pełnej historii, a punkt stały jednej karty nie jest stale obowiązującym punktem wszystkich innych.

## 5. Źródła i materiały uzupełniające

- Yi, Huang, Simon i Doyle (2000), [Robust perfect adaptation in bacterial chemotaxis through integral feedback control](https://authors.library.caltech.edu/records/sa6bx-35q11), EN, artykuł pierwotny. Wyłącznie kontekst historyczny pojęcia pamięci całkowej; nie odtwarzano modeli biologicznych ani procedur i nie wyciągano wniosków fizjologicznych.
- [Sewell, Dynamic Systems, Chapter 1](https://www.math.utep.edu/faculty/sewell/tamu/614/614.video1.pdf), University of Texas at El Paso, EN, notatki matematyczne o punktach stałych i okresowości.
- [Jason Bramburger, Fixed Points and Stability – Dynamical Systems Lecture 3](https://www.youtube.com/watch?v=BlBbPYuQyz0), Concordia University, ok. 2023, EN, publiczne nagranie o różnicy między punktem stałym i stabilnością.
- [Sistemas dinámicos discretos y la función omega](https://videos.matem.unam.mx/todos-los-videos/2022/octubre-2022/seminario-de-becarios-octubre-2022/sistemas-dinamicos-discretos-y-la-funcion-omega), Instituto de Matemáticas UNAM, 2022, ES, publiczne seminarium o abstrakcyjnych iteracjach.
- [MIT OpenCourseWare, Lecture 15: Linear Recurrences](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/resources/lecture-15-linear-recurrences/), 2010, EN, matematyczna lektura o rekurencji.

Źródła i metadane odnośników sprawdzono 27.12.2026. Nagrania nie były odtwarzane, licencji ponownego użycia nie potwierdzono — tylko linki. Tabele, SVG i animacja w ćwiczeniu są własnymi abstrakcyjnymi schematami.

## 6. Samosprawdzenie i H5P

[Pakiet H5P](../h5p/1_3_praktyka_pamiec_odchylenia_i_rownowaga.h5p): cztery hotspoty, cztery ręcznie przełączane plansze, oryginalny GIF czteroklatkowy (1,8 s na klatkę, bez zapętlenia), trzy pytania z feedback. Dostępny odpowiednik tekstowy pod animacją i w tabelach. Pakiet sprawdzono statycznie, bez importowania i potwierdzania renderu w Moodle. Zadania można rozwiązać bez obrazu ani animacji.

[Osobny klucz z rubryką samooceny](1_3_praktyka_pamiec_odchylenia_i_rownowaga_klucz.md), [12 pytań samosprawdzenia](1_3_praktyka_pamiec_odchylenia_i_rownowaga_samosprawdzenie.gift), nie jest to bank oceniania.

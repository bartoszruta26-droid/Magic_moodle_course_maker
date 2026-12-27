# 🧩 5.7 — Zadanie oceniane: sąsiedztwo, lokalna średnia i utrata szczegółu

**Materiał dla uczestnika.** Cel całego pakietu zadanie + klucz: około 3500 słów. Umiejętność: odróżniać oryginalną umowną mapę liczbową od pochodnej mapy uśrednionej; odtwarzać proste lokalne średnie, rozpoznawać, kiedy granice, maksimum, liczba komórek i całkowita suma zmieniają znaczenie, oraz dokumentować niejednoznaczność po utracie szczegółu.

Związek z tematem 5.7 Pozytonowa tomografia emisyjna (PET/CT i PET/MR) ogranicza się do rozumienia pojęcia mapy liczbowej i jej pochodności. To nie jest instrukcja obrazowania, konfiguracji aparatury, filtracji zdjęć medycznych, interpretacji wyniku, rozpoznania ani leczenia. Wszystkie dane to fikcyjne małe całkowite liczby na kartach z kolorowymi polami wystawy. Nie dotyczą tkanek, aktywności promieniotwórczej, anatomii ani rzeczywistych zdjęć. W trakcie pracy nie używamy urządzeń, programów do obróbki obrazowania ani danych rzeczywistych. Reguła poniżej jest prostą grą rachunkową na papierze, nie rekomendacją algorytmu lub ustawienia w medycynie.

## 🎯 Przygotowanie: pierwotna i pochodna karta

Karta W zawiera jeden wiersz liczb x₁,x₂,…,xₙ. Każda liczba jest umownym wynikiem wpisanym do pola o określonym numerze. Nie zakładamy, że są to rzeczywiste wartości fizyczne. Dla wewnętrznych pól definiujemy kartę W′ z liczbami mᵢ=(xᵢ₋₁+xᵢ+xᵢ₊₁)/3. Dwa końce pozostawiamy nieobliczone, bo w tej grze nie określono dla nich pełnego sąsiedztwa. Wszystkie mᵢ obliczamy z oryginalnego W, a nie z kolejno wpisywanych wartości W′. To jednoznaczna konwencja zadania. Nie jest ani metodą pomiaru, ani typową konfiguracją jakiegokolwiek urządzenia.

Średnia lokalna może zmniejszać różnicę między sąsiednimi polami. Jeżeli w trzech polach wpisano identyczną liczbę, ich średnia pozostaje identyczna. Jeśli w środku znajduje się odmienna liczba, średnia zawiera wkład pozostałych dwóch pól. Zmienia się obraz liczb, choć oryginalna karta pozostaje taka sama. Uśredniony wpis nie jest dodatkowym niezależnym obserwowanym polem; jest obliczeniem z trzech oryginalnych wartości. Sąsiednie średnie korzystają z częściowo wspólnych danych.

Nie zakładaj, że po uśrednieniu zawsze zachowuje się suma wszystkich pól. W tej grze końce są nieobliczone i w różnych miejscach różne liczby mogą pojawiać się w różnej liczbie średnich. Zestawienie sum W i W′ bez uwzględnienia zakresu oraz sposobu liczenia jest semantycznie problematyczne. W samych wnętrzach karta W′ może mieć mniej wyrazistą granicę pomiędzy obszarami, choć liczba znanych pól jest z góry określona przez n. Liczba pól nie jest miarą zachowanego szczegółu. Nie wybieramy wyglądu bardziej przyjemnego jako lepszego bez konkretnego celu.

| Pojęcie | Pytanie |
|---|---|
| Oryginał W | Jaka liczba została rzeczywiście podana w konkretnym polu gry? |
| Pochodna W′ | Z których trzech wartości obliczono średnią? |
| Maksimum | Gdzie i w jakiej wersji występuje największa znana liczba? |
| Granica | Jak różnią się sąsiednie liczby w określonym zakresie? |
| Luka | Czy pełne sąsiedztwo jest znane? |
| Nieodwracalność | Czy ta sama pochodna jest zgodna z więcej niż jedną kartą źródłową? |

![Cztery karty: oryginał, sąsiedztwo, średnia, pochodny zakres](../../materialy/5_7_sasiedztwo_i_srednia.svg)

~~~mermaid
flowchart TD
 A["Oryginalny wiersz W"] --> B["Trzy znane pola wokół środka"]
 B --> C["Oblicz średnią lokalną"]
 C --> D["Wiersz pochodny W′"]
 D --> E["Porównaj granice i zakres"]
 E --> F["Nie rekonstruuj nieznanego W bez dodatkowych informacji"]
~~~

Alternatywa: najpierw zachowaj oryginalny wiersz. Dla każdego udokumentowanego środka odczytaj trzy pola z oryginału, policz średnią, wpisz ją w kartę pochodną pod tym samym numerem środka. Następnie osobno porównaj maksima, różnice sąsiednie i zakres. W razie braku oryginału nie dopisuj domniemanych wartości.

## 📝 Przykład rozwiązany (nie wlicza się do punktacji)

Wiersz W: [0,0,9,0,0] na pozycjach 1–5. Pozycja 2 korzysta z 1,2,3: (0+0+9)/3=3. Pozycja 3: (0+9+0)/3=3. Pozycja 4: (9+0+0)/3=3. Pochodna W′=[—,3,3,3,—]. Znak — nie jest zerem. Jest informacją, że reguły gry nie zastosowano dla pozycji końcowych.

Maksimum wewnętrzne oryginału wynosi 9, maksimum znanej pochodnej 3. Maksimum pochodnej jest nie tylko niższe, ale ma trzy pozycje zamiast jednej. Liczba 9 nie została wymazana z oryginału. Nie też możemy na podstawie trójki rozstrzygnąć, czy pierwotnie była pojedyncza dziewiątka. Inny oryginał V=[3,3,3,3,3] daje wewnątrz tę samą pochodną. Obie karty różnią się wyraźnie maksimum i sumą (9 vs 15), a mimo to mają identyczne trzy znane średnie. Średnia nie jest nowym niezależnym źródłem.

Wynik na potrzeby H5P stanowi bezpieczny przykład, a nie zadanie kliniczne. Grafika i animacja mają osobną wersję tekstową. Można wykonać wszystkie zadania bez uruchamiania multimediów, tylko na kartce.

## 🧩 Zadania oceniane — 40 punktów

Każda z pięciu stacji zawiera cztery polecenia. Każde polecenie ma 2 punkty: 1 za poprawny rezultat/odczyt, 1 za uzasadnienie lub odpowiedni podpis statusu i zakresu. Nie podlegają ocenie szybkość ani estetyka zapisu. Brak danych oznacz kreską — lub słowem „nieobliczone”. Przybliżenie ułamka dopuszczalne z wpisaniem jednostki umownego pola i podaniem, że jest to wynik lokalnej średniej. Ocena dotyczy rozumowania w fikcyjnej grze, a nie kompetencji do badania człowieka.

### Stacja A — jeden wysoki wpis

| Pozycja | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 1 | 1 | 1 | 7 | 1 | 1 | 1 |

A1. Policz wszystkie wewnętrzne średnie pozycje 2–6 z oryginału A. Ułóż pełny wiersz pochodny w kolejności indeksów. Na krańcach zachowaj brak, nie wpisuj zera.

A2. Zestaw maksimum oryginału w pozycjach 2–6 z maksimum znanej pochodnej, podając numery wszystkich pozycji, dla których występuje. Czy zdanie „najwyższa liczba jest w pozycji 4” pozostaje jednoznaczne po zmianie wersji? Wyjaśnij różnicę między pojedynczym polem a całym zbiorem maksymalnych pól.

A3. Oblicz różnice podpisane pomiędzy pozycjami 3 a 4 i 4 a 5 dla oryginału oraz pochodnej. Zapisz odjęcie „późniejsza minus wcześniejsza”. Porównaj zmianę granicy, nie tylko maksimum.

A4. Ktoś uznaje pochodną za niezależną kartę, bo ma pięć obliczonych pól. Wskaż oryginalne indeksy wykorzystywane do średniej w pozycji 3 oraz 4 i określ ich część wspólną. Napisz zdanie wyjaśniające zależność między wpisami pochodnymi bez twierdzenia o losowej korelacji rzeczywistych danych.

### Stacja B — granica pomiędzy dwiema grupami liczb

Oryginał B: [0,0,0,6,6,6,6], pozycje 1–7. Nie ma nieczytelnych wartości.

B1. Policz pięć znanych średnich. W tabeli pokaż oryginał i pochodną z dopasowaną numeracją, aby czytelnik widział, że liczba pól źródłowych nie zmienia się.

B2. Oblicz różnice podpisane (4−3) i (5−4) oraz (3−2) w oryginale i w pochodnej. Wskaż, na ilu wewnętrznych granicach występuje dodatnia zmiana w każdym wariancie. Wyjaśnij, dlaczego zastąpienie jednego wyraźnego przejścia trzema mniejszymi jest zmianą reprezentacji, nie zmianą oryginalnej karty.

B3. Obok oryginału i pochodnej narysuj lub opisz profile wzdłuż wiersza. Wersja tekstowa ma wykazywać kolejność cyfr i pozycje ich zmian. Czy mapa z pięcioma liczbami ma automatycznie lepszą rozdzielczość, bo w przejściu ma więcej różnych wartości? Odpowiedz odnosząc się do oryginału.

B4. Porównaj sumę oryginału na pozycjach 2–6 z sumą znanej pochodnej w tym samym zakresie, a następnie z sumą całego oryginału. Czy jakakolwiek równość w tym przykładzie jest dowodem zachowania sumy przy każdej karcie? Podaj argument z zakresem sąsiedztwa lub kontrprzykładem prostego wiersza.

### Stacja C — dwie karty, jedna pochodna

Oryginał C1: [0,6,0,0,6,0], C2: [2,2,2,2,2,2], pozycje 1–6. Reguła sąsiedztwa identyczna.

C1. Policz cztery znane średnie dla obu źródeł. Zapisz pochodne obok siebie z numerami pozycji. Czy możesz odróżnić te dwie karty wyłącznie na podstawie pochodnych w tym modelu?

C2. Oblicz maksimum oryginału w każdej karcie, podaj numery jego wystąpień i porównaj liczbę pól o wartości dokładnie 6. Oblicz dodatkowo sumę całego oryginału w obu kartach. Czy równość sum gwarantuje identyczny rozkład przestrzenny?

C3. Zaproponuj trzecią oryginalną kartę o długości 6, która ma identyczną pochodną (wszystkie średnie 2), lecz różni się od obu poprzednich. Pokaż cztery rachunki kontrolne. Nie zapisuj jej jako zrekonstruowanego rzeczywistego źródła.

C4. Przygotuj krótką etykietę „oryginał nieudostępniony, pochodna [—,2,2,2,2,—]”. Wymień dwa wzajemnie niezgodne profile oryginału oferowane przez C1 i C2. Wyjaśnij, dlaczego sam wiersz pochodny nie potwierdza obecności pola 6, ale też jej nie wyklucza.

### Stacja D — brak wewnątrz sąsiedztwa

Karta D: [2,4,?,8,10,12,14], znak ? oznacza nieznaną wartość pola 3. Nie zgadujemy jej i nie zastępujemy zerem. Reguła wymaga wszystkich trzech liczb dostępnych.

D1. Wskaż, które wewnętrzne środki 2–6 mają kompletne sąsiedztwo, a które nie. Podaj pełne pochodne z zachowaniem obu końców i wszystkich braków. Każdy brak opisz jako koniec zakresu lub niekompletne sąsiedztwo.

D2. Zapisz trzy nieokreślone średnie w postaci symbolicznej z z oznaczającym wartość pola 3. Wyjaśnij, dlaczego zmiana tej pojedynczej liczby wpływa na kilka pochodnych.

D3. Zaproponuj dwa **wyłącznie hipotetyczne** warianty z=0 oraz z=6. Oblicz brakujące średnie dla obu. Które znane pochodne nie zmieniają się? Czy zgodność znanych pochodnych rozstrzyga wartość z?

D4. Otrzymujesz dodatkowy zapis „pole pochodne 4 = 8”, potwierdzony jako obliczony z tego samego oryginału i tej samej reguły bez zaokrąglenia. Policz warunkowo z. Sporządź podpis odróżniający wartość odtworzoną algebraicznie z pochodnej od faktycznie odczytanej w oryginale.

### Stacja E — porównanie dwóch zakresów i wersji

Oryginał E: [3,0,6,0,3], pięć pól. Wersja E1 przepisuje tylko wartości oryginalne wewnętrzne 2–4. Wersja E2 zawiera trzy lokalne średnie. Obie zachowują numery pozycji 2–4. 

E1. Sporządź trzy wiersze z numeracją: pełny oryginał, E1 i E2. Policz maksimum każdej wersji wewnętrznej, sumę znanych trzech pól oraz różnice podpisane na dwóch wewnętrznych granicach. Nie wstawiaj zer za niewidoczne końce.

E2. Redaktor prezentuje E1 i E2 pod wspólnym tytułem „trzy pola tej samej karty”. Wyjaśnij dwie odrębne różnice semantyczne pomiędzy wersjami, mimo identycznych indeksów i rozmiaru. Zaproponuj osobne legendy.

E3. Sprawdź, czy w E2 znane pole 2 wykorzystuje także niewidoczne w E1 pole 1, a pole 4 także niewidoczne w E1 pole 5. Uzasadnij, dlaczego sumy E1 i E2 nie są prostą sumą tych samych trzech niezależnych źródłowych wpisów.

E4. Zaprojektuj własny przykład pięciu liczb o tej samej sumie oryginalnej co E, ale innym maksimum w pozycjach 2–4. Oblicz trzy średnie i wskaż, jak zmieniła się pochodna. Przygotuj dwuzdaniowy wniosek z jasnym rozróżnieniem własnego modelu od danych E. Nie wnioskuj o rzeczywistej anatomii ani jakości obrazowania.

## 📚 Źródła i materiały uzupełniające

- [University of Edinburgh HIPR2, Mean Filter](https://homepages.inf.ed.ac.uk/rbf/HIPR2/mean.htm), EN; znaczenie lokalnego uśredniania i zmniejszania ostrości przejścia.
- [Politechnika Warszawska, Metody przetwarzania obrazu](https://pb.ee.pw.edu.pl/pb/psw/chapter/metody-przetwarzania-obrazu/), PL; pochodna mapa i sąsiedztwo (tylko pojęcia, bez stosowania instrukcji technicznych).
- [PJATK, Jan Zabrodzki, Przetwarzanie obrazów](https://gakko.pjwstk.edu.pl/materialy/1927/lec/wyklad-10.html), PL, wykład; pojęcia filtracji.
- [NPTEL #36 Spatial Domain Filtering](https://www.youtube.com/watch?v=zRmPhGofs3A), EN/Indie, ok. 2023; akademicki materiał o lokalnych średnich.
- [DIP Lecture 6: Spatial filters](https://www.youtube.com/watch?v=q9AqlQ274ss), EN, ok. 2015, kurs ECSE-4540; różnica pomiędzy średnią a medianą.
- [JV-Campus, Akita University, 資源情報学特論](https://www.jv-campus.org/jvc-content/369855/), JA, ok. 2023; wykład multimedialny, wybrane fragmenty dotyczące utraty informacji podczas przekształcenia.

Metadane i strony sprawdzono 27.12.2026; nie odtwarzano materiałów ani nie potwierdzano praw do kopiowania. Nie pobierano ani nie osadzano cudzych nagrań. Autorskie grafiki. H5P jest osobną pomocą formującą, nie częścią punktacji GIFT ani potwierdzonym renderem Moodle. Materiał oceniany wymaga recenzji przed użyciem; nie importowano go do Moodle.

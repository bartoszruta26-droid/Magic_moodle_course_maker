# 12.1 — Odwrócenie indeksów: splot i korelacja na papierowej liście

> Samodzielne, nieoceniane ćwiczenie formujące do modułu 12.1. Wyłącznie abstrakcyjna matematyka na własnych papierowych listach symboli i niewielkich liczbach całkowitych, nie obrazy, sygnały, osoby, rzeczywiste urządzenia ani dane medyczne. Nie uczymy wykonywania badań, analizy rzeczywistych zdjęć, projektowania algorytmów, diagnozy czy leczenia. Cel: zrozumienie, że konwencja odczytu indeksów może zmienić wynik rachunku nawet przy identycznym zbiorze współczynników.

## 🎯 Jądro jako lista z oznaczonym środkiem

W matematyce dyskretnej splot i korelacja krzyżowa są powiązanymi, ale odmiennie zdefiniowanymi działaniami. W fikcyjnym modelu z trzema współczynnikami możemy wyjaśnić różnicę za pomocą odwrócenia ich kolejności względem umownie oznaczonego środka. Nie potrzeba żadnego obrazu ani rzeczywistego sygnału. Stosujemy tylko listy trzech liczb, elementarne działania i podpisane kolumny. Zagadnienie oddzielamy od zmiany kolejności okien, problemu aliasingu, uśredniania, rozkładu barw i histogramów: tutaj zasadniczą różnicą jest kierunek przypisania współczynników w dwóch konwencjach rachunku.

Rozważ trzy pola L, C, R. L znajduje się umownie po lewej, C jest środkiem, R znajduje się po prawej. Na papierze wpisujemy jawne liczby x_L, x_C, x_R. Karta współczynników ma analogiczne oznaczenia k_L, k_C, k_R. W konwencji naszego rzeczywistego, jednowymiarowego rachunku korelacyjnego zapisujemy:

**K = k_L × x_L + k_C × x_C + k_R × x_R.**

Dla splotu przypiszemy współczynniki z odwróconej względem środka listy:

**S = k_R × x_L + k_C × x_C + k_L × x_R.**

Nie odwracamy jednocześnie obu list. Jeżeli wybieramy konwencję splotową, odwracamy kolejność przypisania współczynników, zachowując położenie tych samych etykiet x. W zapisie z indeksami symetrycznymi −1, 0, +1 różnica polega na porównaniu k(j) z k(−j) dla danego przesunięcia x. W innych podręcznikach można spotkać odmienne oznaczenia symboliczne, dlatego obok nazwy działania warto zapisać wzór lub tabelę przypisania. W tym ćwiczeniu nie wykonujemy pełnych operacji na obrazie czy przebiegu, lecz pojedynczy rachunek z trzema pozycjami.

| Pozycja listy x | L | C | R |
|---|---|---|---|
| Korelacja K | k_L | k_C | k_R |
| Splot S | k_R | k_C | k_L |

Jeżeli k_L=k_R, odwrócenie kolejności współczynników niczego nie zmienia, niezależnie od wartości x. Taką kartę nazywamy w modelu symetryczną. Jeżeli k_L≠k_R, dwie konwencje mogą dawać różne wyniki, chociaż przy niektórych szczególnych listach x nadal będą równe. Równość jednego wyniku nie dowodzi więc symetrii współczynników. Można to zobaczyć, odejmując wzory:

**K − S = (k_L − k_R) × (x_L − x_R).**

Środkowe składniki są identyczne i się znoszą. Jeśli którykolwiek z dwóch nawiasów wynosi zero, także K−S wynosi zero. Ta zależność stanowi punkt wyjścia do kilku kontrprzykładów. Nie opisuje dokładności badań ani właściwości biologicznych.

Własną konwencją tego warsztatu jest również zapis brakującej liczby jako ?. To nie jest zero. Czasem możemy podać wynik zależny od brakującej wartości, a czasem brak nie wpływa na wartość działania, bo odpowiada mu współczynnik zerowy. W żadnym przypadku nie zamieniamy ? na zero tylko po to, aby zakończyć rachunek.

## 📘 Rozwiązany przykład

Lista x = (2, 5, 1) i karta współczynników k = (1, 0, 3) zostały wymyślone na potrzeby jednej kartki. Zapisujemy w kolejności L, C, R.

| Pozycja | L | C | R |
|---|---:|---:|---:|
| x | 2 | 5 | 1 |
| k, korelacja | 1 | 0 | 3 |
| odwrócone k, splot | 3 | 0 | 1 |
| iloczyny K | 2 | 0 | 3 |
| iloczyny S | 6 | 0 | 1 |

K=5, S=7. Środkowa liczba 5 nie wpływa na wynik w tym konkretnym przykładzie, ponieważ otrzymała współczynnik 0. Nie jest jednak liczbą nieistniejącą, nieznaną ani celowo usuniętą. Przy innej karcie współczynników może mieć znaczenie. Różnica K−S=−2, co zgadza się z rachunkiem (1−3)(2−1)=−2.

Jeżeli zamiast k użyjemy symetrycznej karty (1,0,1), oba działania dadzą 3. Jeżeli zachowamy asymetryczne k=(1,0,3), lecz wybierzemy x=(2,5,2), oba dadzą 8. Ta druga równość wynika z jednakowych skrajnych wartości x, nie z symetrii k. Jeżeli brakowałoby środkowej liczby x, zapis x=(2,?,1) przy k=(1,0,3) nadal wyznaczałby K=5 i S=7, ponieważ brakująca zmienna występuje wyłącznie w zerowym składniku. W dokumentacji musimy jednak zachować znak zapytania. Nie twierdzimy, że brakująca wartość wynosiła zero.

```mermaid
flowchart TD
A["📄 x: L, C, R"] --> B["k: L, C, R"]
B --> C["K: kolejność zachowana"]
B --> D["S: k odwrócone względem C"]
C --> E["Policz sumę iloczynów"]
D --> E
E --> F["Sprawdź symetrię i zakres danych"]
F --> G["📝 Tylko fikcyjne listy"]
```

Alternatywa tekstowa: oznacz te same pozycje x i k. Dla K użyj współczynników w zapisanej kolejności, dla S zamień skrajne współczynniki. Policz iloczyny, zsumuj je i sprawdź, czy równość wynika z symetrii albo konkretnej listy. Brakujące wartości oznacz jako nieznane.

## 📝 Sześć stacji

Do wykonania zadań wystarczy kartka, tekst, ołówek. Zapisuj trzy kolumny L, C, R, osobny wiersz k oraz wiersz k po odwróceniu. Następnie osobno wpisz K i S, ich różnicę oraz ograniczenie. Nie wykorzystuj obrazów, nagrań, rzeczywistych aplikacji lub urządzeń. Nie dobieraj masek do żadnych zewnętrznych obiektów.

### Stacja 1. Dwie operacje na jednej kartce

x=(4,2,1), k=(2,1,0).

1. Wypisz współczynniki w kolejności dla K i S. W obu rachunkach zachowaj oryginalną kolejność x.
2. Oblicz trzy iloczyny oraz sumę dla K i S. Oblicz także różnicę kontrolnym wzorem (k_L−k_R)(x_L−x_R).
3. Oceń twierdzenie "W obydwu działaniach występuje zbiór współczynników 0,1,2, więc wynik jest równy". Wskaż, czego w nim brakuje.
4. Napisz krótkie zdanie podsumowujące różnicę, z nazwaniem konwencji i położeń. Nie używaj określenia "lepszy wynik", bo zadanie nie daje takiego kryterium.

### Stacja 2. Symetria i przypadkowa równość

Karta P ma k=(1,2,1). Karta Q ma k=(0,2,3). Rozważ listy xA=(3,1,3) oraz xB=(3,1,2).

1. Wykonaj oba rachunki dla każdej kombinacji P/Q i xA/xB. Zapisz cztery pary.
2. Wskaż, która karta daje równe K i S dla każdej listy, a w którym przypadku równość występuje tylko z powodu rozpatrywanej listy x.
3. Narysuj kontrprzykład dla twierdzenia "jeżeli przy jednej liście wyniki K i S są równe, współczynniki muszą być symetryczne".
4. Dopisz, czy środkowy współczynnik różnicuje K i S przy niezmienionej kolejności x, i uzasadnij algebraicznie.

### Stacja 3. Odwrócenie raz, a nie dwa razy

x=(5,2,3), k=(3,1,0). Fikcyjna instrukcja A mówi "oblicz K w kolejności k". Instrukcja B mówi "oblicz S z odwróconą kartą k". Instrukcja C mówi "odwróć zarówno x, jak i k, a następnie oblicz iloczyny w parach".

1. Oblicz sumy w A, B i C. Sprawdź, który wynik C powtarza.
2. Wyjaśnij różnicę między odwróceniem zależności przypisania jednego wiersza i jednoczesnym odwróceniem obu wierszy.
3. Popraw zdanie "Podwójne odwrócenie jest tym samym co jednorazowe odwrócenie współczynników". Podaj dokładny kontrprzykład z podanych liczb.
4. Napisz, dlaczego samo określenie "odwrócono listy" jest za mało precyzyjne, jeżeli nie znamy, które listy i względem czego.

### Stacja 4. Brak danych, zerowa waga

Rozważ x=(?,4,2) oraz dwie karty: kA=(0,1,3), kB=(1,1,3). Oznacz brakujące x_L przez zmienną u, nie podstawiaj zera.

1. Zapisz symboliczne wyrażenia dla K i S przy kA. Wskaż, czy któreś jest jednoznacznie obliczalne bez u.
2. Zapisz oba wyrażenia przy kB. Czy teraz któreś nie zależy od u?
3. Oblicz hipotetyczne wyniki dla u=0 i u=2 w obu wariantach, jednoznacznie oznaczając, że to dwa hipotetyczne uzupełnienia, nie znane fakty.
4. Sformułuj notatkę rozróżniającą "wynik nie zależy od brakującej wartości" od "brakująca wartość wynosi zero".

### Stacja 5. Środkowa liczba zmienia wynik, lecz nie różnicę

x1=(2,1,4), x2=(2,5,4), k=(1,2,0). Jedyną zmienioną liczbą jest środkowa.

1. Oblicz K, S dla obu list. Wskaż, o ile zmieniły się K i S.
2. Oblicz różnicę K−S i sprawdź, czy jest taka sama dla x1 i x2. Uzasadnij wzorem kontrolnym.
3. Oceń zdania "C nie ma żadnego znaczenia dla wyniku" oraz "przy tym samym k wprowadzona zmiana w x_C nie zmienia różnicy K−S". Odróżnij ich zakres.
4. Zaproponuj krótką korektę raportu, który mylnie interpretuje brak wpływu na różnicę jako brak wpływu na wszystkie wyniki.

### Stacja 6. Weryfikacja dokumentu bez domyślania się konwencji

W roboczym katalogu F podano x=(3,4,2), k=(2,0,1) oraz wynik 8, lecz bez nazwy działania. Osobna dokumentacja G podaje x=(2,4,2), ten sam k i wynik 6, również bez nazwy działania. Nie ma informacji, że oba katalogi wykonano według tego samego wzoru.

1. Oblicz K i S dla F i G, porównaj je z odnotowanymi wynikami. Nie dopisuj nazwy na podstawie jednej wspólnej listy współczynników.
2. Wskaż, czy dla G da się rozróżnić konwencje poprzez sam odnotowany wynik. Wyjaśnij, dlaczego F może pasować do jednej, a G do obu.
3. Napisz dwa zdania: "F jest zgodny z rachunkiem..." oraz "Dla G nie można na podstawie samych liczb ustalić...". Nawet poprawne dopasowanie wyniku nie dowodzi intencji autora dokumentu ani sposobu uzyskania liczby.
4. Wymień minimalne uzupełnienie dokumentacji, które jednoznacznie wyznaczy konwencję. Nie projektuj rzeczywistych narzędzi.

## 📚 Źródła i materiały uzupełniające

- [MIT, Foundations of Computer Vision, Linear Image Filtering](https://visionbook.mit.edu/linear_image_filtering.html), EN. Definicje korelacji i splotu, orientacja współczynników. Nie korzystamy z opisanych zastosowań, narzędzi czy obrazów.
- [University of British Columbia, Lecture Notes Week 2: Linear & Non-Linear Filtering](https://www.cs.ubc.ca/~lsigal/425_2022W2/NotesW2.pdf), EN. Pomocnicza definicja związku konwencji i warunku symetrii.
- [Shree Nayar, First Principles of Computer Vision, LSIS and Convolution](https://www.youtube.com/watch?v=0OHRJMNKhX0), 01.03.2021, Columbia University, USA/EN; pojęcia matematyczne.
- [Shree Nayar, Template Matching by Correlation](https://www.youtube.com/watch?v=1_hwFc8PXVE), 01.03.2021, Columbia University, USA/EN; dodatkowy wykład o korelacji, opcjonalny.
- [MIT 18.S191, Convolutions in Image Processing, Week 1 Lecture 6](https://www.youtube.com/watch?v=8rrHTtUzyZA), 2020, USA/EN; opis zawiera przykłady techniczne, które nie są częścią tego ćwiczenia.

Metadane odnośników sprawdzono 27.12.2026. Pełnego odtwarzania i napisów nie weryfikowano. Nie kopiujemy żadnych nagrań, obrazów lub kodu. Wszystkie materiały potrzebne do wykonania zadań są w tekście, a graficzne listy i animacja są autorskie.

## 🎨 Wizualne ćwiczenie

[Autorska infografika SVG](12_1_praktyka_splot_korelacja_indeksy.svg) i [pakiet H5P](../h5p/12_1_praktyka_splot_korelacja_indeksy.h5p) przewidują cztery punkty mapy, cztery nieruchome etapy, jednorazową animację i trzy krótkie pytania formujące. Alternatywa tekstowa: tabela w rozwiązanym przykładzie i sześć stacji. Pakiet sprawdzony statycznie, bez importu i testu renderowania Moodle. [Klucz i rubryka samooceny](12_1_praktyka_splot_korelacja_indeksy_klucz.md), [12 pytań samosprawdzenia](12_1_praktyka_splot_korelacja_indeksy_samosprawdzenie.gift), nie jest to bank egzaminacyjny.

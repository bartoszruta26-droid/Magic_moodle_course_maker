# 4.6 — Ćwiczenie formujące: układ dwóch pojemników, podział i tempo wymiany

Nieoceniane zadanie samodzielne do tematu [Ocena zdolności dyfuzyjnej płuc](../4_6_ocena_zdolnosci_dyfuzyjnej_pluc.md). Ćwiczymy wyłącznie rozumienie różnicy pomiędzy ilością, koncentracją umowną, podziałem przy równowadze i wymianą w fikcyjnym modelu papierowych kart. Nie jest to model płuca, gazów, tkanek, badania czynnościowego, rzeczywistej substancji ani urządzenia. Nie wykonujemy żadnych manewrów, pomiarów, doświadczeń, interpretacji klinicznej ani decyzji terapeutycznych.

## 🎯 Cel i organizacja

Uczestnik potrafi odróżnić liczbę znaczników w pojemniku od liczby przypadającej na jednostkę pojemności, wyznaczyć hipotetyczny podział całkowitego zbioru przy zadanym współczynniku K, odczytać kierunek umownej wymiany na podstawie jawnego modelu oraz rozdzielić warunek równowagi od szybkości lub liczby wymian. Potrafi zachować niewiedzę o współczynniku, warunkach lub przepływie zamiast domyślać się wartości.

Przygotuj cztery kartki z tabelami. Nie potrzebujesz rzeczywistych pojemników ani przedmiotów. Liczby będą umownymi, czasem ułamkowymi, wielkościami symbolicznymi. Nie odnosimy ich do substancji, objętości i stężeń w świecie fizycznym. Cztery stacje po sześć zadań mają odrębny klucz. Nie ma punktów ani progu zaliczenia; tekstowa odpowiedź jest równorzędna z rysunkiem.

## 1. Teoria w granicach modelu

W fizyce i chemii transport jest zależny od warunków, a stan równowagi nie oznacza koniecznie ustania wymiany w obu kierunkach. Podręczniki OpenStax przedstawiają równowagę dynamiczną jako sytuację, w której procesy przeciwne nie dają obserwowalnej zmiany netto. IUPAC definiuje iloraz podziału konkretnej formy substancji przez stosunek jej stężeń w dwóch fazach przy równowadze. Nie należy go automatycznie utożsamiać z ogólnym eksperymentalnym ilorazem dystrybucji, który może opisywać odmienne warunki lub stan nierównowagowy. W zadaniu wykorzystujemy jedynie te ogólne rozróżnienia, nie odtwarzając żadnej metody pomiarowej.

Zdefiniujmy osobny układ papierowy z dwiema kopertami A i B. A ma umowną pojemność V_A, B pojemność V_B, obie dodatnie. Liczby znaczników N_A i N_B są nieujemne. Umowna koncentracja C_A=N_A/V_A i C_B=N_B/V_B. Z góry definiujemy K>0 jako iloraz docelowych koncentracji C_B/C_A w modelowej równowadze z dodatnim zbiorem N. To nie jest rzeczywisty współczynnik fizykochemiczny. Dla K = 1 model mówi o równości koncentracji, dla innych K o odpowiednio odmiennej relacji. Równość koncentracji nie jest automatycznie równością liczby znaczników, bo pojemności mogą być różne.

W zamkniętym modelu całkowita liczba N = N_A + N_B jest zachowana. Jeżeli przyjęto relację równowagową C_B = K·C_A, dostajemy N = V_A·C_A + V_B·K·C_A, czyli C_A = N/(V_A+K·V_B). Następnie C_B = K·C_A i liczby odtwarzamy z pojemności. Jeśli N=0, obie koncentracje są zerowe i nie można obliczyć ich ilorazu 0/0, choć równanie C_B=K·C_A jest spełnione dla każdego K. Nie należy wnioskować o wartości K z takiego stanu.

W niektórych fikcyjnych kartach podajemy umowną różnicę H=C_A−C_B/K. Przyjmujemy wyłącznie na papierze, że H>0 oznacza kierunek netto A do B, H<0 kierunek B do A, a H=0 brak kierunku netto. To jawnie zdefiniowana reguła zadania, nie równanie dyfuzji w płucach. H nie określa samodzielnie wielkości przesunięcia w kolejnym indeksie ani czasu osiągnięcia równowagi. Do tego potrzebna byłaby dodatkowa reguła tempa. Karta może osobno podawać liczbę znaczników przeniesionych w obie strony. Różnica obu liczebności jest wymianą netto, suma opisuje wymianę brutto.

| Pole | Znaczenie |
|---|---|
| N_A, N_B | Ilości znaczników |
| V_A, V_B | Umowne pojemności |
| C_A, C_B | Koncentracje modelowe |
| K | Założona relacja równowagowa |
| H | Umowna kierunkowa różnica do porównania |
| F, G | Liczby wymian w przeciwnych kierunkach |
| ? | Informacja nieznana |

![Mapa podziału: ilości, pojemności, relacja K, oraz osobno wymiany F i G.](4_6_praktyka_podzial_i_wymiana.svg)

```mermaid
flowchart TD
 A[N_A i V_A] --> CA[C_A]
 B[N_B i V_B] --> CB[C_B]
 CA --> H[H: C_A minus C_B/K]
 CB --> H
 K[K: zadana relacja] --> H
 F[F i G: wymiany w obu kierunkach] --> N[Netto F minus G]
 F --> R[Brutto F plus G]
 H --> Q[Opis kierunku według reguły]
 N --> Q
 R --> P[Odrębny opis liczby wymian]
```

Alternatywa: obliczamy koncentracje z ilości i pojemności, porównujemy ich relację przy podanym K. Wymiany brutto i netto wymagają odrębnych danych F i G. Wynik równania kierunku nie jest pomiarem tempa.

## 2. Rozwiązany przykład W

Koperta A ma pojemność 2, B pojemność 4. Całkowity zbiór N=30. Modelowy K=2. W hipotetycznej równowadze C_A=30/(2+2·4)=3, C_B=6. N_A=2·3=6, N_B=4·6=24. Całość 6+24=30, iloraz koncentracji 6/3=2, natomiast iloraz ilości 24/6=4. Nie można pomylić tych dwóch ilorazów. Zmiana pojemności B zmieniłaby podział ilości przy tym samym K, nie musiałaby zmieniać zadanego K.

W karcie W0 mamy N_A=14, N_B=16, te same pojemności i K. C_A=7, C_B=4, H=7−4/2=5, więc według jawnej reguły papierowej kierunek netto A→B. W karcie W1 zadano F=6, G=2 w jednym umownym przedziale. Netto A→B =4, brutto =8. Nowe ilości: A=10, B=20, całość 30. H=5−5/2=2,5. Nadal kierunek taki sam, ale nie znamy następnego F i G. Nie zakładamy powtarzania wartości 6 i 2 bez nowej karty.

W docelowej karcie W2 podano ilości 6 i 24 oraz F=3, G=3. Netto zero, brutto sześć, H=3−6/2=0. Możemy odczytać równowagę zadanego modelu oraz obustronną wymianę w opisanym przedziale. Oddzielna karta W3 zachowuje te same ilości i K, lecz F=0, G=0. Obie mają identyczny stan i zero netto, jednak różnią się liczbą wymian. Nie należy utożsamiać równania równowagowego z dowodem ruchu lub braku ruchu bez informacji F i G.

## 3. Stacja A — podział całkowitej ilości

W czterech modelach A1–A4 znana jest całkowita liczba N=36 oraz dodatnie pojemności. Podajemy umowny K, a karty opisują równowagę w sensie definicji zadania.

| Karta | V_A | V_B | K |
|---|---:|---:|---:|
| A1 | 2 | 4 | 1 |
| A2 | 2 | 4 | 2 |
| A3 | 4 | 2 | 2 |
| A4 | 4 | 4 | 2 |

A1. Oblicz C_A, C_B, N_A i N_B dla każdego modelu. Jeżeli wynik nie jest całkowity, pozostaw ułamek. 
A2. Porównaj A1 i A2. Jak zmienia się iloraz koncentracji i podział ilości przy tych samych pojemnościach? Czy sama równość koncentracji A1 daje równe liczby znaczników?
A3. Porównaj A2 i A3, które mają ten sam K. Wskaż, czy stosunek ilości jest stały. Wyjaśnij rolę pojemności w jego obliczeniu.
A4. Porównaj A3 i A4. Czy ta sama koncentracja w jednej kopercie ma gwarantować tę samą liczbę w drugiej, jeżeli zmieniły się pojemności? Uzasadnij.
A5. Dla A1 podwoj N do 72, zachowując pojemności i K. Oblicz nowe koncentracje oraz ilości. Czy iloraz zmienił się? 
A6. Karta A5 ma N=0, V_A=2, V_B=4, K niepodane. Wypełnij pola ilości i koncentracji. Czy można wyznaczyć K na podstawie tych danych? Podaj odrębnie status równania i ilorazu.

## 4. Stacja B — kierunek wobec zadanej relacji

We wszystkich kartach V_A=2, V_B=4, N=30. Zapisano różne ilości przed umowną wymianą. 

| Karta | N_A | N_B | K |
|---|---:|---:|---:|
| B1 | 14 | 16 | 2 |
| B2 | 6 | 24 | 2 |
| B3 | 4 | 26 | 2 |
| B4 | 10 | 20 | 1 |

B1. Oblicz dla każdego wiersza C_A, C_B i H. Wskaż kierunek lub brak netto według modelu.
B2. Wskaż kartę, w której C_A i C_B są różne, lecz brak kierunku netto. Wyjaśnij, dlaczego proste porównanie nierównych koncentracji bez K nie wystarcza w tym modelu.
B3. W B3 porównaj znak H ze znakiem C_A−C_B. Czy zawsze można stosować prostą różnicę C_A−C_B? Podaj kontrprzykład z tabeli albo ułóż nową fikcyjną kartę o zachowanej całkowitej ilości.
B4. Zmień wyłącznie K w B2 z 2 na 1. Oblicz nowe H przy tych samych ilościach. Jak zmienia się relacja docelowa? Nie planuj wymiany ani nie dodawaj nowej wielkości ruchu.
B5. B5 ma N_A=10, N_B=20, lecz K niepodane. Porównaj dwa warianty K=1 i K=2, zapisz oba H, a następnie właściwy status karty bez K. Czy sama liczba N rozstrzyga kierunek?
B6. Ułóż zdanie o B1 zawierające koncentracje, K, znak H i umowny kierunek. Wskaż dane potrzebne do ustalenia ilości przyszłej wymiany. Nie utożsamiaj wartości H z ilością F.

## 5. Stacja C — wymiana brutto, netto i granice danych

Koperta A ma na początku 6 znaczników, B 24, pojemności 2 i 4. K=2. Przedziały C1–C4 są niezależnymi alternatywami o tym samym stanie początkowym, nie kolejnymi zdarzeniami.

| Karta | F: A→B | G: B→A |
|---|---:|---:|
| C1 | 3 | 3 |
| C2 | 1 | 1 |
| C3 | 0 | 0 |
| C4 | 5 | 2 |

C1. Oblicz w każdym modelu netto F−G i brutto F+G, następnie końcowe ilości A, B. Wskaż, które karty zachowują początkowy podział.
C2. Porównaj C1, C2 i C3. Czy identyczne ilości końcowe oznaczają równą liczbę wymian? Które pola rozstrzygają tę różnicę?
C3. Dla C4 oblicz koncentracje i H po przedziale. Czy początkowy stan spełniał równanie równowagowe? C4 jest celowo zadanym wariantem niezgodnym z regułą zerowej wymiany netto przy H=0 — wskaż konflikt deklaracji, nie próbuj naprawiać go wymyślając ruch.
C4. Karta C5 podaje wyłącznie początkowe i końcowe ilości 6,24 w obu stanach. Udowodnij na podstawie dwóch różnych wariantów z tabeli, że dokładne brutto nie jest ustalone.
C5. C6 podaje F=4 oraz netto A→B=1. Oblicz G i brutto. Jakie ilości końcowe otrzymalibyśmy w papierowej arytmetyce? Czy to mówi, z jakiego mechanizmu wynikła wymiana?
C6. C7 podaje netto 0, brutto 5 przy całkowitych F i G. Sprawdź zgodność obu równań z domeną całkowitych liczb. Jeżeli wynik nie mieści się w domenie, oznacz kartę jako niespójną zamiast ją poprawiać.

## 6. Stacja D — współczynnik, szybkość i dokumentacja

Karta D1 deklaruje V_A=2, V_B=4, K=2. Początek: 14 i 16 znaczników, po jednym umownym indeksie: 10 i 20, po drugim: 6 i 24. Karta D2 ma ten sam początek, po indeksie pierwszym: 13 i 17, po drugim: 12 i 18. Deklarowany cel równowagi jest ten sam, ale brak dalszych indeksów D2. Obie karty opisują tylko fikcyjne ilości net­to, bez F i G.

D1. Oblicz H przy początku, pierwszym i drugim stanie każdej karty. Które stany spełniają zadane równanie równowagowe? 
D2. Porównaj zmiany netto N_A pomiędzy kolejnymi indeksami w D1 i D2. Czy różne tempo w podanych odcinkach zmienia deklarowany K? 
D3. Czy D2 dowodzi, że układ nigdy nie osiągnie równowagi? Co można stwierdzić na podstawie dwóch zapisanych indeksów, a czego nie?
D4. Karta D3 jest kopią D1 z inną paletą symboli. Karta D4 podaje na końcu N_A=6 i N_B=24, ale nie zawiera pojemności B ani K. Porównaj brak danych D4 z powtórzeniem D3. Czy sam iloraz ilości 4 wystarcza do ustalenia K?
D5. Załóż, że w dodatkowej karcie D5 podano stan 6,24, V_A=2, V_B=4 oraz adnotację „równowaga według jawnego modelu”. Oblicz wynikowy K, jeżeli obie koncentracje są dodatnie. Wyjaśnij, dlaczego w karcie bez adnotacji taki sam iloraz koncentracji nie musi dowodzić równowagi.
D6. Przygotuj opis końcowy D1 i D2 w czterech polach: stan początkowy, zadany warunek docelowy, zmiany netto w oknie i brak informacji o wymianach brutto. Nie twierdź, że wartości umowne są wynikami klinicznymi lub parametrami rzeczywistej dyfuzji.

## 📌 Materiały

[Klucz i samoocena](4_6_praktyka_podzial_i_wymiana_klucz.md) · [12 pytań samosprawdzenia](4_6_praktyka_podzial_i_wymiana_samosprawdzenie.gift) · [Infografika H5P](../h5p/4_6_praktyka_podzial_i_wymiana.h5p).

Pakiet zawiera cztery hotspoty, cztery fazy odkrywania obrazów, autorski GIF 4 klatki po 1,8 sekundy bez pętli i trzy pytania formatywne z informacją zwrotną. Alternatywa: tabela, przykład W i opis diagramu. Walidacja pakietu statyczna; nie importowano i nie potwierdzono renderu Moodle.

Źródła zweryfikowane 27.12.2026: IUPAC Gold Book [partition ratio](https://goldbook.iupac.org/terms/view/P04440/plain) i [distribution ratio](https://goldbook.iupac.org/terms/view/D01817), EN, definicje; [OpenStax Chemistry 2e, Chemical Equilibria](https://openstax.org/books/chemistry-2e/pages/13-1-chemical-equilibria), EN, ogólna równowaga dynamiczna. Parafrazujemy wyłącznie pojęcia, bez odtwarzania doświadczeń.

Materiały publiczne, metadane bez odtwarzania i bez potwierdzonych praw reprodukcji: USA EN, Khan Academy [Reversible reactions and equilibrium](https://www.youtube.com/watch?v=i_LCF8gmcWQ), ok. 2023; USA EN, Khan Academy [Dynamic equilibrium, AP Chemistry](https://www.youtube.com/watch?v=zaHM74k9Z1w), ok. 2021; Indie EN, NPTEL IIT Madras [Partition Constants](https://www.youtube.com/watch?v=JwcmWZVqegk), 2020, terminologia środowiskowa poza zakresem naszych kart. Nie wymagamy oglądania, nie wykonujemy opisanych działań i nie kopiujemy grafik lub nagrań.

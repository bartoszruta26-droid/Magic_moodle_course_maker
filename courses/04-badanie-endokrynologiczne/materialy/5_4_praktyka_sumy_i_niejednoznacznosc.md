# 5.4. 🧩 Praktyka formująca: identyczne sumy, różne układy

**Kurs badania endokrynologicznego, moduł 5 — temat TK.** Odrębny materiał do samodzielnej nauki, nieoceniany. Uczy ograniczeń informacji zbiorczej i rozumowania o niejednoznaczności. Wykorzystujemy wyłącznie losowo wymyślone kratki papierowe z zerami i jedynkami. Nie opisują anatomii, struktur biologicznych, obrazów medycznych, urządzeń, parametrów akwizycji, promieniowania, procedur rekonstrukcji klinicznej ani diagnoz. Nie wykonujemy badań ani nie wykorzystujemy rzeczywistych danych. Model jest łamigłówką matematyczną o ograniczonej informacji, a nie symulacją tomografu.

## 🎯 Umiejętność: zgodność podsumowania nie jest tożsamością układu

Jeżeli układ informacji przedstawimy jako tabelę, możemy podać sumy wierszy i kolumn. Takie sumy opisują liczbę znaków w każdym z wierszy i kolumn, ale nie identyfikują automatycznie ich wzajemnych położeń. W matematyce dyskretnej badania nad sumami projekcji binarnych pokazują, że różne macierze mogą mieć identyczne podsumowania. Rozważamy jedynie szczególny, bardzo mały przykład tablic papierowych. Warto mieć świadomość, że informacja o tym, ile elementów znajduje się w wierszu, nie odpowiada na pytanie o to, które dokładnie pola są zajęte.

| Warstwa | Pytanie do papierowego modelu | Granica wniosku |
|---|---|---|
| Układ | Które pola zawierają 1? | Odpowiedź wymaga pełnej informacji o polach |
| Podsumowanie | Ile jedynek w każdym wierszu i kolumnie? | Nie musi wyznaczać układu |
| Spójność | Czy liczby całkowite i ograniczenia są zgodne? | Nie gwarantuje jednoznacznego rozwiązania |
| Dodatkowa informacja | Czy nowe niezależne pole rozróżnia warianty? | Ustalenie dotyczy tylko zadanego modelu |

W ćwiczeniu 1 oznacza czarną kropkę, 0 brak kropki w jawnie odsłoniętym polu. Znak ? odpowiada polu nieujawnionemu. Nie jest zerem. Wiersze i kolumny mają identyfikatory, dzięki którym wiadomo, do jakiej części kartki odnosi się każda suma. Nie zmieniamy kolejności identyfikatorów bez odnotowania tej zmiany.

**Po ukończeniu** uczestnik potrafi znaleźć dwa różne układy o wspólnych sumach; wskazać prostą sprzeczność sum; odróżnić warunek konieczny od wystarczającego; sprawdzić, czy dodatkowa informacja rzeczywiście zmniejsza niejednoznaczność; opisać zakres niepewności bez zgadywania. Ta kompetencja służy krytycznemu czytaniu opisów, nie interpretacji obrazów pacjentów.

![Cztery etapy: dwa układy, identyczne sumy, dodatkowy warunek, jawna granica](5_4_praktyka_sumy_i_niejednoznacznosc.svg)

```mermaid
flowchart TD
 A[Układ znaków] --> B[Sumy wierszy i kolumn]
 B --> C{Czy sumy są spójne?}
 C -->|Nie| D[Opisz sprzeczność modelową]
 C -->|Tak| E[Sprawdź różnych kandydatów]
 E --> F{Czy dodatkowa informacja rozróżnia?}
 F -->|Nie| G[Zachowaj niejednoznaczność]
 F -->|Tak| H[Ogranicz do zgodnych kandydatów]
```

Alternatywa: obliczamy podsumowania układu, sprawdzamy ich spójność i rozważamy różne zgodne warianty. Niezależna dodatkowa informacja może wykluczyć część wariantów. Bez takiej informacji nie przypisujemy modelowi jednego szczegółowego układu. Diagram dotyczy wyłącznie matematycznej kartki.

## 1. Rozwiązany przykład

Dane dwa układy dwuwierszowe:

| A | c1 | c2 | suma |
|---|---:|---:|---:|
| r1 | 1 | 0 | 1 |
| r2 | 0 | 1 | 1 |
| Suma | 1 | 1 | 2 |

| B | c1 | c2 | suma |
|---|---:|---:|---:|
| r1 | 0 | 1 | 1 |
| r2 | 1 | 0 | 1 |
| Suma | 1 | 1 | 2 |

W obu przypadkach każdy wiersz i każda kolumna ma dokładnie jedną kropkę. Suma całkowita wynosi 2. Mimo to A i B różnią się we wszystkich czterech polach. Gdy wiadomo tylko, że sumy wynoszą [1,1] oraz [1,1], nie da się ustalić, który układ wypełnia ukrytą kartę. W modelu 2 × 2 z dwiema jedynkami i po jednej w każdym wierszu oraz kolumnie istnieją dokładnie te dwie możliwości: pierwsze pole jest albo 1, albo 0, co wyznacza pozostałe trzy pola. 

Jeśli dodatkowo otrzymamy jawny odczyt pola r1c1 równy 1, kandydat B odpada. Jeśli natomiast dostaniemy informację „w tabeli znajdują się dwie jedynki”, nie uzyskujemy nowej wiadomości rozróżniającej A i B. Oba warianty ją spełniają. To rozróżnienie między powtórzeniem informacji i niezależnym ograniczeniem jest kluczowe. 

Wniosek opisujemy tak: „Sumy wierszy i kolumn są zgodne z A oraz B; nie rozróżniają ich. Przy dodatkowym założeniu, że r1c1 = 1, spośród tych dwóch wariantów pozostaje A”. Nie piszemy „obraz jest A”, gdy nie ujawniono dodatkowego pola. Własny układ może być spójny i jednocześnie nie być jedyną możliwością. 

## 2. Sześć warsztatów

Korzystaj wyłącznie z cyferek na papierze. Każdy warsztat wymaga zapisania układów lub rachunków i jednego zdania o granicy wniosku. Zapisz własne rozwiązanie przed zajrzeniem do klucza. Kiedy nie ma danych, pozostaw znak zapytania. Nie wykonuj rzeczywistych rekonstrukcji obrazów ani symulacji sprzętu, nie wybieraj parametrów obrazowania.

### A — poszukiwanie alternatyw

Otrzymujesz tablicę 3 × 3. Podsumowania trzech wierszy wynoszą [1,1,1], a trzech kolumn [1,1,1]. Wszystkie pola mogą być 0 lub 1. Narysuj trzy różne układy spełniające ten sam warunek. Dla każdego podaj wszystkie sumy i oznacz pozycje jedynek kodami r1c1 itd. Ustal, czy istnieje możliwość umieszczenia dwóch jedynek w jednym wierszu bez naruszenia danych. Następnie uzasadnij, ile w sumie różnych układów można zbudować, wybierając dla każdego wiersza jedną różną kolumnę. Podaj jedno zdanie, które będzie prawdziwe dla wszystkich układów, oraz jedno, które dotyczy wyłącznie pierwszej propozycji.

### B — sprzeczność a brak jednoznaczności

Dla tabeli 3 × 3 podano trzy zestawy sum. B1: wiersze [2,1,0], kolumny [1,1,1]. B2: wiersze [2,2,0], kolumny [1,1,1]. B3: wiersze [3,0,0], kolumny [2,1,0]. Wszystkie pola są binarne. Dla każdego zestawu sprawdź sumę całkowitą uzyskaną z wierszy oraz kolumn. Jeśli zachodzą równe sumy, sprawdź ograniczenia liczby jedynek w poszczególnych wierszach i kolumnach. Ustal, który przypadek jest spójny, który ma oczywistą sprzeczność sum, a który posiada równe sumy, ale jest mimo to niemożliwy. Dla przypadku spójnego narysuj co najmniej dwie realizacje, jeśli istnieją. Opisz różnicę między brakiem rozwiązania i istnieniem kilku rozwiązań.

### C — jedna kropka nie jest pełną odpowiedzią

Zestaw C ma trzy wiersze i trzy kolumny z sumami [1,1,1] w obu kierunkach. Otrzymujesz dodatkowy jawny odczyt r1c2 = 1. Wskaż wszystkie układy, które nadal są możliwe. Następnie otrzymujesz informację „w całej tabeli znajdują się trzy kropki”. Wyjaśnij, czy pozwala ona rozróżnić pozostałe układy. Zastanów się, jaką informację wniesie jawny odczyt r2c1 = 1. Napisz dwa zdania: przed i po drugim odsłonięciu pola. Nie zakładaj, że dodatkowe dane zawsze mają jednakową wartość informacyjną. Zwróć uwagę, czy przy zmienionej konfiguracji informacji ograniczenie wymaga jednej czy kilku możliwości.

### D — zera, niewiadome i kolejność

Dostajesz trzy karty. D1 zawiera wiersze [1,0,1] i [0,1,0]. D2 pokazuje jedynie fragment D1 z wierszami [1,?,1] i [?,1,?], bez informacji o odsłonięciu pozostałych pól. D3 zawiera te same sumy wierszy co D1, ale ich etykiety są przestawione, a kolumny nie mają identyfikatorów. Oblicz sumy wierszy i kolumn D1. Dla D2 podaj zakres możliwych sum wierszy przy niewiadomych binarnych, a nie jeden arbitralnie wybrany wynik. Wyjaśnij różnicę między jawnie pustym polem a polem nieujawnionym. Dla D3 napisz, jakich metadanych potrzeba, aby porównać poszczególne sumy z D1. Nie zmieniaj kolejności pól i etykiet w celu uzyskania pozornej zgodności.

### E — ta sama liczebność, inna relacja przestrzenna

Rozważ układ E1: [1,1,0] w pierwszym wierszu, [0,0,1] w drugim, [0,0,0] w trzecim. E2: [1,0,1], [0,1,0], [0,0,0]. Oblicz sumy wierszy, kolumn i sumę całkowitą obu układów. Zdefiniuj sąsiedztwo wyłącznie przez wspólną krawędź dwóch kwadratów — nie liczymy zetknięcia narożników. Ustal liczbę par sąsiadujących jedynek w każdej tabeli. Czy podsumowania są takie same? Czy układy mają identyczne relacje przestrzenne? Napisz, którą właściwość zachowują sumy, a której nie mogą w tym wypadku ustalić. Nie przenoś pojęcia sąsiedztwa na budowę biologiczną. To jedynie zależność między kwadratami na kartce.

### F — rzetelne podsumowanie rozwiązania

W modelowym raporcie autor przedstawił jeden układ zgodny z sumami, a w podsumowaniu napisał „uzyskano jedyny możliwy obraz”. Drugi autor pokazał inny układ spełniający identyczne sumy. Trzeci dopisał, że przy znanym pierwszym polu część wariantów może zostać wykluczona, ale pole nie zostało jeszcze ujawnione. Przygotuj krótką korektę raportu. Oddziel potwierdzone fakty (istnienie co najmniej dwóch układów), ograniczenia (nieznane dodatkowe pole) oraz warunkowy wniosek (jeśli pole zostanie ujawnione, należy sprawdzić wszystkich kandydatów zgodnych z nową informacją). Dopisz zdanie mówiące, że prezentacja konkretnej propozycji nie jest dowodem jej wyłączności. Nie twierdź, że określono cokolwiek o rzeczywistym obrazie medycznym, jakości urządzenia lub strukturach anatomicznych.

## 3. Mapa interaktywna

[H5P: sumy i niejednoznaczność](../h5p/5_4_praktyka_sumy_i_niejednoznacznosc.h5p) — cztery punkty odkrywania, cztery fazy, autorska animacja bez dźwięku oraz trzy pytania z feedbackiem. Alternatywa: A i B to dwa różne układy 2 × 2; obie sumy wierszy i kolumn to [1,1]. Suma całkowita 2 niczego więcej nie rozróżnia. Jawny odczyt r1c1 = 1 wyklucza B. Bez takiej informacji oba warianty pozostają zgodne. Zadanie można wykonać bez animacji, korzystając z tabel i tekstu. Pakiet sprawdzono statycznie; nie zaimportowano go i nie potwierdzono renderu w Moodle.

[Klucz](5_4_praktyka_sumy_i_niejednoznacznosc_klucz.md) · [12 pytań samosprawdzenia](5_4_praktyka_sumy_i_niejednoznacznosc_samosprawdzenie.md)

## 4. Źródła i materiały audiowizualne

- [Péter Balázs, On the Ambiguity of Reconstructing hv-Convex Binary Matrices with Decomposable Configurations, Acta Cybernetica](https://cyber.bibl.u-szeged.hu/index.php/actcybern/article/view/3727), 2008, EN, Węgry. Zaawansowane źródło matematyczne wykazujące, że projekcje nie zawsze wyznaczają jednoznacznie macierz. Nie stosujemy opisywanych algorytmów do obrazowania klinicznego.
- [University of Szeged, Discrete Tomography lecture](https://www.inf.u-szeged.hu/ssip/2006/lectures/SSIP06-DT-new.pdf), 2006, EN, Węgry — kontekst macierzy binarnych i niejednoznaczności.
- [Khan Academy, Introduction to matrices](https://www.youtube.com/watch?v=xyAuNHPsq-g), 07.06.2008, EN, USA — wprowadzenie do pojęcia macierzy.
- [Cracking The Cryptic, Nonograms With Maths](https://www.youtube.com/watch?v=LBaJMAJLbuM), 01.11.2021, EN, UK — łamigłówki z dodatkowymi wskazówkami. Ich zasady są inne od samych sum wierszy i kolumn w naszym modelu.
- [Pathologic, The logic behind Nonogram puzzles](https://www.youtube.com/watch?v=DxfOloUZAkU), 01.09.2025, EN, region twórcy niepotwierdzony — przykład łamigłówek z długościami bloków, tylko kontekst dodatkowych informacji.

Metadane i opisy publiczne sprawdzono 26.12.2026, bez potwierdzenia pełnego odtwarzania i praw do kopiowania. Nie odtwarzamy rozwiązań cudzych łamigłówek ani muzyki, wszystkie modele są oryginalnymi miniaturowymi tabelami. Nie stanowią instrukcji obrazowania ani konkretnego postępowania klinicznego. 

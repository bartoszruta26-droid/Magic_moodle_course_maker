# 1.10 — Ćwiczenie formujące: proporcjonalny zanik i zmienność czasu połowicznego

Samodzielny nieoceniany materiał do [Wpływu środowiska na układ hormonalny](../1_10_wplyw_srodowiska_na_uklad_hormonalny.md). Celem jest umiejętność czytania umownego modelu trwałości w czasie, nie obliczanie rzeczywistych narażeń, zachowania substancji, dawek, stężeń lub wyników biologicznych. Nie ma tu konkretnej substancji, rzeczywistych jednostek czasu, miejsc, organizmów ani procedury. Pracujemy na kartce, bez urządzeń, bez czynności laboratoryjnych i bez ludzi. Wszystkie liczby oznaczają punkty fikcyjnego wskaźnika papierowej karty.

## 🎯 Umiejętności

- Rozpoznasz spadek o stałą liczbę i spadek o stały ułamek aktualnego stanu.
- Odróżnisz pozostałą frakcję od frakcji ubytku, także po wielu umownych krokach.
- Wykażesz, że jedno osiągnięcie połowy stanu początkowego nie wystarcza do ustalenia stałej charakterystyki dalszego zaniku.
- Porównasz różne sposoby zestawiania kilku zanikających kart i obliczysz efektywną pozostałą frakcję ich sumy.
- Wskażesz, czego nie dowiemy się o historii modelu z samej pierwszej i ostatniej kartki.

## 1. Teoria w granicach analogii

W opisie zjawisk środowiskowych trwałość może być związana z czasem potrzebnym na zmniejszenie opisywanej wielkości. IUPAC definiuje czas połowiczny z uwzględnieniem stanu końcowego: przy całkowitym zaniku do zera chodzi o osiągnięcie połowy wartości początkowej. W tekstach technicznych EPA omawiane są wyraźnie założenia modelu zaniku pierwszego rzędu i odróżnienie go od innych sposobów opisu. Rzeczywiste modele wymagają osobnego uzasadnienia; nie wyprowadzamy z tych dokumentów liczb dla substancji ani nie kopiujemy żadnej metody badawczej. Uczymy się wyłącznie czytać proste własności matematyczne.

Na kartce mamy ciąg S0, S1, S2, ..., gdzie indeks oznacza kolejny umowny krok, a nie dzień, godzinę czy rzeczywisty moment. S jest punktowym wskaźnikiem z dowolnymi nieujemnymi wartościami, dopuszczamy ułamki. Rozpatrujemy dwa modele:

- **stały ubytek** d: S(n+1) = max(0, S(n) − d);
- **stała pozostała frakcja** r: S(n+1) = r × S(n), gdzie 0 < r < 1.

Pierwszy obcina tę samą liczbę punktów, dopóki model nie dojdzie do zera. Drugi zachowuje tę samą proporcję stanu z poprzedniego kroku. W tym drugim pozostała frakcja po k krokach wynosi r do potęgi k, a nie r pomnożone przez k. Frakcja ubytku w jednym kroku to 1 − r. Po k krokach ubytek względem początku wynosi 1 − r do potęgi k. Połowa połowy to jedna czwarta wartości początkowej, a nie jej zero.

Jeżeli stosujemy r = 1/2, po każdym umownym kroku pozostaje połowa poprzedniej wartości. W innym modelu z r = 3/4 półtrwanie nie musi przypadać dokładnie na granicy kolejnego pełnego kroku. Na kartce nie interpolujemy automatycznie do części kroku, bo przyjęliśmy tylko regułę dyskretną. Określenie „pierwszy wiersz nie większy od połowy” jest w takim przypadku inną informacją niż dokładny moment osiągnięcia połowy, który wymagałby dodatkowo przyjętego modelu między wierszami.

| Cecha | Stała różnica | Stała frakcja |
|---|---|---|
| Aktualny ubytek | Taki sam do chwili dojścia do zera | Proporcjonalny do aktualnego stanu |
| Iloraz kolejnych dodatnich stanów | Zwykle się zmienia | Taki sam |
| Dalsze przepołowienia | Nie są regularnie rozmieszczone | Przy stałej frakcji są powtarzalne, z zastrzeżeniem kroków dyskretnych |
| Zero | Może zostać osiągnięte w skończonym kroku | Przy r dodatnim i dodatnim starcie nie występuje w skończonym kroku |

Jeżeli zapis wygląda jak zanik proporcjonalny na dwóch wierszach, to nie dowodzi jego zachowania w każdym następnym wierszu. Jeśli natomiast przedstawiono regułę całego modelu oraz wartości początkowe, możemy konsekwentnie wyliczać dalsze karty. Nie mylimy opisu empirycznego fragmentu z regułą zadanej zabawy.

## 2. Rozwiązany przykład W

Karty A i B zaczynają z S0 = 16. Dla A d = 8, dla B r = 1/2. Na początku obie zmniejszają się o osiem punktów i po pierwszym kroku obie przyjmują stan osiem.

| Krok n | A: stały ubytek | B: stała frakcja |
|---:|---:|---:|
| 0 | 16 | 16 |
| 1 | 8 | 8 |
| 2 | 0 | 4 |
| 3 | 0 | 2 |
| 4 | 0 | 1 |

A ma stały ubytek do zera. B ma malejący ubytek bezwzględny: osiem, cztery, dwa, jeden. W B iloraz kolejnych stanów wynosi 1/2, na tym odcinku również ubytek względny jest połową poprzedniego stanu. W A iloraz między pierwszym i drugim krokiem wynosi 0 (0/8); pomiędzy zerami nie dzielimy przez zero. Nie ma potrzeby wymyślania tam ilorazu 1 czy 0, gdy oba stany wynoszą zero.

![Dwie karty z punktami 16, 8, 0 i 16, 8, 4, 2, 1, wspólne pierwsze przepołowienie, różna dalsza historia.](1_10_praktyka_frakcja_i_zanik.svg)

```mermaid
flowchart TD
 S["Stan 16"] --> A["Karta A: odejmij 8, z ograniczeniem do zera"]
 S --> B["Karta B: zachowaj połowę poprzedniego stanu"]
 A --> A1["8"] --> A2["0"] --> A3["0"]
 B --> B1["8"] --> B2["4"] --> B3["2"]
```

Alternatywa: obie karty zaczynają od szesnastu i po pierwszym kroku mają osiem. A potem osiąga zero; B dalej cztery, dwa, jeden. Tylko B ma stały iloraz kolejnych dodatnich stanów. Nie nazywamy samego pierwszego przejścia przez połowę dowodem wykładniczej charakterystyki.

## 3. Stacje praktyki

Rysuj osobne tabele. Przed skorzystaniem z klucza zaznacz regułę obowiązującą w danym przykładzie. Każdy punkt wymaga uzasadnienia słownego. W zadaniach z brakującymi danymi nie wpisuj zera ani średniej z sąsiednich wierszy jako faktu.

### A — Dwie reguły i ich rozpoznawanie

Karty C i D rozpoczynają się od S0 = 32. C ma d = 8, D ma r = 3/4. Pierwszy krok obu daje 24.

1. Oblicz stany obu kart dla n od 0 do 4. Zachowaj dokładne ułamki lub liczby dziesiętne; nie obcinaj punktów do liczb całkowitych.
2. Dla przejść od 0 do 1 i od 1 do 2 wyznacz ubytek bezwzględny oraz iloraz nowego stanu do poprzedniego. Wskaż, na której karcie stała pozostaje różnica, a na której iloraz.
3. Znajdź w obu tabelach pierwszy pełny krok o stanie nie większym niż połowa początkowego. Czy w obu przypadkach stan jest dokładnie równy połowie? Jeżeli nie, czy reguła dyskretna podaje dokładny moment jej osiągnięcia?
4. Policz dla obu kart ubytek względem S0 po trzech krokach. Nie sumuj trzech ubytków względnych względem zmieniających się poprzednich stanów; porównaj odpowiednie wartości początkową i końcową.
5. Przyjmij teraz S0 = 64 w obu kartach, bez zmieniania d ani r. Oblicz stany po pierwszym i drugim kroku. Jak zmiana początku wpływa na pierwszy ubytek bezwzględny?
6. Wyjaśnij na podstawie tych kart, dlaczego jeden wspólny wiersz albo jeden taki sam ubytek nie rozstrzyga rodzaju modelu. Podaj najmniejszy podzbiór już obliczonych wierszy pozwalający odróżnić C i D z S0 = 32.

### B — Frakcja pozostała, utracona i wielokrotne przepołowienie

Karta E: S0 = 81 i r = 1/3. Karta F: S0 = 64 i r = 1/2. W obu przypadkach brak innych reguł zmiany stanu.

1. Wylicz stany E oraz F po kolejnych czterech krokach. Osobno zaznacz zachowaną frakcję i ubytek względny w jednym kroku.
2. Dla E oblicz pozostałą część S0 i ubytek względem S0 po dwóch i po trzech krokach. Pokaż, dlaczego trzy razy frakcja ubytku jednego kroku nie jest prawidłowym ubytkiem całkowitym.
3. Dla F wskaż wiersze odpowiadające zachowaniu 1/2, 1/4 oraz 1/8 początku. Wyjaśnij, dlaczego w drugim wierszu utrata stanowi 3/4 początku, a nie dwie połowy początku.
4. E spada poniżej połowy po jednym pełnym kroku. Czy na podstawie tej karty można stwierdzić, że dokładny czas przepołowienia wynosi jeden krok? Porównaj znaczenie pełnego kroku z nieznanym zachowaniem między wierszami.
5. Na innej karcie zapisano, że po dwóch krokach pozostaje 1/9 S0 i reguła ma stały dodatni r. Oblicz r, korzystając z iloczynu dwóch jednakowych frakcji, i sprawdź, czy r odpowiada E lub F.
6. Przygotuj krótką notatkę o błędzie: „jeżeli ubytek na krok to 1/2, po dwóch krokach nie zostaje nic”. Popraw to zdanie i wyjaśnij, względem której wartości liczymy połowę w drugim kroku.

### C — Dwie składowe i pozornie zmienna frakcja sumy

Karta G rozpoczyna się od 32 i ma rG = 1/2. Karta H również rozpoczyna się od 32, ale rH = 1/4. Zestawienie Z jest sumą G + H w tym samym wierszu. Nie przyjmujemy, że G i H oddziałują na siebie. Zestawienie nie jest osobnym elementem z własnym niezależnym stanem, lecz opisem sumy dwóch kart.

1. Oblicz G, H i Z dla n od 0 do 4. Zachowaj ułamki, także gdy H spada poniżej jednego punktu.
2. Oblicz ilorazy Z1/Z0, Z2/Z1 oraz Z3/Z2. Porównaj je z 1/2 oraz 1/4. Czy sumie można przypisać jedną stałą frakcję pozostającą w każdym kroku?
3. Oblicz udział G w sumie Z na początku, po jednym i po dwóch krokach. Wyjaśnij, dlaczego zmieniająca się kompozycja Z zmienia obraz jego procentowego zaniku mimo stałych reguł obu składowych.
4. W fikcyjnym modelu zastąp H nową kartą I o początku 32 oraz rI = 1/2. Oblicz sumę G + I dla pierwszych trzech wierszy i sprawdź, czy w tej sytuacji iloraz sumy jest stały.
5. Przy zachowaniu oryginalnych G i H, ustal pierwszy pełny krok, w którym Z jest nie większe niż połowa Z0. Co mówi ten wynik o składowych G i H, a czego nie mówi o istnieniu jednej stałej frakcji sumy?
6. Wyjaśnij, dlaczego iloraz sumy w danym przejściu jest średnią ważoną frakcji składowych, przy wagach zależnych od stanów G i H w poprzednim wierszu. Udowodnij na wzorze Z(n+1)/Z(n), nie używając średniej bez wag.

### D — Zgodne końce i niepełny zapis

Na pierwszej kartce S0 = 64; na ostatniej S3 = 8. Pomiędzy nimi są dwa pola zasłonięte. Nie ma informacji, że w każdym kroku obowiązywała ta sama frakcja. Rozważ dwie niezależne historie, bez dopisywania rzeczywistych zjawisk.

1. Jeżeli narzucimy stałe r > 0 dla wszystkich trzech kroków, oblicz r i uzupełnij S1 oraz S2. Sprawdź iloczyn trzech kolejnych frakcji i odczyt końcowy.
2. Zbuduj odmienną historię z frakcjami 1/4, 1, 1/2, zachowującą te same końce. Podaj dwa pośrednie stany i porównaj je z rozwiązaniem 1. W tej historii frakcja 1 oznacza jedynie brak ubytku na danym kroku.
3. Zbuduj trzecią historię z frakcjami w kolejności 1/2, 1/4, 1. Czy jej końcowy stan jest taki sam jak w historii 2 mimo odmiennych stanów pośrednich? Wyjaśnij własność iloczynu w modelu.
4. Czy stwierdzenie „punkt końcowy odpowiada trzem przepołowieniom” oznacza, że w każdym kroku wystąpiło jedno przepołowienie? Odpowiedz bez zakładania z góry stałego r.
5. Jeżeli nowy odczyt S1 = 32 jest pewny, które z trzech historii z zadań 1–3 pozostają zgodne z danymi? Czy nadal wolno odtworzyć S2 jednoznacznie?
6. Przygotuj notatkę z trzema polami: obserwowane wartości, wartości wyprowadzone pod warunkiem stałej reguły oraz nierozstrzygnięte. Podkreśl, że wnioski o proporcjach między końcami nie są informacją o rzeczywistej historii wszystkich etapów.

## 4. Materiały

🧩 [H5P: stały ubytek i stała frakcja](../h5p/1_10_praktyka_frakcja_i_zanik.h5p): cztery hotspoty, cztery przewijane fazy, autorski GIF 300 × 160 z czterema klatkami po 1,8 s bez zapętlenia, trzy pytania i alternatywa tekstowa. Zadania można wykonać bez animacji. Sprawdzono statyczną strukturę pakietu, bez importu do Moodle i bez potwierdzania renderu.

[Klucz i rubryka samooceny](1_10_praktyka_frakcja_i_zanik_klucz.md); [12 pytań samosprawdzenia](1_10_praktyka_frakcja_i_zanik_samosprawdzenie.gift), nie egzamin.

### Źródła i materiały multimedialne

- IUPAC Gold Book, [Half life](https://goldbook.iupac.org/terms/view/H02716), DOI 10.1351/goldbook.H02716, EN, międzynarodowy słownik terminów; różnica między połową początkowego stanu a połową odległości od stanu końcowego.
- US EPA, [Guidance for Evaluating and Calculating Degradation Kinetics in Environmental Media](https://www.epa.gov/sites/default/files/2015-09/documents/degradation-kin.pdf), EN, USA, dostęp publiczny; odróżnienie modeli zaniku, nie źródło rzeczywistych parametrów dla ćwiczenia.
- Khan Academy, [How to Build Exponential Models: Half-Life](https://www.youtube.com/watch?v=Xp1MP_dWTC8), EN, USA, 2016 według indeksu; ogólna matematyka modelu wykładniczego, bez przenoszenia przykładów substancji do naszej zabawy.
- Programa Matemática DuocUC, [Álgebra: Crecimiento o decrecimiento exponencial](https://www.youtube.com/watch?v=GLO37KDBT0g), 2020-05-12, ES, Chile; wykresy funkcji.
- Ingenia UdeA, Andrés Galvis, [Matemáticas clase 12: La función exponencial](https://www.youtube.com/watch?v=czX6-hdhRtk), 2015-08-25, ES, Kolumbia; znaczenie i wykres funkcji wykładniczej.

Weryfikacja 27.12.2026: strony i metadane publiczne, bez odtwarzania filmów. Dokładna data pierwszego filmu, dostęp w poszczególnych regionach, napisy i prawa ponownego wykorzystania niepotwierdzone. Nie kopiujemy chronionych nagrań, muzyki ani grafik. Diagram jest autorski.

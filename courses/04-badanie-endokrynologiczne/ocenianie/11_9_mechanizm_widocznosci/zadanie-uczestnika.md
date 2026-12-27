# 11.9 — Zadanie oceniane: mechanizm widoczności papierowych etykiet

**Powiązanie:** [11.9 Big Data i integracja danych](../../11_9_big_data_i_integracja_danych.md). Cel: odróżniać warunkowe mechanizmy braków MCAR, MAR i MNAR w skończonych, fikcyjnych zbiorach papierowych znaków. Zadanie nie zawiera danych osób, dokumentacji rzeczywistej, obrazów medycznych, praktycznych czynności klinicznych, diagnozy ani leczenia. Nie szacujemy żadnego rzeczywistego parametru. Nie projektujemy narzędzi do uzupełniania danych. Wszystkie wartości, oznaczenia i zależności są umownymi modelami matematycznymi.

## 🔍 Teoria: mechanizm, a nie tylko odsetek pustych pól

Niech G oznacza jawny podpis grupy papierowych kart: A lub B. Każda karta ma również umowną etykietę Y: X albo O. Nie istnieje pomiar ani rzeczywista cecha kryjąca się za tymi oznaczeniami. Na wydrukowanym katalogu etykieta Y jest albo widoczna, albo ukryta. G jest znane dla wszystkich kart. Zmienna R ma wartość 1 przy widocznym Y i 0 przy ukrytym. R=0 nie oznacza Y=O ani Y=X, oznacza wyłącznie status widoczności. W ćwiczeniu nie wolno zamieniać tych danych na siebie.

W najprostszym modelu znamy jawnie podaną regułę, która określa prawdopodobieństwo widoczności przy danej parze G, Y, zapisane jako r(G,Y). To założenie o rozkładzie fikcyjnych znaków. Nie jest ono częstością zaobserwowaną w jednym katalogu. Zrealizowane liczby mogą odchylać się od wartości oczekiwanych. Przy kompletnym sztucznym modelu można obliczyć oczekiwaną liczbę widocznych X jako liczbę X w danej grupie razy r(G,X). Analogicznie dla O. Liczność ukrytych w grupie to oczekiwana suma niewidocznych obu typów. Różnica pomiędzy oczekiwaniem a rzeczywistą realizacją jest ważna: mechanizm jest właściwością przyjętych zależności, nie pojedynczej tabeli wyników.

W literaturze o brakach danych rozróżnia się między innymi następujące trzy klasy. Przy naszym szczególnym układzie, gdzie G zawsze jest obserwowane, a tylko Y może być ukryte, można je przedstawić prosto:

| Mechanizm | Właściwość reguły | Przykład r w kolejności AX, AO, BX, BO |
|---|---|---|
| MCAR | widoczność niezależna od G i Y | 1/2, 1/2, 1/2, 1/2 |
| MAR, ale nie MCAR | zależy od jawnego G, po ustaleniu G nie od Y | 3/4, 3/4, 1/4, 1/4 |
| MNAR | w ustalonej grupie pozostaje zależność od ukrywanego Y | 3/4, 1/4, 1/2, 1/2 |

Słowo „losowy” w tych pojęciach nie oznacza zawsze tej samej rzeczy. MCAR jest szczególnym przypadkiem MAR; aby rozróżnić klasy w ćwiczeniu, stosujemy określenie „MAR, lecz nie MCAR”, gdy r zależy od G, ale nie od Y przy ustalonym G. MNAR jest nazwą sytuacji niespełniającej warunku MAR, jeśli wewnątrz jakiejś grupy wartość Y wpływa na widoczność. W bardziej ogólnych układach obserwowany zestaw zmiennych i wzorzec braków mogą mieć złożoną postać. Nasza tablica 2×2 ilustruje wyłącznie jedną sytuację.

W MAR zależność od jawnej grupy może zmienić proporcję X w połączonym katalogu widocznych wpisów nawet wtedy, gdy w każdej grupie oczekiwana proporcja widocznych X i O odpowiada proporcji pełnego zbioru. Przy niezerowej r wspólnej dla X i O w danej grupie, oba oczekiwane liczebniki są pomnożone przez tę samą stałą; ich stosunek do sumy pozostaje ten sam. Jeżeli jednak r różni się między grupami, skład połączonego zbioru widocznych etykiet się zmienia. Nie jest to podstawa do stosowania określonej metody korekty w badaniach. Uczymy się jedynie czytać zależności w znanym fikcyjnym modelu.

Przy MNAR nawet po ustaleniu G oczekiwana proporcja X w widocznej części może się zmienić, ponieważ r(G,X) i r(G,O) nie są wspólne. Jeśli jedna grupa ma r=0 dla obu symboli, widoczny katalog nie ma w niej ani X, ani O; proporcja X wśród widocznych jest wówczas nieokreślona, nie wynosi zero. W tej sytuacji próba dzielenia przez liczbę widocznych wpisów oznaczałaby dzielenie przez zero.

Sama tabela braków zwykle nie rozstrzyga mechanizmu. Istnieją różne hipotetyczne rozkłady pełnego Y i reguły widoczności, które generują ten sam rozkład obserwowanego zapisu. Na przykład w grupie A przy pełnym prawdopodobieństwie X równym 1/2, oraz widoczności niezależnej od Y r=1/2, oczekiwane prawdopodobieństwa widocznego X i O wynoszą odpowiednio 1/4 i 1/4. Jeżeli pełne prawdopodobieństwo X wynosi 1/4, widoczność X wynosi 1, a O wynosi 1/3, to otrzymujemy również 1/4 oraz 1/4. Prawdopodobieństwo brakującej etykiety jest w obu modelach 1/2. Oba modele dają zatem identyczny rozkład pojedynczego widocznego zapisu, ale różnią się pełnym rozkładem Y oraz zależnością R od Y. To przykład nieidentyfikowalności mechanizmu na podstawie tych danych. Nie jest propozycją imputacji, estymatora ani wniosku o dowolnych rzeczywistych zbiorach.

## Rozwiązany przykład W

Dwa fikcyjne katalogi mają po 16 papierowych kart w grupie. Pełne, znane wyłącznie w przykładzie, liczności A to 12 X i 4 O, B to 4 X i 12 O. Mechanizm M1 ma r(A,X)=r(A,O)=3/4, r(B,X)=r(B,O)=1/4.

| G | Pełne X | Pełne O | Oczekiwane widoczne X | Oczekiwane widoczne O | Oczekiwane ukryte razem |
|---|---:|---:|---:|---:|---:|
| A | 12 | 4 | 9 | 3 | 4 |
| B | 4 | 12 | 1 | 3 | 12 |

W całym pełnym zbiorze udział X to 16/32=1/2. W podsumowaniu oczekiwanych liczebników widocznych kart udział wynosi (9+1)/(9+3+1+3)=10/16=5/8. Nie przez zmianę Y, lecz przez inny udział grup w katalogu. Pełna grupa A ma 3/4 X, widoczna w oczekiwaniu 9/12=3/4. Pełna grupa B ma 1/4 X, widoczna w oczekiwaniu 1/4. To MAR, ale nie MCAR. Zachowanie proporcji wewnętrznej przy podanych założeniach nie gwarantuje zachowania proporcji połączonej. Wyrażenie „udział w podsumowaniu oczekiwanych liczebników” nie jest twierdzeniem o wartości oczekiwanej losowego ilorazu; w tym zadaniu liczymy właśnie iloraz obliczonych oczekiwań.

Wariant M2: r(A,X)=r(A,O)=r(B,X)=r(B,O)=1/2. Oczekiwane widoczne liczby to A:6,2 oraz B:2,6. Oczekiwany poziom widoczności obydwu grup jest 1/2. Łączny udział X w oczekiwanych widocznych liczebnikach to 8/16=1/2. M1 i M2 mają ten sam oczekiwany łączny odsetek braków, lecz różny mechanizm i różne oczekiwane składy widocznego katalogu.

![Cztery panele: pełna grupa A/B, MAR widoczność, MCAR widoczność oraz dwie zgodne z tym samym katalogiem alternatywy](../../materialy/11_9_mechanizm_widocznosci.svg)

Alternatywa: A pełne liczby AX12 AO4 BX4 BO12; B MAR: widoczne AX9 AO3 BX1 BO3; C MCAR: widoczne AX6 AO2 BX2 BO6; D wspólny rozkład obserwowany X1/4 O1/4 ?1/2 może wynikać z różnych pełnych rozkładów i reguł. Ilustracja nie reprezentuje rzeczywistych danych.

```mermaid
flowchart TD
    A["📝 Pełny fikcyjny model G,Y"] --> B["Reguła r(G,Y)"]
    B --> C{"Czy r zależy od Y przy ustalonym G?"}
    C -->|Tak| D["MNAR"]
    C -->|Nie| E{"Czy r zależy od G?"}
    E -->|Tak| F["MAR, lecz nie MCAR"]
    E -->|Nie| G["MCAR"]
    B --> H["Widoczny zapis R, Y lub znak ?"]
    H --> I["Nie odtwarzaj mechanizmu automatycznie"]
```

Alternatywa diagramu: klasę ustala się przez zależność reguły od Y warunkowo względem G, a następnie od G; sam zapis widoczności nie zawsze wystarcza do wyznaczenia tej reguły.

## ✍️ Cztery stacje oceniane

Za każdą z 24 odpowiedzi przysługuje jeden punkt, maksymalnie 24, bez ustalania progu zaliczenia. Pracuj wyłącznie na podanych fikcyjnych liczbach i jawnych modelach. Obliczaj ilorazy oczekiwanych liczebników, nie prognozuj rzeczywistych danych.

### A — rozpoznawanie warunku

| Reguła | AX | AO | BX | BO |
|---|---:|---:|---:|---:|
| A1 | 1/2 | 1/2 | 1/2 | 1/2 |
| A2 | 1/4 | 1/4 | 3/4 | 3/4 |
| A3 | 3/4 | 1/4 | 1/4 | 3/4 |
| A4 | 1 | 1 | 0 | 0 |
| A5 | 1/2 | 1/2 | 3/4 | 1/4 |

A.1. Dla każdej reguły podaj klasę mechanizmu (MCAR, MAR lecz nie MCAR, MNAR). Uzasadnij przez porównanie AX z AO, BX z BO, następnie grup. Nie porównuj tylko jednej kolumny.

A.2. Dla r=A3 i pełnych liczności AX8 AO8 BX8 BO8 oblicz oczekiwane widoczne liczby każdego typu. Porównaj oczekiwaną widoczność grup A i B, a następnie proporcje X wewnątrz widocznych grup. Czy jednakowa widoczność grup dowodzi MAR?

A.3. Dla A2 przy tych samych pełnych licznościach oblicz widoczne liczby. Porównaj oczekiwane proporcje X i łączny odsetek widoczności z A3. Wyjaśnij różnicę mechanizmu mimo wybranych równych podsumowań.

A.4. Dla A4 przy tych samych pełnych licznościach oblicz oczekiwane proporcje X wśród widocznych A i B. Wskaż, dla której proporcja jest niezdefiniowana. Wyjaśnij, dlaczego mechanizm A4 może być MAR mimo pełnego braku zapisów Y dla B.

A.5. Zmień A5 tylko w kolumnie BO, aby reguła stała się MAR, ale nie MCAR. Napisz dokładną nową tablicę. Następnie zaproponuj zmianę tej tablicy na MCAR, uzasadnij, które pola musisz zmienić.

A.6. Sformułuj warunek, który czyni A1 przypadkiem MAR, oraz warunek, który wyklucza A3 z MAR. Nie używaj skrótu „w obu losowo”, zamiast tego porównaj jawnie prawdopodobieństwa warunkowe.

### B — rozkład wewnętrzny i połączony

Pełne fikcyjne liczności: AX4 AO12 BX12 BO4, obie grupy po 16. Rozważ M1 z rA=1/4, rB=3/4 i M2 z rA=rB=1/2, oraz M3 z r(AX)=1/2, r(AO)=1/2, r(BX)=1/4, r(BO)=3/4.

B.1. Zapisz pełny udział X w A, B i obu razem. Oblicz oczekiwane widoczne liczebniki M1 dla czterech pól.

B.2. Oblicz proporcje X wśród oczekiwanych widocznych w A, B i razem dla M1. Porównaj z pełnymi. Wyjaśnij, dlaczego zmieniony łączny udział nie oznacza zmiany proporcji wewnętrznych.

B.3. Analogicznie oblicz oczekiwane liczby i proporcje dla M2. Porównaj łączną oczekiwaną widoczność M1 i M2. Czy jednakowy odsetek braków definiuje mechanizm?

B.4. Dla M3 oblicz widoczne liczby i proporcje w grupach. Wskaż, w której grupie naruszony jest warunek MAR. Oblicz też łączny udział X w widocznych oczekiwaniach.

B.5. Dla M3 porównaj r(B,X) i r(B,O) z oczekiwanym odsetkiem widoczności w całej B. Wyjaśnij, dlaczego jeden odsetek dla B nie zastępuje znajomości obu r warunkowych.

B.6. Zapisz krótki wniosek o różnicy pomiędzy „średnim odsetkiem widoczności” i „składem widocznej kolekcji”. Powołaj się na dwa konkretne obliczenia tej stacji.

### C — identyczny rozkład obserwowany, odmienne pełne rozkłady

W jednej grupie G=A rozkład widocznego zapisu ma trzy kategorie: widoczny X, widoczny O, znak ?. Podano prawdopodobieństwa 1/4,1/4,1/2. Przyjmij pełne prawdopodobieństwo X oznaczone p, prawdopodobieństwa widoczności rX i rO.

C.1. Zapisz prawdopodobieństwa tych trzech kategorii przez p,rX,rO. Uzasadnij, czemu suma wynosi jeden niezależnie od p.

C.2. Dla p=1/2, rX=rO=1/2 oblicz wszystkie trzy wartości. Wskaż, czy w tej jednej grupie r zależy od Y.

C.3. Dla p=1/4, rX=1, rO=1/3 oblicz wszystkie trzy wartości. Porównaj z C.2 oraz opisz zależność widoczności od Y.

C.4. Zaproponuj trzeci model p=3/4, znajdując rX i rO tak, aby zachować ten sam rozkład obserwowany. Upewnij się, że prawdopodobieństwa r należą do przedziału 0…1. Uzasadnij obie wartości.

C.5. Przy pełnym p nieznanym wyznacz wszystkie dopuszczalne granice p, które wynikają z widocznych prawdopodobieństw 1/4 i 1/4, przy rX,rO najwyżej jeden. Nie podstawiaj konkretnej wartości p bez dodatkowej informacji.

C.6. Wyjaśnij, dlaczego dowolne zwiększenie liczby kart obserwowanych pod identycznym rozkładem nie rozstrzygnie pomiędzy C.2 i C.3, jeśli informacja o pełnym Y nadal jest ukryta. Opisz, którą dodatkową informację należałoby znać w fikcyjnym modelu, aby je odróżnić.

### D — obserwowane i ukryte kategorie

Nowy papierowy katalog ma dwie grupy G. W A widocznych jest 6 X i 2 O, ukrytych 8; w B widocznych jest 2 X i 6 O, ukrytych 8. Liczby są zrealizowanymi wpisami, nie podano reguły r.

D.1. Oblicz proporcje X wśród widocznych A oraz B i w całym widocznym katalogu. Oblicz odsetek widoczności kart w obu grupach. Czy proporcja X w pełnej kolekcji jest znana?

D.2. Podaj dwa odmienne kompletne uzupełnienia ukrytych etykiet A i B, które zachowują widoczne dane. Oblicz pełne proporcje X w obu wariantach. Nie wybieraj ich jako domyślnych wartości — są jedynie kontrprzykładami.

D.3. Rozważ hipotetyczny model K z pełnymi licznościami AX12 AO4 BX4 BO12, wspólnym r=1/2. Porównaj oczekiwane widoczne liczby z podaną tabelą. Czy sam fakt zgodności oczekiwań dowodzi, że K jest prawdziwym mechanizmem?

D.4. Rozważ inny model L z pełnymi licznościami AX8 AO8 BX8 BO8, r(AX)=3/4 r(AO)=1/4 r(BX)=1/4 r(BO)=3/4. Oblicz oczekiwane widoczne liczby i odsetki widoczności. Porównaj z K. Wskaż, na czym polega różnica mechanizmu.

D.5. Przy założeniu kompletnych identyfikatorów 32 kart podaj granice pełnego udziału X, zakładając wyłącznie podane widoczne zapisy i nieznane wartości ukrytych. Wytłumacz różnicę pomiędzy granicami możliwego udziału a przedziałem ufności (nie szacujemy poziomu ufności).

D.6. Zredaguj notatkę: obserwowany katalog, ewentualna kompletacja, jawnie zakładana reguła, oczekiwane liczebniki i pytanie, które mechanizm pozostawia nierozstrzygnięte. Wyjaśnij, dlaczego wspólny odsetek braków nie uzasadnia automatycznego wyboru MCAR lub MAR.

## 📱 Materiał interaktywny

[Pakiet H5P](../../h5p/11_9_mechanizm_widocznosci.h5p) przewiduje cztery hotspoty, cztery fazy odsłaniania plansz, własny czteroklatkowy GIF (po 1,8 sekundy, bez pętli), trzy pytania z feedbackiem oraz pełny odpowiednik tekstowy. Można pominąć animację. Potwierdzono strukturę pliku i odczyt, nie render w Moodle.

## 📚 Źródła

- D. B. Rubin, [Inference and Missing Data](https://dash.harvard.edu/entities/publication/73120378-8764-6bd4-e053-0100007fdf3b), Biometrika 63(3), 1976, EN; źródło formalizacji warunków braków.
- Eurostat, [An overview of methods for treating selectivity in big data sources, matematyczny aneks](https://ec.europa.eu/eurostat/documents/3888793/9053568/KS-TC-18-004-EN-N.pdf/52940f9e-8e60-4bd6-a1fb-78dc80561943?t=1530781176000#page=107), EN, 2018; rozróżnienie zależności warunkowych.
- University of Melbourne Statistical Consulting Centre, [Missing data](https://scc.ms.unimelb.edu.au/resources/preparing-your-data/missing-data), EN, Australia; uwaga historyczna o terminologii.
- Stats with Mia, [Missing Data Assumptions (MCAR, MAR, MNAR)](https://www.youtube.com/watch?v=YpqUbirqFxQ), EN, 2020-09-26.
- Statistik-Akademie / Daniela Keller, [The different types of missing values: MCAR, MAR and NMAR](https://www.youtube.com/watch?v=WCInws7vM8I), EN, 2018-12-03, Niemcy; materiał pomocniczy, nie instrukcja analizy realnych danych.
- [Datos faltantes](https://www.youtube.com/watch?v=P8HTDIj0cUc), ES, 2024 wg metadanych, autor kanału i dokładna data niepotwierdzone; wyłącznie jako uzupełnienie pojęć, nie realizujemy technik imputacji prezentowanych w nagraniu.

Sprawdzono publiczne metadane 27.12.2026. Nie odtwarzano nagrań, nie pobierano chronionych fragmentów, nie potwierdzono licencji na reprodukcję i regionalnej dostępności odtwarzania. Diagramy i zadania są oryginalnymi fikcyjnymi modelami.

Oddaj cztery tabele i uzasadnienia. Odrębny [klucz prowadzącego](klucz-prowadzacego.md) oraz [bank pytań](../../question-bank/11_9.gift).

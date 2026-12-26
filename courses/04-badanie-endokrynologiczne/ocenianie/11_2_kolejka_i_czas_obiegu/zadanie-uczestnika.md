# 11.2. Zadanie oceniane: kolejki, przepustowość i czas obiegu w modelu automatyzacji

**Kurs:** Badanie endokrynologiczne, moduł 11, rozdział 11.2: Automatyzacja laboratoryjna w diagnostyce hormonalnej. Temat rozwija kompetencję rozumienia przepływu dużych serii i dokumentowania statusów w wieloetapowym procesie. Nie jest planem działania rzeczywistego laboratorium, instrukcją obsługi aparatury, kalibracji, pobierania lub oznaczania materiału ani podstawą decyzji klinicznych. Pracujemy wyłącznie na kartonikach i wymyślonych symbolach A, B, C. Każda liczba jest umowną właściwością gry dydaktycznej.

**Czas:** 75 minut. Materiały: wydruk tabel, ołówek, 12 wyciętych kartoników albo ich symbole, prosty kalkulator. Pracę wykonaj samodzielnie. Prowadzący ocenia poprawność bilansu, rekonstrukcję czasu i interpretację miar, nie prędkość wykonywania ćwiczenia. Do plików nie wolno wprowadzać rzeczywistych danych osobowych, medycznych ani laboratoryjnych.

## 📚 Wprowadzenie do pojęć

Gdy czytamy raporty o automatyzacji, liczba operacji wykonanych w jednostce czasu jest inną miarą niż liczba zakończonych zleceń i inną niż czas potrzebny pojedynczemu obiektowi na przejście przez cały układ. W tym zadaniu wyodrębniamy cztery pojęcia: nominalną pojemność stacji w jednym okresie, faktyczną liczbę kart opuszczających wyznaczony etap, czas przebywania karty wewnątrz granic systemu oraz liczbę kart pozostających w układzie. Wszystkie cztery dają potrzebne, lecz odmienne informacje. Pojemność nie jest obietnicą wykonania; faktyczne wyjście nie oznacza wyniku pojedynczej karty w innym momencie.

Fikcyjna linia ma trzy stanowiska połączone w szeregu. Stacja wykonuje abstrakcyjne zadanie na kartoniku; wynik jest wyłącznie papierowym znakiem potwierdzenia zakończenia etapu. Pomiędzy stanowiskami znajdują się bufory. Każdy etap przyjmuje na początku okresu tylko karty gotowe na końcu poprzedniego okresu. Karta może przejść co najwyżej jeden etap w każdym okresie. Nominalne granice stacji wynikają z reguł gry, nie ze specyfikacji jakiegokolwiek urządzenia. Liczymy wyłącznie wyjątkowo prosty układ, w którym wszystkie obiekty przechodzą te same etapy raz, chyba że osobne zadanie wyraźnie mówi o powtórzeniu.

| Miara | Jednostka w grze | Warunek jednoznacznego opisu |
|---|---|---|
| Pojemność nominalna etapu | karty/okres | Określony etap i jego reguły |
| Faktyczny przepływ wyjściowy | zakończone karty/okres | Granica wyjścia i obserwowane okno |
| Czas obiegu pojedynczej karty | okresy | Moment wejścia i wyjścia tej samej karty |
| Stan niezakończonych kart | karty | Określony moment albo średnia po czasie |
| Liczba potwierdzeń etapów | wpisy | Rozróżnienie czynności, kopii i tożsamości karty |

Szczególny związek pomiędzy średnią liczbą obiektów w systemie L, tempem przepływu λ a średnim czasem pobytu W opisuje prawo Little'a [1–3]. Kluczowe jest, aby granice systemu, jednostki czasu i zbiór obiektów były zgodne. W klasycznej długookresowej wersji potrzebne są warunki istnienia odpowiednich średnich. Dla naszej krótkiej gry, rozpoczynającej się i kończącej pustym systemem, skończona suma czasów pobytu jest równa sumie stanów od początku do końca wszystkich okresów; stąd można sprawdzić tożsamość bez zakładania stanu stacjonarnego. Gdy obserwację urwano przy niepustej kolejce, samo pomnożenie średniej przepustowości wyjściowej przez średni czas kart już ukończonych nie daje pełnej średniej liczby kart w układzie. Karty pozostające w systemie nadal zajmowały czas, chociaż ich pełny pobyt nie jest znany.

```mermaid
flowchart LR
 I["Wejście kart"] --> A["A: 6 kart / okres"]
 A --> Q["Bufor A–B"]
 Q --> B["B: 3 karty / okres"]
 B --> R["Bufor B–C"]
 R --> C["C: 5 kart / okres"]
 C --> O["Wyjście kart"]
 B --> F["Odrębne wpisy ponowień"]
```

**Tekst alternatywny:** kolejno karta wchodzi do A, oczekuje w buforze A–B, przechodzi B, oczekuje w B–C i przechodzi C, po czym opuszcza układ. Reguła nominalnych pojemności to odpowiednio 6, 3 i 5 kart na okres. Informacja o powtórzeniach jest osobnym zapisem, a nie automatycznie kolejnymi unikalnymi kartami.

![Trzy etapy papierowej linii z pojemnościami 6, 3 i 5, kolejne okresy wyjściowe, stan kart i oś czasu.](../../materialy/11_2_kolejka_i_czas_obiegu.svg)

*Rycina autorska; wszystkie liczby są fikcyjne. [Interaktywny H5P: cztery widoki przepływu](../../h5p/11_2_kolejka_i_czas_obiegu.h5p) zawiera cztery punkty odkrywania, cztery ręcznie przełączane plansze, oryginalną animację 4 × 1,8 sekundy bez zapętlenia i trzy odpowiedzi z feedbackiem. Wersja statyczna powyżej i tekstowe tabele są dostępną alternatywą. Import do Moodle i render nie zostały uruchomione.*

## 🔢 Rozgrzewka rozwiązana: 12 kart na linii A–B–C

Dwanaście kart przychodzi w momencie T0. System był pusty przed T0. Pojemność A to 6, B to 3, C to 5 kart na okres. Zasada FIFO w grze oznacza, że najpierw obsługujemy starsze karty według listy numerów; wszystkie przeniesienia następują na końcu okresu. Po wyjściu z C kartę odkładamy poza system. Nie ma nowych wejść po T0, nie ma ponowień, nie ma zgubionych kart. Poniższe wartości liczone są na końcu każdego okresu.

| Okres | Zakończenie A | Zakończenie B | Zakończenie C | W buforze A–B | W buforze B–C | Pozostaje w układzie |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 6 | 0 | 0 | 6 | 0 | 12 |
| 2 | 6 | 3 | 0 | 9 | 3 | 12 |
| 3 | 0 | 3 | 3 | 6 | 3 | 9 |
| 4 | 0 | 3 | 3 | 3 | 3 | 6 |
| 5 | 0 | 3 | 3 | 0 | 3 | 3 |
| 6 | 0 | 0 | 3 | 0 | 0 | 0 |

Największa chwilowa kolejka po A ma 9 kart na końcu drugiego okresu. A ukończyła wszystkie 12 kart już w T2, ale w T2 nic nie opuściło systemu. Faktyczne wyjście wynosi 3 karty w każdym z okresów 3–6. Pojemność B jest ograniczeniem w tym prostym szeregu; nie jest to dowód, że B byłaby ograniczeniem w dowolnym innym układzie lub przy różnych typach kart.

Pierwsza trójka opuszcza układ w T3, druga w T4, trzecia w T5, ostatnia w T6. Czas obiegu ma cztery różne wartości: 3,4,5,6 okresów, każda dla trzech kart. Średnia wynosi (3×3 + 3×4 + 3×5 + 3×6)/12 = 54/12 = 4,5 okresu. Średnie tempo wyjścia w całym sześciokresowym oknie to 12/6 = 2 karty/okres. Nie jest to ani 3 karty/okres aktywnego wyjścia, ani nominalne 5 na stacji C. Średni stan w czasie: na początku kolejnych okresów 12,12,12,9,6,3 kart; suma 54 kartookresy, podzielona przez 6 daje 9 kart. Sprawdzamy L = 2×4,5=9. To spójne, ponieważ wszystkie karty weszły i wyszły w oknie.

## 🧩 Stanowisko A. Dwie nominalne zmiany w papierowym układzie (8 pkt)

W tabeli A rozpatruj osobno trzy eksperymenty, każdy początkowo pusty, z 12 kartami w T0 i bez kolejnych wejść. Karty przechodzą dokładnie trzy etapy, transfer na końcu okresu. C zawsze ma dostateczną pojemność, jeśli w jednym okresie czekają na nią co najwyżej 5 kart. Reguły nie odnoszą się do żadnego urządzenia.

| Model | A: karty/okres | B: karty/okres | C: karty/okres |
|---|---:|---:|---:|
| A0 | 6 | 3 | 5 |
| A1 | 8 | 3 | 5 |
| A2 | 6 | 4 | 5 |

A1. Dla każdego modelu wskazuj etap o najmniejszej nominalnej przepustowości. Czy sama najmniejsza wartość mówi, ile kart wyszło w pierwszym okresie? A2. Dla A1 utwórz tabelę sześciu okresów z zakończeniami A, B, C oraz stanem A–B. Porównaj maksymalny stan bufora z A0 i ostatni moment wyjścia. A3. Dla A2 utwórz tabelę do opróżnienia układu, podając stany A–B oraz B–C i liczbę wszystkich wyjść. Zapisz czas wyjścia poszczególnych grup kart. A4. Napisz dwa zdania: dlaczego większa nominalna pojemność A nie musi skrócić obiegu wszystkich kart i dlaczego „szybciej na pojedynczym etapie” nie oznacza automatycznie szybszego wyjścia całego układu. Pytanie dotyczy tylko fikcyjnego gry papierowej.

## ⏳ Stanowisko B. Ten sam wynik końcowy, różny moment udostępnienia (6 pkt)

Osiem kart D1–D8 opuszcza stację C według dwóch scenariuszy publikacji różniących się tylko chwilą, w której redaktor przekłada gotową kartę do publicznej teczki. Scenariusz R: gotowa karta natychmiast pojawia się w teczce. Scenariusz S: gotowe karty trafiają do teczki dopiero w T6, razem. System techniczny oraz moment ukończenia C nie zmieniają się. Wszystkie karty weszły w T0.

| Karty | Ukończenie C | Udostępnienie R | Udostępnienie S |
|---|---:|---:|---:|
| D1,D2 | T2 | T2 | T6 |
| D3,D4 | T3 | T3 | T6 |
| D5,D6,D7,D8 | T5 | T5 | T6 |

B1. Oblicz średni czas do ukończenia C i osobno średnie czasy do udostępnienia w R oraz S. B2. Podaj dodatkowy czas oczekiwania na publikację dla każdej grupy w S. Sformułuj uczciwe zdanie o tym, czego nie zmieniło gromadzenie grupowe. B3. Porównaj liczbę kart udostępnionych do T3, T5 i T6. Redaktor pokazuje tylko ostatni wynik „osiem kart” i nazywa oba scenariusze identycznymi. Wyjaśnij różnicę między zgodnością wyniku końcowego a zgodnością przebiegu czasowego. Nie proponuj sposobu pracy rzeczywistego laboratorium; omawiasz granicę pomiaru w grze.

## 🔁 Stanowisko C. Wpisy techniczne i ukończone karty (6 pkt)

W kolejnym modelu archiwista zapisuje każdą czynność w dzienniku etapu B. Identyfikator X1–X4 oznacza kartę; klucz p1–p5 oznacza konkretne zdarzenie. Status „ponowienie” jest jawnym nowym zdarzeniem dla istniejącej karty, a „kopia” nie jest zdarzeniem. Jedynie całkowite wyjście z C oznacza zakończoną kartę w układzie; nie znamy żadnych rzeczywistych powodów procesowych.

| Wiersz | Karta | Klucz | Rodzaj wpisu | Wyjście C do końca okna |
|---|---|---|---|---|
| 1 | X1 | p1 | pierwsza czynność B | tak |
| 2 | X1 | p1 | kopia wpisu | tak |
| 3 | X2 | p2 | pierwsza czynność B | nie |
| 4 | X2 | p3 | ponowienie B | nie |
| 5 | X3 | p4 | pierwsza czynność B | tak |
| 6 | X4 | p5 | pierwsza czynność B | tak |

C1. Policz wiersze, odrębne zdarzenia B i odrębne karty obsłużone na B. C2. Policz ukończone karty w całym układzie, liczbę kart z ponowieniem oraz liczbę kopii wpisu. Dlaczego liczbę wierszy należy opisać inną nazwą niż liczbę unikalnych wyjść? C3. W notatce do raportu zaproponuj sześć oddzielnych pól metadanych: karta, zdarzenie, kopia, etapa/granica, moment, stan ukończenia. Oblicz, czy z tabeli da się ustalić średni czas obiegu X2. Wskaż dokładnie, które wartości są nieznane, nie zgaduj ich.

## 📐 Stanowisko D. Okno ucięte w połowie (4 pkt)

Wróć do rozgrzewki, lecz zamknij raport po T4. Pokaż stan początkowy, liczbę wejść, wyjść i kart pozostających. Oblicz średni stan kart przez pierwsze cztery okresy. Oblicz tempo wyjścia w tym oknie oraz średni czas tylko sześciu ukończonych kart. Czy ich iloczyn równa się średniemu stanowi? Wyjaśnij różnicę, podając kartookresy już zużyte przez sześć niezakończonych kart. Tożsamość bilansu czasu w skończonej grze nie ginie, ale proste użycie niezgodnych zbiorów obiektów daje inną liczbę. Pokaż tożsamość, której wszystkie składniki można dokładnie odczytać.

## ✅ Oddanie

Oddaj tabele z czasem i bilansami, trzy noty redakcyjne z określeniem granic systemu oraz krótkie podsumowanie, w którym rozdzielisz przepustowość etapu, wyjście całego układu i czas pojedynczej karty. Łącznie 24 pkt według osobnego klucza. Nie używamy rozwiązań do rzeczywistych decyzji procesowych, klinicznych lub obsługi urządzeń.

## 🌍 Źródła i publiczne multimedia

1. John D. C. Little, *A Proof for the Queuing Formula: L = λW*, Operations Research 1961;9:383–387. [DOI](https://doi.org/10.1287/opre.9.3.383). Oryginalny opis warunków tożsamości.
2. John D. C. Little, *Little’s Law as Viewed on Its 50th Anniversary*, 2011. [Tekst udostępniony na stronie University of Massachusetts](https://people.cs.umass.edu/~emery/classes/cmpsci691st/readings/OS/Littles-Law-50-Years-Later.pdf). Rozróżnienie skończonych okien oraz długookresowych własności.
3. MIT News, [John Little, 2024](https://news.mit.edu/2024/institute-professor-emeritus-john-little-dies-1009). Geneza i zastosowania teorii kolejek, nie potwierdzenie parametrów laboratoryjnych.

| Materiał publiczny | Autor, data, język/region | Cel i warunki |
|---|---|---|
| [Lec 3: Little’s Law, General Relationships](https://www.youtube.com/watch?v=VtksT_vacAc) | N. Selvaraju, NPTEL IIT Guwahati, 16.01.2022, EN/Indie | Podstawa teorii kolejek. Tylko link, licencja niepotwierdzona. |
| [Little’s Law, Inventory Economic Order Quantity Model, and Single-Period Inventory Model](https://www.youtube.com/watch?v=ekp2ez7UvuI) | Mark Gavoor, North Park University, 01.11.2020, EN/USA | Zależności średnich, bez przenoszenia przykładów na proces kliniczny. Tylko link, licencja niepotwierdzona. |
| [Little’s Law Explained — Throughput, Flow Time & WIP](https://www.youtube.com/watch?v=r_T8veWYrEA) | Brent Bolton, Operations & Supply Chain Management University, 24.06.2023, EN/serwis międzynarodowy | Materiał pomocniczy komercyjnego nadawcy, bez polecania kursów płatnych; tylko link, licencja niepotwierdzona. |

Metadane sprawdzono 26.12.2026, nagrań nie odtwarzano. Publiczny dostęp nie jest licencją na kopiowanie. Grafy, tabele, pytania i H5P są autorskie; nie wykorzystują cudzych nagrań, muzyki ani rycin. Materiał do niezależnej recenzji dydaktycznej, nie do wdrożenia w laboratorium.

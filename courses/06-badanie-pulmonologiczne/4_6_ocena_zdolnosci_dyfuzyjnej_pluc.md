# 4.6. Ocena zdolności dyfuzyjnej płuc

**Status:** szkic szkoleniowy do niezależnego przeglądu klinicznego i próbnego importu. Przykłady nie zawierają danych pacjentów i nie służą do samodzielnego doboru badań ani leczenia.

## 4.6.1. Co opisuje wynik

Po ćwiczeniu uczestnik potrafi odróżnić DLCO, VA i KCO, wskazać brakującą informację o jakości oraz przekazać wynik bez dopisywania przyczyny. DLCO (nazywana też TLCO) opisuje transfer tlenku węgla w warunkach pomiaru. W metodzie pojedynczego oddechu objętość VA opisuje przestrzeń dostępną dla gazu znacznikowego w tej próbie. Nie jest zastępczym wynikiem całkowitej pojemności płuc, TLC. KCO odnosi transfer do VA, ale związek między objętością i wychwytem gazu nie jest prostym przelicznikiem. Jeśli VA jest mała, KCO w zakresie odniesienia nie skoryguje ani nie unieważni obniżonej DLCO [1–2]. Nie utożsamiaj DLCO z saturacją ani nie wnioskuj z niej samodzielnie o utlenowaniu.

| Pole | Co zachować przy przekazaniu | Czego nie dopisywać |
| --- | --- | --- |
| DLCO | Wartość, jednostkę, zakres odniesienia i ocenę jakości pracowni. | Rozpoznania choroby na podstawie samej liczby. |
| VA | Wartość z tego samego pomiaru i sposób jej uzyskania. | TLC wyliczonego z VA ani potwierdzenia restrykcji. |
| KCO | Odczyt razem z VA i DLCO. | Stwierdzenia, że prawidłowe KCO unieważnia obniżoną DLCO. |
| Hemoglobina i korekty | Informację, czy i na jakich danych oparto korektę. | Założenia, że brak wzmianki oznacza korektę lub jej brak. |

## 4.6.2. Jakość przed klasyfikacją

W raporcie znajdź ocenę przydatności i powtarzalności manewrów oraz uwagi o wdechu, szczelności i rejestracji próbki. Jeśli pracownia ogranicza interpretację, nie przepisuj wyniku bez jej komentarza. Wywiad i raport mogą zawierać informacje o paleniu, warunkach badania lub hemoglobinie. Oznacz źródło i datę tych danych; przy ich braku zapytaj, czego rzeczywiście użyto. Nie wyliczaj korekty z założonej hemoglobiny ani nie podawaj własnych instrukcji dotyczących zmiany leków lub tlenu [1–2].

```mermaid
flowchart TD
    A["Odczytaj metodę i ocenę jakości"] --> B{"Czy zakres interpretacji opisano?"}
    B -->|Nie| C["Zapisz brak i poproś o pełny raport"]
    B -->|Tak| D["Odczytaj DLCO razem z VA i KCO"]
    D --> E["Sprawdź odniesienie i informację o korektach"]
    E --> F["Oddziel wzorzec pomiarów od rozpoznania"]
```

**Tekstowy odpowiednik:** najpierw ustal, w jakim zakresie raport pozwala interpretować pomiar. Następnie odczytaj DLCO, VA i KCO wspólnie. Uzupełnij informację o odniesieniu i korektach, a na końcu opisz wzorzec bez samodzielnego rozpoznania.

### 4.6.2.1. Akceptowalność manewru i powtarzalność serii

[Standard ERS/ATS, tabela 3](https://publications.ersnet.org/highwire/markup/item_fulltext/536923) [1] rozdziela sprawdzenie pojedynczego manewru od porównania wyników w sesji. Według tabeli można raportować DLCO z jednego manewru spełniającego pełne kryteria akceptowalności, jeśli nie uzyskano drugiego takiego manewru. Liczba w raporcie pozostaje wynikiem z jednej próby, więc nie dowodzi powtarzalności między próbami. I odwrotnie: dwie podobne liczby nie wykazują, że obie próby były technicznie akceptowalne.

| Karta | Materiał fikcyjny | Co należy zachować w przekazaniu |
| --- | --- | --- |
| PQ1 | Podano DLCO z jednego w pełni akceptowalnego manewru. | Wynik i liczba prób. Nie potwierdzono powtarzalności między próbami. |
| PQ2 | Dwie wartości są zbliżone, lecz pracownia oznaczyła jedną próbę jako niespełniającą kryteriów technicznych. | Wartości są podobne, ale status jakości różny. Nie odrzucaj uwagi o jakości. |
| PQ3 | Podsumowanie mówi „dwa akceptowalne manewry”, lecz nie podaje ich zgodności ani komentarza o powtarzalności. | Akceptowalność potwierdzono dla dwóch prób. Sprawdź pełny opis przed wpisaniem powtarzalności. |
| PQ4 | Raport zawiera wynik opatrzony ograniczeniem jakości, a krótkie skierowanie przytacza samą liczbę. | Przekaż wynik łącznie z ograniczeniem. Nie traktuj go jak wyniku bez zastrzeżeń. |

**Ćwiczenie:** uzupełnij [kartę jakości manewrów (CSV)](materialy/4_6_karta_powtarzalnosci_dlco.csv). Dla PQ1 zapisz w dwóch zdaniach, co pracownia zaraportowała i czego nie ustalono. Dla PQ2 oddziel podobieństwo liczb od statusu technicznego każdej próby. To ćwiczenie z czytania raportu, nie instrukcja wykonywania manewrów ani decyzja o powtórzeniu badania.

## 4.6.3. Jak przekazać wynik obniżony lub podwyższony

Określenia „obniżony” i „podwyższony” mają odnosić się do właściwego zakresu odniesienia raportu, nie do porównania samych liczb. Przykładowo niższa DLCO może współwystępować z różnymi wzorcami VA i KCO oraz wynikać z różnych mechanizmów. Jeśli wynik jest podwyższony, również sprawdź jego jakość oraz podstawę porównania, w tym udokumentowane korekty. Wyniku opisywanego jako wyższy od poprzedniego nie utożsamiaj z wynikiem ponad górną granicą odniesienia. Standard ERS/ATS [2] proponuje analizę wzorca, nie ustalenie rozpoznania z jednego parametru.

| Karta | Materiał fikcyjny | Uzasadniony zapis |
| --- | --- | --- |
| DY1 | Raport opisuje niskie DLCO i VA oraz KCO w zakresie odniesienia. | Zachowaj wszystkie trzy informacje. Nie zgłaszaj „prawidłowej dyfuzji” na podstawie KCO. |
| DY2 | Wydruk pokazuje niską VA, lecz nie zawiera niezależnego pomiaru TLC. | Opisz, którą objętość zmierzono. Na tej podstawie nie potwierdzaj restrykcji. |
| DY3 | Dostępne są dwie wydrukowane wartości, ale tylko jedna ma udokumentowaną korektę hemoglobiny. | Zapisz brak informacji o porównywalności; nie ogłaszaj zmiany funkcji na podstawie samej różnicy. |
| DY4 | Streszczenie mówi „wyższe niż ostatnio”; brak wartości odniesienia i uwag jakościowych. | Przekaż sformułowanie jako relację. Nie zamieniaj go na „powyżej górnej granicy”. |

**Ćwiczenie:** na [karcie odczytu raportu (CSV)](materialy/4_6_karta_raportu_dlco.csv) zapisz: „co zmierzono / czego nie wiadomo / jakie pole raportu odczytam”. W DY3 zadaj pytanie o podstawę korekty, nie o diagnozę. [Sprawdź trzy pytania GIFT](question-bank/4_6.gift).

## 4.6.4. Materiały audiowizualne i źródła internetowe

[Omówienie standardu interpretacyjnego ERS/ATS](https://channel.ersnet.org/media-241-ersats-technical-standard-on-interpretive-strategies-for-routine-lung-function-tests), ERS Respiratory Channel, anglojęzyczna strona wydawcy. 6 XII 2026 potwierdzono tytuł i powiązanie z publikacją [2]. Nie potwierdzono odtwarzania, napisów ani praw do ponownego użycia. Zadanie nie wymaga nagrania: równoważny materiał stanowią tabela i opis procesu powyżej oraz rycina 11 w standardzie [2], bez kopiowania grafiki.

## Bibliografia

1. Graham BL, Brusasco V, Burgos F, et al. 2017 ERS/ATS standards for single-breath carbon monoxide uptake in the lung. Eur Respir J. 2017;49(1):1600016. [doi:10.1183/13993003.00016-2016](https://doi.org/10.1183/13993003.00016-2016). Standard pomiaru, EN, zakres międzynarodowy.
2. Stanojevic S, Kaminsky DA, Miller MR, et al. ERS/ATS technical standard on interpretive strategies for routine lung function tests. Eur Respir J. 2022;60(1):2101499. [doi:10.1183/13993003.01499-2021](https://doi.org/10.1183/13993003.01499-2021). Interpretacja DLCO, VA i KCO, w tym ryc. 11, EN, zakres międzynarodowy. Oba źródła sprawdzono 6 XII 2026.

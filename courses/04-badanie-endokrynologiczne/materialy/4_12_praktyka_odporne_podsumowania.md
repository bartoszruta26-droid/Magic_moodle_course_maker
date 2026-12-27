# 📋 4.12. Ćwiczenie formujące: różne miary środka i odporność opisu na zmianę kart

**Powiązanie programowe:** [4.12 Dokumentacja i interpretacja wyników badań laboratoryjnych](../4_12_dokumentacja_i_interpretacja_wynikow_badan_laboratoryjnych.md) — wyłącznie efekt dotyczący umiejętności interpretowania zakresu i sposobu sporządzenia podsumowania. Wszystkie liczby poniżej to wymyślone punkty na kartach neutralnej gry papierowej. Nie są wynikami badań, stężeniami, normami, danymi osób ani pomiarami urządzeń. Nie uczymy wykonywania badań, wykrywania błędów klinicznych, odrzucania wyników, podejmowania decyzji o leczeniu lub kwalifikowania rzeczywistych danych. Samodzielna praktyka nieoceniana, do recenzji dydaktycznej.

## 🎯 Cele

- Policzysz średnią arytmetyczną i medianę dla tej samej listy znaków liczbowych.
- Porównasz średnią symetrycznie obciętą z pełną średnią, zachowując wszystkie pierwotne karty.
- Obliczysz medianę bezwzględnych odchyleń od mediany (MAD) jako odrębny opis rozproszenia.
- Pokażesz kontrprzykłady: identyczna mediana nie oznacza identycznego rozproszenia; MAD równe zero nie wymaga, aby wszystkie wartości były identyczne.
- Uzasadnisz różnicę między właściwością opisu statystycznego a informacją o prawdziwości pojedynczego zapisu.

Na wykonanie czterech stacji przeznacz około 50 minut. Możesz sporządzić listy na kartce, bez urządzeń, programów lub innych osób. Kalkulator jest opcjonalny. Nie usuwaj żadnego oryginalnego zapisu: jeśli obliczenie dotyczy ograniczonej części listy, podpisz tę część i zachowaj pełną listę obok. Najpierw wykonaj stacje samodzielnie, a następnie otwórz [klucz](4_12_praktyka_odporne_podsumowania_klucz.md).

## 1. Teoria w neutralnym modelu

Jeden zestaw liczb można opisać na różne sposoby. Średnia arytmetyczna uwzględnia wartości wszystkich kart i ich liczebność. Mediana odnosi się do środkowej pozycji po uporządkowaniu listy. Średnia obcięta odnosi się do ustalonej części uporządkowanej listy po symetrycznym pominięciu pewnej liczby pozycji na obu krańcach **wyłącznie w rachunku**. Każdy z tych opisów ma inne własności. Żaden sam w sobie nie jest stwierdzeniem, że konkretna liczba jest nieprawdziwa.

W naszym ćwiczeniu mediana listy o nieparzystej liczebności jest elementem środkowym po uporządkowaniu wartości od najmniejszej do największej. Przy parzystej liczebności przyjmujemy średnią arytmetyczną dwóch położonych centralnie wartości. W szczególności mediana nie musi być jedną z istniejących kart. Liczebność i jawna konwencja są potrzebne, aby dwie osoby otrzymały porównywalny opis.

Średnią symetrycznie obciętą T1 definiujemy tu jako średnią po pominięciu w samym rachunku jednej najniższej i jednej najwyższej pozycji uporządkowanej listy. W listach z powtórzeniami takie pominięcie dotyczy pozycji, a nie wszystkich kart mających tę samą wartość. W T2 pomijamy po dwie pozycje z obu końców. Nie jest to zalecenie do stosowania w rzeczywistych danych; parametry T1 i T2 są po prostu regułami kartonowej gry. Nie wolno dopasowywać liczby pomijanych miejsc po to, aby uzyskać pożądany wynik. Niezależnie od tworzonego opisu pierwotna lista pozostaje niezmieniona.

Własność zwaną odpornością można tu zobaczyć, porównując, jak silnie dana statystyka zmienia się po zmianie wartości jednej karty przy niezmienionej liczbie wszystkich kart. Zmiana skrajnej wartości może istotnie przesunąć pełną średnią, podczas gdy mediana pozostanie taka sama. Jeśli jednak zmiana dotyczy karty centralnej lub wielu kart, mediana również może się zmienić. Nie jest zatem wielkością niezmienną, a stabilność wobec konkretnej zmiany nie rozstrzyga, który opis jest właściwszy w każdym zastosowaniu.

Miara MAD w zadaniu oznacza dokładnie medianę wartości bezwzględnych różnic pomiędzy każdą kartą i medianą całej listy. Po wyznaczeniu mediany m tworzymy nową listę odległości od m: |x−m|, a potem jeszcze raz wyznaczamy medianę, już na liście odległości. Nie stosujemy współczynnika przeliczeniowego ani progów. Nie mylimy tej wielkości ze średnią arytmetyczną odległości. Nie traktujemy MAD jako niepewności pojedynczego pomiaru, kryterium usunięcia wartości ani normy.

Jeżeli większość kart ma tę samą centralną wartość, mediana ich odległości może wynosić zero także wtedy, gdy pozostałe karty są inne. Również dwie listy o jednakowym MAD nie muszą mieć jednakowego rozstępu, czyli różnicy największej i najmniejszej wartości. Wartość środkowa, rozrzut centralny i krańce to trzy różne aspekty opisu. Opisy skrótowe zawsze tracą część informacji, dlatego ważne jest zachowanie zarówno listy źródłowej, jak i nazwy zastosowanej statystyki.

| Opis | Informacja w modelu | Czego sam nie rozstrzyga |
|---|---|---|
| Średnia | Bilans wszystkich liczbowych kart | Najczęściej występującej wartości |
| Mediana | Środkowe położenie po sortowaniu | Wartości krańcowych |
| T1/T2 | Średnia ustalonej części środkowej | Przyczyny różnic na krańcach |
| MAD | Mediana odległości od mediany | Pełnego rozstępu ani prawdziwości danych |
| Rozstęp | Odległość pomiędzy krańcami | Typowego rozproszenia wewnątrz listy |

## 2. Rozwiązany przykład W — jedna zmieniona karta

Wersja W1 zawiera pięć różnych kart o wartościach 6, 8, 10, 12, 14. Wersja W2 ma te same numery kart, ale ostatnia wartość została w grze celowo zmieniona na 34. Nie wiemy, co oznaczałaby taka zmiana w jakimkolwiek innym kontekście.

| Opis | W1: 6,8,10,12,14 | W2: 6,8,10,12,34 |
|---|---|---|
| Suma | 50 | 70 |
| Średnia | 10 | 14 |
| Mediana | 10 | 10 |
| T1 (trzy środkowe) | 8,10,12 → 10 | 8,10,12 → 10 |
| Odległości od mediany | 4,2,0,2,4 | 4,2,0,2,24 |
| MAD | 2 | 2 |
| Rozstęp | 8 | 28 |

W obu wersjach środkowa pozycja po sortowaniu jest ta sama. Średnia W2 rośnie o 4, ponieważ pojedyncza zmiana wynosi +20, a liczba kart 5. T1 i MAD pozostają takie same. Rozstęp zwiększa się o 20, ponieważ zmieniono jedną wartość krańcową. Żaden z tych wyników nie pozwala potraktować karty z liczbą 34 jako fałszywej: w zadaniu to jedynie drugi celowo zdefiniowany zestaw.

Napiszmy opis W2: „Pięć zachowanych kart; pełna średnia 14, mediana 10, T1=10 z trzech pozycji, MAD=2 oraz rozstęp 28”. Odbiorca może odróżnić zmianę pełnej średniej i rozstępu od stabilności części środkowej. Gdyby dostał tylko informację T1=10, nie zauważyłby zmiany na skraju listy.

```mermaid
flowchart TD
 A["📋 5 kart: 6,8,10,12,14"] --> B["Zamiana ostatniego zapisu na 34"]
 B --> C["Średnia 10 → 14"]
 B --> D["Mediana 10, T1 10, MAD 2"]
 B --> E["Rozstęp 8 → 28"]
 C --> F["Różne opisy jednej kompletnej listy"]
 D --> F
 E --> F
```

**Tekstowy odpowiednik:** jedna zmiana krańcowej karty przesuwa pełną średnią i rozstęp, ale w tym przykładzie nie przesuwa mediany, T1 ani MAD. Wszystkie pięć kart pozostaje w dokumentacji.

![Cztery karty podsumowania: pełna średnia, mediana, T1 oraz MAD i rozstęp](4_12_praktyka_odporne_podsumowania.svg)

## 3. Stacja A — pojedyncza zmiana w różnych miejscach

Lista A1 zawiera siedem kart: 3, 5, 7, 9, 11, 13, 15. A2 różni się od A1 tylko ostatnią wartością: zamiast 15 jest 43. A3 natomiast różni się od A1 wartością czwartej karty: 9 zmieniono na 10.

1. Oblicz pełną średnią, medianę i T1 dla A1. Podaj pięć pozycji faktycznie uwzględnionych w rachunku T1.
2. Dla A2 oblicz te same trzy miary oraz różnicę pełnej średniej względem A1. Wskaż, czemu mediana pozostaje bez zmian.
3. Dla A3 uporządkuj listę i przelicz trzy miary. Wskaż, która zmiana dotyczy centralnej pozycji i jak wpływa na medianę.
4. Wyznacz MAD i rozstęp dla A1, A2 oraz A3. Pokaż uporządkowaną listę bezwzględnych odległości przynajmniej w A3.
5. Przygotuj tabelę zbiorczą, w której każda statystyka ma nazwę, a T1 informację o liczbie pozycji. Nazwij statystyki, które pozostały stałe w A2, a zmieniły się w A3.
6. Wyjaśnij, dlaczego samo wskazanie stałości mediany w A2 nie daje podstawy do usunięcia karty 43. Zapisz opis faktycznej zmiany i odrębne podsumowanie, bez oceny prawdziwości zapisu.

## 4. Stacja B — ten sam środek, odmienne rozproszenie

B1 zawiera pięć kart 8, 9, 10, 11, 12. B2 zawiera 2, 9, 10, 11, 18. B3 zawiera 10, 10, 10, 10, 30. B4 zawiera 6, 8, 10, 12, 14.

1. Oblicz średnią i medianę dla B1 oraz B2. Wskaż, czy można odróżnić te dwa zestawy na podstawie samych dwóch miar.
2. Wyznacz MAD i rozstęp w B1 i B2. Opisz różnicę krańców z użyciem konkretnych danych, a nie ogólnego słowa „zmienność”.
3. W B3 oblicz średnią, medianę, MAD i rozstęp. Wyjaśnij, jak MAD może być równy zero mimo różnicy wartości na kartach.
4. Oblicz te same wartości dla B4. Porównaj B4 z B1 i B2, które mają ten sam środek.
5. Stwórz własną pięciokartową listę o medianie 10, MAD 0 i niezerowym rozstępie, różną od B3. Pokaż, które karty sprawiają, że MAD jest równy zero.
6. Zapisz dwuzdaniowy wniosek: kiedy miary środka nie wystarczają do opisania różnicy, a kiedy także MAD jest niewystarczający. Nie twierdź, że którakolwiek z kart jest błędna.

## 5. Stacja C — reguła T1, T2 i powtórzenie wartości

Partia C1 obejmuje dziewięć kart: 0, 0, 2, 4, 6, 8, 10, 20, 40. Reguła T1 pomija w samym rachunku jedną skrajną pozycję z każdej strony. T2 pomija dwie. W C2 usuń wyłącznie z przykładowej kopii listy jedną kartę o wartości zero; oryginalna C1 pozostaje zachowana jako inna wersja, żadna karta w archiwum nie znika.

1. Oblicz pełną średnią i medianę C1. Podpisz liczebność 9 i środkową pozycję.
2. Wypisz pozycje uwzględniane w obliczeniu T1 oraz jego wartość. Czy w rachunku pozostało drugie zero?
3. Powtórz dla T2. Porównaj T1 z T2 i wyjaśnij, czemu wynik nie jest wnioskiem o prawdziwości dwóch najwyższych liczb.
4. Oblicz medianę, średnią oraz T1 dla C2. Wyjaśnij zasadę wyznaczania mediany przy parzystej liczebności.
5. Zapisz dwie alternatywne prezentacje C1: pełną listę i tabelę wartości z liczebnościami. Wskaż, jak przy liczeniu średniej i mediany zachować fakt wystąpienia dwóch zer.
6. Wymyśl treść etykiety, którą powinno nosić obliczenie C1/T2. Powinna określać wersję, regułę, liczebność pełnego zbioru i liczebność części użytej w tym konkretnym opisie. Odróżnij statystykę od zmodyfikowanej listy C2.

## 6. Stacja D — utrata kolejności a niepełny zapis

D1 składa się z siedmiu kart oznaczonych literami a=6, b=8, c=10, d=12, e=14, f=16, g=18. D2 zawiera te same karty w odwróconej kolejności. D3 ma znane tylko sześć wartości, bo d nie udostępniono. Wersja D4 kopiuje kartę f z tą samą liczbą 16 i numerem f, nie dodając nowego obiektu.

1. Oblicz średnią, medianę, T1 i MAD w D1. Wyjaśnij, co stanie się z nimi po odwróceniu kolejności w D2.
2. W D3 wypisz sześć znanych wartości i oblicz ich średnią oraz medianę, bez odtwarzania d. Opis D3 musi pozostać oznaczony jako dotyczący sześciu kart.
3. Rozpatrz dwie fikcyjne alternatywy nieznanej wartości d: 0 oraz 30. Wyznacz średnią i medianę całych siedmiu kart dla każdej z nich. Nie wybieraj alternatywy jako faktycznego zapisu.
4. Porównaj wynik z podpunktem 2. Czy wartość środka wyliczona z części dostępnej jest dokładnym opisem pełnych siedmiu kart? Wykorzystaj dwa wyraźnie odmienne warianty, by uzasadnić odpowiedź.
5. Gdy na kopii D4 pojawia się drugi zapis f=16, wylicz średnią dla listy ośmiu wpisów, a potem dla siedmiu unikalnych kart. Wyjaśnij, który opis odpowiada powtórzonemu wpisowi, a który obiektom. Czy kopia rozstrzyga brak d w D3?
6. Sporządź końcowy raport, w którym D1, D2, D3 i D4 mają odrębne oznaczenia, liczebności oraz informację, czego dotyczy obliczenie. Zapisz, czy i w jakim zakresie podsumowanie niepełnej listy można porównywać z pełną listą.

## 7. Multimedia i samosprawdzenie

[Interaktywna mapa H5P](../h5p/4_12_praktyka_odporne_podsumowania.h5p) zawiera cztery punkty odkrywania, cztery plansze, autorski GIF w czterech klatkach po 1,8 sekundy bez pętli, trzy pytania i informacje zwrotne. Alternatywa tekstowa pozwala rozwiązać całość bez grafiki. Zweryfikowany statycznie pakiet nie był uruchamiany w Moodle. [Dwanaście pytań samosprawdzenia](4_12_praktyka_odporne_podsumowania_samosprawdzenie.gift) stanowi odrębny zestaw, nie bank oceniania.

### 📚 Źródła i materiały uzupełniające

- [OpenStax Statistics 2.5 — Measures of the Center of the Data](https://openstax.org/books/statistics/pages/2-5-measures-of-the-center-of-the-data) oraz [Principles of Data Science 3.1 — Measures of Center](https://openstax.org/books/principles-data-science/pages/3-1-measures-of-center): średnia, mediana, średnia obcięta.
- [NIST — Median Absolute Deviation](https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/mad.htm) i [Measures of Scale](https://www.itl.nist.gov/div898/handbook/eda/section3/eda356.htm): definicje miar rozrzutu. W zadaniu używamy wyłącznie nieskalowanej MAD i opisowego modelu papierowego.

Publiczne multimedia pomocnicze:
- [Introducción a la estadística media, mediana y moda](https://www.youtube.com/watch?v=SNkQ4NxPwEI), KhanAcademyEspañol, ES, 14.05.2013.
- [Describing Numerical Data, Part II](https://www.youtube.com/watch?v=X-Ry7ruS_zI), NPTEL-NOC IITM, Indie/EN, 06.05.2019.
- [Trimmed Mean – Intro to Statistics](https://www.youtube.com/watch?v=6XAFr3gZdEA), Rahul Sir, RSG Classes, Indie, materiał z 2024 r. według metadanych; pomocniczy, język i dokładna data nagrania niepotwierdzone.

Sprawdzono publiczne metadane 27.12.2026. Nie odtwarzano wideo ani nie sprawdzano napisów lub licencji reprodukcyjnych. Wyłącznie odsyłacze, nie pobieranie filmów, muzyki i grafik. Infografika i ćwiczenia są autorskie.

# 12.2. 🧩 Zadanie oceniane: skład, zmiana masy i niezmienniki etykiety

**Powiązanie programowe:** moduł 12, temat 12.2 „Dieta a funkcjonowanie układu hormonalnego”. Kompetencja pomocnicza: rozumienie matematycznej struktury opisów składu, sposobów prezentacji wartości i granic wnioskowania z etykiety. Jest to **wyłącznie fikcyjny model papierowy nieżywnościowych mieszanin kolorowych żetonów**. Nie dotyczy rzeczywistych produktów, składników odżywczych, spożycia, diety, kalorii, leczenia, diagnozy lub oceny funkcji hormonalnej. Żadna liczba i żadna transformacja nie jest zaleceniem postępowania wobec człowieka. Nie wykonujemy eksperymentów, nie mieszamy substancji ani nie ważymy rzeczywistych materiałów. Symulujemy przeliczenia na kartkach. 

**Czas pracy:** 145 minut, z czego 105 minut samodzielnych zadań, 40 minut przygotowania i modelu interaktywnego. Materiały: papier, ołówek, opcjonalnie kalkulator. Przekaż rozwiązania jako tabele z zapisanymi jednostkami i uzasadnieniami. Osobny klucz zawiera rubrykę 12 punktów. Bank 12 pytań GIFT jest dodatkową formą sprawdzenia wiedzy, nie importowano go do Moodle.

## 🎯 Cel dydaktyczny

Uczestnik odróżnia ilość komponentu od jego udziału w mieszaninie, wykonuje transformację składu na modelach o różnych masach, sprawdza zamknięcie bilansu, odróżnia zmianę rozmiaru próbki od zmiany proporcji, rozumie, że odebranie lub dodanie jednego komponentu zmienia udziały innych również bez zmiany ich ilości, a wreszcie identyfikuje, kiedy odtworzenie nieznanej ilości z samej etykiety jest niemożliwe.

Źródła opisujące informacje o składzie żywności operują różnymi podstawami odniesienia; Komisja Europejska opisuje sposób prezentowania wartości m.in. dla masy lub objętości i dodatkowo porcji. FAO/INFOODS wyjaśnia znaczenie podania rodzaju wielkości i podstawy, np. masy świeżej lub suchej. W tym zadaniu nie stosujemy przepisów do rzeczywistych opakowań i nie uczymy żywienia. Przenosimy tylko logikę matematyczną na fikcyjne etykiety, gdzie symbole A, B, C oznaczają trzy niezależne klasy żetonów, nie składniki odżywcze.

Wielkość całkowita M jest sumą nieujemnych ilości A, B, C w rozłącznych klasach. Zakładamy, że wszystkie żetony zliczono w jednej umownej jednostce masy j, a M jest dodatnia. Udział klasy A wynosi A/M, a jego prezentacja na sto jednostek wynosi 100·A/M. Te trzy operacje są przydatne, ale nie są tym samym. Ilość A ma jednostkę j; udział jest bezwymiarowy; liczba na sto jednostek odpowiada skali procentowej. Słowo „na sto” opisuje sposób skalowania, nie rzeczywisty rozmiar woreczka.

Jeśli mieszanina zawiera dokładnie trzy rozłączne klasy, każda reprezentowana jest tylko raz, ich udziały sumują się do 100%. Jeśli dodamy czwartą klasę D, ale pozostawimy w tabeli jedynie A, B i C, suma trzech udziałów może być mniejsza niż 100%. Jeżeli A jest podklasą B, nie wolno sumować A i B jako dwóch rozłącznych klas. W naszych podstawowych kartach zawsze podano rozłączne klasy, chyba że ćwiczenie jawnie zmienia model. Nie zakładamy analogii z fizjologią ani prawdziwymi opisami składników pokarmowych.

Zmiana ilości całej mieszaniny może nastąpić na kilka sposobów:
- **Zmiana rozmiaru**: każda ilość mnożona jest przez ten sam dodatni współczynnik k. Wówczas udziały pozostają identyczne.
- **Zmiana jednego komponentu**: A i B pozostają stałe, C rośnie lub maleje. Masa całkowita i udziały zmieniają się, mimo stałych ilości A i B.
- **Przesunięcie między klasami**: część umownych żetonów zostaje oznaczona inaczej, masa całkowita może być stała, ale ilości klas się zmieniają.
- **Złączenie dwóch rozłącznych woreczków**: sumujemy ilości każdego komponentu i masę całkowitą, potem przeliczamy udziały. Średnia procentów jest poprawna dla dwóch woreczków tylko wtedy, gdy ich masy są jednakowe, albo w szczególnych przypadkach gdy mają ten sam udział.

Wyniki są cechami modelu. Równy udział dwóch fikcyjnych materiałów nie oznacza równego działania na organizm, a zmiana koncentracji nie wykazuje sama zmiany zdrowotnej. Z etykiety nie odczytamy dostępności biologicznej, efektu hormonalnego lub przydatności dla danej osoby. Takie twierdzenia wymagają niezależnej wiedzy i dowodów, których ten model nie zawiera.

### 🔎 Rozwiązany przykład

Woreczek P ma A=20 j, B=30 j, C=50 j. Masa M=100 j. Wersja P2 to wynik fikcyjnego podwojenia wszystkich żetonów: 40,60,100 i M=200. Udziały P i P2 są takie same: 20%,30%,50%. Wersja P3 ma A=20, B=30, C=10, M=60. A nie zmieniło się względem P, jednak jego udział wzrósł do 33,33%, ponieważ masa całkowita jest mniejsza. B również pozostaje 30 j, udział wynosi teraz 50%. C wynosi 16,67%. Zamknięcie bilansu jest zachowane (20+30+10=60), z zastrzeżeniem zaokrąglenia procentów.

| karta | A [j] | B [j] | C [j] | M [j] | A na 100 | B na 100 | C na 100 |
|---|---:|---:|---:|---:|---:|---:|---:|
| P | 20 | 30 | 50 | 100 | 20 | 30 | 50 |
| P2 | 40 | 60 | 100 | 200 | 20 | 30 | 50 |
| P3 | 20 | 30 | 10 | 60 | 33,33 | 50 | 16,67 |

Prawidłowa notatka brzmi: „W P2 względem P wszystkie ilości podwojono, proporcje nie zmieniły się. W P3 ilość A jest taka sama jak w P, ale udział A jest większy ze względu na mniejszą M. Nie wnioskujemy stąd o efekcie innym niż matematyczny skład fikcyjnych woreczków.” 

![Schemat: ilość, masa, udział, transformacja](../../assets/12_2_sklad_masa_niezmienniki.svg)

Autorska infografika. [H5P cztery warstwy składu](../../h5p/12_2_cztery_warstwy_skladu.h5p), rzeczywisty pakiet treści zweryfikowany statycznie, bez importu do Moodle.

```mermaid
flowchart TD
 A[Odczytaj ilości klas i M] --> B[Sprawdź rozłączność i zamknięcie bilansu]
 B --> C[Wyznacz udział każdej klasy]
 C --> D{Jak zmieniono model?}
 D -->|Skalowanie całości| E[Udziały pozostają]
 D -->|Zmiana komponentu| F[Przelicz wszystkie udziały]
 D -->|Połączenie woreczków| G[Sumuj ilości i masy]
 E --> H[Opisz niezmienniki i ograniczenia]
 F --> H
 G --> H
```

Alternatywa: obliczamy M i udziały, rozpoznajemy, czy zmienił się rozmiar całej mieszaniny, pojedynczy komponent lub połączono woreczki; następnie identyfikujemy to, co pozostało niezmienione.

## 📝 Zadanie 1. Dwie etykiety, różne rozmiary (20 min)

Oto cztery papierowe woreczki z trzema niezależnymi klasami żetonów. Wypisz wszystkie wartości całkowite i trzy udziały na sto jednostek.

| karta | A | B | C |
|---|---:|---:|---:|
| K1 | 12 | 18 | 30 |
| K2 | 24 | 36 | 60 |
| K3 | 12 | 18 | 10 |
| K4 | 12 | 28 | 30 |

1. Znajdź parę identycznych etykiet proporcji, mimo różnych całkowitych ilości; uzasadnij jednym wspólnym współczynnikiem przeliczenia.
2. Porównaj K1 i K3: podaj zmianę bezwzględną A, zmianę udziału A w punktach procentowych oraz zmianę C. Czy wzrost udziału A oznacza przyrost liczby żetonów A? Uzasadnij.
3. Porównaj K1 i K4. Które ilości nie zmieniły się, które udziały się zmieniły? Odpowiedz również o C, nie tylko A.
4. Narysuj dwa słupki dla K1 i K2: w pierwszym długość odpowiada M, w drugim oba słupki mają tę samą długość odpowiadającą 100%. Wyjaśnij różne znaczenie tych rysunków. Zapis tekstowy obok rysunku jest obowiązkowy, aby można było odczytać wszystkie informacje bez koloru.
5. Uzupełnij zdanie: „Przy zmianie rozmiaru próbki ... pozostaje niezmienne; przy zmianie jednej klasy ... pozostaje niezmienione albo wymaga ponownego przeliczenia”. Podaj konkretne wartości z K3 i K4.

## 📝 Zadanie 2. Złączenie dwóch woreczków (25 min)

Dwa zestawy A i B mają ten sam składnik A, ale różne masy, a klasy żetonów są rozłączne. Wszystkie wartości wyrażono w j.

| woreczek | M | A | B | C |
|---|---:|---:|---:|---:|
| W1 | 40 | 8 | 12 | 20 |
| W2 | 160 | 64 | 48 | 48 |
| W3 | 40 | 16 | 12 | 12 |

A. Oblicz udziały trzech klas dla każdego woreczka. Zauważ, że W2 i W3 są proporcjonalne, mimo różnej masy.
B. Połącz na papierze W1 z W2 (założenie: rozłączne zasoby i brak strat, żadnych rzeczywistych mieszanin). Oblicz ilości i udziały każdej klasy. Porównaj je ze zwykłą średnią udziałów W1 i W2. Wskaż wartość, która przypadkowo jest taka sama niezależnie od sposobu obliczenia, i wyjaśnij, dlaczego akurat ona jest stała.
C. Połącz W1 i W3. Dlaczego teraz średnia arytmetyczna procentów jest poprawna? Sprawdź każdy komponent, nie tylko A.
D. Podaj wagi odpowiadające udziałom masy W1 i W2 w ich sumie. Pokaż obliczenie ważonego udziału A, B i C. Nie stosuj wag jako zaleceń proporcji rzeczywistych produktów; w tym zadaniu są one wyłącznie udziałami mas dwóch fikcyjnych woreczków.
E. Ułóż notatkę, która precyzyjnie rozróżnia „średni skład etykiet W1 i W2” od „składu połączonego zbioru żetonów”. Oba obliczenia mogą być poprawnymi odpowiedziami na różne pytania, ale nie są zamienne.

## 📝 Zadanie 3. Zmiana jednego komponentu i niezmienniki (20 min)

W kolekcji R początkowa karta R0 przedstawia A=30, B=20, C=50, M=100. Na papierze wykonano trzy alternatywne transformacje tej samej karty R0, nie kolejne transformacje jednej mieszaniny:
- R1: odjęto 25 jednostek C, nie zmieniono A i B.
- R2: dodano 50 jednostek C, A i B pozostają takie same.
- R3: wszystkie trzy klasy pomnożono przez 1,5.

Oblicz nową masę i wszystkie trzy udziały. Porównaj ilości A na wszystkich kartach, następnie ich udziały. Wskaż, która para ma identyczną proporcję A:B i dlaczego ten stosunek pozostaje taki sam nawet wtedy, gdy zmienia się M. Wskaż dwie karty z identycznym udziałem A, B, C, mimo różnych ilości. Odróżnij dwie tezy: „udział A wzrósł” i „ilość A wzrosła”. Ułóż zdanie, które zapobiega traktowaniu obu tez jako równoważnych. Narysuj prostą tabelę niezmienników: ilości A/B, stosunek A:B, M, wszystkie udziały. Zaznacz, że są to alternatywne scenariusze papierowe i nie można ich bezpośrednio odnosić do zmiany składu prawdziwej żywności.

## 📝 Zadanie 4. Zamknięcie bilansu i zmiana klasyfikacji (20 min)

Zestaw Z ma początkowo 80 j: A=16,B=24,C=40. W katalogu V2 osiem jednostek wcześniej przypisanych do C oznaczono jako D. Jest to wyłącznie zmieniona klasyfikacja tych samych papierowych żetonów, bez fizycznej zmiany zasobu. 

A. Oblicz udziały wszystkich czterech klas w V2. Czy M zmieniła się? Czy ilości A i B zmieniły się? Czy zmienił się ich udział?
B. W wydruku V2 widoczna jest tabela tylko A/B/C, D pominięto. Jaka jest suma prezentowanych udziałów? Wyjaśnij, dlaczego nie wolno automatycznie rozdzielić brakującego procentu między A/B/C. Jakie jedno zdanie pozwala poprawić wydruk bez wymyślania danych?
C. Redaktor przeliczył A/B/C do 100% po pominięciu D. Oblicz nowe proporcje w tym zawężonym modelu. Czy są fałszywe matematycznie? Jakie pytanie rzeczywiście rozwiązują? Czy odpowiadają oryginalnym udziałom w całym Z? Przygotuj osobne etykiety „w całej mieszaninie” i „wśród A/B/C po wyłączeniu D”.
D. Rozpatrz inną hipotetyczną definicję: D jest podklasą C i nie została z C zdjęta, czyli C=40 obejmuje te same 8 jednostek D. Jeśli ktoś doda wszystkie cztery liczby jako rozłączne kategorie, jaka suma powstanie? Wyjaśnij błąd klasyfikacji, nie interpretuj go jako różnicy fizycznej.
E. Wskaż, jak opisać wersję modelu i typ relacji klas, aby odbiorca nie uznał zmiany nazwy za zmianę rzeczywistej ilości.

## 📝 Zadanie 5. Co można odzyskać z etykiety? (20 min)

Dostajesz dwie karty: E1 podaje skład 20%,30%,50% i M=120 j. E2 podaje te same proporcje, ale nie zawiera M. Oblicz ilości E1. Dla E2 zaproponuj dwie różne dodatnie masy całkowite oraz odpowiadające im ilości; wyjaśnij, dlaczego nie można wybrać jednej poprawnej masy bez dodatkowej informacji. Trzecia karta E3 podaje M=120 oraz ilości A=24 i B=36, a C nie zapisano. Przy założeniu dokładnie trzech rozłącznych klas wyznacz C. W czwartym wariancie E4 wiadomo, że istnieje dodatkowe D, lecz ilość nieznana. Podaj co najmniej trzy zgodne podziały pozostałej ilości na C i D. Nie przypisuj pewnego wyniku do E4.

Na końcu stwórz krótkie objaśnienie dla osoby, która utożsamiła procenty z ilościami: podaj przykład E1 i E2, a następnie wyjaśnij, dlaczego przy modelu niepełnym nie należy udawać, że różnica M–A–B ma zawsze jedno znaczenie. Odpowiedź ma dotyczyć etykiet i matematyki, bez wyciągania wniosków żywieniowych.

## 📚 Źródła i multimedia

- Komisja Europejska, [Nutrition labelling](https://food.ec.europa.eu/food-safety/labelling-and-nutrition/food-information-consumers-legislation/nutrition-labelling_en), EN, data nieustalona, oficjalne informacje ogólne o podstawach prezentacji. Wykorzystano pojęcie odniesienia, nie porady prawne.
- FAO/INFOODS, [Food Composition Data, rozdział 7](https://www.fao.org/4/y4705e/y4705e09.htm), EN, podręcznik akademicki ok. 2003, rozróżnienie podstaw porównania; nie odtwarzano technik laboratoryjnych.
- FDA, [Know your serving sizes on the new Nutrition Facts label](https://www.youtube.com/watch?v=tTVh30UaG-8), USA, EN, 10.03.2020; terminologia wielkości odniesienia. Nie stosujemy norm ani zaleceń USA.
- Cincinnati Children's, [Reading Food Labels – Spanish Version](https://www.youtube.com/watch?v=P8GcvQNwKI8), ES, 24.02.2020, opis etykiet; wyłącznie analiza jednostki i odniesienia, bez porad.
- Česká televize, [UčíTelka: Čteme text psaný malým písmem](https://edu.ceskatelevize.cz/video/5809-ucitelka-4-tr-cteme-text-psany-malym-pismem), CZ, data nieustalona, edukacyjne odczytywanie etykiet i liczb.
- Warren County Agriculture / Joanna Coles i Amy Lawrence, [Reading a Nutrition Label](https://www.youtube.com/watch?v=KBqHOIhsjZo), USA, EN, 27.08.2025; zakres zapisu dla porcji i opakowania, bez wykorzystywania porad żywieniowych.

Metadane sprawdzono 26.12.2026, filmów nie odtwarzano, nie kopiowano treści ani multimediów, licencje i regionalna dostępność niepotwierdzone. Nie przytaczamy wartości zdrowotnych, zaleceń, progów, kalorii lub prawdziwych składów. Wszystkie liczby w zadaniu są wymyślonymi wartościami żetonów, a grafiki i animacja są autorskie.

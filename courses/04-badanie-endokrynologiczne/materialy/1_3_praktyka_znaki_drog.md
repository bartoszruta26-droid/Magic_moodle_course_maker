# 1.3 🧩 Praktyka formująca: znaki zależności i drogi pośrednie w modelu regulacji

Materiał samodzielny, nieoceniany; moduł 1, zagadnienie 1.3 – mechanizmy regulacji hormonalnej. Wszystkie symbole, wielkości i tablice w ćwiczeniach oznaczają fikcyjne papierowe modele, a nie hormony, wyniki badań, organizmy czy zalecenia. Nie wykonujemy żadnych pomiarów, doświadczeń biologicznych ani procedur; nie wnioskujemy o stanie człowieka. Model strzałek służy wyłącznie nauce czytania schematów.

## Cel i przygotowanie

Po ukończeniu materiału uczestnik potrafi odróżnić bezpośrednią relację pobudzającą lub hamującą od pośredniej relacji na zadanej drodze, obliczyć znak takiej drogi, oznaczyć konflikt dwóch dróg oraz wskazać, czego nie można wywnioskować z samej topologii. Rozpoznaje także, że znak krawędzi i znak zamkniętego obiegu to różne własności. Potrzebujesz kartki, ołówka oraz około sześciu pól na oznaczenia literowe. Możesz całkowicie zrezygnować z animacji i skorzystać z tekstu.

## 📖 Teoria: co rysuje autor schematu?

Podstawowe opracowania anatomii i fizjologii opisują wzajemne regulowanie aktywności elementów układu dokrewnego. W uproszczonym schemacie jedna strzałka może oznaczać relację pobudzającą, inna hamującą. Fizjologiczna regulacja obejmuje wiele mechanizmów, a nie tylko jeden zamknięty obieg. W materiale rozpatrujemy wyłącznie formalny język takich diagramów. Znak plus nie jest oceną dobrej jakości, a znak minus nie mówi o szkodzie. Znaczenie przyjmujemy wyłącznie z legendy konkretnej ilustracji.

W naszej konwencji plus oznacza hipotetyczny zgodny kierunek lokalnej zmiany przy pozostałych założeniach modelu, minus oznacza przeciwny. Nie znaczy to, że dwa elementy zawsze zmieniają się razem ani że dowolny zaobserwowany związek ma charakter przyczynowy. Krawędź skierowana z X do Y nie daje automatycznie krawędzi odwrotnej. W odrębnym rysunku można narysować odwrotną krawędź, lecz trzeba ją jawnie zdefiniować.

Rozróżniamy trzy poziomy opisu: pojedyncza krawędź, wskazana droga kilku krawędzi, a także łączny efekt wszystkich istniejących dróg. Na pierwszym poziomie odczytujemy legendę. Na drugim składamy znaki, zliczając minusy. Parzysta liczba minusów daje znak dodatni, nieparzysta daje ujemny. Jest to rachunek symboliczny: nawet pięć krawędzi dodatnich nie gwarantuje dużego efektu. Na trzecim poziomie sam rysunek może już nie wystarczać, szczególnie jeśli drogi mają przeciwne znaki, różne opóźnienie bądź nieznaną siłę. W razie braku informacji piszemy „nierozstrzygnięte”, a nie „zero”.

| Symbol | Znaczenie w ćwiczeniu | Co nie wynika |
|---|---|---|
| X →+ Y | lokalna relacja o zgodnym kierunku | wielkość rzeczywistej zmiany |
| X →− Y | lokalna relacja o przeciwnym kierunku | niekorzystny wynik |
| X →? Y | krawędź o nieokreślonym znaku | obecność lub brak efektu netto |
| ∅ | w podanej wersji nie opisano krawędzi | że związek w świecie realnym nie istnieje |

Dodatnia droga pośrednia może zawierać dwie krawędzie hamujące. Wyobraź sobie trzy papierowe pola: gdy zmiana A jest dodatnia, pole B otrzymuje w tej umowie kierunek przeciwny. Gdy B otrzymuje kierunek przeciwny, C otrzymuje kierunek przeciwny do B. Z tego wynika dodatni znak drogi A–B–C, bez stwierdzania czegokolwiek o rzeczywistym układzie biologicznym. Z drugiej strony dodatnia droga otwarta nie jest jeszcze dodatnim sprzężeniem zwrotnym: potrzebny jest powrót do początku. Jeżeli jest powrót, znak całego obwodu nadal nie rozstrzyga dynamiki systemu. Na przykład długość kroku, opóźnienie lub ograniczenie zakresu mogą zmienić przebieg. Nie modelujemy tych mechanizmów klinicznie.

## 🗺️ Infografika, opis i materiał interaktywny

[Autorska infografika statyczna SVG](1_3_praktyka_znaki_drog.svg) • [Pakiet treści H5P](../h5p/1_3_praktyka_znaki_drog.h5p) • [Oddzielny klucz](1_3_praktyka_znaki_drog_klucz.md) • [Dwanaście pytań samosprawdzenia](1_3_praktyka_znaki_drog_samosprawdzenie.md).

```mermaid
flowchart LR
 A["A: początek"] -->|minus| B["B: pośrednik"]
 B -->|minus| C["C: cel"]
 A -->|minus| C
 C -.->|plus| A
```

Alternatywa: z A do C prowadzą dwie drogi. Bezpośrednia ma znak minus. Pośrednia przez B ma dwa minusy, zatem znak plus. Krawędź powrotna C do A ma plus; można wskazać dwa całe zamknięte obiegi o odmiennych znakach. Diagram nie określa wyniku łącznego. W H5P cztery punkty otwierają wyjaśnienia, cztery dostępne fazy pokazują kolejne informacje, animacja jednorazowa trwa cztery sekundy, a dwa pytania na końcu dają feedback. Tekst niżej zastępuje animację bez utraty treści; pakiet nie stanowi oceny i wymaga sprawdzenia po imporcie w odpowiednio wyposażonej instancji Moodle.

## ✍️ Rozwiązany przykład W: podpisz każdą drogę, nie cały obraz

Na stoliku znajdują się papierowe karty A, B, C, D i E. Dla tej fikcyjnej umowy zapisano A→+B, B→−C, C→−D, A→−D, D→+A oraz E→+C. Nie dopisuj żadnej krawędzi.

Krok 1. Wskaż drogę od A przez B i C do D. Zapis jej znaków to +, −, −. Dwa minusy dają plus. Jest to znak tej jednej drogi, nie obietnica wzrostu wartości D.

Krok 2. Porównaj z bezpośrednią A→−D. Znak jest przeciwny. Gdyby ktoś zapisał na D napis „ostatecznie zero”, dodałby do modelu nieuzasadnione założenie o równości obu wpływów. Poprawnym zapisem jest para wyników: pośrednia +, bezpośrednia −, suma nieokreślona.

Krok 3. Dodaj powrót D→+A. Droga A–B–C–D–A ma znak plus, druga A–D–A ma minus. Nie nazywaj całego układu tylko dodatnim albo tylko ujemnym. Obie zamknięte drogi zostały zdefiniowane w tej samej fikcyjnej mapie.

Krok 4. E ma strzałkę do C. E nie należy do żadnego z obu wskazanych obiegów. Nie wiemy, czy zmiana na E faktycznie wywoła zmianę na A; znamy jedynie potencjalną drogę E→C→D→A o znaku minus.

Krok 5. Zmień wyłącznie znak B→C z minusa na plus. Droga A–B–C–D staje się ujemna, natomiast bezpośrednia nadal jest ujemna. Obie oznaczone drogi mają więc ten sam znak, choć nie znamy skali ani czasu efektu. Zmiana legendy jednego połączenia nie zmienia pozostałych krawędzi. Używając takich kart, uczymy się uzasadniać wniosek na podstawie konkretnej ścieżki zamiast ogólnego wrażenia z rysunku.

## 🔎 Sześć zadań samodzielnych

Najpierw rozwiąż samodzielnie. Pisz znak, listę użytych krawędzi i osobne zdanie o granicy. Jeśli zadanie mówi o zmianie wersji, pozostaw stary szkic obok nowego; nie poprawiaj go po cichu. Zadania nie są sprawdzianem klinicznym.

### A. Od dwóch minusów do plusa

Karty X, Y, Z, W mają połączenia X→−Y, Y→−Z, Z→+W. Dorysuj X→−W. Obok każdej krawędzi wpisz tylko jej znak. Następnie zapisz drogi X–Y–Z, X–Y–Z–W i X–W. Dla każdej zaznacz osobno liczbę minusów i znak końcowy. Spróbuj wypowiedzieć wynik dla kolegi, który widzi jedynie listę symboli. Czy zauważysz, że ta sama para elementów X i W może być połączona przez dwie różne ścieżki?

W drugim wariancie usuń krawędź X–W. Czy znak pozostałej ścieżki się zmienia? Co możesz powiedzieć o wyniku w pierwszej i drugiej wersji, a czego nie? Zapisz krótki opis z użyciem słowa „wskazana”. Warianty nie są interwencjami na organizmie; zmieniasz wyłącznie kartkę.

### B. Kiedy odbiorca nie jest początkiem

Otrzymujesz listę K→+L, L→−M, M→−K, N→−M i K→+P. Koleżanka nazwała każde połączenie z M „sprzężeniem zwrotnym ujemnym”. Zweryfikuj jej zdanie w odniesieniu do całego obiegu K–L–M–K. Następnie rozpatrz drogę od N do P, która wykorzystuje M i K. Podaj znak, zaznacz początek oraz koniec. Czy N i P należą do obiegu K–L–M–K? Czy na liście widnieje powrót z P do N?

Na koniec przygotuj dwuzdaniowy podpis pod schematem. Pierwsze zdanie niech opisuje zamkniętą drogę, drugie otwartą. Użyj różnych rzeczowników. Wyjaśnij, dlaczego samo wystąpienie strzałki ujemnej nie wystarcza do nazwania sprzężenia zwrotnego.

### C. Brak legendy

Na karcie R widnieją połączenia R→+S, S→?T, T→−U, R→+U. Otrzymujesz trzy kartki z możliwymi uzupełnieniami znaku S→T: plus, minus lub nieustalony. Dla każdej wersji sporządź dwa wiersze: znak ścieżki R–S–T–U oraz znak R–U. Dopiero po obliczeniu odpowiedz, czy ścieżki są zgodne, sprzeczne albo nie można tego rozstrzygnąć.

Z kolejną osobą wymień tylko te trzy wiersze, bez rysunku. Niech spróbuje odtworzyć znaki. Czy rozpoznacie jedną brakującą informację? Nie uzupełniajcie jej wiedzą o hormonach, ponieważ wszystkie pola są wymyślone. Zadanie ćwiczy interpretację dokumentu i uczciwe zaznaczenie niepewności.

### D. Rozgałęziona mapa

Masz siedem pól A, B, C, D, E, F, G oraz krawędzie A→+B, A→−C, B→−D, C→−D, D→+E, E→−F, B→+G, G→+E. Wskaż trzy proste drogi z A do E. Zapisz dla każdej podpis od początku do celu. Sporządź legendę odrębną dla każdej krawędzi, a następnie zsumuj tylko informację o znakach dróg: ile jest dodatnich i ile ujemnych? Nie dodawaj ich algebraicznie jako współczynników.

Ktoś argumentuje, że skoro drogi dodatnie są liczniejsze, E musi otrzymać dodatnią zmianę. Przygotuj korektę. Wymyśl czysto umowne ciężary na papierowych ścieżkach, przykładowo 1, 1 i 5, które obalają argument o większości. Zaznacz, że ciężary są ilustracją logicznej możliwości, nie wyliczeniem realnych zależności. Podaj także znaki dróg do F, gdy do każdej poprzedniej dodamy E→−F. 

### E. Dwie wersje mapy i kontrola rewizji

Wersja P z dnia fikcyjnego D1: J→−K, K→+L, L→−M, J→+M, M→−J. Wersja Q z dnia D2: J→−K, K→−L, L→−M, J→+M, M→−J. Wyodrębnij zmianę bez przepisywania reszty mapy. Sporządź tabelę znaków drogi J–K–L–M, J–M i obu obiegów po dodaniu M→J dla P i Q. Uzasadnij każdą pozycję rachunkiem znaków.

Dopisz dwa zdania do protokołu, który zachowa historię obydwu rysunków. Nie utożsamiaj zmiany rysunku ze zmianą rzeczywistego stanu biologicznego. Podpisz, która wersja ma konflikt dróg i który obieg jest w niej dodatni. Zidentyfikuj, dlaczego krawędź powrotna nie zmieniła się wskutek samej zmiany K→L.

### F. Własny kontrprzykład

Narysuj mapę czterech pól z początkiem A i celem D, tak aby droga bezpośrednia była dodatnia, droga przez B ujemna, a droga przez C dodatnia. Samodzielnie dobierz znaki krawędzi przy zachowaniu tego warunku. Następnie dodaj jedną krawędź D→A. Ustal znak każdego zamkniętego obiegu zawierającego A. Nie musisz dodawać innych krawędzi. Zapisz, czy zmiana znaku powrotu odwraca znaki wszystkich trzech obiegów. Wyjaśnij, czy zmienia również znaki trzech dróg otwartych od A do D.

W ostatnim kroku rozstrzygnij, co jest koniecznym warunkiem do odróżnienia bezpośredniej i pośredniej drogi w Twoim zapisie. Przekaż koledze sam opis tekstowy, bez ilustracji; niech odtworzy trzy możliwe drogi i wybierze jedną do sprawdzenia. Porównaj, czy oboje opisujecie tę samą wersję mapy. Rozwiązanie może być inne niż przykład w kluczu, jeżeli spełnia warunki.

## Źródła i materiały multimedialne

- [OpenStax, Anatomy and Physiology 2e, 17.2 Hormones](https://openstax.org/books/anatomy-and-physiology-2e/pages/17-2-hormones), Rice University, EN, wydanie 2022 – podstawy fizjologicznej regulacji. 
- [OpenStax, 1.5 Homeostasis](https://openstax.org/books/anatomy-and-physiology-2e/pages/1-5-homeostasis) – rozróżnienie typu sprzężenia od procesu utrzymywania równowagi.
- [OpenStax, Biology 2e, 37.4 Regulation of Hormone Production](https://openstax.org/books/biology-2e/pages/37-4-regulation-of-hormone-production), 2018 EN – kontekst różnorodnych mechanizmów regulacji. Nie kopiowano grafik.
- [ZPE, Regulacja wydzielania hormonów](https://zpe.gov.pl/a/regulacja-wydzielania-hormonow/D1GJKXNZE), PL, data niepotwierdzona, osadzony film o pojedynczej i podwójnej pętli. Odczytaj legendę, nie wykonuj czynności.
- [Ryan Scott Patton, Khan Academy Medicine, Hormone concentration metabolism and negative feedback](https://www.youtube.com/watch?v=RycF0ub2Al0), EN, 18.09.2013, film publiczny; wskaż pojęcia dotyczące regulacji.
- [Khan Academy Brasil, Hormone concentration metabolism and negative feedback](https://www.youtube.com/watch?v=TPqc_iWY5T4), 18.02.2021, kanał brazylijski (język nagrania niepotwierdzony), wersja edukacyjna do porównania nazewnictwa.
- [Khan Academy, Endocrine system and influence on behavior – Part 2](https://en.khanacademy.org/test-prep/mcat/behavior/biological-basis-of-behavior-ner/v/endocrine-system-and-influence-on-behavior-part-2), EN, data niepotwierdzona, materiał wideo z opisem – porównaj kontekst przekazywania informacji z legendą własnej mapy.

Stan metadanych 26.12.2026: zweryfikowano publiczne opisy i adresy, nie oglądano nagrań, nie potwierdzono licencji każdego nagrania ani dalszej dostępności. Nie pobierano lub kopiowano chronionych treści. Brak potwierdzonego odpowiedniego filmu w językach CZ/SK/RU/ZH/JA oznacza pominięcie, nie dorabianie odsyłaczy. Diagramy i materiały ćwiczeniowe są oryginalne. Materiał wymaga recenzji dydaktycznej przed wykorzystaniem w nauczaniu.

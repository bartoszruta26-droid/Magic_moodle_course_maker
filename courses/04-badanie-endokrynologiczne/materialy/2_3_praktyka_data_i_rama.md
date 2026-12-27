# 2.3 🗓️ Ta sama karta, data przesunięta

## Samodzielna praktyka formacyjna

Materiał uzupełniający do tematu 2.3: rozumowanie o chronologii w przekazywanych informacjach. Wszystkie zdarzenia są wymyślonymi papierowymi wpisami katalogu znaczków i ilustracji. Żadne nie dotyczy rzeczywistych osób, objawów, chorób, leków, procedur, badań, wyników lub danych osobowych. Nie zbieramy wywiadu medycznego, nie sprawdzamy pamięci ani nie oceniamy wiarygodności rzeczywistych ludzi. Nie określamy klinicznych przedziałów czasu ani progów. Dni oznaczone liczbami to fikcyjne pozycje w szeregu, nie daty rzeczywiste. Nauka jest dobrowolna, bez punktów i zmian formalnego oceniania.

Celem jest odróżnienie identyfikacji zdarzenia od przypisania go do okresu na podstawie daty i przyjętej granicy. Porównujemy z góry przygotowany, przyjęty na potrzeby zadania zapis źródłowy oraz drugi, retrospektywny opis. Oba są fikcyjne. W szczególności nie ustalamy przyczyny rozbieżności — może być dowolnym błędem przypisania daty. Nie jest to ćwiczenie pomiaru pamięci, ankieta ani sposób jej poprawiania.

Czas pracy: około 55 minut. Wystarczy kartka, ołówek i tabele. Wyniki porównaj z [osobnym kluczem](2_3_praktyka_data_i_rama_klucz.md), a następnie użyj [odrębnego zestawu samosprawdzenia](2_3_praktyka_data_i_rama_samosprawdzenie.gift) z komentarzami. Nie zastępuje on banku oceniania ani istniejących pytań.

## 🎯 Kompetencja

Po wykonaniu stacji potrafisz wskazać różnicę między błędem w oznaczeniu daty a błędnym przypisaniem do okresu, wyodrębnić przejście spoza okresu do jego wnętrza i przejście odwrotne oraz zauważyć, dlaczego równość łącznej liczby zdarzeń w dwóch opisach nie stanowi dowodu, że obejmują identyczne zdarzenia. W osobnym komunikacie podasz warunek graniczny, identyfikator, źródło daty i stan wiedzy. Nie wyciągniesz przy tym wniosków o intencjach autora fikcyjnego wpisu.

## 📖 Data i okno odniesienia

W metodologii ankiet retrospektywnych opisuje się zjawisko teleskopowania, czyli przypisywania zdarzeniu daty późniejszej lub wcześniejszej od czasu jego wystąpienia. W efekcie zdarzenie spoza okresu odniesienia może zostać zaliczone do niego albo zdarzenie z okresu może znaleźć się w innym przedziale. Pojęcie to nie oznacza tego samego co pominięcie zdarzenia: w przypadku teleskopowania identyfikator zdarzenia może pozostać zachowany, a błędna jest jego data. Oficjalne opracowania statystyki ankietowej opisują tę różnicę, ale nasz papierowy przykład nie rekonstruuje procesów psychologicznych ani nie stanowi metody oceny rzeczywistej pamięci.

Nie każde przesunięcie daty zmienia przynależność do rozważanego okresu, a nie każda zmiana przynależności wynika z teleskopowania. Wystarczy zmienić definicję granicy okresu, pozostawiając datę bez zmian. Mogą też istnieć inne przyczyny różnicy między zapisami, na przykład zmiana typu rejestrowanego zdarzenia. W naszym ćwiczeniu oznaczenia zdarzeń są z góry ustalone; typ, liczba i tożsamość zapisów nie zmienią się, chyba że podano taki warunek wprost.

Przyjmijmy okno R obejmujące wymyślone dni 10, 11, 12, 13 i 14, z obydwiema granicami włączonymi. Dzień 9 jest poza nim, dzień 10 w środku, dzień 14 w środku, dzień 15 poza nim. Najpierw odczytujemy datę źródłową s, datę z retrospektywnego opisu r, a następnie status w R dla każdej z tych dat. Korzystamy z trzech różnych pytań:

1. Czy identyfikator zdarzenia jest taki sam w obu zapisach?
2. Czy data przesunęła się wcześniej lub później?
3. Czy to przesunięcie zmieniło kwalifikację w określonym R?

Przykładowo zdarzenie A o dacie źródłowej 9 i dacie retrospektywnej 10 zostało przesunięte później oraz zaliczone do okresu, choć pierwotnie nie należało do niego. Zdarzenie B o dacie źródłowej 11 i dacie retrospektywnej 12 również zostało przesunięte później, ale obie daty należą do R. To inny rodzaj konsekwencji błędu daty. Zdarzenie C o dacie źródłowej 14 i retrospektywnej 15 zmienia kwalifikację wzdłuż tej samej osi w przeciwnym sensie: wypada za prawą granicę. Kierunek przesunięcia daty sam nie rozstrzyga, czy do okresu dodano zdarzenie, czy je z niego wykluczono. Potrzeba obu dat i granic okresu.

Jeżeli źródłowy zapis jest dostępny i przyjęty w zadaniu jako wzorzec, różnice możemy nazwać w odniesieniu do niego. Jeśli jego data jest nieznana albo obie daty pochodzą z równorzędnych opisów bez wskazania wzorca, można stwierdzić rozbieżność, ale nie jej kierunek względem faktu. Nie wybieramy daty dlatego, że lepiej pasuje do oczekiwanego wyniku.

| Data s względem R | Data r względem R | Status przypisania |
|---|---|---|
| Poza | Wewnątrz | Dodatkowe zaliczenie w opisie względem źródła |
| Wewnątrz | Poza | Pominięcie w opisie okresu mimo zachowanego ID |
| Wewnątrz | Wewnątrz | Zgodna przynależność, możliwa różnica dat |
| Poza | Poza | Zgodne wykluczenie, możliwa różnica dat |

![Ta sama karta przy dwóch datach i jawnych granicach](2_3_praktyka_data_i_rama.svg)

```mermaid
flowchart TD
 A["📄 Identyfikator i dwie daty"] --> B["🗓️ R z jawnymi granicami"]
 B --> C["🔍 Przynależność według s"]
 B --> D["🔍 Przynależność według r"]
 C --> E["📝 Porównanie dat oraz kwalifikacji"]
 D --> E
```

Alternatywa tekstowa: zachowaj identyfikator, osobno zastosuj tę samą granicę R do każdej z dwóch dat, następnie zapisz różnice. [Autorski H5P](../h5p/2_3_praktyka_data_i_rama.h5p) przedstawia cztery pola odkrywania, cztery fazy, animację bez dźwięku oraz trzy pytania z feedbackiem. Dostępny jest pełny odpowiednik tekstowy. Pakiet sprawdzono statycznie, nie testowano jego renderu i nie importowano do Moodle.

## 🧪 Rozwiązany przykład: katalog Sygnał

| ID | s | r | s w R? | r w R? |
|---|---:|---:|---|---|
| A | 9 | 10 | nie | tak |
| B | 10 | 9 | tak | nie |
| C | 12 | 13 | tak | tak |
| D | 14 | 15 | tak | nie |
| E | 16 | 15 | nie | nie |

Według źródła w R są B, C i D. Według retrospektywnego opisu w R są A i C. A zostało przypisane później i wchodzi do R; B przypisano wcześniej i opuszcza R; D przypisano później i także opuszcza R, ale przy przeciwnej granicy. C zmienia datę bez zmiany przynależności. E zmienia datę, lecz pozostaje poza R. Nie są to dwa różne zestawy zdarzeń w całym katalogu, ponieważ identyfikatory pozostają takie same. Różnica liczebności w R wynosi jeden: jedno dodatkowe zaliczenie A minus dwa wykluczenia B i D. Osobno zapisujemy jednak trzy rozbieżne identyfikatory, których kwalifikacja się zmieniła. Raport: „W źródle trzy karty w R, w opisie dwie. Wspólna jest C, do opisu dodano A, a pominięto B i D. E pozostaje poza R”. Nie oznacza to żadnej zmiany liczby zdarzeń w całym katalogu.

## 📝 Sześć stacji

### A. Równa liczba, wymiana identyfikatorów

Katalog Alfa, R od 10 do 14 włącznie: A s=9 r=11, B s=14 r=15, C s=12 r=13, D s=16 r=16. Wyznacz przynależność każdej karty według obu zapisów. Ile jest zdarzeń w R według s i r? Wskaż, czy ta sama liczebność oznacza ten sam zbiór, a potem podaj identyfikatory różniące. Ustal kierunek przesunięcia dla każdej karty oraz oddziel go od wpływu na przynależność do R.

### B. Ten sam kierunek, odmienny skutek

Katalog Beta: J s=8 r=10, K s=13 r=15, L s=10 r=11, M s=16 r=17. Wszystkie daty przesunięto później. Odczytaj status w R i nazwij skutek dla każdego zdarzenia. Wskaż przykład późniejszej daty, która dodaje zdarzenie, i późniejszej daty, która je wyklucza. Dlaczego zdanie „wszystkie przesunięcia były późniejsze, więc wzrosła liczba zdarzeń w R” jest błędne? Napisz dokładny raport ze zbiorami i liczebnościami.

### C. Nowa granica, nie nowa data

Gamma ma karty P=10, Q=14, R=15 oraz T=9 w identycznych zapisach s i r. Pierwsze okno obejmuje 10–14 włącznie, drugie 11–14 włącznie, trzecie 10–15 włącznie. Wyznacz zbiory we wszystkich trzech oknach. Czy zmiana przypisania P lub R wynika z błędu datowania? Wyjaśnij różnicę między zmianą definicji okresu a przesunięciem daty w danym okresie. Napisz raport, w którym jawnie zapiszesz obie granice.

### D. Nieznany wzorzec

Delta zawiera U s nieznane, r=12; V s=9, r nieznane; W s=11, r=12; X s=15, r=14. Okres R jak wcześniej. Wypisz status każdej daty: wewnątrz, poza, nieustalone. Dla U rozważ dwie możliwe źródłowe daty 8 i 12, dla V dwie możliwe daty retrospektywne 9 i 11. Czy można z góry wybrać którąś wersję, aby uzyskać oczekiwaną liczbę zdarzeń? Podaj potwierdzone minimum i możliwe maksimum liczebności w każdym zapisie na podstawie opisanych możliwości. Nie wyciągaj wniosków o autorach.

### E. Brak identyfikatora a przesunięta data

W źródłowym katalogu Epsilon są A=9, B=11, C=14, D=16. W retrospektywnym zapisie są A=10, B=11, D=16 oraz nowy identyfikator E=12. Nie ma informacji, że E jest tym samym zdarzeniem co C. Porównaj oba zestawy ID przed zastosowaniem R. Wskaż osobno potwierdzone przesunięcie daty, brak wpisu oraz wpis o niepotwierdzonym odpowiedniku. Czy E wolno automatycznie uznać za C, aby liczebności się zgadzały? Napisz granicę wniosku.

### F. Dwa źródła bez pierwszeństwa

W katalogu Zeta zarejestrowano dwie równorzędne kartki: T1 mówi F=10, G=13, H=15; T2 mówi F=9, G=13, H=14. Obie dotyczą tych samych trzech ID, lecz żadna nie ma wskazanego statusu wzorca. Okres to 10–14 włącznie. Zapisz przynależność według każdej wersji. Czy wolno nazwać datę T2 wcześniejszą dla F? Czy wolno stwierdzić jej błędność bez źródła odniesienia? Czy zgodna łączna liczba kart w R rozstrzyga spór o właściwe identyfikatory? Ułóż dwa zdania warunkowe oraz zdanie określające brak podstaw do jednoznacznego rozstrzygnięcia.

## 📚 Źródła i multimedia

- [U.S. Census Bureau, Survey Questionnaire Construction (2006)](https://www.census.gov/content/dam/Census/library/working-papers/2006/adrm/rsm2006-13.pdf), USA EN: wyłącznie pojęcia retrospektywnego datowania i teleskopowania.
- [United Nations Statistics Division, Household Sample Surveys, chapter 9](https://unstats.un.org/unsd/hhsurveys/pdf/chapter_9.pdf#page=12), ONZ EN 2005, odrębność ramy odniesienia i datowania. Nie odtwarzamy procedur ankietowania.
- [Nienke de Glas, What is recall bias?](https://www.youtube.com/watch?v=kJ2gaQu-MOM), Niderlandy, EN, 28.04.2021; ogólny kontekst jakości relacji retrospektywnych, nie instrukcja.
- [Monika Wahi, Q. What is recall bias?](https://www.youtube.com/watch?v=mLIj_excX7E), EN, 22.03.2022, region niepotwierdzony; rozbieżność opisu i źródła, nie test pamięci.
- [McMaster University Libraries, Sampling Methods and Bias with Surveys](https://library.mcmaster.ca/spark/sampling-methods-and-bias-surveys-crash-course-statistics-10), Kanada, EN, materiał Crash Course Statistics z 2018; strona edukacyjna do ogólnego kontekstu błędów ankiet, data wpisu niepodana.

Publiczne opisy i metadane zweryfikowano 27.12.2026. Pełnego odtwarzania, napisów i licencji nie potwierdzono; nie kopiowano treści filmów, muzyki ani grafik. Diagram, animacja, dane i wszystkie przypadki są autorskie. Nie przenosimy żadnych wyników na rzeczywisty wywiad.

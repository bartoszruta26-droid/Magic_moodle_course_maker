# 10.12 🧩 Praktyka formująca: jednostka przydziału, obserwacji i powtórzenie

Materiał samodzielny, nieoceniany, do modułu 10, temat 10.12: badania naukowe nad psychologią hormonalną. Ćwiczenie dotyczy metodologii czytania opisów badań i poprawnego określenia jednostki porównania. Wszystkie grupy, kartki, wartości i reguły przydziału są wymyślone. Nie są to dane psychologiczne, kliniczne, interwencje ani badania wykonywane na ludziach; nie prowadź żadnego eksperymentu, pomiaru ani rzeczywistej rekrutacji. Nie wyciągaj wniosków dotyczących zdrowia, terapii lub działania hormonów.

## 🎯 Cel

Uczestnik odróżnia jednostkę, do której przypisano warunek w fikcyjnej umowie, od jednostki, której dotyczy pojedynczy wiersz tabeli, a także od jednostki użytej do porównania. Potrafi odtworzyć z opisu hierarchię grup i kartek, sprawdzić, czy liczba wierszy nie została nazwana liczbą niezależnych przydziałów, sporządzić opis braków na właściwym poziomie oraz odróżnić porównanie średnich grup od średniej kart. Nie wykonuje obliczeń mocy statystycznej, analizy klinicznej ani doboru interwencji.

## 📖 Pojęcia: przydział nie jest każdą obserwacją

W opisach naukowych trzeba ustalić, na jakim poziomie zdefiniowano warunki porównania. W badaniach losowanych grupowo, po angielsku cluster randomised trials, jednostką losowego przydziału jest grupa, nie każdy uczestnik z osobna. Wiersz tabeli może natomiast odnosić się do pojedynczej obserwacji lub jeszcze mniejszej jednostki wewnętrznej. Zależnie od celu i rodzaju projektu autor powinien jawnie określić poziom przydziału, obserwacji, wnioskowania oraz sposób uwzględnienia zależności. Raportowanie tych kwestii opisują wytyczne CONSORT dla projektów grupowych oraz rozdział 23 podręcznika Cochrane. Nie będziemy projektować ani analizować rzeczywistego badania; uczymy się tylko odczytywać konstrukcję opisów, posługując się papierową analogią.

Wyobraź sobie cztery koperty z kartami. Na dwóch kopertach jest etykieta X, na pozostałych Y. Etykietę nadano całej kopercie, a nie osobno każdej karcie. Wewnątrz jednej koperty może znajdować się dziesięć kartek. Dziesięć kartek nadal reprezentuje jeden przydział koperty. Jeżeli kartkę skopiujemy, pojawią się dwa dokumenty, lecz nie dwie niezależnie przydzielone jednostki. To podstawowy rodzaj błędu poziomu interpretacji: liczenie elementów wewnętrznych tak, jakby każdy reprezentował osobny przydział.

Inny problem to wspólny kontekst. Kartki w tej samej kopercie mogą być podobne z powodu właściwości samej koperty albo wspólnego sposobu przygotowania. Nie należy zakładać niezależności obserwacji tylko na podstawie oddzielnych wierszy tabeli. Możliwe jest wykonanie analizy na poziomie indywidualnych jednostek, ale w rzeczywistym badaniu musi ona uwzględniać odpowiednią strukturę zależności; samo agregowanie nie jest uniwersalną receptą na poprawną analizę. W tej lekcji obliczamy tylko opisowe średnie syntetycznych liczb.

| Poziom | Symbol | Pytanie |
|---|---|---|
| przydział | P | Któremu obiektowi nadano etykietę X/Y? |
| obserwacja | O | Co reprezentuje wiersz tabeli? |
| powtórzenie | R | Czy ten sam obiekt ma kilka zapisów? |
| podsumowanie | S | Czy średnia waży po równo grupy czy kartki? |

Podsumowanie opisowe można wykonać na dwa sposoby. Jeśli każda koperta ma własną średnią, średnia średnich potraktuje koperty jednakowo. Średnia ze wszystkich kartek potraktuje jednakowo kartki, a liczniejsze koperty będą miały większy udział w tej wartości. Oba wyniki mogą być poprawnymi rachunkami dla różnych pytań. Nie jest poprawne bezwarunkowe zastępowanie jednego drugim. Warto też oddzielić liczbę pierwotnie przydzielonych kopert od liczby kopert z kompletnymi dokumentami, z przynajmniej jednym zapisem lub z danymi w określonym podsumowaniu.

## 🗺️ Diagram i materiały

[Autorska infografika SVG](10_12_praktyka_jednostka_przydzialu.svg) • [Interaktywny H5P](../h5p/10_12_praktyka_jednostka_przydzialu.h5p) • [Klucz do ćwiczeń](10_12_praktyka_jednostka_przydzialu_klucz.md) • [Samosprawdzenie GIFT – odczyt tekstowy, bez importu](10_12_praktyka_jednostka_przydzialu_samosprawdzenie.gift).

```mermaid
flowchart TD
 X["Warunek X"] --> A["Koperta A: przydział"]
 X --> B["Koperta B: przydział"]
 A --> A1["2 kartki"]
 B --> B1["6 kartek"]
 A1 --> R["8 zapisów O, 2 przydziały P"]
 B1 --> R
 R --> S["Wybierz jawne podsumowanie S"]
```

Alternatywa: w warunku X są dwie koperty A i B, z odpowiednio dwiema i sześcioma kartkami. Przydziałów jest dwa, obserwacji osiem. Liczba obserwacji nie podwaja liczby przydziałów. H5P zawiera cztery punkty, cztery nieruchome fazy, jednorazową animację czterosekundową i dwa pytania z feedbackiem. Pełny tekst zastępuje animację; nie potwierdzono renderu Moodle.

## ✍️ Przykład rozwiązany W: dwa prawidłowe opisy, inne pytania

Przydzielono etykiety czterem kopertom (to wyłącznie zadanie na kartce). A i B otrzymały X, C i D otrzymały Y. Zapisano następujące bezwymiarowe wartości:

| Koperta | Etykieta | Wartości | Liczba kart | Średnia koperty |
|---|---|---|---|---|
| A | X | 2, 4 | 2 | 3 |
| B | X | 8, 8, 8, 8, 8, 8 | 6 | 8 |
| C | Y | 5, 5 | 2 | 5 |
| D | Y | 5, 5, 5, 5, 5, 5 | 6 | 5 |

Krok 1. Przydział dotyczy czterech kopert, dwóch na etykietę. W tabeli znajduje się szesnaście kartek. Nie mamy szesnastu niezależnych przydziałów; kartki wewnątrz kopert współdzielą etykietę.

Krok 2. Średnia jednakowo ważonych kopert X wynosi (3+8)/2 = 5,5. Dla Y wynosi 5. Różnica opisowa X minus Y to 0,5 umownej jednostki.

Krok 3. Średnia kart X to (2+4+48)/8 = 6,75. Dla Y wynosi 5. Różnica opisowa to 1,75. Obie mają poprawny rachunek, lecz odpowiadają innym pytaniom. Nie twierdzimy, że 1,75 jest bardziej prawdziwe; odnosimy się do innej jednostki ważenia.

Krok 4. Jeżeli odnajdziemy cztery kopie kartek B, nie możemy uznać, że nowe koperty zostały przydzielone. Nie dopisujemy ich do sumy oryginałów. Jeżeli cztery kartki są rzeczywiście nowymi zapisami, nadal trzeba opisać ich relację do istniejącej koperty B i właściwe pytanie. Żaden z wyników nie jest dowodem efektu, istotności statystycznej lub jakiegokolwiek wpływu na człowieka.

## 🔎 Sześć zadań samodzielnych

### A. Licz jednostkę przydziału

W fikcyjnej talii sześć kopert K1–K6 ma etykiety: X dla K1,K2,K3, Y dla K4,K5,K6. Liczby różnych kart to odpowiednio 2,4,5,3,7,3. Sporządź tabelę liczebności kopert i kart dla X, Y i całej talii. Sprawdź, czy etykieta została przypisana osobno każdej kartce. Wskaż, o ile wzrośnie liczba wierszy, jeżeli każdą kartę z K2 skopiujemy raz, a kopie zapiszemy w tabeli jako kopie. Czy wzrośnie liczba przydziałów albo liczba różnych kart? Ułóż dwuzdaniowy podpis pod tabelą z określeniami „koperty”, „różne karty” i „kopie”.

### B. Który wynik podsumowujemy?

W czterech kopertach M1–M4 znajdują się papierowe wartości:

| koperta | etykieta | wartości |
|---|---|---|
| M1 | X | 0, 0 |
| M2 | X | 10, 10, 10, 10, 10, 10 |
| M3 | Y | 6, 6 |
| M4 | Y | 6, 6, 6, 6, 6, 6 |

Oblicz średnią kopert i średnią kartek dla obu etykiet. Porównaj znak różnicy X minus Y w obu opisach. Wytłumacz, skąd różnica mimo identycznych wartości źródłowych. Następnie zapisz, które pytanie odpowiada pierwszej, a które drugiej średniej. Nie ustalaj, która etykieta jest skuteczniejsza. Liczby są czysto arytmetyczne, nie są pomiarami.

### C. Zapis, brak zapisu i brak całej grupy

Pierwotnie przydzielono sześć kopert; X: A, B, C, Y: D, E, F. W każdej pierwotnie planowano trzy kartki. Z A odebrano trzy, B dwie, C zero, D trzy, E trzy, F jedną. Zapisz osobno pierwotne koperty, koperty z przynajmniej jedną kartką, kompletnie opisane koperty oraz liczbę dostępnych kartek dla każdej etykiety. Zero w C oznacza brak kartek, a nie trzy kartki o wartości zero. Czy liczba przydziałów ulega zmianie? Ułóż neutralny opis, który nie ukrywa różnic między poziomami braków. Wytłumacz, dlaczego kompletne koperty i wszystkie koperty z jakąkolwiek obserwacją tworzą dwa osobne zbiory.

### D. Jedna koperta na etykietę

Fikcyjna wersja V składa się z jednej koperty X z dwudziestoma kartkami po 8 oraz jednej Y z dwudziestoma kartkami po 3. Autor podpisuje: „40 odrębnych, niezależnych przydziałów, X spowodowało różnicę 5”. Popraw podpis, wskazując rzeczywistą liczbę przydziałów w tej papierowej konstrukcji i poziom arytmetycznej różnicy. Podaj dwie hipotetyczne historie o kopertach zgodne z tymi danymi: jedną, w której wartości wynikały z istniejących wcześniej cech kopert, drugą, w której papierowa umowa przypisuje wartości do etykiety. Obie są fikcyjnymi modelami logicznymi, nie wynikami badań. Czy sama tabela pozwala je odróżnić? Wyjaśnij, dlaczego dodanie kolejnych kopii kartek nie tworzy nowych przydziałów.

### E. Powtórzenie wewnątrz kart

Otrzymujesz zapis z dwóch kopert:

| koperta | karta | zapis |
|---|---|---|
| G | 1 | R1, R2 |
| G | 2 | R1 |
| H | 1 | R1, R2, R3 |
| H | 2 | R1, R2 |

G ma etykietę X, H etykietę Y. Podaj liczbę kopert, różnych kart oraz zapisów. Numer 1 jest lokalny w obrębie koperty, dlatego G-1 i H-1 to różne karty. Narysuj hierarchię trzech poziomów. Jeżeli jeden zapis karty H-1 zostanie oznaczony jako techniczna kopia R2, jak zmieni się liczba różnych oryginalnych zapisów, a jak liczba kart? Na końcu podaj minimalny zestaw pól identyfikacyjnych, który pozwoli odróżnić dwa wiersze z numerem 1. Nie używaj realnych identyfikatorów.

### F. Własny kontrprzykład

Narysuj cztery fikcyjne koperty, po dwie na każdą etykietę. Wymagania: każda etykieta ma łącznie po sześć różnych kartek; jedna z kopert X zawiera dwie, druga cztery, natomiast koperty Y po trzy. Samodzielnie wybierz liczby całkowite tak, aby średnia kopert X była taka sama jak dla Y, ale średnia kartek różna. Wypisz wartości kart, policz każdą średnią i podaj różnicę w modelu. Następnie zaproponuj drugą konstrukcję, w której wszystkie koperty mają po trzy kartki i ich średnie pozostają te same. Sprawdź, czy średnia kopert i średnia kartek mogą się wtedy różnić. Uzasadnij wprost za pomocą jednakowych wag. Nie używaj wniosku o przyczynowości ani o rzeczywistych efektach.

## 📚 Źródła i multimedia

- [Campbell i in., CONSORT extension to cluster randomised trials](https://www.bmj.com/content/345/bmj.e5661), BMJ 2012, EN – standard raportowania poziomu przydziału i wyników, nie instrukcja pracy klinicznej.
- [Cochrane Handbook, rozdział 23 – Including variants on randomized trials](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-23), EN, aktualny opis metodologii – zagadnienie błędu jednostki analizy.
- [Cochrane, RoB 2 Bias in other types of studies: cluster-randomised and cross-over](https://www.cochrane.org/pl/events/rob-2-bias-other-types-studies-cluster-randomised-and-cross-over), webinar grudzień 2020, EN, międzynarodowy.
- [Vernon Chinchilli, Penn State CTSI, Design of Cluster Randomized Trials](https://www.youtube.com/watch?v=zrzBW688Ct8), EN, wykład 26.10.2022, USA.
- [Joanne McKenzie, Including variants of randomised trials in meta-analysis](https://www.cochrane.org/pl/learn/webinars/online-training-statistical-editors-and-statisticians-supporting-cochrane-groups), EN, data niepotwierdzona, wykład Monash University w projekcie Cochrane, Australia.
- [Cochrane, A day with Statistical Methods Group](https://www.cochrane.org/events/day-smg), EN, 11.05.2021, nagrania seminarium; prezentacja o heterogeniczności projektów grupowych.

Zweryfikowano publiczne opisy i adresy 26.12.2026, nie odtwarzano nagrań, nie potwierdzono indywidualnych licencji i nie kopiowano treści. Brak potwierdzonych adekwatnych materiałów w językach PL/CZ/SK/RU/ZH/JA oznacza pominięcie, nie wymyślanie odsyłaczy (polskie adresy Cochrane nie przesądzają o języku nagrania). Diagram jest autorski. Wymagana recenzja dydaktyczna przed użyciem w kursie.

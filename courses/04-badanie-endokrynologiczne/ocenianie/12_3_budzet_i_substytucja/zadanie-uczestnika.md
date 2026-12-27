# 🧩 12.3 — Zadanie oceniane: zamknięty budżet czasu i kontrast substytucji

**Materiał dla uczestnika.** Cel zadania i osobnego klucza: około 3500 słów. Umiejętność: w neutralnym harmonogramie rozpoznawać, czy zmiana jednej kategorii czasu jest zastąpieniem innej, rozszerzeniem obserwowanego okresu czy skutkiem nakładania się etykiet. Nazywać właściwy kontrast zmiany i nie przypisywać samemu wzrostowi jednej kategorii skutków poza obserwowanym modelem.

Powiązanie z tematem 12.3 Aktywność fizyczna a regulacja hormonalna dotyczy rozumienia ograniczeń opisu podziału czasu i porównywania składowych, nie zaleceń aktywności, ćwiczeń, treningu, zdrowia, diagnostyki lub leczenia. Wszystkie dane to umowne żetony czasu w fikcyjnym kalendarzu przygotowania wystawy drukowanych kart. A oznacza składanie kart, B oznacza opisywanie, C oznacza opracowanie legend, D oznacza rezerwę okna ekspozycji. Nie reprezentują czynności prawdziwej osoby ani żadnych danych klinicznych. Żadna kategoria nie jest „zdrowa” albo „niezdrowa”, nie oceniamy nawyków, nie badamy osób i nie ustalamy rzeczywistych planów. Celem jest papierowa arytmetyka kompozycji.

## 🎯 Ograniczony zasób i różne kontrasty

W fikcyjnym oknie W jest T jednakowo długich żetonów. Każdy należy do dokładnie jednej kategorii głównej A, B, C lub D. Liczebności nA,nB,nC,nD są nieujemne i sumują się do T. To zamknięty budżet. Udział kategorii A wynosi nA/T przy dodatnim T. Jeżeli kalendarz pozostaje tej samej długości, a kategorie w dalszym ciągu są rozłączne i wyczerpują T, zmiany ΔnA,ΔnB,ΔnC,ΔnD muszą sumować się do zera. Wzrost A musi mieć odpowiednik spadku w co najmniej jednej innej kategorii. Z samej liczby nA przed i po nie można wskazać, z której konkretnie kategorii przeniesiono żetony, jeśli nie znamy pozostałych liczb lub mapy pojedynczych żetonów.

**Zastąpienie** opisuje nazwany kontrast: np. „zwiększono A o 2, zmniejszono B o 2, C i D pozostały bez zmian, T bez zmian”. To inny kontrast niż „zwiększono A o 2, zmniejszono C o 2”. Oba mają ten sam wzrost A, ale inne otoczenie. Nie można wniosku z jednego kontrastu automatycznie przypisać drugiemu. W niniejszych zadaniach nie interpretujemy efektu zastąpienia poza kalendarzem; opisujemy jedynie zmienione liczebności. Jeżeli mamy tylko dwie tabele zbiorcze, nawet zachowanie sumy oraz wektora różnic nie zawsze pozwala wskazać, które konkretne żetony zmieniły etykietę. Wektor zmian jest informacją o bilansie, mapa przejść o historii poszczególnych żetonów.

**Rozszerzenie okna** to zmiana T. Jeżeli dodajemy nowe żetony i nie zmieniamy poprzednich, zmiana A może być wzrostem liczby, bez zastępowania innej kategorii. Udział A może zmaleć mimo identycznej liczby żetonów A, jeżeli T wzrósł. Możemy również mieć te same udziały w dwóch oknach o innych liczebnościach. Zawsze zapisuj zarówno T, jak i n kategorii, zanim porównasz proporcje.

**Etykiety równoczesne** to odrębna warstwa opisu. Żeton główny A może mieć dodatkowy znak X oznaczający na przykład użycie czerwonego naklejonego symbolu. X nie jest nowym żetonem czasu. Liczba A plus liczba X może przekroczyć liczbę różnych żetonów objętych jedną z etykiet, gdy A i X mają część wspólną. Obie warstwy są użyteczne, lecz nie wolno dodawać ich jak rozłącznych kategorii głównych bez zdefiniowanego celu i reguły.

| Pojęcie | Stan budżetu | Wymagana informacja |
|---|---|---|
| Zastąpienie netto | T stałe | wektor zmian wszystkich kategorii |
| Przejścia indywidualnych żetonów | T stałe, wspólne ID | tabela ID przed i po |
| Rozszerzenie | T inne | co zachowano, co dodano |
| Równoczesna etykieta X | nakłada się na kategorię główną | nakładanie i odrębne liczniki |
| Niepełny odpis | T znane lub nieznane, nie wszystkie kategorie rozpoznane | status brakujących żetonów |

![Cztery karty: budżet bazowy, zamiana B na A, rozszerzenie D, dodatkowa etykieta X](../../materialy/12_3_budzet_i_substytucja.svg)

~~~mermaid
flowchart TD
 A["Dwa fikcyjne kalendarze"] --> B["Sprawdź T i regułę kategorii"]
 B --> C["T stałe: różnice netto"]
 B --> D["T inne: rozszerzenie lub skrócenie"]
 B --> E["Etykiety równoczesne: nakładanie"]
 C --> F["Nazwij kontrast, bez zgadywania konkretnych przejść"]
 D --> F
 E --> F
~~~

Alternatywa: najpierw ustal długość obu okien i to, czy kategorie są rozłączne. W stałym oknie bilans zmian wynosi zero. Przy różnej długości oddziel zmianę liczebności od udziałów. W warstwie równoczesnej sprawdź liczbę różnych identyfikatorów i część wspólną. W każdym przypadku zapisuj źródło hipotezy o konkretnych żetonach.

## 📝 Przykład rozwiązany (niepunktowany)

Karta Q0 ma T=12 i wektor [A=3,B=4,C=2,D=3]. Karta Q1 ma T=12 i [5,2,2,3]. Różnica Q1−Q0=[+2,−2,0,0]. Suma różnic 0. Udział A rośnie z 3/12=25% do 5/12≈41,67%, a B maleje z 4/12≈33,33% do 2/12≈16,67%. Można powiedzieć „netto A +2 i B −2 przy pozostałych liczebnościach bez zmian”, ale bez indywidualnej historii nie można potwierdzić, że to właśnie dwa konkretne żetony B bezpośrednio przeszły do A. Może istnieć bardziej złożona zamiana ze wspólnym bilansem.

Q2 zachowuje wszystkie żetony Q0 i dodaje dwa nowe D: T=14, wektor [3,4,2,5]. A nadal ma 3 żetony, ale jego udział wynosi 3/14≈21,43%, mniej niż w Q0. Nie zastąpiono A, jedynie rozszerzył się mianownik.

Q3 zachowuje Q0 i dodaje X do żetonów 1 i 4. Zakładamy, że żetony A to 1,2,3; X obejmuje 1,4. A ma 3, X ma 2, część wspólna ma 1, liczba różnych żetonów A lub X wynosi 3+2−1=4. Gdy liczymy wystąpienia etykiet A i X, mamy 5 oznaczeń, nie 5 odrębnych żetonów czasu. To odrębne pytania. Animacja H5P przedstawia ten przykład jako pomoc formującą, nie podlega punktacji zadania.

## 🧩 Zadania oceniane — 40 punktów

Pięć stacji po cztery polecenia. Każde polecenie ma 2 punkty: 1 za poprawny rezultat lub rozróżnienie danych, 1 za wyjaśnienie i podpis zakresu/statusu. Liczby ułamkowe lub zaokrąglenia w pełnych procentach przy właściwym zapisie są akceptowane. Nie ocenia się szybkości pracy ani stylu rysunku. H5P nie jest zaliczeniem; zadanie odpowiada wyłącznie fikcyjnemu budżetowi papierowemu.

### Stacja A — dwie różne zamiany

| Karta | A | B | C | D |
|---|---:|---:|---:|---:|
| A0 | 4 | 5 | 3 | 4 |
| A1 | 6 | 3 | 3 | 4 |
| A2 | 6 | 5 | 1 | 4 |

Każdy wiersz ma rozłączne kategorie główne.

A1. Oblicz T i udziały A, B, C, D dla A0 oraz A1. Zapisz także różnice liczebności A1−A0 i sumę różnic. Czy wzrost A odpowiada wprost jednej innej zmianie netto?

A2. Powtórz różnicę liczebności oraz udział A dla A2 względem A0. Porównaj A1 i A2. Czy identyczny wzrost A mówi, z jakiej kategorii pochodzi różnica? Wskaż jawnie dwa różne kontrasty.

A3. Na papierze narysuj trzy paski o tej samej długości 16, dzieląc na A,B,C,D. Zamiast koloru zastosuj litery lub wzory. W wersji tekstowej podaj kolejność i długości segmentów. Czy dowolne przemieszczanie się granicy paska stanowi historię przepływu pojedynczych żetonów?

A4. Fikcyjny redaktor podsumowuje A1 i A2 jako „A wzrosło o 2, więc jest to ta sama zamiana”. Napisz dwa krótkie skorygowane podpisy i uzasadnij, dlaczego samo A nie wystarcza do określenia kontrastu. Nie przypisuj żadnemu wariantowi wartości lepszej lub gorszej.

### Stacja B — ten sam bilans, różna historia

Wersja B0 ma osiem żetonów: 1–3=A, 4–6=B, 7=C, 8=D.

Wersja B1: 1–4=A, 5–6=B, 7=C, 8=D.
Wersja B2: 1–3=A, 4=C, 5–6=B, 7=A, 8=D.

Identyfikatory są zachowane i jednoznaczne, wszystkie kategorie główne rozłączne.

B1. Policz w każdym wariancie nA,nB,nC,nD oraz T. Wyznacz wektor zmian B1−B0 i B2−B0. Czy na poziomie sum widać różnicę pomiędzy B1 i B2?

B2. Sporządź listę pojedynczych zmienionych identyfikatorów dla B1 oraz B2: „ID, kategoria przed, kategoria po”. Nie wpisuj niezmienionych żetonów jako przesuniętych. Policz liczbę rzeczywiście przetykietowanych żetonów w każdym wariancie.

B3. W B2 zmiana netto C wynosi 0. Czy to znaczy, że każdy żeton C pozostał na miejscu? Rozpisz wejście i wyjście tej kategorii. Porównaj liczbę żetonów objętych zmianą z bezwzględną zmianą liczebności kategorii, wyjaśniając odrębne jednostki.

B4. Opracuj informację, którą otrzyma redaktor mający tylko sumy, a następnie drugą informację po uzyskaniu list ID. W pierwszej pisz o kontrastach netto, w drugiej o rzeczywistych przejściach w danym modelu. Nie rekonstruuj historii B2 z samych sum.

### Stacja C — dłuższe okno

| Karta | A | B | C | D | Warunek |
|---|---:|---:|---:|---:|---|
| C0 | 4 | 4 | 2 | 2 | bazowa |
| C1 | 4 | 6 | 2 | 4 | zachowuje stare i dodaje 4 nowe |
| C2 | 6 | 6 | 3 | 3 | osobne okno |

C1. Oblicz T każdego okna, udział A w każdym i zmianę liczebności A w C1 i C2 względem C0. Który wariant ma identyczną liczbę A i niższy udział, a który większą liczbę i identyczny udział?

C2. Policz wektory różnic C1−C0 i C2−C0, wraz z sumą różnic. Wyjaśnij różnicę względem zamkniętego budżetu. Dla C1 wskaż, w których kategoriach dodano nowe żetony.

C3. Czy z samego wektora C2−C0 można rozstrzygnąć historię przejść pomiędzy starymi żetonami? Zaproponuj dwa hipotetyczne scenariusze zgodne z C2: pierwszy wyłącznie dodając nowe, drugi z co najmniej jednym przetykietowaniem starego żetonu. Sprawdź rachunki i zaznacz status obu scenariuszy.

C4. Redaktor pokazuje tylko „A 33% → 25%”. Przypisz wartości do właściwej pary okien i popraw podpis tak, aby liczebność A i T były jawne. Wskaż, czy można na podstawie tych odsetków powiedzieć, że w C1 zabrano A trzy lub cztery żetony.

### Stacja D — warstwa równoczesna

Kalendarz D ma 12 żetonów. Główne kategorie: 1–4=A, 5–8=B, 9–10=C, 11–12=D. Dodatkowy znak X występuje na 2,4,6,9. Drugi znak Y występuje na 4,9,11.

D1. Policz główne liczebności oraz T. Policz osobno liczbę oznaczeń X i Y. Czy wpisanie X oraz Y jako nowych rozłącznych kategorii daje nadal budżet 12?

D2. Wylicz liczbę różnych żetonów A lub X, wskazując identyfikatory części wspólnej. Następnie wylicz X lub Y i liczbę żetonów X oraz Y jednocześnie. Przy obu odpowiedziach nazwij użyte działania.

D3. Zastosuj hipotetyczną regułę „licz tylko żetony X, których główna kategoria nie jest A”. Wylicz liczbę takich żetonów i wskaż, czego ta wielkość nie obejmuje. Czy różnica potwierdza, że X usunięto z oryginalnego zapisu na pozycjach A?

D4. Przygotuj tabelę raportową, oddzielając główne kategorie A–D od dodatkowych X,Y oraz ich części wspólnej. Wskaż, która suma odpowiada czasowi rozłącznemu, a która może przekroczyć T. Nie rozstrzygaj dodatkowych interpretacji o organizacji pracy prawdziwego człowieka.

### Stacja E — niepełny odpis i własny kontrast

Kalendarz E0 ma T=12, A=3,B=5,C=2,D=2. Kalendarz E1 ma T=12, potwierdzone A=5,C=2, lecz B i D nieczytelne. Kategorie główne rozłączne i wyczerpujące okres.

E1. Oblicz B+D w obu oknach i zmianę tej sumy oraz A i C. Czy możesz ustalić osobno ΔB i ΔD? Podaj równanie dotyczące sumy różnic bez podstawiania zera za nieczytelny wpis.

E2. Skonstruuj dwie różne pełne hipotetyczne karty E1: jedną, w której netto A zastępuje dwa B, drugą, w której zastępuje dwa D. Sprawdź nieujemność i sumę 12. Czy obydwie spełniają potwierdzony zapis E1? 

E3. Nowy potwierdzony odpis wskazuje D=1. Oblicz brakujące B i wektor zmian. Sporządź podpis „B odtworzone z sumy” odróżniony od bezpośrednio odczytanych A,C,D. Czy możesz potwierdzić liczbę indywidualnych żetonów, które zmieniono?

E4. Zaproponuj własny zamknięty budżet 12 żetonów i dwie różne zamiany, które mają ten sam wzrost C, lecz obniżają różne kategorie. Podaj oba wektory zmian i sprawdź sumy. W dwóch zdaniach wyjaśnij, dlaczego opisana zamiana jest jedynie konstrukcją papierowego kalendarza.

## 📚 Źródła i materiały uzupełniające

- [United Nations Statistics Division, Guide to Producing Statistics on Time Use, rozdział II](https://unstats.un.org/UNSDWebsite/demographic-social/time-use/guidelines/II/), EN, metodologia zamkniętego budżetu i równoczesności.
- [UNSD, rozdział VII](https://unstats.un.org/UNSDWebsite/demographic-social/time-use/guidelines/VII/), EN, odrębność kategorii głównej i nakładających się.
- [OECD Data Explorer, Time use](https://data-explorer.oecd.org/vis?df%5Bag%5D=OECD.WISE.INE&df%5Bds%5D=DisseminateFinalDMZ&df%5Bid%5D=DSD_TIME_USE%40DF_TIME_USE), EN, zasady definicji czasu; nie używano realnych danych.
- [UNECE, Time Use Surveys](https://unece.org/statistics/video/time-use-surveys), EN, materiał multimedialny, data nieustalona; kontekst kategorii.
- [UN DESA DISD Webinar on MTUS+](https://www.youtube.com/watch?v=qeCCpIiyngc), EN, ok. 2026; o równoczesnych aktywnościach, wyłącznie link.
- [ISI Academy, The Evolution of Time-Use Surveys](https://vimeo.com/1236538749), EN, webinar Vimeo, data nieustalona; problemy pomiaru równoczesności.
- [Statistics Canada: film instruktażowy MOTUS](https://youtu.be/TjhfBhkFJjo), EN, łącznik zweryfikowany w streszczeniu IATUR; jedynie kontekst rejestru, bez korzystania z aplikacji.

Strony/metadane sprawdzono 27.12.2026, odtwarzanie i licencje ponownego użycia niepotwierdzone. Materiały jawnie linkowane, nie kopiowane ani osadzane. Grafika i animacja własne, brak importu Moodle i twierdzenia o renderowaniu. Recenzja przed użyciem; nie stosować do organizacji rzeczywistej aktywności człowieka.

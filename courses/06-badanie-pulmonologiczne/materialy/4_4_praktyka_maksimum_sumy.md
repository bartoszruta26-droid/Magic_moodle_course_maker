# 4.4. Monitorowanie szczytu — ćwiczenie formujące: maksimum sumy a suma maksimów

**Nieoceniany materiał do nauki samodzielnej.** Wszystkie liczby odnoszą się do fikcyjnej tablicy żetonów w dwóch i trzech równoległych kolejkach bibliotecznych. Nie są wynikami pomiarów, przepływami oddechowymi, parametrami klinicznymi, czasami badań, zaleceniami ani progami. Nie wykonuje się żadnego badania, ćwiczenia oddechowego, pomiaru lub procedury. Z tytułowej problematyki wybieramy wyłącznie uniwersalną kompetencję matematyczną: odróżnianie wartości największej w szeregu od największej sumy równoczesnych wartości. Nie stosujemy tego modelu do podejmowania decyzji medycznych. 

## 🎯 Cel dydaktyczny

Po wykonaniu stacji potrafisz wskazać wartość maksymalną i wszystkie jej miejsca w tabeli, porównać maksimum sumy z sumą maksimów oraz wyjaśnić warunek ich równości. Umiesz rozpoznać kiedy maksimum pochodzi z chwili, w której żadna pojedyncza składowa nie ma własnego maksimum. Zachowujesz etykiety umownych chwil, odróżniasz brak od liczby zero, wskazujesz do jakich danych odnosi się rezultat. Potrafisz też utworzyć dwa różne układy o identycznych zbiorach wartości składowych, lecz różnym maksimum sumy. W zadaniach nie pojawiają się rzeczywiste jednostki medyczne ani cokolwiek, co należy odtworzyć u osoby.

## 📖 Teoria: dwie różne kolejności działań

Kiedy zapisujemy obserwacje w jednakowo oznaczonych krokach k1,k2,k3,k4, dla dwóch grup A i B każda kolumna odpowiada tej samej umownej chwili. W modelu A_i oraz B_i to liczba żetonów w dwóch różnych koszykach w chwili i. Każdy żeton należy tylko do jednego koszyka, dlatego można obliczyć łączną liczbę w konkretnej kolumnie. Nie wolno jednak mylić dwóch działań: najpierw dodać wartości A_i i B_i w każdej wspólnej kolumnie, a potem znaleźć największą sumę, lub najpierw znaleźć największą wartość A i największą wartość B, po czym je zsumować.

Oznaczmy M = max_i(A_i+B_i), N = max_i A_i + max_i B_i. Dla każdej kolumny A_i ≤ max A i B_i ≤ max B, więc A_i+B_i ≤ N. Największa ze wszystkich wspólnych sum nie może zatem przewyższyć N. Jeśli istnieje przynajmniej jedna kolumna, w której oba koszyki jednocześnie mają swoje maksima, wtedy M=N. I odwrotnie: przy pełnej skończonej tablicy, jeżeli M=N, to w pewnej kolumnie obie składowe osiągnęły własne maksima. Nie jest konieczne, aby maksimum każdej składowej występowało tylko w jednej kolumnie; przy remisach trzeba rozpatrzyć wszystkie. Jest to proste twierdzenie o skończonej tabeli addytywnej, nie interpretacja medyczna.

Rozróżnienie jest stosowane także poza medycyną. Amerykańska Energy Information Administration (EIA) w [słowniku pojęć energii](https://www.eia.gov/tools/glossary/?id=electricity) rozdziela szczyt równoczesny i sumę niezbieżnych szczytów. Przywołujemy to wyłącznie jako przykład terminologii, nie planowanie sieci energetycznej; w naszym zadaniu wszystkie wartości są fikcyjnymi żetonami, nie poborem energii lub inną rzeczywistą wielkością fizyczną. Warunek wspólnej etykiety jest kluczowy: jeśli k1 w A oznacza inną chwilę niż k1 w B, nie tworzymy łącznej kolumny na podstawie samego podobieństwa etykiet. Dopiero określenie relacji czasowej pozwala stwierdzić, które wiersze odpowiadają sobie.

| Symbol | Co oznacza w tym modelu | Czego nie oznacza |
|---|---|---|
| A_i, B_i | liczba żetonów w dwóch odrębnych koszykach w tej samej chwili | parametru klinicznego |
| A_i+B_i | łączna liczba w jednej wspólnej kolumnie | sumy niezależnych maksimów |
| M | maksimum wspólnych sum | maksimum dowolnych niesparowanych liczb |
| N | suma osobnych maksimów | koniecznie zaobserwowanej sumy chwilowej |
| M=N | wspólne osiągnięcie maksimów w pełnym modelu | gwarancji rzeczywistego mechanizmu |

```mermaid
flowchart TD
 A["Wiersz A: zachowaj etykiety k"] --> S["Dodaj A i B w tej samej kolumnie"]
 B["Wiersz B: zachowaj etykiety k"] --> S
 A --> N["Znajdź osobne maksima i dodaj"]
 B --> N
 S --> M["Znajdź największą wspólną sumę M"]
 N --> C["Porównaj M i N"]
 M --> C
 C --> R["Równość wymaga wspólnej kolumny maksimów"]
```

Alternatywa: najpierw utwórz sumę w każdej dopasowanej kolumnie, znajdź M; niezależnie znajdź maksima w A i B i dodaj je jako N. M nie przekracza N. Przy pełnej wspólnej tabeli równość wymaga co najmniej jednej kolumny będącej miejscem maksimum obu wierszy.

## 🔎 Rozwiązany przykład

| Model X | k1 | k2 | k3 | k4 |
|---|---:|---:|---:|---:|
| A | 8 | 2 | 4 | 1 |
| B | 1 | 7 | 4 | 2 |
| A+B | 9 | 9 | 8 | 3 |

Maksimum A to 8 w k1, maksimum B to 7 w k2, zatem N=15. Wspólne sumy: 9,9,8,3; M=9 w k1 i k2. Różnica N−M=6 nie oznacza utraconych żetonów; porównuje dwie różne operacje. N nie jest zaobserwowaną wspólną liczbą, ponieważ maksima wystąpiły w różnych kolumnach. 

| Model Y | k1 | k2 | k3 | k4 |
|---|---:|---:|---:|---:|
| A | 8 | 2 | 4 | 1 |
| B | 7 | 1 | 4 | 2 |
| A+B | 15 | 3 | 8 | 3 |

Model Y zawiera dokładnie ten sam zbiór wartości A oraz ten sam zbiór wartości B co X; zmieniono jedynie przyporządkowanie wartości B do kolumn k1 i k2. N nadal wynosi 15, ale M teraz wynosi 15 w k1. To pokazuje, że przechowywanie samych osobnych maksimów lub osobno uporządkowanych wartości nie wystarcza do odtworzenia maksimum wspólnej sumy. Jeżeli nie znamy przyporządkowania wartości do tej samej chwili, nie możemy uzasadnić M. 

Rozważmy jeszcze model Z: A=(7,5,0), B=(0,5,7). Suma maksimów N=14, wspólne sumy 7,10,7, M=10 w k2. W k2 żadna składowa nie jest maksymalna osobno. To rozróżnienie ma znaczenie w pracy z dowolnymi tabelami: nie wystarczy spojrzeć wyłącznie na kolumny, w których indywidualnie występują maksima, ponieważ największa suma może przypadać gdzie indziej. Nie ma związku z wyborem maksimum oddechowego ani innym rzeczywistym badaniem. 

## 📝 Stacje A–F

### A. Wszystkie miejsca maksimum

W fikcyjnej tabeli A=(5,2,5,0), B=(1,6,6,2). Oblicz wspólne sumy, M i N. Wypisz wszystkie miejsca maksymalne A i B. Czy zbiory tych miejsc mają wspólną kolumnę? Jeżeli ktoś wskazał tylko pierwsze wystąpienie maksimum A w k1 oraz maksimum B w k2, czy opisuje pełną informację? Wyjaśnij, czemu z samego wyboru dwóch pierwszych maksimów nie można stwierdzić nierówności M<N. Narysuj tabelę, w której zaznaczasz wszystkie maksima symbolem gwiazdki; nie polegaj tylko na kolorze. Napisz krótki wniosek warunkowy: przy pełnej wspólnej tabeli wiadomo, czy występuje równość, a nie przy samych dwóch skalarach.

### B. Zmień przypisanie, nie zbiór liczb

B1: A=(6,1,3,2), B=(1,5,2,3). B2: A bez zmian, B=(5,1,2,3). Dla obu przygotuj wiersz wspólnych sum i oblicz M,N. Porównaj maksima składowe i zwykłą sumę wszystkich wpisów A oraz wszystkich wpisów B w dwóch modelach. Które informacje się nie zmieniły? Która zmieniła się wskutek innego przyporządkowania? Wyjaśnij, dlaczego samo sortowanie obu wierszy osobno od największej do najmniejszej wartości nie jest neutralnym sposobem przygotowania do liczenia M. Pomyśl o danych jako o parach: gdy przenosisz całą kolumnę w tabeli wraz z etykietą, zachowujesz sumy i M; gdy przesuwasz tylko B do innej kolumny A, zmieniasz pary. Zademonstruj różnicę w dwóch krótkich tabelach.

### C. Szczyt poza maksimami składowymi

Karta C ma trzy koszyki A=(8,4,0), B=(0,4,7), D=(0,4,2). Oblicz sumę osobnych maksimów N i wspólne sumy M. Wskaż miejsca najwyższej wartości każdego koszyka. Czy w kolumnie, gdzie M jest największe, występuje maksimum A lub B? A D? Oceń, czy ten przykład jest dokładnym pokazaniem reguły „żadne indywidualne maksimum nie występuje w kolumnie M”. Jeżeli któreś maksimum występuje, przygotuj własny model trzech koszyków o czterech kolumnach, tak aby maksimum wspólnej sumy miało miejsce inne niż wszystkie trzy maksima składowe. Sprawdź każdy wiersz i podaj rachunek. Nie używaj prawdziwych pomiarów.

### D. Dopasowanie etykiet przed dodawaniem

A jest opisane niechronologicznie jako k3=5, k1=2, k2=6. B jest zapisane k2=1, k3=4, k1=8. Oblicz wspólne sumy po dopasowaniu etykiet i porównaj z błędnym dodaniem wg kolejności wierszy. Ustal M oraz N dla prawidłowej tabeli. Czy błędna tabela może dać inną wartość M mimo użycia dokładnie tych samych liczb składowych? Wariant D2: B ma zamiast k3 etykietę z3, a brak informacji o relacji z3 i k3. Opisz, które kolumny można dopasować i czego nie można ustalić dla pełnego zbioru. Nie zmieniaj etykiety arbitralnie. Zaproponuj zapis dla odbiorcy, który odróżnia „pozostały brak dopasowania” od „wartość zero”.

### E. Brak zapisu i granice maksimum

W E1: A=(4,6,2), B=(1,?,3). Pytajnik dotyczy k2; z samego wpisu nie znamy liczby żetonów. W modelu dodatkowa informacja mówi jedynie, że w tej pozycji może być od 0 do 8 całkowitych żetonów. Oblicz dwa zaobserwowane sumy i dolną oraz górną granicę możliwego M po rozszerzeniu do pełnej tabeli. Czy wolno zapisać M=5 jako maksimum pełnej tabeli? Czy N jest jedną potwierdzoną liczbą? Oblicz N przy dwóch skrajnych wariantach B_k2=0 i B_k2=8; oznacz je jako hipotetyczne. Powiedz, co można stwierdzić, jeśli informacja o zakresie 0–8 również została usunięta. Nie zamieniaj nieznanej wartości na zero ani nie dodawaj niezaobserwowanej sumy do opisu wyniku.

### F. Projekt dwóch tabel o jednakowych maksimach

Zbuduj własne dwa pełne modele o dwóch koszykach i czterech kolumnach. Każdy wiersz ma zawierać te same zbiory nieujemnych liczb w obu modelach, lecz przynajmniej jeden wiersz ma mieć inne przyporządkowanie. W pierwszej tabeli M=N, w drugiej M<N. Zaznacz wszystkie miejsca maksimów i podaj obie wartości. Dołącz trzeci wariant, w którym jedna pozycja jest nieznana; wypisz, jaki dodatkowy zapis jest potrzebny, aby ustalić M. Opracuj neutralne objaśnienie dla odbiorcy, który chce dodać maksima, ponieważ to najprostszy rachunek. Wyjaśnij różnicę między górną granicą a rzeczywiście zaobserwowanym maksimum sumy. Nie opisuj osoby, stanu zdrowia lub techniki badania. 

## 🎨 Wizualne ćwiczenie

[Autorska infografika SVG](4_4_praktyka_maksimum_sumy.svg) pokazuje tabele X i Y. [H5P](../h5p/4_4_praktyka_maksimum_sumy.h5p) zawiera cztery punkty informacyjne, cztery fazy, krótki autorski GIF oraz dwa pytania z informacją zwrotną. Alternatywa: odczytaj tabele X/Y i podaj rachunek w stacji B; animacja jest niema, możliwy jest nieruchomy odczyt. Zadanie nie wymaga szybkiej reakcji ani wykonania czynności. Stosujemy tylko fikcyjne liczby żetonów. Pakiet sprawdzono statycznie, bez importu do Moodle. [Klucz](4_4_praktyka_maksimum_sumy_klucz.md), [Samosprawdzenie](4_4_praktyka_maksimum_sumy_samosprawdzenie.gift) stanowią osobne materiały nieoceniane.

## Źródła i multimedia

- U.S. EIA, [Glossary — electricity](https://www.eia.gov/tools/glossary/?id=electricity), EN, definicje szczytu równoczesnego i nierównoczesnego; analogia dziedzinowa, nie źródło kliniczne.
- U.S. Department of Energy, [Uniform Methods Project, rozdział 10](https://www.energy.gov/sites/prod/files/2013/11/f5/53827-10.pdf#page=6), 2013, EN; terminy dla sumy maksimów, różnorodności i współwystępowania; nie stosujemy wzorów energetycznych do medycyny.
- Flathead Electric, [Why is there a demand charge?](https://vimeo.com/704326410), opis EN, data niepotwierdzona; ilustracja różnicy jednoczesności i sumowanego zużycia w innej dziedzinie.
- Flathead Electric, [Your Demand Explained: From Bill to SmartHub](https://vimeo.com/1130017150), opis EN, data niepotwierdzona; miejsce szczytu i zapis czasu, jedynie kontekst terminologiczny, nie porada zakupowa.
- BloombergNEF, Helen Kou, [Can the Grid Keep Up with Rising Power Demand](https://vimeo.com/1159374038), opis EN, wydarzenie 26–27.01.2026; przykład znaczenia struktury czasowej, nie instrukcja techniczna ani niezależna weryfikacja statystyk.

Zweryfikowano metadane publiczne 27.12.2026; nie odtwarzano materiałów ani nie potwierdzono licencji pozwalających kopiować. Wszystkie grafiki i animacja w ćwiczeniu są oryginalne. Nie znaleziono odpowiednio trafnych zweryfikowanych multimediów PL/CZ/SK/RU/ZH w tym przebiegu; nie zastępujemy ich niepewnymi linkami. Żadna z zewnętrznych analogii nie stanowi podstawy klinicznej.

# 11.6. Praktyka formująca: wspólne pochodzenie kart i przeciek między zbiorami

## 🎯 Cel i granice modelu

Temat 11.6 planu kursu uwzględnia między innymi walidację, ograniczenia i nadzór nad użyciem sztucznej inteligencji. Ten samodzielny zestaw ćwiczeń nie rozwija modelu medycznego i nie dostarcza algorytmu diagnostycznego. Uczymy się wyłącznie jednego pojęcia: jak wspólne pochodzenie dwóch pozornie różnych rekordów może sprawić, że sprawdzian generalizacji odpowiada na inne pytanie niż zadeklarowane. Wszystkie dane to fikcyjne papierowe kartoteki wymyślonych wzorów graficznych. Nie dotyczą ludzi, materiałów biologicznych, obrazów medycznych, urządzeń, danych zdrowotnych ani rzeczywistej oceny klinicznej. Nie szkolimy modelu komputerowego, nie piszemy kodu, nie uruchamiamy aplikacji. Rachunki dotyczą zgodności znaków na papierze, nie efektywności diagnostycznej, klinicznych progów czy leczenia. Ćwiczenie jest formujące i nie wpływa na formalne ocenianie.

Po zakończeniu uczestnik powinien potrafić nazwać jednostkę podziału, odróżnić różny rekord od nowej grupy, wykazać nieuczciwe zaniżenie trudności sprawdzianu poprzez wspólny rodowód kart, opisać kompromis pomiędzy równymi liczebnościami rekordów a rozdzieleniem grup oraz zapisać ograniczenie sprawdzianu, gdy pochodzenie nie jest ustalone.

## 📖 Dlaczego dwie kartki nie zawsze są dwiema niezależnymi próbami?

Wyobraź sobie katalog ilustracji szkolnej wystawy. Każdy autor fikcyjnej planszy przygotował wzór, a redakcja sporządziła jego dwie albo trzy papierowe wersje. Pierwszą kartę można wydrukować ponownie, odwrócić kolejność podpisów lub zmienić margines, zachowując znacznie więcej treści wspólnej niż w przypadku nowej planszy. Każda wersja ma osobny numer rekordu, ale wszystkie wersje pochodzą z jednego wzoru. W projekcie ćwiczeniowym nazwiemy ten wspólny wzór „grupą”. Nie jest to grupa osób lub obszar biologiczny.

Wprowadzamy dwa pudełka: „znane przykłady” i „sprawdzenie”. W pierwszym znajdują się karty z oznaczeniem klasy wzoru, np. litera A lub B. W drugim ćwiczący ma przewidzieć literę na podstawie dostarczonego wybranego przykładu. Jeśli zna już inne wydanie dokładnie tego samego wzoru, może rozpoznać kopię, nawet gdyby nie umiał rozpoznać nowego wzoru o podobnych ogólnych cechach. Dobra odpowiedź na znajomą wersję może być wartościowa w zadaniu rozpoznawania kopii. Nie jest jednak odpowiedzią na pytanie o umiejętność rozpoznawania nowych, wcześniej nieznanych wzorów.

Dokumentacja scikit-learn opisuje różnicę między zwykłym podziałem rekordów a podziałem uwzględniającym grupy zależnych obserwacji. Chodzi o oddzielanie całych grup, jeśli deklarowany cel dotyczy generalizacji na grupy niewidziane wcześniej. W naszej pracy nie wykorzystujemy bibliotek ani schematów uczenia automatycznego. Używamy tej zasady jako prostego modelu papierowego.

Pojęcie przecieku informacji ma szersze znaczenie niż powtarzanie kopii. Nie każdy przeciek ma źródło we wspólnych grupach, a oddzielenie grup nie gwarantuje braku innych błędów. W tym zestawie celowo ograniczamy się do przecieku między częściami katalogu przez wspólne pochodzenie. Nie rozważamy udostępniania etykiety, doboru cech, techniki trenowania ani przewidywania rzeczywistego stanu zdrowia. 

| Pytanie | Jednostka odpowiednia do pytania | Co może stanowić problem |
|---|---|---|
| Czy rozpoznaję kolejne wydanie znanej planszy? | wydanie planszy | niejasna definicja wydania |
| Czy rozpoznaję wcześniej nieznany wzór? | cały pierwotny wzór | jego kopie w obydwu częściach |
| Czy porównuję tylko liczbę kartek? | rekord | wielokrotne liczenie tego samego wzoru |
| Czy pochodzenie jest ustalone? | udokumentowana grupa | brak powiązania kopii z pierwowzorem |

![Cztery pola: rekord, grupa, rozdzielenie, ograniczenie](11_6_praktyka_wspolne_pochodzenie.svg)

```mermaid
flowchart TD
 A["Karty z identyfikatorami"] --> B["Pochodzenie: rodzina wersji"]
 B --> C{"Czy rodzina występuje w obu pudełkach?"}
 C -->|Tak| D["Sprawdzian obejmuje znajomą rodzinę"]
 C -->|Nie| E["Rozdzielono grupy według założenia"]
 C -->|Nie wiadomo| F["Nie potwierdzono rozdzielenia"]
```

Alternatywa: najpierw ustal identyfikatory kart i ich wspólny rodowód. Sprawdź, czy cały wzór jest tylko w jednym pudełku. Osobno zaznacz niewyjaśnione pochodzenie. [Ćwiczenie H5P](../h5p/11_6_praktyka_wspolne_pochodzenie.h5p) przedstawia cztery kolejne pola, animację bez dźwięku oraz wybory z wyjaśnieniem. Wszystkie zadania można wykonać bez animacji.

## 📝 Przykład rozwiązany: katalog sześciu kart

| Karta | Pierwowzór | Klasa | Pudełko w wersji I |
|---|---|---|---|
| P1 | P | A | znane |
| P2 | P | A | sprawdzenie |
| Q1 | Q | B | znane |
| Q2 | Q | B | sprawdzenie |
| R1 | R | A | znane |
| R2 | R | A | sprawdzenie |

Zauważ, że numer żadnej kartki nie pojawia się dwukrotnie. Każde pudełko zawiera trzy karty. Mimo to każdy pierwowzór występuje w obu pudełkach. Jeśli ćwiczący rozpoznaje wyłącznie pierwowzór, który widział wcześniej, może prawidłowo przypisać wszystkie trzy sprawdzane karty do liter. Taki wynik nie mówi nic o jego decyzji dotyczącej planszy S, której nigdy nie znał.

Zmieńmy papierowy przydział: wszystkie cztery wersje P oraz Q umieśćmy w pudełku znanym, obie karty R w sprawdzającym. Rekordy nie rozkładają się teraz po równo, ale grupy są oddzielone. Uczestnik, który odtwarza tylko znaki poznane dla pierwowzorów P oraz Q, nie zna reguły dla R. Nie można domniemywać jego odpowiedzi ani jej trafności. Dla tego fikcyjnego katalogu wartość tego wariantu polega na zadaniu innego pytania o niewidzianą rodzinę. Jednocześnie sprawdzenie obejmuje tylko jeden pierwowzór, więc ma bardzo ograniczony zakres. Usunięcie konkretnego problemu wspólnego pochodzenia nie oznacza, że wszystkie pozostałe aspekty oceny stały się poprawne.

## 🧩 Sześć stacji papierowych

Przygotuj dla każdej stacji osobną kartę, dwie rubryki z nazwami pudełek oraz zestaw identyfikatorów. Nie twórz rzeczywistych zbiorów, programów, klasyfikatorów ani aplikacji. Celem jest logiczna ocena zastanej organizacji fikcyjnego katalogu, nie projektowanie procesu medycznego.

### Stacja 1. Różne identyfikatory, wspólny pierwowzór

Katalog Alfa zawiera A1,A2,A3, B1,B2 oraz C1,C2,C3. Wzory A, B i C są odrębne; cyfry oznaczają kolejne wersje. W pudełku znanym znajdują się A1,A2,B1,C1, w sprawdzającym A3,B2,C2,C3. Porównaj liczebności obu pudełek. Zapisz identyfikatory wzorów w każdym z nich bez powtarzania. Ustal, ile rodzin występuje po obu stronach.

Następnie zaproponuj rozdzielenie całych rodzin przy zachowaniu każdej z ośmiu kart dokładnie raz. Nie ma wymogu, aby obydwa pudełka miały jednakową liczbę rekordów. Wyjaśnij, czy równa liczba kart w pierwotnym układzie gwarantuje, że sprawdzane wzory nie były wcześniej znane. Wskaż, na jakie inne pytanie odpowiada układ pierwotny, jeżeli ćwiczenie dotyczy rozpoznawania następnej wersji znajomej planszy.

### Stacja 2. Niejednakowe rozmiary rodzin

Katalog Beta obejmuje rodziny D (pięć wersji), E (jedną), F (dwie) i G (dwie). Redaktor chce dokładnie pięć rekordów po każdej stronie. Czy można to osiągnąć bez dzielenia rodzin? Podaj co najmniej dwa przydziały różniące się tym, co jest znane, a co sprawdzane. Następnie zapisz liczbę rodzin oraz liczbę rekordów w każdym pudełku dla obu przydziałów.

Czy jednakowy rozmiar pudełka rekordów oznacza w tym przypadku jednakową liczbę niezależnych pierwowzorów? Jaki jest koszt opisowy umieszczenia dużej rodziny po jednej stronie? Zamiast obliczać wynik rzeczywistego modelu, zapisz, dlaczego na podstawie pięciu kart z jednej rodziny nie wolno wnioskować o rozpoznaniu pięciu odrębnych wzorów. Czy można rozdzielić rodziny w taki sposób, aby w każdym pudełku były dwie rodziny? Sprawdź, co wtedy stanie się z liczebnościami rekordów.

### Stacja 3. Zmienione nazwy i zachowane pochodzenie

Zachował się papierowy rejestr: H1 pochodzi z wzoru H. Karta X8 jest fotografią rysunku H, karta Y4 jest nowym wydaniem X8, lecz ma inny tytuł. Zostały też Z2, Z3 należące do wzoru Z oraz W1 pochodząca z W. W pudełku znanym zapisano H1, Z2, W1. W sprawdzającym zapisano X8, Y4, Z3. 

Rozpisz rodziny na podstawie powiązań w rejestrze, a nie pierwszej litery nazwy karty. Wskaż, czy brak powtórzonych identyfikatorów wystarcza do potwierdzenia rozdzielenia. Zaproponuj układ z co najmniej jedną pełną rodziną po każdej stronie. Obok każdego identyfikatora wypisz, skąd pochodzi informacja o rodzinie. Wyjaśnij, dlaczego zmieniony identyfikator wydania nie jest dowodem nowego pierwowzoru.

### Stacja 4. Podział a zakres klas

Wzór J ma trzy karty klasy A, K dwie karty klasy A, L trzy karty klasy B, M jedną kartę klasy B. Redaktor wybiera J i L jako znane, a K i M jako sprawdzane. Ustal liczbę kart klas A i B oraz rodzin w obu pudełkach. Zaproponuj inny przydział z oddzielonymi rodzinami i obiema klasami w obu pudełkach. 

Następnie zmień fikcyjne założenie: karta M należy jednak do L, będąc jego kolejną wersją. Czy nadal można zachować obie klasy w obydwu pudełkach bez przekraczania granicy rodziny? Wyjaśnij konflikt w danych i sposób jego uczciwego opisania. Nie uzupełniaj brakujących rodzin fikcją przedstawianą jako faktyczny zapis; nie przypisuj też kart do innej klasy tylko po to, aby wyrównać liczby.

### Stacja 5. Niepełny rejestr rodowodu

Cztery znane karty to N1, N2, O1, O2. Sprawdzającymi są P1, Q1 i X1. Rejestr wskazuje, że N1 i N2 należą do N, O1 i O2 do O, P1 do P, Q1 do Q. Nie ma informacji o pochodzeniu X1. Na kartce X1 widnieje jednak nowa nazwa katalogowa.

Zapisz dwie możliwe sytuacje: X1 jest kolejną wersją N lub X1 jest odrębnym wzorem X. Czy w obu wariantach całe sprawdzenie spełnia założenie braku wspólnych rodzin? Co można stwierdzić o kartach P1 i Q1 niezależnie od X1? Sporządź krótki raport, w którym odróżnisz brak rozpoznanego powiązania od potwierdzonego odrębnego pochodzenia. Ustal, jaka dodatkowa informacja pozwoliłaby rozstrzygnąć warianty, nie przypisując X1 rodzaju na podstawie domysłu.

### Stacja 6. Wynik i pytanie, na które odpowiada

W fikcyjnym sprawdzianie pierwszej wersji testowano po jednej kopii czterech znanych wzorów, uzyskując cztery zgodne litery. W drugiej wersji testowano po dwie karty dwóch niewidzianych wzorów: w rodzinie S obie odpowiedzi zgodne, w rodzinie T obie niezgodne. 

Opisz obydwa wyniki jako rekordy oraz jako rodziny. Nie przypisuj liter, które nie są podane. Wyjaśnij, dlaczego różnicy liczby zgodnych zapisów nie można nazwać zmianą umiejętności uczestnika bez uwzględnienia różnicy między zadaniami. Zapisz dwa zdania do raportu, określające zakres każdego sprawdzenia. Dodaj ograniczenie dotyczące generalizacji na inne rodziny. Nie porównuj tych dydaktycznych liczb z żadnymi wartościami uzyskanymi w rzeczywistych zastosowaniach.

## 📚 Źródła i multimedia

- [Scikit-learn, Cross-validation: grouped data](https://scikit-learn.org/stable/modules/cross_validation.html), dokumentacja projektu, EN, wersja dostępna 27.12.2026, rozdział o grupach zależnych; korzystamy z pojęcia, nie kodu ani przykładów klinicznych.
- [Scikit-learn, Common pitfalls](https://scikit-learn.org/stable/common_pitfalls), EN, dokumentacja projektu o oddzieleniu informacji uczącej i sprawdzającej. Uzupełnienie, nie procedura kliniczna.
- Machine Learnia, [SKLEARN PYTHON CROSS-VALIDATION](https://www.youtube.com/watch?v=VoyMOVfCSfc), FR, 20.11.2019, region afiliacji niepotwierdzony; opis zawiera pojęcie grupowego podziału, nie wykonujemy kodu.
- Josh Starmer, StatQuest, [Machine Learning Fundamentals: Cross Validation](https://www.youtube.com/watch?v=fSytzGwwBVw), USA, EN, 24.04.2018. Ogólne pojęcie rozdzielania materiału, nie rozstrzyga wszystkich problemów grupowania. W metadanych autor odnotował korektę przykładu.
- NPTEL-NOC IITM, [Distance Metric and Cross-Validation, Introduction to Machine Learning (Tamil) 4.3](https://www.youtube.com/watch?v=Q-J8cC51yoY), Indie, tamilski, 28.01.2022. Wykład pojęciowy; nie przenosimy przykładów na dane medyczne.

Metadane publiczne sprawdzono 27.12.2026. Nie zweryfikowano odtwarzania, napisów, dostępu regionalnego ani otwartej licencji filmów. Nie kopiowano treści, dźwięku ani grafiki. Całe ćwiczenie ma własne ilustracje i tekst. [Klucz](11_6_praktyka_wspolne_pochodzenie_klucz.md) i [samosprawdzenie](11_6_praktyka_wspolne_pochodzenie_samosprawdzenie.md).
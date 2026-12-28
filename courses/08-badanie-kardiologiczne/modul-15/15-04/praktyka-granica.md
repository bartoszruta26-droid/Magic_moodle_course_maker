# 15.4. Pracownia pojęciowa: awaria transmisji, stan i granica usługi

> Ćwiczenie samodzielne, nieoceniane, związane z punktem „Awaria transmisji” w zarysie modułu 15.4. Nie jest pełną lekcją o ścieżce reakcji w telemedycynie. Nie zastępuje instrukcji, konsultacji ani recenzji specjalisty.

## 🧭 Cel i granice

Rozróżniamy trzy znaczenia słowa „awaria”, które w potocznym języku bywają wymienne: przyczynę odchylenia, niepoprawny stan wewnątrz umownej struktury oraz odstępstwo usługi od uzgodnionego opisu na jej granicy. Przedmiotem nauki jest czytanie i precyzyjne opisywanie **gotowych fikcyjnych zapisów**, nie rzeczywista transmisja. Wszystkie występujące poniżej karty, skrzynki i kolorowe symbole są wymyślonymi elementami papierowej wystawy. Nie są urządzeniami, programami, siecią, wiadomościami pacjentów ani modelami ich danych. Nie przeprowadzamy połączeń, pomiarów, rozpoznawania przyczyn usterek, prób, napraw czy reakcji na rzeczywistą awarię. Nie określamy priorytetów klinicznych ani ścieżek postępowania w telekonsultacji. Nie pojawia się żadna rada dotycząca zdrowia. Przed rzeczywistym wykorzystaniem dydaktycznym potrzebna jest recenzja specjalisty.

## 1. Fundament pojęciowy

W klasycznej taksonomii Avižienisa, Lapriego, Randella i Landwehra (2004, sekcja 2.2) terminy *fault*, *error* i *failure* mają różne funkcje. W tej lekcji stosujemy autorskie polskie nazwy P, S, U, które nie pretendują do bycia terminologią normatywną.

| Symbol | Znaczenie w pracowni | Co pozwala powiedzieć? | Czego sam zapis nie rozstrzyga? |
|---|---|---|---|
| P — przyczyna (*fault*) | postulowana lub wskazana przyczyna niepoprawnego stanu | w opisie występuje czynnik, któremu przypisano powstanie błędu | czy czynnik rzeczywiście był aktywny w danej scenie |
| S — stan (*error*) | wewnętrzna niezgodność stanu, która może prowadzić do odstępstwa usługi | stan odróżnia się od tego, jaki opisano jako poprawny | czy niezgodność dotarła do granicy usługi |
| U — odstępstwo usługi (*failure*) | wydarzenie, w którym usługa na określonej granicy przestaje odpowiadać uzgodnionemu zachowaniu | różnica jest określona na poziomie tego, co ma być dostępne odbiorcy | jaka była przyczyna ani ile ich było |
| ? — nieustalone | brakuje informacji potrzebnej do przypisania pojęcia | obowiązuje ograniczenie wniosku | nie oznacza braku P, S lub U |

Zwykle mówimy o przyczynie, błędnym stanie i odstępstwie, ale to nie jest nieuchronna sekwencja. P może pozostać uśpione, a S nie musi przełożyć się na U. Wystąpienie U jest odmienne od obserwacji U przez konkretną osobę. W modelu papierowym znamy z góry opis tego, co wystąpiło na granicy, nawet jeśli w ilustracji żadna postać tego nie zauważyła. W praktyce rzeczywista wiedza o zdarzeniach bywa ograniczona; nie uczymy tu sposobów pozyskiwania takich danych. Nie twierdzimy również, że sam błąd wewnętrzny pozwala ocenić bezpieczeństwo czegokolwiek.

### Granica i umowa

Wyraz „poprawny” jest relacyjny: potrzebuje wskazania, co jest przedmiotem porównania. Na wystawie kart umowa może obiecywać kolejność symboli X, Y, Z albo tylko ich obecność. Jeżeli obiecana jest wyłącznie obecność trzech symboli, zamiana pierwszych dwóch nie narusza tej części umowy. Jeżeli kolejność jest elementem umowy, identyczny układ już jej nie spełnia. Nie zmieniamy umowy w trakcie oceny. Rozbieżność opisujemy w odniesieniu do jednej, jawnie podanej funkcji.

Ustalenie granicy ma podstawowe znaczenie. W ogólnej taksonomii zdarzenie niepoprawnej usługi jednego elementu może wystąpić jako przyczyna błędnego stanu drugiego. To nie sprzeczność: zdania dotyczą dwóch odmiennych obiektów. Nie wolno jednak przenosić tej klasyfikacji automatycznie z części na całość. W naszym ćwiczeniu nie modelujemy prawdziwych architektur połączeń ani zależności medycznych. Rozpatrujemy wyłącznie gotowe opowiadania o papierowej wystawie.

![Cztery plansze: przyczyna w opisie, niezgodny stan, granica usługi, nieustalone.](mapa.svg)

~~~mermaid
flowchart LR
 P["📦 P: przyczyna opisana"] -->|"może się ujawnić"| S["🟨 S: stan niezgodny"]
 S -->|"może przekroczyć granicę"| U["🚪 U: odstępstwo usługi"]
 P -.-> X["❔ brak wystarczającego opisu"]
 S -.-> X
 U -.-> X
~~~

Alternatywa tekstowa: P i S mogą wystąpić bez U; za każdym razem warto odróżnić występowanie zdarzenia od zakresu dostępnej wiedzy. Strzałki nie oznaczają pewnego następstwa. Jest to mapa pojęć, nie działający schemat techniczny.

### 📚 Słownik

- **Granica usługi:** umowna krawędź między opisywaną funkcją a jej odbiorcą w modelu.
- **Umowa usługi:** wcześniejszy opis tego, co na krawędzi ma być dostępne; w przykładach wyłącznie konwencja wystawy.
- **Stan wewnętrzny:** opis zawartości wewnętrznej koperty, odróżniony od jawnej okładki.
- **Przyczyna postulowana:** czynnik wymieniony jako możliwy powód, ale jeszcze nierozstrzygnięty w opowieści.
- **Niezgodność:** relacja między konkretnym zapisem i jego wcześniej podanym wzorcem.
- **Nieustalone:** informacja nie zawiera podstaw do rozstrzygnięcia; nie jest liczbą ani klasą zdarzenia.

## 2. Rozwiązany przykład

Katalog wystawy ma dwie papierowe warstwy: kopertę wewnętrzną i widoczną tablicę. Autor scenariusza podaje umowę: na zewnętrznej tablicy musi widnieć słowo KOT; w środku powinien znajdować się symbol koła. W scenie A autor zaznacza: „W środku znajduje się trójkąt zamiast koła, a tablica zawiera KOT. Przyczyny nie podano.” W scenie B: „W środku znajduje się koło, a na tablicy zamiast KOT jest LAS. Przyczyny nie podano.” W scenie C: „Kartę przyczyny oznaczono jako możliwe pomieszanie symboli, lecz zarówno środek, jak i tablica odpowiadają opisowi.” 

W scenie A zapis o środku spełnia S, natomiast obserwacja zewnętrzna nie wskazuje na U względem podanej umowy. P pozostaje nieustalone. W scenie B wystąpiło U; opisana koperta nie wykazuje S, ale nie znamy stanu wszystkich hipotetycznych części, więc nie wykluczamy wewnętrznej niezgodności poza tym polem. Nie ustalamy P. W scenie C wpis o możliwej przyczynie nie jest dowodem aktywnego P; oba opisane stany są zgodne. Rozwiązanie nie wymaga wymyślania, jak powstało zdarzenie. Wymaga jedynie oddzielenia poziomów i ograniczenia tezy.

Zwięzła forma notatki: „Na granicy tablicy scena B nie odpowiada umowie KOT. Wnętrze opisano jako zgodne w zakresie koła. Przyczyna nieustalona.” Zdanie „wnętrze na pewno nie miało błędów” byłoby silniejsze od danych w tekście. Zdanie „nie ma awarii, ponieważ środek jest zgodny” pomija granicę usługi. Tak właśnie różni się poprawna analiza opisu od intuicyjnego użycia jednego słowa „awaria”.

## 3. Sześć stacji praktycznych

Przygotuj tylko kartkę i ołówek albo przeczytaj zadania i zapisz odpowiedzi tekstowo. Nie potrzeba żadnego sprzętu. W każdej stacji zachowaj symbole P, S, U, ? oraz dopisz krótki argument. Nie proponuj przyczyn, których nie zawiera scenariusz, ani metod ich ustalania. Ustalenie jawnego zakresu i odpowiedni kontrprzykład są ważniejsze niż liczba przypisanych etykiet.

### Stacja I — trzy pola bez automatycznego następstwa

Umowa wystawy: wewnętrzna karta ma zawierać kwadrat, a zewnętrzna okładka napis ZŁOTO. Autor scenariusza podał następujące całkowicie fikcyjne opisy.

| Karta | Przyczyna według scenarzysty | Wewnętrzny symbol | Okładka |
|---|---|---|---|
| A | brak informacji | kwadrat | ZŁOTO |
| B | etykieta „możliwe pomieszanie”, brak dowodu aktywności | kwadrat | ZŁOTO |
| C | wskazany czynnik Q spowodował pomieszanie symbolu | gwiazda | ZŁOTO |
| D | brak informacji | gwiazda | ZŁOTO |
| E | brak informacji | kwadrat | SREBRO |
| F | wskazany czynnik R spowodował pomieszanie symbolu | trójkąt | SREBRO |
| G | brak informacji | nieopisany | nieopisany |

1. Uzupełnij osobną tabelę trzema kolumnami P, S, U; w każdej wybierz „w opisie tak”, „w zakresie pola nie” lub „nieustalone”.
2. Porównaj C z D: co możesz powiedzieć o S i U, a co odróżnia P?
3. Porównaj C z F. Czy znajomość wpisu przyczyny wystarcza do ustalenia, czy doszło do odstępstwa usługi?
4. Rozważ G i A: nie nazywaj obu „bezbłędnymi”, tylko wyjaśnij różnicę w zakresie informacji.
5. Ułóż dwa zdania: pierwsze o dokładnym zakresie wniosku dla E, drugie o tym, czego karta nie pozwala ustalić.

Cel stacji nie polega na przewidywaniu scenariusza. Dobry wynik pokazuje, że wpis o przyczynie, stan opisanej koperty i treść okładki są odmiennymi osiami opisu. Żadna tabela nie jest danymi z prawdziwego systemu.

### Stacja II — jedna karta, dwie umowy

W kartonie widoczne są trzy litery Y, X, Z. W umowie A wymagano dokładnie X, Y, Z w tej kolejności. W umowie B wymagano obecności dokładnie jednego X, jednego Y i jednego Z, bez wymogu dotyczącego ich kolejności. Wewnętrzny wzorzec nie został podany.

| Widok | Notatka |
|---|---|
| Y, X, Z | trzy litery, wszystkie różne |
| X, Y, Z | wzorzec z umowy A |
| X, X, Z | brak jednej litery |
| Z, Y, X | odwrócona kolejność |
| X, Y, Z, Z | nadmiar jednego znaku |

Rozpatrz każdy widok najpierw względem A, a potem względem B. Wpisz U tylko wtedy, kiedy treść widoku rzeczywiście narusza wskazaną umowę. Narysuj tabelę dwóch kolumn zamiast próbować znaleźć jedną „prawdziwą” odpowiedź dla karty. Wyjaśnij, dlaczego identyczny widok w pierwszym i czwartym wierszu może otrzymać różną klasyfikację, zależnie od funkcji.

Czy wiersz drugi pozwala wywnioskować poprawność nieopisanego wnętrza? Czy wiersz trzeci informuje o P? Odpowiedz na oba pytania osobnymi zdaniami. Na koniec zaproponuj trzecią **czysto literacką** umowę, w której widok X, Y, Z, Z spełnia wymaganie, ale X, X, Z nie. Możesz określić wyłącznie zasady wystawienia papierowych liter, nie zasady rzeczywistej usługi. Podaj, co zmieniła umowa i czego wciąż nie ustalasz o wnętrzu.

### Stacja III — granica części i całości

Opublikowana historia zawiera dwa wymyślone katalogi A i B. A ma obiecaną tablicę z literą M. B ma obiecaną końcową tablicę z literą N. Autor scenariusza podaje cztery zakończenia, z których każde jest osobnym światem fikcyjnym.

- W I tablica A pokazuje L zamiast M, autor przypisał temu stan B oznaczony jako S; końcowa tablica B mimo to pokazuje N.
- W II tablica A pokazuje L, autor przypisał temu stan B oznaczony jako S, a końcowa tablica B pokazuje O.
- W III tablica A pokazuje M, opisany stan B jest zgodny z własnym wzorcem; końcowa tablica pokazuje O, a przyczyny nie znamy.
- W IV tablica A jest nieopisana, stan B nieopisany, końcowa tablica pokazuje N.

Na papierze stwórz dwa wiersze dla każdego świata: „granica A” i „granica B”. Wypełnij pola P, S, U wyłącznie w zakresie informacji sceny. Nie opisuj fizycznego przekazu między katalogami. Katalogi są metaforą logiczną z ustalonymi przez autora danymi.

Wyjaśnij, dlaczego w świecie I U dla A nie jest równoznaczne z U dla B. W świecie II sformułuj dwa osobne argumenty dla dwóch odstępstw. W świecie III powstrzymaj się od dopisania odpowiedzialności A tylko dlatego, że wystąpił błąd na końcu. W świecie IV omów ograniczenie wniosku dotyczącego A. Zaproponuj zwięzły opis B, używając słów „względem swojej umowy”. 

Na koniec oceń zdanie „każdy błąd w jednej części oznacza awarię całej wystawy”. Podaj najprostszy kontrprzykład spośród gotowych światów. To zadanie uczy precyzji zakresu, a nie projektowania części, mechanizmów czy napraw.

### Stacja IV — karta przyczyny potwierdzona a hipoteza

Opis literacki mówi, że zewnętrzny napis miał brzmieć RZEKA. W czterech wersjach opowieści napis brzmi LAS. Różnią się jedynie zdaniem dodatkowym:

- A: autor wskazuje czynnik T jako przyczynę niezgodnego stanu wewnętrznej karty.
- B: autor notuje, że „być może T jest przyczyną”, i nie opisuje stanu wewnętrznego.
- C: autor stwierdza, że wewnętrzna karta jest zgodna, ale nie podaje przyczyny.
- D: autor nie podaje ani przyczyny, ani zawartości karty.

Dla każdej wersji sformułuj notatkę o trzech faktach: zewnętrzny wynik, stan opisanej karty, zakres rozstrzygnięcia przyczyny. Użyj innego sformułowania dla przyczyny potwierdzonej w fikcyjnym scenariuszu i dla hipotezy. Nie wolno Ci ustanowić niepodanej przyczyny na podstawie samego słowa LAS. 

Porównaj A i B: czy identyczna treść zewnętrzna oraz to samo wymienione słowo T dają równą wiedzę o P? Porównaj C i D: czy określenie „nieopisany stan” jest takie samo jak „stan zgodny we wskazanym polu”? Podaj kontrprzykłady z gotowego materiału. Zapisz krótki opis wspólnej cechy wszystkich czterech kart oraz dwóch odmienności. Pozwoli to uniknąć utożsamiania przyczyny z widzialnym wynikiem sceny.

### Stacja V — odstępstwo a zauważenie odstępstwa

Wszystkie plansze mają umowę: na zewnętrznej okładce ma widnieć znak A. Animator wystawy zapisał następujące zdania.

| Świat fikcyjny | Treść okładki według autora | Ktoś w fabule zauważył różnicę |
|---|---|---|
| K | A | nie |
| L | B | nie |
| M | B | tak |
| N | nieopisany | nieopisany |
| O | A | ktoś uważał, że był tam B |

Przepisz kolumny „U według podanego opisu” oraz „wiedza postaci w fabule”. Nie wprowadzaj rzeczywistych obserwatorów ani testów pamięci. Rozważ L oraz M: czy zdarzenie jest identyczne względem umowy, chociaż fabuła opisuje inną świadomość postaci? W O porównaj jawny opis autora z przekonaniem bohatera. Który element służy do określenia U w tym zadaniu i dlaczego?

Napisz zdanie, które nie utożsamia braku zauważenia z brakiem zdarzenia. W drugim zdaniu opisz, dlaczego dla N brakuje podstaw. W trzecim zaproponuj zmianę treści relacji jednej postaci bez zmiany okładki i pokaż, co pozostało takie samo. Różnicę między zdarzeniem i wiedzą o nim możesz wyjaśnić bez wprowadzania zasad wykrywania czegokolwiek.

### Stacja VI — biegły opis bez uzupełniania luk

Opracuj krótką notatkę redaktora na temat zamkniętego, fikcyjnego katalogu: umowa nadruku to K, stan wewnętrzny ma być niebieski. Scena pierwsza: wewnętrzny znak jest czerwony, na zewnątrz K; możliwy czynnik Z wymieniono bez rozstrzygnięcia. Scena druga: wewnętrzny znak jest nieopisany, na zewnątrz H; nie ma żadnej karty przyczyny. Scena trzecia: oba znaki są zgodne, ale opowieść nie informuje o innych stanach.

Zapisz po trzy zdania na scenę: osobno P, S i U. Następnie zamień trzy nieprecyzyjne tytuły „wszystko zepsute”, „nic się nie stało” i „ustalono przyczynę” na ograniczone, uzasadnione opisy jednej sceny. Jeśli żaden tytuł nie jest uzasadniony, wyjaśnij dlaczego. 

Zaprojektuj statyczną kartę podsumowania czterech pól: wzorzec zewnętrzny, zewnętrzny wynik, opis wnętrza, status przyczyny. Umieść osobno znak ? dla braku informacji. Uzupełnij kartę sceny drugiej i objaśnij w jednym zdaniu, czego nie można wywnioskować. 

Ostatni krok: porównaj swoje trzy notatki z rozwiązanym przykładem. Czy wszystkie klasyfikacje U odwołują się do umowy? Czy każde zdanie o P używa tylko informacji podanej w scenariuszu? Czy żadne z nich nie jest instrukcją czynności? Zapisz najważniejszą różnicę między precyzyjną analizą języka a próbą rozpoznawania awarii. 

## 4. Infografika i samosprawdzenie

[Oryginalny pakiet H5P](granica_uslugi.h5p) przedstawia cztery pola i cztery etapy ilustracji. Otwórz je, aby porównać opis przyczyny, stan, okładkę i zmianę granicy. Krótkie pytania mają feedback, a animacja wyłącznie porządkuje przejście między planszami; nie przedstawia rzeczywistej transmisji. Statyczna alternatywa w powyższej tabeli i w [kluczu](klucz-granica.md) zawiera wszystkie informacje potrzebne do wykonania zadania. Pakiet sprawdzono statycznie, nie importowano go do Moodle.

## 5. Źródła i ograniczenia

Podstawowa taksonomia pochodzi z pracy Avižienis, Laprie, Randell, Landwehr, *Basic Concepts and Taxonomy of Dependable and Secure Computing*, IEEE TDSC, 2004, DOI 10.1109/TDSC.2004.2, sekcja 2.2. [Rekord University of Maryland](https://drum.lib.umd.edu/items/6b297ffc-373b-404f-be3a-70cc849e21fd) i [autorski PDF](https://www.landwehr.org/2004-aviz-laprie-randell.pdf). Opisy, karty, ilustracje i pytania są własnymi adaptacjami dydaktycznymi; nie są cytatem technicznej procedury ani standardem telemedycznym. Dodatkowe źródła i media w [oddzielnej karcie](media-granica.md). Nie wyciągamy z definicji wskazówek postępowania w rzeczywistych problemach technicznych lub zdrowotnych.

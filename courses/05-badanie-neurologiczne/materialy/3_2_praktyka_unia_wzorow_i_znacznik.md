# 3.2 • 🧩 Unia wzorów i rozłączny znacznik: kiedy papierowa kompozycja zachowuje tożsamość
Samodzielna praktyka formująca związana z [tematem 3.2](../3_2_nerw_i_wechowy.md) jedynie w zakresie ogólnego rozróżnienia identyfikacji pojedynczej cechy i rozpoznawania składowych złożonego opisu. Materiał jest nieoceniany. Pracujemy na wymyślonych kartach wystawy z nadrukowanymi literami; nie przedstawiamy ani nie modelujemy prawdziwych zapachów, receptorów, organizmów, osób, próbek, aparatury, danych, wyników, procedur czy diagnoz. Nie wykonujemy żadnych rzeczywistych badań. Literom nie przypisuje się jednostek fizycznych. Rozważana własność jest dokładna dlatego, że sami definiujemy regułę gry; nie jest prawem działania układu biologicznego.

## Cel
Po przejściu czterech stacji potrafisz zestawić zbiór znaków pojedynczej karty, zbiór kart wybranych spośród jawnego katalogu oraz unię znaków tych kart. Potrafisz wykazać niejednoznaczność wyboru przez podanie dwóch różnych składów o tej samej unii. Nauczysz się odróżniać sytuację, kiedy wszystkie składy do dwóch kart mają różne unie, od silniejszego warunku istnienia znacznika każdej wyłączonej karty poza unią dowolnych dwóch pozostałych. Zrozumiesz, dlaczego wystarcza taki znacznik i dlaczego nie jest konieczny do samej jednoznaczności. Porównasz również brak widocznego miejsca z jednoznacznie widocznym pustym miejscem.

Przygotuj kartkę i tabelę. Wszystkie zadania mają rozwiązania w [osobnym kluczu](3_2_praktyka_unia_wzorow_i_znacznik_klucz.md). Przed sprawdzeniem zapisz własną argumentację. Najistotniejszym produktem jest przekonujące uzasadnienie, nie szybkość rozwiązania. Nie potrzeba żadnej aplikacji ani dodatkowego urządzenia. Można przepisać zbiory zamiast rysować. W każdym zadaniu wskazuj, który katalog przyjmujesz oraz czy wybór może być pusty, jednoelementowy lub dwuelementowy. Uzasadnienie ograniczone do wybranego przykładu nie wystarcza do ogólnego twierdzenia o całym katalogu.

## Teoria: co jest zachowane przy nałożeniu?
Każda karta należy do katalogu o określonej wersji i ma zbiór cech oznaczonych małymi literami. Przykładowo karta X zawiera a oraz b, ale karta Y zawiera tylko b. Wielkie litery są nazwami kart, małe są nazwami znaków. Wybór kart może być pusty; karty nie powtarzają się w wyborze. Papierowy rejestr mozaiki wypisuje wszystkie znaki występujące przynajmniej na jednej wybranej karcie. Jest to unia zbiorów, a nie dodawanie liczby ich wystąpień. Jeżeli b znajduje się na dwóch kartach, to w rejestrze b nadal występuje jako jeden znak. Nie zapisano kolejności, liczby kopii ani położenia nadruków. Nie wolno ich potem traktować jako zaobserwowanych informacji.

Zapis U(S) oznacza unię znaków kart z wyboru S, U(∅) oznacza zbiór pusty. W szczególności U({X,Y}) zawiera a i b tak samo jak U({X}). Znajomość unii nie jest więc automatycznie znajomością wyboru. Na planszy mogą być wszystkie znaki X, a mimo to kartę X mogą zastępować inne karty. Jeżeli na widocznej części planszy brakuje znaku, który X na pewno zawiera, X nie mogła zostać użyta według jawnej reguły. To rozumowanie jest asymetryczne: pełne pokrycie znaków X nie potwierdza jeszcze obecności samej karty X. Wykluczenie wymaga pełnej informacji o danym miejscu oraz niezmienionej reguły.

Jednoznaczność na zbiorze wyborów o liczności do dwóch (nazywana tutaj rozdzielnością do dwóch) oznacza, że każda para różnych dozwolonych wyborów ma inną unię. Zauważ słowo "do": sprawdzamy pusty wybór, pojedyncze karty i wszystkie różne nieuporządkowane pary. Dla czterech kart jest to 1 + 4 + 6 = 11 możliwości. Jeżeli ograniczymy zadanie do dokładnie dwóch kart, otrzymamy odmienny zbiór dopuszczalny. Własność wykazana dla dokładnie dwóch kart nie mówi automatycznie nic o pojedynczej karcie. W przeciwnym kierunku rozdzielność do dwóch zapewnia także rozdzielność dokładnie dwóch.

Silniejsza własność, nazywana niepokrywalnością do dwóch (ang. 2-disjunctness), wymaga dla każdej karty X i każdego zbioru S do dwóch kart bez X, by na X pozostał przynajmniej jeden znak nieobecny na S. Nazwijmy go świadkiem niepokrycia. Nie musi to być znak występujący wyłącznie na X w całym katalogu: dla różnych wyborów przeciwnych świadek może być inny. Prywatny znak całego katalogu jest prostym wystarczającym rozwiązaniem, ale nie jest konieczny. Aby sprawdzić właściwość, można zestawić wszystkie wymagane sytuacje bez zakładania wyniku z jednego przypadku.

Dowód wystarczalności: dla dwóch różnych wyborów S i T o liczności do dwóch istnieje karta X należąca do jednego, a nie do drugiego; w razie potrzeby zamieniamy nazwy S oraz T. Wybieramy X z S poza T. Jeżeli obowiązuje warunek niepokrycia, istnieje znak X nieobecny na T. Ten znak należy do U(S), ale nie należy do U(T). Unie różnią się. Dowód działa również wtedy, gdy jeden z wyborów jest pusty. Nie wymaga zachowania liczby powtórzeń ani kolejności. Odwrotność nie jest prawdziwa: można mieć wszystkie różne dozwolone unie, choć znaki którejś karty są pokryte unią dwóch innych. Przykład rozwiążemy w stacji B.

## Rozwiązany przykład W
Katalog W: X={a,b}, Y={b,c}, Z={a,c}. Wersja W1 dopuszcza do dwóch kart. Rejestr drukuje jedynie znaki występujące na przynajmniej jednej karcie. Osobny rejestr nie podaje, ile kart wybrano.

| Wybór | Unia |
|---|---|
| pusty | ∅ |
| X | ab |
| Y | bc |
| Z | ac |
| X,Y | abc |
| X,Z | abc |
| Y,Z | abc |

Wartość abc daje trzy zgodne wyjaśnienia. Żaden wybór jednoelementowy nie pasuje. Wiemy więc, że wybrano dwie karty, ale nie wiemy które. Gdy wiadomo tylko, że złożono dwie karty, nadal pozostają trzy możliwości. Zmienna liczba kart nie odpowiada tu za niejednoznaczność. Wszystkie pary są różne, lecz mają ten sam obraz. Nie da się wybrać rozwiązania przez policzenie znaków, ponieważ wszystkie trzy mają po trzy znaki. Jeśli ktoś uzna X za konieczną, kontrprzykładem jest Y,Z. Jeśli ktoś uzna Y za konieczną, kontrprzykładem jest X,Z. Jeśli ktoś uzna Z za konieczną, kontrprzykładem jest X,Y.

Katalog W2 różni się od W1 jedną zmianą: do X dodano znak d. X={a,b,d}, pozostali bez zmian. Pojedyncze unie to abd, bc i ac; pary to abcd, abcd i abc. Teraz rejestr abc wskazuje jedyną parę Y,Z, ale abcd pozostaje zgodne z X,Y oraz X,Z. Dodanie prywatnego znaku jednej karcie usuwa pewną kolizję, ale nie gwarantuje pozostałych. Rozwiązanie wymaga rozpatrzenia całej rodziny, nie samego wyniku W. W2 jest inną wersją katalogu; stary rejestr W1 nie staje się rejestrem W2 przez zmianę nazwy pliku.

![Cztery plansze: kolizja trzech par w W1, osobny znak d, odróżnianie kart za pomocą znaczników i brak widocznego miejsca.](3_2_praktyka_unia_wzorow_i_znacznik.svg)

```mermaid
flowchart TD
    A["Jawny katalog kart"] --> B["Dozwolony wybór S"]
    B --> C["Unia wszystkich znaków"]
    C --> D["Porównanie z możliwymi uniami"]
    D --> E["Jeden zgodny wybór"]
    D --> F["Kilka zgodnych wyborów"]
    D --> G["Brak zgodnego wyboru"]
```
Alternatywa: najpierw ustalamy wersję katalogu i dziedzinę wyborów. Obliczamy unię każdego dopuszczalnego wyboru. Porównujemy obserwację z otrzymanymi uniami. Zgodność jednego wyboru pozwala wnioskować jednoznacznie w tym modelu; kilka zgodnych wyborów wymaga zachowania niejednoznaczności; brak zgodnych wyborów oznacza niezgodność z przyjętymi przesłankami, a nie przyzwolenie na wymyślenie brakującej informacji.

## Stacja A. Katalog z wieloznaczną parą
W fikcyjnym katalogu A1 wszystkie znaki należą do alfabetu {a,b,c,d,e}. Karty P={a,b}, Q={b,c}, R={a,c}, S={d,e}. Wszystkie karty mają po dwa znaki, więc liczba znaków pojedynczej karty nie rozróżnia nazw. Wybrano do dwóch różnych kart. Wersja A2 będzie odmienna jedynie przez dodanie f do R, alfabet zaś zostanie jawnie rozszerzony. Nie łącz wyników wersji.

1. Wypisz jedenaście wyborów A1, w tym pusty, i każdą unię. Uporządkuj w tabeli według nazwy wyboru, nie według wyglądu unii. Następnie osobno zaznacz wiersze z identycznym obrazem. Wyjaśnij dlaczego napisanie tylko czterech pojedynczych kodów nie jest dowodem rozdzielności.
2. Dla rejestru abc wyznacz wszystkie zgodne wybory; oblicz ich liczbę oraz wskaż, które karty należą do każdego zgodnego wyboru. Czy można powiedzieć o obecności dokładnie jednej znanej karty? Oddziel to, co wiadomo o liczności wyboru, od wiedzy o nazwach.
3. Dla rejestru abde znajdź wszystkie możliwe składy. Zapisz argument o konieczności znaku d oraz porównaj możliwe karty drugie. Nie zakładaj, że obecność a automatycznie oznacza P; sprawdź także b.
4. W A2 sporządź ponownie tylko zmienione wiersze. W jakich składach zmieniła się unia? Czy teraz obraz abc ma jeden możliwy skład? Oceń także abcf: wypisz wszystkie pary, które go dają. Zapisz, dlaczego poprawa jednego obrazu nie jest globalną poprawą dla każdej unii.
5. Zaproponuj kartę z rejestrem acde i wyjaśnij różnicę między hipotezą "R wybrano" oraz jawnym wynikiem z A1. Co stanie się z tym samym rejestrem w A2? Wniosek opisz bez uznawania starszego rejestru za błędny tylko dlatego, że później zmieniono katalog.
6. Zapisz dwa zdania do katalogu wystawy: pierwsze stwierdza dokładnie, co wiadomo o abc w A1; drugie wyjaśnia, czego nie wiadomo, podając kontrprzykłady. Unikaj określenia "chyba P" bez dowodu; wszystkie trzy możliwe składy są zgodne z regułą i żadnemu nie przypisano prawdopodobieństwa.

## Stacja B. Rozdzielność i jej silniejszy warunek
Nowy katalog B1 ma trzy karty X={a,b}, Y={a,c}, Z={b,d}. Zauważ, że znaki X występują w innych kartach, ale Y ma c, a Z ma d. Można wybierać do dwóch kart. W B2 do X dodano e.

1. Sporządź siedem wierszy B1. Zaznacz, że każda unia jest inna. Wykaż brak niepokrywalności do dwóch przez wskazanie jednej karty oraz dwóch innych, których unia pokrywa całą kartę. Dlaczego ta obserwacja nie obala rozdzielności? Rozróżnij porównanie dozwolonych wyborów od porównania wyboru z dołączeniem trzeciej karty.
2. Na podstawie obrazu abcd wskaż możliwy skład w B1. Następnie rozszerz dziedzinę do trzech kart. Podaj dodatkowy skład o tym samym obrazie. Wytłumacz, jaki element deklaracji o dziedzinie przestał obowiązywać.
3. W B2 znajdź świadek niepokrycia dla każdej karty w odniesieniu do zbioru pozostałych dwóch. Wykorzystaj ten sam dowód także dla mniejszych wyborów. Zapisz uzasadnienie bez wypisywania wszystkich obrazów, ale nie pomijaj żadnej karty.
4. Porównaj B1 i B2 dla obserwacji abc. Czy zmiana katalogu zmienia zgodność tej obserwacji? Wskaż pierwotny skład oraz wyjaśnij, dlaczego teraz dodanie e wpływa na niego. Rozważ osobno abce. Nie dopisuj e do zanotowanej obserwacji.
5. Ustal, czy pokrycie X przez U({Y,Z}) wystarcza do wykazania braku rozdzielności dokładnie dwóch kart w B1. Jeśli nie, wyjaśnij, który porównywany wybór nie spełnia warunku. Następnie wskaż mechanizm, przez który pokrycie powoduje kolizję w dziedzinie do trzech.
6. Utwórz własny trzykartowy katalog z alfabetu a,b,c, w którym każda karta ma prywatny znak, oraz katalog z trzema różnymi kartami, lecz bez rozdzielności do dwóch. Dla pierwszego podaj świadków, dla drugiego dwa rzeczywiste składy o identycznym obrazie. Nie wystarczy narysować różnych pojedynczych kart.

## Stacja C. Świadek zależny od przeciwnego wyboru
Cztery karty tworzą rodzinę wszystkich trójelementowych gwiazd na sześciu znakach: A={ab,ac,ad}, B={ab,bc,bd}, C={ac,bc,cd}, D={ad,bd,cd}. Dwuliterowe oznaczenie, np. ab, jest w tej stacji jednym atomowym znakiem, nie dwiema literami. Każdy znak występuje dokładnie na dwóch kartach. Nie ma globalnie prywatnego znaku. Przyjmij wybory do dwóch kart.

1. Dla A i przeciwnych wyborów {B,C}, {B,D}, {C,D} wypisz po jednym świadku. Co się zmienia w jego nazwie? Dlaczego nie trzeba szukać znaku występującego tylko na A w całym katalogu?
2. Uogólnij rozumowanie z A na dowolną kartę. Wybór przeciwny ma do dwóch elementów, więc spośród trzech pozostałych zawsze przynajmniej jednej nie wybrano. Wskaż znak łączący X z niewybraną kartą. Uzasadnij, że ten znak nie wystąpi w unii przeciwnej. Nie używaj wcześniejszego dowodu rozdzielności jako dowodu niepokrywalności: zachowaj kolejność wnioskowania.
3. Oblicz U({A,B}) i U({C,D}). Którego atomowego znaku brakuje w każdej z tych unii? Czy pominięty znak jest wspólny dla obu wybranych kart? Opisz regułę, która rozpoznaje brakujący znak w parze, i sprawdź ją na U({A,C}).
4. Przeanalizuj obserwację {ab,ac,ad,bc,cd}. Wyeliminuj pary na podstawie brakującego bd. Wskaż jedyny zgodny skład. Podaj także dowód, że pojedyncza karta nie daje takiej unii. Twoje uzasadnienie nie powinno zakładać, że każde pięć znaków może pojawić się na planszy bez sprawdzenia katalogu.
5. Rozszerz dziedzinę do trzech kart i oblicz U({A,B,C}) oraz U({A,B,D}). Czy rodzina nadal jest rozdzielna do trzech? Ustal także, czy X=A ma świadka przeciw wszystkim pozostałym trzem. Wyjaśnij różnicę między własnością dla dwóch a własnością dla trzech, bez obwiniania samego rejestru.
6. Przedstaw koledze dwa odmienne dowody rozdzielności do dwóch: jeden przez niepokrywalność, drugi przez liczbę znaków pojedynczej karty i jedyny brakujący atomowy znak w parze. Porównaj zakres dowodów. Drugi korzysta ze szczególnej budowy tej rodziny; pierwszy działa dla każdej rodziny spełniającej warunek.

## Stacja D. Nieznane miejsce i konwencja odczytu
Katalog D1 jest równy B2: X={a,b,e}, Y={a,c}, Z={b,d}. Dziedzina do dwóch kart. Rejestr czasem podaje pełną obserwację, a czasem zaznacza miejsca, których nie zapisano. W tabeli znak ? oznacza brak informacji o obecności lub nieobecności, znak 0 oznacza jawny brak, znak 1 oznacza jawną obecność. Pozycje idą kolejno a,b,c,d,e. To wyłącznie konwencja papierowej łamigłówki.

| Rejestr | a | b | c | d | e |
|---|---:|---:|---:|---:|---:|
| D-A | 1 | 1 | 1 | 0 | 1 |
| D-B | 1 | 1 | 1 | 0 | ? |
| D-C | 1 | 1 | ? | ? | ? |
| D-D | 1 | 0 | 0 | 0 | 0 |

1. Dla każdego D-A i D-B wypisz wszystkie zgodne wybory. Rozważ, czy informacja o e rzeczywiście jest potrzebna do rozpoznania danego składu, jeśli zachowano informacje o pozostałych literach. Nie traktuj ? jako zera; porównuj tylko miejsca jawnie zapisane.
2. Dla D-C wyznacz wszystkie zgodne wybory i zaznacz, czy każda karta jest konieczna, możliwa czy wykluczona. Wyjaśnij, dlaczego prywatne znaczniki katalogu nie pomogą, jeśli właśnie ich nie zapisano. Zachowaj wszystkie rozwiązania dozwolone przez widoczne miejsca, nawet jeżeli jedno wydaje się bardziej intuicyjne.
3. Dla D-D sprawdź, czy istnieje choć jeden zgodny wybór. Podaj przyczynę niezgodności wprost: każda karta zawierająca a wymusza inny znak, którego zapis nie zawiera. Wniosek nie mówi, że należy usunąć znaki z kart, lecz że model i pełny rejestr nie mogą jednocześnie być poprawnym opisem tej samej łamigłówki.
4. Na podstawie D-C rozważ uzupełnienie jednego miejsca, np. c=1. Które składy pozostaną? Co wypadnie, gdy c=0? Ustal czy samo poznanie c zawsze rozwiązuje niejednoznaczność. Następnie znajdź przykład dwóch jawnych dodatkowych miejsc, które pozwolą jednoznacznie rozpoznać pewien skład. Nie twierdź, że taki sam zestaw zawsze wystarczy dla każdego możliwego wyniku.
5. W katalogu D2 zmień X na {a,b}, a Y,Z zachowaj; znak e nadal może być zapisany jako pozycja alfabetu. Przeanalizuj D-A oraz D-B na nowo. Zapisz, co rozstrzyga znajomość wersji, czego sam rejestr nie rozstrzyga i kiedy brak wartości e oznacza tylko brak zapisu. Nie przenoś właściwości D1 na D2.
6. Napisz komunikat końcowy dla fikcyjnej wystawy. Podaj wersję, dziedzinę, znane miejsca, listę zgodnych wyborów i zakres pewności. Rozróżnij "brak zgodnego wyboru" od "więcej niż jeden zgodny wybór", oraz "każdy zgodny wybór zawiera X" od "X występuje w przynajmniej jednym zgodnym wyborze". Ostatnie zdania mają różne znaczenie, choć bazują na tej samej tabeli.

## Samodzielna kontrola i H5P
Najpierw rozwiąż ćwiczenia bez klucza. Następnie porównaj [osobny klucz](3_2_praktyka_unia_wzorow_i_znacznik_klucz.md) i sprawdź [12 pytań samosprawdzenia](3_2_praktyka_unia_wzorow_i_znacznik_samosprawdzenie.gift). Nie ma punktów zaliczeniowych. Własny [pakiet H5P](../h5p/3_2_praktyka_unia_wzorow_i_znacznik.h5p) zawiera mapę z czterema hotspotami, cztery kolejne plansze, oryginalną czteroklatkową animację GIF oraz trzy pytania jednokrotnego wyboru z uzasadnieniami. Każdy etap ma opis tekstowy; nie trzeba polegać na kolorze ani animacji. W trybie papierowym użyj tabel i opisów. Format pakietu zweryfikowano statycznie na lokalnym wzorcu kursu, a nie przez import lub render Moodle.

## Źródła i materiały uzupełniające
Matematyczne pojęcia: [University at Buffalo, A Short Course on Algorithmic Group Testing, lecture 1](https://cse.buffalo.edu/~hungngo/classes/GT-Seminar/lectures/1.pdf), definicja rozdzielności; [University at Buffalo, Error Correcting Codes, lecture 28, 2010](https://cse.buffalo.edu/faculty/atri/courses/coding-theory/spr10/lectures/lect28.pdf), własność niepokrywania; [Illinois Institute of Technology, Introduction to group testing design matrices](https://www.iit.edu/events/introduction-group-testing-design-matrices), rozróżnienie dwóch własności. Korzystamy jedynie z abstrakcyjnych twierdzeń o rodzinach zbiorów. Żadne zastosowania techniczne ani dotyczące realnych próbek nie należą do ćwiczenia.

Publiczne linki pogłębiające matematykę, bez kopiowania nagrań:
- [Lecture 8, Video 2: Disjunct Matrices](https://www.youtube.com/watch?v=7-I2LshzDfk), Mary Wootters, 30.03.2021, angielski według metadanych.
- [Cover-free families of sets, their generalizations and applications](https://www.youtube.com/watch?v=nLEKehv-sWo), Grigory Kabatiansky (Skoltech), Combgeo Lab, 15.06.2020, tytuł i abstrakt angielski; język całego nagrania niepotwierdzony.
- [Teoría de Conjuntos MA-0320](https://www.youtube.com/watch?v=UWynI2VjmrM), Profe Césarmg, 17.08.2021, hiszpański, materiał Universidad de Costa Rica według tytułu.
Zweryfikowano publiczne tytuły, autorów/kanały i metadane; nie odtwarzano materiałów, nie potwierdzono licencji na reprodukcję. Linki mogą się zmienić. Grafiki i animacja w tym pakiecie są oryginalne, nie zawierają cudzych materiałów ani dźwięku.

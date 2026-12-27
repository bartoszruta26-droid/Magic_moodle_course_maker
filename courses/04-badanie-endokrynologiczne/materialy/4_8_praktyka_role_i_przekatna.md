# 4.8. Dwa miejsca, jedna para – ćwiczenie formujące 🧩

Samodzielny moduł nieoceniany, powiązany z tematem 4.8 kursu badania endokrynologicznego wyłącznie przez umiejętność poprawnego rozróżniania jednostki zestawienia i znaczenia oznaczeń. Nie jest to opis płodności ani rzeczywistego doboru. Wszystkie litery są umownymi etykietami papierowego katalogu fikcyjnych ornamentów. Nie ma materiału biologicznego, osób, wyników laboratoryjnych ani wskazówek klinicznych. Nie wykonujemy żadnego działania poza pisaniem symboli i analizowaniem gotowych kart. 

## Cel i instrukcja
Rozpoznasz, kiedy odwrócenie dwóch miejsc zachowuje tożsamość pary, kiedy zmienia zapis i kiedy nie zmienia nawet zapisu. Sporządzisz kompletną listę, rozdzielisz punkty stałe od par różnych, uzasadnisz liczbę klas i narysujesz kontrprzykład dla zbyt silnego wniosku. Zapisuj założenia przed obliczeniami. Nie potrzeba żadnego urządzenia: kartka, ołówek i tekst wersji dostępnej wystarczą. Zatrzymaj się przy każdej stacji, zanotuj własne rozwiązanie i dopiero potem przeczytaj [klucz](4_8_praktyka_role_i_przekatna_klucz.md). Korzystaj z [samosprawdzenia](4_8_praktyka_role_i_przekatna_samosprawdzenie.md) dowolnie, bez oceny i limitu czasu.

## Teoria: co jest jedna jednostką?
W fikcyjnym archiwum papierowych ornamentów istnieją trzy typy wzoru A, B i C. Rejestr pierwszego rodzaju opisuje dwie niezależne rubryki: wzór po lewej i wzór po prawej. Oba miejsca mają niezamienne role. Wpis AB mówi co innego niż BA. Rejestr drugiego rodzaju opisuje jedynie zestaw dwóch typów, nie pamiętając położenia. Tu AB i BA należą do jednej klasy, ale AA to nie to samo co A: druga litera jest istotna dla liczby elementów. Mówimy o parze nieuporządkowanej z dozwolonym powtórzeniem, nie o zwykłym zbiorze dwóch różnych elementów.

Zamiana miejsc jest przekształceniem, które zastosowane dwa razy daje początkowy zapis. Dla A i B różniących się od siebie tworzy dwuelementową klasę AB, BA. Dla AA działa jak tożsamość: AA pozostaje AA. To punkt stały. Przekątna tabeli zawiera właśnie takie pary, o ile powtórzenia są dopuszczalne. Wszystkie pozostałe pola występują w lustrzanych parach. Nie jest to reguła o fizycznej symetrii ornamentu, lecz o znaczeniu zapisu określonym w zadaniu.

Jeżeli n różnych typów może niezależnie zajmować każde miejsce, uporządkowanych zapisów jest n × n. Na przekątnej znajduje się n punktów stałych. Pozostałe n × (n−1) pól tworzą dwuosobowe klasy, więc rejestr nieuporządkowany ma n + n × (n−1)/2 pozycji. Gdy obowiązuje zakaz powtórzenia, przekątna znika i liczba pozycji wynosi n × (n−1)/2. Dzielimy tylko część, w której każde zestawienie rzeczywiście ma dwa różne zapisy. W liczbach nie ma prawdopodobieństwa: nie ustalono żadnego losowania ani częstości.

Kolejny warunek: lista dopuszczalnych zapisów musi być domknięta względem zamiany, aby można było interpretować każdy pozaprzekątniowy zapis jako część obecnej pary lustrzanej. Jeżeli jedno miejsce ma odmienną listę dozwolonych typów, nie wolno dopisywać brakującego odbicia. Można nadal opisać zestawy nieuporządkowane, które rzeczywiście występują, ale trzeba je wyprowadzić z istniejących zapisów. Zmiana konwencji opisu nie zmienia sama z siebie zestawu dostępnych wpisów.

## Przykład rozwiązany 🗂️
Katalog K ma typy R, S, T. W każdym miejscu wolno użyć każdego typu, także powtórzyć typ. Sporządź listę wszystkich wpisów.

| Miejsce pierwsze / drugie | R | S | T |
|---|---|---|---|
| R | RR | RS | RT |
| S | SR | SS | ST |
| T | TR | TS | TT |

W rejestrze oznaczonych miejsc jest dziewięć wpisów. Jeżeli zrezygnujemy z rozróżnienia miejsc, pozostają klasy RR, SS, TT, RS/SR, RT/TR, ST/TS. To sześć jednostek: trzy pojedyncze klasy przekątniowe i trzy lustrzane klasy dwuelementowe. Przykład ma pełną listę, nie jest próbką. Zapis „9 podzielone przez 2” dałby 4,5 i już brak całkowitości jest sygnałem błędu. Ważniejsze jest jednak uzasadnienie: przekątna nie ma drugiego wpisu. Przy zakazie powtórzeń pozostałoby sześć uporządkowanych wpisów i trzy klasy.

Kiedy katalog podaje tylko klasę RS, można stwierdzić obecność R i S, ale nie odtworzyć, który ornament zajmował pierwszą rubrykę. Przy RR odwrócenie nie tworzy drugiej możliwości, nawet jeżeli dwa miejsca istniały. Utrata informacji zależy od klasy, a nie od samego faktu skrócenia zapisu.

![Cztery kroki: tabela par, przekątna, odbicia, klasy](4_8_praktyka_role_i_przekatna.svg)

[Interaktywny materiał H5P](../h5p/4_8_praktyka_role_i_przekatna.h5p) przewiduje odkrywanie czterech kart oraz odpowiedzi z informacją zwrotną. Alternatywa tekstowa: najpierw dziewięć pól tabeli, potem trzy pola przekątnej RR, SS, TT, następnie pozostałe sześć pól w parach i końcowy zapis sześciu klas. Odsłanianie jest opcjonalne: wszystkie informacje są dostępne bez animacji. Nie potwierdzono renderu w Moodle.

```mermaid
flowchart TD
 A["Zapis dwóch nazw"] --> B{"Znaczenie miejsc?"}
 B -->|"różne role"| C["Zachowaj uporządkowany wpis"]
 B -->|"zamienne pozycje"| D{"Jednakowe nazwy?"}
 D -->|"tak"| E["Punkt stały: pojedyncza klasa"]
 D -->|"nie"| F["Odbicie: jedna klasa dwóch zapisów, jeśli oba dostępne"]
```

Alternatywa: najpierw ustal znaczenie miejsc. Jeżeli mają role, nie redukuj wpisu. Jeżeli miejsca są zamienne, odrębnie potraktuj przekątną i pary lustrzane, pamiętając o dostępności obu odbić.

## Stacje praktyczne

### 1. Dwie wersje tego samego katalogu
Archiwum fikcyjnych ornamentów używa czterech typów A, B, C, D. Formularz P rozpoznaje miejsce pierwsze i drugie, formularz Q jedynie zestaw dwóch typów. Powtórzenie jest dopuszczalne w obu. Narysuj tabelę czterech wierszy i czterech kolumn. Zapisz wszystkie pola, zaznacz przekątną symbolem kółka, pozostałe pola połącz w pary przy pomocy liter albo opisz ich wspólne klasy pod tabelą. Nie polegaj wyłącznie na kolorze.

Policz liczbę wpisów P i liczbę klas Q. Podaj pełną listę klas Q, a nie tylko wynik ze wzoru. Następnie usuń przekątną i zapisz, które klasy zniknęły. Czy liczba klas pozostałych po zakazie powtórzeń jest równa połowie pierwotnej liczby P? Uzasadnij bez odwoływania się do mechanicznego przepisu. Na końcu napisz zdanie, które dobrze opisuje różnicę między archiwum listowym a archiwum zestawów, bez sugestii, że jedno zawiera więcej rzeczywistych ornamentów.

### 2. Dwie nazwy rodzajów, trzy fizyczne karty papierowe
W katalogu R znajdują się papierowe karty z indywidualnymi identyfikatorami a1, a2, b1. Pierwsze dwie należą do typu A, trzecia do typu B. Dwa miejsca obsadzane są dwiema różnymi kartami, a żadna karta nie może być użyta dwukrotnie. Rozdziel identyfikator i nazwę typu. Sporządź listę wszystkich uporządkowanych par kart i klas nieuporządkowanych identyfikatorów. Osobno przepisz ich opisy jako pary samych typów.

Czy AA jest możliwe, mimo ograniczenia „bez ponownego użycia karty”? Czy BB jest możliwe? Ile różnych klas typów udaje się uzyskać? Podaj przykład dwóch różnych klas identyfikatorów, które dają tę samą klasę typów. Wytłumacz, dlaczego liczba etykiet typów nie wystarcza do ustalenia liczby możliwych zapisów kart. Wyobraź sobie, że odczytano raport z dwiema literami AB i niczym więcej. Wypisz wszystkie klasy identyfikatorów zgodne z tym raportem. W prostym komunikacie do fikcyjnego archiwisty oddziel wniosek pewny od identyfikacji, której nie udało się uzyskać.

### 3. Role ograniczają dostępność
W nowym formularzu pierwsze miejsce może zawierać tylko A lub B, drugie tylko B lub C. Powtórzenie B jest dopuszczalne. Sporządź wszystkie uporządkowane wpisy. Utwórz ich klasy po pominięciu informacji o miejscach. Dla każdej klasy zanotuj liczbę dostępnych uporządkowanych reprezentantów w tym konkretnym formularzu. Zaznacz różnicę między brakiem odbicia AB w postaci BA z powodu ograniczeń katalogu a punktem stałym BB, którego odbicie jest tym samym wpisem.

Napisz, dlaczego nie wolno użyć wzoru dla pełnej tablicy trzech typów. Następnie wyobraź sobie drugi formularz, w którym oba miejsca mogą przyjmować A, B, C, a dozwolone są wyłącznie dokładnie te same klasy nieuporządkowane, które przed chwilą uzyskałeś. Wypisz nowe uporządkowane zapisy. Podaj, które reprezentanty dodano. Czy wynikowa liczba klas jest inna? Czy wynikowa liczba zapisów z rolami jest inna? Rozdziel odpowiedzi i nazwij założenie o zmianie konwencji.

### 4. Raport nie pozwala odtworzyć orientacji
Papierowy dziennik wystawy zawiera cztery wpisy z zachowaną kolejnością: AB, BA, AA, BC. Zrobiono skrót bez kolejności, w którym zachowano liczność wystąpień: AB dwukrotnie, AA raz, BC raz. Zapisz, ile jest klas, ile jest wpisów w dzienniku i ile różnych uporządkowanych zapisów widzieliśmy przed skróceniem. Te trzy liczby mogą być różne. 

Wyobraź sobie, że poprzedni dziennik zaginął, ale skrót zachowano. Podaj drugi możliwy dziennik o dokładnie takim samym skrócie, w którym AB występuje dwa razy w tej samej orientacji. Jakie informacje da się udowodnić na podstawie skrótu, a jakich już nie? Wyjaśnij różnicę pomiędzy klasą jako typem układu a liczbą obserwowanych wystąpień. Nie przeliczaj liczności klas automatycznie jako liczności dziennika. Napisz dwa zdania do opisu archiwalnego, jedno o danych zachowanych, jedno o utracie orientacji.

### 5. Niejednakowe klasy w niepełnym rejestrze
Archiwista otrzymał pięć ocalałych pól tabeli: AA, AB, BA, BC, CC. Nie wiadomo, czy pozostałe pola były kiedyś dopuszczalne, czy ich nie zapisano. Wypisz klasy obecnie udokumentowane oraz liczby reprezentantów, które są pewne. Dla BC podaj dwie różne hipotezy o całym rejestrze: jedna dopuszczała CB, druga nie. Nie rozstrzygaj między nimi bez dodatkowej karty.

Zaproponuj minimalną dodatkową informację, która rozstrzygnie dla klasy BC, czy zaginęło odbicie, czy reguła go wykluczała. Przygotuj tabelę z trzema kolumnami: wpis widoczny, klasa udokumentowana, status odbicia. Przy AA i CC zaznacz tożsamość po zamianie, nie „brak danych”. Uzasadnij, dlaczego kompletność źródła i symetria reguły są odrębnymi własnościami.

### 6. Zmiana katalogu, a nie tylko numeru
Porównaj katalog X z typami A, B, C oraz katalog Y z typami A, B, C, D. W obu miejsca są zamienne i dopuszcza się powtórzenia. Najpierw oblicz liczbę klas w X i Y. Następnie wypisz dokładnie nowe klasy zawierające D. Rozdziel DD od par DA, DB, DC. Porównaj liczbę nowych klas z liczbą nowych uporządkowanych pól; wskaż, dlaczego różnią się w określony sposób. 

Drugi scenariusz: D nie jest nowym typem, tylko alternatywną etykietą dla C. Napisz, jak zmieni się liczba klas typów po ujednoliceniu nazw. Podaj przykłady klas etykiet, które staną się jedną klasą typów. Zbuduj notę dla fikcyjnego katalogu: „zmiana liczby klas zależy od tego, czy D oznacza ...”. Na końcu przygotuj własny kontrprzykład pokazujący, że sama liczba napisów nie rozstrzyga liczby typów. To nie jest zadanie o częstościach biologicznych, wyłącznie rachunek na papierowych typach ornamentów.

## Źródła i dalsza nauka 📚
- [OpenStax, Algebra and Trigonometry 2e, §13.5 Counting Principles](https://openstax.org/books/algebra-and-trigonometry-2e/pages/13-5-counting-principles), EN, USA, podręcznik akademicki, zasady rozróżniania kolejności i kombinacji; stosujemy tylko pojęcie matematyczne, wszystkie przykłady są autorskie.
- [OpenStax, Contemporary Mathematics, §7.3 Combinations](https://openstax.org/books/contemporary-mathematics/pages/7-3-combinations), EN, USA. Uzupełnienie rozróżnienia wyboru i uporządkowania. 

Publiczne materiały wideo, sprawdzone metadane 27.12.2026 (bez pobierania lub odtwarzania; dostęp i licencja dalszego wykorzystania mogą być ograniczone; linki, nie kopie):
- [Khan Academy India – Using AND and OR | Permutations and Combinations](https://www.youtube.com/watch?v=EswVjS-KwLQ), Ashish Gupta, 18.02.2025, EN, Indie; porównanie konwencji powtórzeń.
- [UPV – Variaciones con repetición](https://www.youtube.com/watch?v=Ng3yENQCchI), Andrés Camacho García, 04.10.2017, ES, Hiszpania; uporządkowane warianty z powtórzeniem.
- [Marek Valášek – Kombinatorika - Kombinace s opakováním](https://www.youtube.com/watch?v=V2sLK9aGlac), 11.10.2017, CZ według metadanych, Czechy (język, afiliacja niepotwierdzona); wybory z powtórzeniem.

Grafika, animacja i karty ćwiczeń są autorskie, nie wykorzystują materiałów filmowych ani muzyki. Nie wyciągaj wniosków medycznych z żadnej liczby. Materiał wymaga odrębnego przeglądu dydaktycznego przed wdrożeniem w kursie.
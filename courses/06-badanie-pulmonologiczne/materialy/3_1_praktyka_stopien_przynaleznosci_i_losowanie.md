# 3.1 • 🎴 Stopień przynależności i losowanie: te same liczby, różne informacje

Samodzielna praktyka formująca związana z [tematem 3.1](../3_1_ocena_ogolna_pacjenta.md) wyłącznie w zakresie ogólnego rozumowania o nieprecyzyjnych określeniach i precyzyjnego odróżniania różnych rodzajów informacji. Materiał jest nieoceniany. Pracujemy na fikcyjnych papierowych znacznikach wystawy i jawnie umownych kategoriach L, C, R. Nie są to dane osób, objawy, stany zdrowia, kategorie kliniczne, badania, skale pacjenta, procedury czy zalecenia. Nie wykonujemy żadnych badań ani nie klasyfikujemy ludzi lub rzeczywistych obiektów. Wszystkie wartości, reguły i rozkłady losowania zostały wymyślone w celu rozwiązania matematycznej łamigłówki.

## Cele i sposób pracy

Po rozwiązaniu czterech stacji potrafisz odróżnić stopień przynależności elementu do jawnie zdefiniowanego zbioru rozmytego od prawdopodobieństwa zdarzenia w danym losowaniu. Obliczysz kilka stopni przynależności dla jednej karty i wyjaśnisz, dlaczego nie muszą sumować się do jedności. Rozpoznasz min i max jako umownie wybrane działania na funkcjach przynależności, a nie wzory do obliczania prawdopodobieństw. Przećwiczysz rozróżnianie informacji o samej karcie od rozkładu losowania, wpływu zmiany wersji słownika od zmiany liczby kopii, oraz zachowanie niejednoznaczności, gdy brakuje wartości.

Rozwiązania można przygotować na kartce, zapisując tabele lub ułamki. Nie potrzeba żadnego urządzenia, programu ani eksperymentu na prawdziwych materiałach. Użyj podanych tabel i reguł. Po samodzielnej pracy przeczytaj [osobny klucz](3_1_praktyka_stopien_przynaleznosci_i_losowanie_klucz.md). W każdym podpunkcie podpisz liczby: μ oznacza przynależność według słownika, P prawdopodobieństwo w fikcyjnym losowaniu, E oczekiwaną wartość jawnie określonej funkcji. Nie zastępuj nieznanego μ przez zero i nie wyciągaj wniosków o prawdziwych stanach. Żadna umowna kategoria w tym materiale nie jest klasyfikacją kliniczną.

## 1. Dwie różne konstrukcje matematyczne

W klasycznej teorii zbiorów element należy do zbioru albo do niego nie należy. Jeśli w fikcyjnej kolekcji X={A,B,C,D,E} zbiór S={A,B} ma określoną listę kart, to przynależność karty A jest prawdziwa w sensie tej listy, a karty E nie. Można to zapisać jako funkcję charakterystyczną, przypisującą 1 kartom z listy i 0 pozostałym. Jeśli wszystkie karty są widoczne i znamy listę, nie ma w tym żadnego losowania. Liczba 1 nie opisuje prawdopodobieństwa wyboru konkretnej karty.

W teorii zbiorów rozmytych, przedstawionej przez Lotfiego A. Zadeha w 1965 r., elementowi przypisujemy stopień przynależności w przedziale od 0 do 1. Jest to własność funkcji opisującej wybraną kategorię. Nie oznacza automatycznie stopnia pewności o prawdziwej własności elementu ani częstości jego występowania. Na przykład karta o symbolicznym indeksie x=1 może mieć przynależność μ_L(x)=3/4 do jednej umownej kategorii i μ_C(x)=1/2 do drugiej. Obie liczby są dokładnie znane, jeśli znamy słownik oraz indeks; nie wyrażają naszej niewiedzy o tym, jaka jest karta.

Prawdopodobieństwo należy do innej konstrukcji. Definiujemy zdarzenie, przestrzeń możliwych wyników i regułę losowania. Gdy losujemy jeden spośród pięciu różnych papierowych znaczników z równą szansą, P({A})=1/5. Jeżeli losowana karta może być A, B, C, D albo E i te możliwości są rozłączne i wyczerpują wszystkie wyniki, ich prawdopodobieństwa sumują się do 1. Nie trzeba jednak przypisywać wszystkim kategoriom tej samej karty takich prawdopodobieństw; nie są one rozłącznymi wynikami losowania. Dwie kategorie mogą mieć przynależność dodatnią dla jednej karty, a trzecia może też mieć wartość dodatnią. Suma trzech przynależności może być większa, mniejsza lub równa 1 zależnie od jawnie zadanego słownika.

Przykład: przyjmijmy z góry funkcje dla indeksu x∈{0,1,2,3,4}. Wszystkie liczby są bezjednostkowe. Kategoria L otrzymuje μ_L(x)=1−x/4, R otrzymuje μ_R(x)=x/4, a C otrzymuje μ_C(x)=1−|x−2|/2. Obie skrajne kategorie L i R zostały umownie wybrane jako dopełnienia, ale środkowa C została dodana niezależnie. Funkcje nie opisują żadnej właściwości biologicznej, nie stanowią warunków klinicznych.

### Min i max — jawnie przyjęta konwencja

Można zdefiniować nowy zbiór rozmyty jako przecięcie dwóch zbiorów, przypisując mu dla każdego x mniejszą z wartości funkcji: μ_{L∩C}(x)=min(μ_L(x),μ_C(x)). Analogicznie unia według przyjętej w zadaniu konwencji nadaje wartość maksymalną. Korzystamy z klasycznych działań min/max, nie z dowolnej innej definicji działań rozmytych. Nie są to obliczenia prawdopodobieństwa wspólnego lub alternatywnego zdarzenia. W losowaniu, gdy dwa zdarzenia są określone przez rozłączne lub wspólne wyniki, trzeba znać ich relację i rozkład prawdopodobieństwa. Wartość min nie jest ogólnym wzorem na P(A∩B). 

Na ustalonym zbiorze można dodatkowo zdefiniować dopełnienie jako 1−μ. Dla klasycznego zbioru o wartościach tylko 0 albo 1 przecięcie z dopełnieniem ma zawsze 0, unia z dopełnieniem zawsze 1. Przy wartościach pośrednich i konwencji min/max nie zachodzi to w ogólności. Na przykład μ=1/2 i 1−μ=1/2 mają min=1/2 i max=1/2. To właściwość jawnie zdefiniowanych operacji, nie sprzeczność i nie opis niepewności co do jakiejś rzeczywistej etykiety. 

## 2. Rozwiązany przykład W

Dla papierowej karty B o indeksie x=1 używamy funkcji L,C,R z teorii. 

| Kategoria | Stopień przynależności |
|---|---:|
| L | 3/4 |
| C | 1/2 |
| R | 1/4 |

Suma wynosi 3/2, a mimo to wszystkie trzy wartości są prawidłowe: każda określa stopień przynależności do odrębnej kategorii. Zgodnie z min/max μ_{L∩C}(1)=1/2 oraz μ_{L∪C}(1)=3/4. Jeżeli kartę B wyjęto z katalogu i leży już na stole, nie ma w obliczeniu żadnej losowej zmiennej. Wiemy, że jest to B. Stopień 3/4 nie oznacza, że w trzech spośród czterech obserwacji karta B będzie kartą L według jakiejś klasycznej listy.

W osobnej grze losujemy z pięciu znaczników A–E o indeksach 0–4 z równymi szansami. P(B)=1/5. Jeżeli pytamy o klasyczne zdarzenie S={A,B}, to P(S)=2/5. Jeśli natomiast pytamy o przeciętną wartość funkcji μ_L po losowaniu, obliczamy E[μ_L(X)]=(1+3/4+1/2+1/4+0)/5=1/2. To oczekiwana wartość przypisanej funkcji, nie automatycznie prawdopodobieństwo ostrej kategorii. Moglibyśmy umownie zdefiniować dodatkowe losowe zdarzenie powiązane z μ, ale wymagałoby to nowej reguły losowania; w tym zadaniu takiej reguły nie ma.

![Karta B ma przynależności L 3/4, C 1/2, R 1/4; min i max L,C; osobna urna pięciu kart daje P(B)=1/5.](3_1_praktyka_stopien_przynaleznosci_i_losowanie.svg)

```mermaid
flowchart TD
    A["Znana karta i wersja słownika"] --> M["Oblicz stopnie przynależności"]
    B["Zbiór wyników i reguła losowania"] --> P["Oblicz prawdopodobieństwo zdarzenia"]
    M --> C["Jawna konwencja min/max"]
    M --> E["E: średnia funkcji przy podanym rozkładzie"]
    P --> E
    C --> R["Nie utożsamiaj dwóch konstrukcji"]
    E --> R
```
Alternatywa: najpierw ustalamy, czy pytanie dotyczy znanej karty i słownika, czy zdarzenia losowego. Stopień przynależności obliczamy z funkcji, prawdopodobieństwo — z reguły losowania. Można obliczyć oczekiwaną wartość funkcji po losowaniu, o ile znany jest rozkład. Żaden wynik nie staje się automatycznie drugim tylko dlatego, że oba są liczbami z przedziału 0–1.

## 3. Stacja A — tabela, nakładanie i dopełnienie

Katalog A1 zawiera pięć różnych kart A–E o indeksach 0,1,2,3,4. Słownik L,C,R jest identyczny jak w teorii. Nie ma losowania; wszystkie karty są znane.

1. Wypełnij tabelę 5×3 stopni przynależności. Podaj dla każdej karty trzy wartości i ich sumę. Zaznacz, gdzie suma jest równa 1, gdzie większa od 1, i wyjaśnij dlaczego nie jest wymogiem normalizacja po kategoriach.
2. Oblicz dla każdego indeksu μ_{L∩R}=min(μ_L,μ_R) oraz μ_{L∪R}=max(μ_L,μ_R). Porównaj skrajne indeksy 0,4 oraz środkowy 2. Jak zachowują się przecięcie i unia dla funkcji dopełniających w przyjętej konwencji?
3. Oblicz μ_{L∩C} i μ_{L∪C} dla A, B i C. Wskaż kartę, dla której obie wartości są identyczne, jeśli istnieje wśród tych trzech. Jeżeli nie istnieje, opisz warunek równości min i max i wskaż, czy można go spełnić w innym jawnie zdefiniowanym katalogu.
4. Redaktor zastąpił wszystkie trójki przez ich znormalizowane udziały, dzieląc każdą wartość przez sumę tej trójki. Dla B oblicz trzy nowe wartości. Porównaj z pierwotnymi stopniami i wyjaśnij, dlaczego przedstawiają inną funkcję opisu, choć zachowują lokalny porządek liczb.
5. Przyjmij nowy zbiór klasyczny S={A,B}. Zapisz jego funkcję charakterystyczną dla pięciu kart. Oblicz przecięcie min i unię max z jego dopełnieniem dla każdej karty i porównaj z wynikami L,R. Ustal, w jakim szczególnym przypadku przyjęte działania rozmyte odtwarzają działania na zbiorach klasycznych.
6. Zapisz trzy różne zdania dla B: o μ_L(B), o μ_C(B) i o braku określonej reguły losowania. Nie używaj słowa "szansa" w pierwszych dwóch zdaniach. Wskaż, czy z tych wartości można obliczyć P(B).

## 4. Stacja B — losowanie i wartość funkcji

Kolekcja B1 zawiera po jednej karcie A–E o indeksach 0–4, wszystkie losowane z równą szansą. Kolekcja B2 zawiera trzy kopie karty A, jedną B, jedną C, jedną D i dwie E. Każda fizyczna kopia w tej fikcyjnej grze ma równą szansę wyboru. Nazwa karty i jej indeks decydują o stopniach przynależności, nie liczba kopii.

1. W B1 wylicz P({A}), P({B}) i P(S), gdzie S={A,B}. Porównaj P(B) z μ_L(B) i μ_C(B). Choć liczby mieszczą się między 0 i 1, odnoszą się do innych pytań.
2. W B2 wylicz prawdopodobieństwa wylosowania każdej z pięciu nazw. Wskaż P(S). Sprawdź, czy prawdopodobieństwa nazw sumują się do 1. Wyjaśnij, dlaczego kopie wpływają na rozkład losowania, ale nie na funkcje przynależności L,C,R.
3. Dla B1 wylicz E[μ_C(X)] oraz E[μ_R(X)], a dla B2 wylicz E[μ_L(X)]. Pokaż użyte wagi. Nie utożsamiaj oczekiwanej wartości funkcji z prawdopodobieństwem wybrania konkretnej karty.
4. W B2 oblicz P({A,B}) i porównaj z E[μ_L(X)]. Jeżeli liczby przypadkowo są takie same lub różne, wyjaśnij, co stanowi odrębność obu pojęć. Podaj zakres zdarzenia klasycznego, a osobno wszystkie wiersze z wartościami μ_L.
5. W B1 przyjmij zdarzenia S={A,B} oraz T={B,C}. Oblicz P(S∩T) i P(S∪T). Porównaj z min(P(S),P(T)) i max(P(S),P(T)). Wyjaśnij różnicę między działaniami na funkcjach przynależności a działaniami na zdarzeniach losowych. Nie przypisuj analogii praktycznego zastosowania.
6. Karta E ma μ_C(E)=0 w obu kolekcjach. Podaj P(E) w obu. Wyjaśnij, dlaczego zerowa przynależność do umownej kategorii C nie oznacza zerowego prawdopodobieństwa wylosowania E. Odwrotna sytuacja jest również możliwa: gdy E nie ma w urnie, jej prawdopodobieństwo wyboru jest zerowe, ale jako element jawnego słownika jej funkcja pozostaje określona.

## 5. Stacja C — zmiana słownika i nieznany indeks

Wersja słownika C1 to L,C,R z teorii. W C2 zmieniono jedynie kategorię C na C*: μ_C*(x)=1 dla każdego z pięciu indeksów. Są to umowne nazwy, nie stwierdzenia o rzeczywistych właściwościach. Kolekcja i rozkład losowania pozostają identyczne z B1.

1. Dla wszystkich pięciu kart oblicz μ_C* i porównaj z μ_C. Wskaż, gdzie wynik się zmienił, a gdzie pozostał taki sam. Czy zmiana funkcji musi oznaczać zmianę karty albo rozkładu losowania? Uzasadnij.
2. Dla B w obu wersjach oblicz sumę μ_L+μ_C+μ_R lub μ_L+μ_C*+μ_R. Wskaż, który składnik uległ zmianie i jakie są konsekwencje dla min/max L,C. Nie normalizuj tych wartości bez nowej deklaracji.
3. Wylicz E[μ_C(X)] w C1 i E[μ_C*(X)] w C2. Porównaj z P({B,C}) w obu wersjach. Zmieniło się przypisanie funkcji, nie zdarzenie określone przez nazwy ani rozkład losowania.
4. Nieznana karta Q ma indeks 1 albo 3, ale nie ma informacji o rozkładzie prawdopodobieństwa między tymi dwiema możliwościami. W C1 wypisz możliwe trójki μ_L, μ_C, μ_R dla obu indeksów. Czy μ_C jest tu jednoznaczne nawet bez znajomości x? Czy można powiedzieć to samo o μ_L?
5. Dla Q rozważ założenie dodatkowe, że indeks 1 i 3 mają równe szanse w umownym losowaniu. Oblicz oczekiwane μ_L i μ_R. Porównaj z możliwymi stopniami przynależności samej Q, rozróżniając średnią od każdej z wartości. Czy oczekiwanie musi odpowiadać pewnej rzeczywiście możliwej trójce?
6. Sporządź etykietę "wersja, znane informacje, możliwe wartości, ewentualny rozkład, zakres wniosku". Wypełnij dla Q bez danych o losowaniu. Nie przeliczaj nieznanego indeksu na 0,5 oraz nie prezentuj oczekiwanej wartości bez jawnego rozkładu.

## 6. Stacja D — klasyczny wybór z funkcji, granice informacji

Dla katalogu A1 zdefiniowano w ramach zabawy dwie klasyczne listy: U obejmuje karty o μ_C≥1/2, V obejmuje karty o μ_C>1/2. Te nierówności to jawna umowa matematyczna do budowy dwóch list, nie jakiekolwiek progi kliniczne lub ocena rzeczywistych właściwości. Wciąż nie wnioskujemy o człowieku, stanie zdrowia, objawie lub działaniu.

1. Wypisz listy U i V. Wskaż, co się stało z kartami o stopniu dokładnie 1/2. Porównaj przypisanie do klasycznej listy z pierwotną wartością funkcji i wyjaśnij, jaką informację tracimy przy zastąpieniu tabeli jedną etykietą 0/1.
2. Dla równomiernego losowania B1 oblicz P(U) i P(V). Dla B2 oblicz P(U) oraz P(V) według liczby kopii. Porównaj z oczekiwaną μ_C w B1. Uzasadnij, dlaczego prawdopodobieństwo danej ostrej listy zależy od reguły jej tworzenia.
3. Rozważ alternatywną funkcję C' z wartościami (0, 3/4, 1, 3/4, 0). Wyznacz listę według reguły U i według V. Wskaż, która jest taka sama jak w C1, a która nie. Wylicz E[μ_C'(X)] w B1 i porównaj z E[μ_C(X)].
4. Wyobraź sobie, że zachowano jedynie listę U, a tabela została utracona. Czy można odzyskać każdą wartość μ_C? Podaj dwa różne pełne słowniki zgodne z U na podstawie C1 i C'. Nie myl utraty informacji o funkcji z niepewnością samego losowania.
5. Zapis D zawiera μ_L(B)=3/4 i μ_C(B)=nieznane. Ustal zakres możliwych wartości min(μ_L,μ_C) oraz max(μ_L,μ_C), gdy wiemy jedynie, że nieznany stopień należy do [0,1]. Nie zakładaj losowego rozkładu μ_C i nie zastępuj go wartością 0.
6. Przygotuj krótkie sprawozdanie końcowe: jaka istnieje karta, jaka jest wersja funkcji, jaka reguła tworzenia listy, jakie zdarzenie losowe i czego brakuje. Wybierz przykład D5 lub D4. Odróżnij "nie można jednoznacznie ustalić stopnia" od "nieznane prawdopodobieństwo".

## 7. Samosprawdzenie i materiały

Skorzystaj z [osobnego klucza](3_1_praktyka_stopien_przynaleznosci_i_losowanie_klucz.md) i [12 pytań samosprawdzenia](3_1_praktyka_stopien_przynaleznosci_i_losowanie_samosprawdzenie.gift). Ćwiczenie nie jest oceniane. [Własny H5P](../h5p/3_1_praktyka_stopien_przynaleznosci_i_losowanie.h5p) zawiera mapę z czterema hotspotami, cztery fazy odsłaniania diagramu, oryginalną niemą animację GIF oraz trzy pytania jednokrotnego wyboru z uzasadnieniami. Alternatywa tekstowa zawiera te same odpowiedzi i relacje. Format zweryfikowano statycznie na lokalnym wzorcu kursu, bez importu do Moodle lub potwierdzenia renderu.

Źródła: [L.A. Zadeh, Fuzzy Sets, 1965](https://people.eecs.berkeley.edu/~pister/publications/FamousPapers/Zadeh65FuzzySets.pdf), definicja i konwencje min/max; [University of California, Berkeley, Theory of Fuzzy Sets](https://digicoll.lib.berkeley.edu/record/137114/files/ERL-m-77-1.pdf), odrębność rozmytości i losowości; [Universidade de Vigo, Conjuntos Difusos](https://ccia.esei.uvigo.es/docencia/MRA/0910/apuntes/LogicaDifusaMRA.pdf), hiszpańskojęzyczne wprowadzenie matematyczne. Korzystamy z abstrakcyjnych definicji, nie zastosowań technicznych lub medycznych.

Publiczne multimedia (tylko linki):
- [Membership function and normalized fuzzy set](https://www.youtube.com/watch?v=B38yfziksIY), Prof. S. Chakraverty, NIT Rourkela, Indie, 22.06.2016, angielski według metadanych.
- [Lecture 02: Introduction to Fuzzy Sets](https://www.youtube.com/watch?v=eELyd9zV47Q), NPTEL IIT Kharagpur, Indie, 6.05.2019, angielski.
- [Wywiad z Lotfim Zadehem](https://www.fbbva.es/multimedia/lotfi-zadeh-dialogo-hombre-maquina/), Fundación BBVA, Hiszpania, 22.01.2014 według powiązanego [nagrania YouTube](https://www.youtube.com/watch?v=DUsHLhn2f-8), hiszpańska strona i angielski tytuł filmu; kontekst historyczny.
Sprawdzono publiczne metadane, nie odtwarzano materiałów ani nie potwierdzono licencji pozwalającej na kopiowanie. Własne ilustracje są nieme; nie reprodukujemy filmów ani stosowanych w nich przykładów technicznych lub medycznych.

# 23.10. Telemedycyna — edukacyjna mapa czasu i miejsca

**Zakres i bezpieczeństwo.** Wąski brakujący cel teoretyczno-praktyczny: odróżnianie dwóch wymiarów opisu współdzielenia informacji według historycznej macierzy czasu i miejsca stosowanej w CSCW (Computer-Supported Cooperative Work). Lekcja nie uczy prowadzenia telemedycyny, wyboru formy opieki, obsługi systemów, wykonywania konsultacji ani dokumentowania danych pacjenta. Wszystkie przykłady to wymyślone karty ekspozycji figur, a oznaczenia A, B nie są danymi osób. Nie stosujemy rzeczywistych komunikatorów ani urządzeń. Nie ma decyzji medycznych, procedur, progów, rozpoznawania, oceny bezpieczeństwa usług ani porad prawnych. Przed wykorzystaniem w rzeczywistym nauczaniu wymagana recenzja specjalisty.

## 1. Cel dydaktyczny 🔎

Dwa pytania o zdarzenie informacyjne bywają błędnie sprowadzane do jednego: gdzie przebiega określona interakcja i kiedy odbywają się jej dwa składniki? Samo ustalenie, czy nie zachodzą w tym samym czasie, nie rozstrzyga, czy zachodzą w jednym miejscu. Analogicznie wspólne miejsce nie oznacza wspólnego czasu. Ćwiczenie umożliwia nazwanie każdej kombinacji na podstawie jawnego opisu fikcyjnych wymian jednej karty. Nie zajmujemy się skutecznością komunikacji, jej szybkością, dostępnością, dostępem do informacji ani wyborem kanału dla konkretnego przypadku.

Po lekcji uczestnik:

- oddzielnie odczytuje oznaczenia czasu i miejsca;
- identyfikuje parę składników, której dotyczy opis;
- rozpoznaje cztery pola macierzy;
- umie wskazać zmianę tylko jednego wymiaru;
- odróżnia nieokreślone pole od pola różnego;
- rozpoznaje, że jeden pakiet może mieć różnie opisane składniki;
- nie przypisuje klasy całemu pakietowi, gdy opisał tylko jeden fragment.

Do wykonania zadań wystarczy kartka, a odpowiedzi można zapisać słownie, bez odtwarzania diagramów.

## 2. Kontekst źródłowy

Robert Johansen w książce Groupware: Computer Support for Business Teams (1988, Free Press) jest jednym ze źródeł historycznej taksonomii pracy wspomaganej komputerowo. Artykuł Ellis, Gibbs i Rein, Groupware: Some Issues and Experiences (Communications of the ACM, 34(1), 1991, s. 39–58) przedstawia w rysunku 2 cztery kombinacje tego samego lub różnego czasu oraz tego samego lub różnego miejsca. Autorzy rozróżniają w macierzy sytuacje bezpośrednie i rozproszone oraz synchroniczne i asynchroniczne. Zaznaczają, że istnieją również inne wymiary, których prosta macierz nie ujmuje. Nie jest to więc kompletna teoria jakości współpracy i nie wolno jej traktować jako kryterium usług zdrowotnych.

W tym materiale macierz ma charakter historycznej i uproszczonej analogii dydaktycznej. Jej osie przenosimy na umowny świat wystawy, gdzie para składników opisu jest wskazana wcześniej. Dla każdej pary mamy dwa jawne atrybuty: miejsce P oraz turę T. P i T są jedynie znakami w tabeli, a nie lokalizacją komunikacji ani prawdziwym czasem. Tury nie są miarą długości, tempa ani opóźnienia. Dwa składniki w tej samej turze są w grze nazywane współczasowymi. Nie wnioskujemy na tej podstawie o istnieniu wspólnej interakcji. Związek między składnikami jest zawsze wskazywany odrębnie przez identyfikator pary.

| Miejsce składników | Taka sama tura | Różna tura |
|---|---|---|
| Takie samo miejsce | PP–TT: wspólne miejsce i czas w modelu | PP–TR: wspólne miejsce, różny czas |
| Różne miejsce | PR–TT: różne miejsca, wspólny czas | PR–TR: różne miejsca i czas |

Zachowanie tego samego miejsca i zmiana tury to przejście wzdłuż wiersza. Zachowanie tej samej tury i zmiana miejsca to przejście wzdłuż kolumny. Zmiana numeru tury jednej karty nie musi zmieniać jej miejsca; również zmiana miejsca nie musi oznaczać zmiany tury. Są to możliwe kombinacje definicji, nie twierdzenie o statystycznej niezależności obserwacji rzeczywistych.

Dodatkowo używamy znaku „?” dla wymiaru nieokreślonego. Jeśli nie wiemy, gdzie jest drugi składnik, nie mamy podstaw stwierdzić PR. Nie rozszerzamy macierzy o „piątą kategorię miejsca”; po prostu zaznaczamy niekompletność opisu. Wykonanie drugiego zapisu nie jest wymagane, gdy w zadaniu brakuje informacji. Równie ważna jest jawna para. Nawet jeśli wpisy K1 i K2 mają identyczne znaczniki, nie wiadomo, czy są składnikami tej samej wymiany. Pole klasy określamy tylko dla par zapisanych w tabeli. Równość atrybutów nie jest dowodem związku.

## 3. Rozwiązany przykład

Katalog wystawy zawiera dwa składniki A1 i A2 związane przez podany identyfikator R1. A1 ma miejsce X i turę 2, A2 ma miejsce X i turę 4. To dane umowne i wyłącznie ilustracyjne. R1 jest parą wskazaną w opisie, nie na podstawie wyliczonego podobieństwa.

| Para | Pierwsza karta | Druga karta | P | T | Klasa |
|---|---|---|---|---|---|
| R1 | X, 2 | X, 4 | PP | TR | PP–TR |
| R2 | X, 2 | Y, 2 | PR | TT | PR–TT |
| R3 | X, 2 | ?, 2 | ? | TT | ?–TT |

R1 jest przykładem wspólnego miejsca i różnej tury. Nie musimy znać długości tur. R2 pokazuje, że odmienne miejsce nie przesądza różnej tury. R3 nie daje informacji o drugim miejscu. Zatem nadal potrafimy określić T, a P pozostawiamy nieokreślone. Nie przypisujemy automatycznie R3 do pola PR–TT.

Jeżeli w hipotetycznej kopii R1 zmienimy jedynie miejsce drugiej karty z X na Y, tura 4 pozostanie różna od 2. Klasa zmieni się z PP–TR na PR–TR. Zmieniliśmy tylko jedną oś. Jeżeli zamiast tego pozostawimy obie karty w X, a turę drugiej zmienimy na 2, klasa stanie się PP–TT. Ten przykład nie dowodzi, że którakolwiek kombinacja jest preferowana lub bardziej efektywna. Pokazuje wyłącznie, jak odczytać klasy z zadanych informacji.

```mermaid
flowchart TD
 A["📄 Jawna para kart"] --> P["P: takie samo czy różne miejsce?"]
 A --> T["T: taka sama czy różna tura?"]
 P --> M["Mapa 2×2"]
 T --> M
 M --> G["Klasa tej pary, nie ocena jakości"]
 P --> U["Brak danych: ?"]
 T --> U
```

Alternatywa: najpierw ustal identyfikator pary. Porównaj znaczniki miejsca i tury oddzielnie. Wybierz pasujące pole macierzy. Gdy któregoś znacznika nie podano, zachowaj znak zapytania. Wniosek nie dotyczy bezpieczeństwa, poprawności ani skuteczności komunikacji.

![Macierz czasu i miejsca, cztery odrębne pola](media/23_10_mapa_czasu_miejsca.svg)

## 4. Pracownia — sześć stacji papierowych 🧩

We wszystkich stacjach przyjmij informacje w kartach jako reguły świata gry. Nie odgrywaj rozmów i nie testuj rzeczywistych sposobów wymiany informacji. Zapisuj identyfikator pary, dwa porównania oraz granicę wniosku. Przygotuj krótkie zdania, nie tylko symbole.

### Stacja 1. Cztery pola bez hierarchii

| Para | Karta pierwsza (P,T) | Karta druga (P,T) |
|---|---|---|
| A1 | X, 1 | X, 1 |
| A2 | X, 1 | X, 3 |
| A3 | X, 1 | Y, 1 |
| A4 | X, 1 | Y, 3 |

Wyznacz dwie litery relacji dla każdej pary (PP lub PR oraz TT lub TR), następnie zapisz cztery klasy. Porównaj A1 z A2 i A3. Wyjaśnij, dlaczego w pierwszej parze porównań zmienia się tylko T, a w drugiej tylko P. Wskaż parę kart przeczącą twierdzeniu „różna tura oznacza różne miejsce”. Następnie przygotuj kontrprzykład dla zdania „wspólny czas oznacza wspólne miejsce”. Zwróć uwagę, że do wykazania obu błędów nie trzeba żadnych dodatkowych danych. Nie obliczaj średniej ani tempa. Napisz granicę wniosku dotyczącą każdej klasy: nie znasz treści współdzielonego komunikatu ani wyniku współdzielenia.

### Stacja 2. Co naprawdę zmieniono?

Parę B opisano przez B1 = X, 2 oraz B2 = Y, 2. W odrębnych, fikcyjnych kartach wariantowych podano następujące dane drugiego składnika; pierwsza karta B1 nie ulega zmianie.

| Wariant | Karta druga B2 | Zaznacz zmianę klasy |
|---|---|---|
| V1 | X, 2 | ? |
| V2 | Y, 4 | ? |
| V3 | X, 4 | ? |
| V4 | Z, 2 | ? |

Podaj klasę pary pierwotnej, następnie klasę każdego wariantu. Wskaż, w którym przypadku zmienia się tylko relacja P, tylko T, obie naraz lub żadna. Ważny jest wariant V4: miejsce drugiej karty różni się od wcześniejszego Y, ale nadal nie jest X. Czy zmiana konkretnego znacznika musi zmienić relację równości? Wyjaśnij odpowiedź na podstawie porównania z B1. Zapisz przykład zmiany tury, która nie zmienia klasy: skorzystaj z wariantu V2 i zastąp turę 4 inną, która nie jest 2. Co zachowano wspólne? Odpowiedź nie powinna polegać na ocenianiu, które miejsce jest dostępniejsze.

### Stacja 3. Nieznany a różny

| Para | Karta pierwsza | Karta druga |
|---|---|---|
| C1 | X, 1 | ?, 1 |
| C2 | X, 1 | X, ? |
| C3 | X, 1 | ?, ? |
| C4 | X, 1 | Y, 3 |

Dla każdej pary wpisz to, co potrafisz ustalić o P i T; nie uzupełniaj znaków zapytania. Przy C1 wypisz obie możliwe pełne klasy zgodne z jawnymi danymi, bez wybierania jednej z nich. Zrób analogiczną listę dla C2. Ile pełnych klas dopuszcza C3? Wyjaśnij różnicę między taką listą możliwości a rozstrzygnięciem, która klasa zachodzi. Porównaj C3 i C4: czy „?” oznacza to samo co PR–TR? Dla C2 wskaż dodatkowy rodzaj informacji, który rozstrzygnąłby o T, ale nie wymyślaj numeru tury. Wniosek dotyczy wyłącznie niekompletności opisu kart.

### Stacja 4. Klasa pary nie jest klasą przedmiotu

W katalogu Q zapisano trzy składniki: Q1 = X, 1, Q2 = X, 2, Q3 = Y, 2. W treści zadania jawnie wskazano odrębne pary R12 = Q1–Q2 oraz R23 = Q2–Q3. Nie ma pary R13; można ją rozważyć tylko w hipotetycznym dodatku do gry.

Wyznacz klasę R12 oraz R23. Który składnik występuje w obu parach? Czy Q2 sam w sobie ma klasę PP–TR, skoro występuje w pierwszej parze? Uzasadnij, czemu relację wyznacza porównanie dwóch elementów, a nie pojedynczy element. Następnie w odrębnym hipotetycznym wariancie wprowadź R13 i wyznacz jego klasę na podstawie Q1 i Q3. Czy z tego, że R12 ma wspólne miejsce, a R23 wspólną turę, wynikają oba rodzaje wspólności dla R13? Sprawdź bez uogólniania. Wniosek dla oryginalnego katalogu powinien nadal wymieniać tylko dwie jawnie wskazane pary. Nie opisuj rzeczywistych sposobów wymiany dokumentów.

### Stacja 5. Jeden napis, różne opisy zdarzeń

| Karta katalogu | Nazwa pakietu | Para składników |
|---|---|---|
| S1 | Przegląd | X, 1 i Y, 1 |
| S2 | Przegląd | X, 2 i X, 3 |
| S3 | Przegląd | Y, 2 i ?, 2 |
| S4 | Wystawa | X, 1 i X, 1 |

Określ klasę każdej pary. Rozważ proponowany podpis „pakiet Przegląd jest zawsze rozproszony i współczasowy”. Wskaż wszystkie karty, które nie uzasadniają tego podpisu w pełnym zakresie, odróżniając sprzeczność od braku informacji. Następnie sporządź dwa krótsze zdania: jedno prawidłowe dla S1 i jedno dla S2. Odróżnij funkcję fikcyjnej nazwy pakietu od danych potrzebnych do opisania konkretnej pary. W szczególności nie wnioskuj z nazwy, że wszystkie jej składniki mają tę samą klasę. S4 ma odrębną nazwę, ale to nie rozstrzyga żadnego porównania z S1–S3. Wniosek ma pozostać lokalny, nie być oceną nazw katalogowych.

### Stacja 6. Opracowanie metryczki z granicą

Wymyślona wystawa posiada trzy metryczki:

| ID pary | Karta pierwsza | Karta druga | Nazwa zdarzenia |
|---|---|---|---|
| Z1 | P, c | P, d | opis A |
| Z2 | Q, c | R, c | opis B |
| Z3 | Q, e | Q, ? | opis C |

Przygotuj trzy metryczki tekstowe, w każdej podając ID, relację miejsca, relację tury oraz granicę. Nie zamieniaj liter c, d, e na godziny i nie ustalaj ich rzeczywistej kolejności; w zadaniu są wyłącznie różnymi znakami. Wskaż, co wspólnie wiemy o Z1 i Z3, choć ich klasy nie są identyczne. Dla Z2 dopisz kontrprzykład pokazujący, że zmiana nazwy R na Q zmienia P, ale nie zmienia T. Potem ponownie przeczytaj metryczki: jeśli gdziekolwiek pojawia się ocena poprawności komunikacji, usuń ją i zastąp jednym zdaniem o granicy. Zadanie nie obejmuje ani wyboru formy porozumiewania się, ani organizacji usług.

## 5. Klucz po pierwszej samodzielnej próbie

**Stacja 1.** A1 PP–TT, A2 PP–TR, A3 PR–TT, A4 PR–TR. Zmiana tury bez zmiany miejsca zachodzi między A1 i A2; zmiana miejsca bez zmiany tury między A1 i A3. A2, czyli dwie karty X z różnymi turami, wystarcza do obalenia pierwszego zbyt szerokiego zdania. A3 ma różne miejsca i tę samą turę, więc obala drugie. A4 pokazuje, że różnica obydwu wymiarów również jest możliwa. Jeśli w tabeli utożsamiłeś oba atrybuty, porównaj je od nowa kolumnami. Nie ma informacji o treści ani rezultacie zdarzenia.

**Stacja 2.** Pierwotna para PR–TT. V1 PP–TT, zmiana relacji P; V2 PR–TR, zmiana T; V3 PP–TR, zmiana obu; V4 PR–TT, brak zmiany relacji mimo nowego znacznika miejsca. Jeśli w V2 zmienimy 4 na 5, relacja T pozostaje TR, bo 5 nie jest 2. Dwie wartości znacznika mogą być różne, lecz oznaczać tę samą relację względem atrybutu pierwszej karty. Wniosek nie dotyczy rzeczywistej dostępności miejsc lub czasu.

**Stacja 3.** C1 ?–TT, możliwe PP–TT lub PR–TT. C2 PP–?, możliwe PP–TT lub PP–TR. C3 ?–?; wszystkie cztery pełne pola pozostają dopuszczalne. C4 PR–TR. Znak zapytania nie oznacza różnicy. C2 rozstrzygnąłby jawny znacznik drugiej tury lub informacja o jego równości w stosunku do pierwszej tury. Nie wolno z góry wpisać 1, zanim otrzymamy taką daną. Lista możliwych klas jest formą zapisu niepełnej informacji, nie liczbą rzeczywistych zdarzeń.

**Stacja 4.** R12 PP–TR, R23 PR–TT. Q2 znajduje się w obu parach. Sam Q2 nie posiada relacyjnej klasy. Hipotetyczna dodatkowa R13 to PR–TR, gdyż Q3 ma miejsce Y i turę 2 zamiast X i 1. Nie można złożyć wspólności różnych atrybutów z dwóch różnych par tak, jakby dotyczyły jednej. W pierwotnej tabeli brak pary R13, więc dopisanie jej jako istniejącej byłoby błędem zakresu. W kontrprzykładzie została jawnie dodana jako nowy wariant.

**Stacja 5.** S1 PR–TT, S2 PP–TR, S3 ?–TT, S4 PP–TT. S2 przeczy pełnemu uogólnieniu, a S3 nie dostarcza danej o rozproszeniu. S1 uzasadnia opis PR–TT dla danej pary; S2 uzasadnia odmienny opis dla drugiej. Identyczność nazwy nie jest informacją o czasie i miejscu. Warto zapisać: „S1 – różne miejsca, ta sama tura”; „S2 – to samo miejsce, różne tury”. Nie orzekamy o pełnym pakiecie ani o tym, czy był prawidłowy.

**Stacja 6.** Z1 PP–TR, Z2 PR–TT, Z3 PP–?. Z1 i Z3 mają wspólne miejsce w obrębie własnych par. Nie można jednak porównywać ich tur bez doprecyzowania Z3. Zmiana R na Q przy Z2 daje PP–TT, a T pozostaje TT. Trzy metryczki powinny wskazywać parę i klasę. Przykładowa granica brzmi: „Dane nie opisują treści, skuteczności ani sposobu wymiany”; w Z3 dodatkowo: „Druga tura nieznana”. Nie wybieramy bardziej właściwego kanału ani miejsca.

## 6. Rubryka i materiał interaktywny

Samoocena dotyczy tylko fikcyjnej gry. Dwanaście punktów nie jest stopniem zawodowym ani wynikiem egzaminu klinicznego.

| Stacja | Jeden punkt | Drugi punkt |
|---|---|---|
| 1 | poprawne cztery klasy | dwa kontrprzykłady |
| 2 | poprawne cztery warianty | rozróżnienie zmiany wartości i relacji |
| 3 | zachowane znaki zapytania | lista możliwości bez przypisania |
| 4 | odrębne klasy par | odróżnienie nowej pary hipotetycznej |
| 5 | sprzeczność vs brak informacji | nieuogólnianie nazwy |
| 6 | trzy poprawne metryczki | jawna granica |

[Mapa czterech pól H5P](h5p/23_10_mapa_czasu_miejsca.h5p) zawiera cztery hotspoty, cztery slajdy, autorski jednokrotny GIF bez migotania i dźwięku oraz trzy pytania z feedbackiem dla każdej odpowiedzi. Wersja statyczna SVG i tekst są alternatywą przekazującą te same informacje. Pakiet sprawdzono statycznie, nie wykonywano importu ani testu odtwarzania Moodle. Nie ma żadnego połączenia z platformami współpracy.

## 7. Słownik

Para: jawnie wskazane dwa składniki opisu. Relacja miejsca: równość lub różnica jawnych znaczników P. Relacja tury: równość lub różnica jawnych znaczników T. Synchroniczność: w kontekście źródłowym współczasowość; w grze wyłącznie równość znacznika tury. Asynchroniczność: różny czas; w grze różne znaczniki tur. Nieokreślone: brak danej koniecznej do rozstrzygnięcia osi. Klasa: kombinacja dwóch relacji, nie cecha pojedynczej karty.

## 8. Źródła i multimedia

- Robert Johansen, Groupware: Computer Support for Business Teams, Free Press, 1988, [rekord bibliograficzny w CiNii](https://ci.nii.ac.jp/ncid/BA05071360), książka EN, rekord dostępny w japońskim katalogu; źródło historyczne, bez twierdzenia o dostępności pełnej książki.
- Clarence A. Ellis, Simon J. Gibbs, Gail L. Rein, Groupware: Some Issues and Experiences, Communications of the ACM 34(1), 1991, szczególnie rys. 2, [kopia artykułu udostępniona jako lektura przez University of Calgary](https://cspages.ucalgary.ca/~saul/601.13/readings/ellis%2Bgibbs.pdf#page=4), EN; źródło pierwotne dla dwóch osi.
- Georgia Tech, John Stasko, [CSCW — wykład 6750, Time/Space Matrix](https://faculty.cc.gatech.edu/~stasko/6750/Talks/24-cscw-bw.pdf#page=5), EN, slajdy z semestru wiosennego 2007, odczyt dwóch osi.
- Stanford HCI, [CS376 Collaboration](https://hci.stanford.edu/courses/cs376/2013/lectures/2013-05-22-collaboration/CS376-2013-collaboration.pdf#page=4), EN, slajdy 22.05.2013, cyfrowy materiał wizualny o macierzy.
- AJ Jay Kaenampornpan, [Lecture 11 CSCW — Groupware, CSCW Space Time Matrix](https://www.youtube.com/watch?v=EbFBo66Dcug), TH (tytuł tajski, terminy angielskie), opublikowano 2.03.2023, metadane publiczne. Materiał pomocniczy pojęciowy, nie kliniczny.

Odsyłacze i dostępne metadane sprawdzono 29.12.2026. Nie kopiowano grafik źródłowych ani nagrań, nie pobierano dźwięku, nie zakładano praw do ich reprodukcji. Slajdy i nagranie to odsyłacze do publicznych materiałów edukacyjnych. Własny diagram jest niezależnie opracowanym modelem fikcyjnych kart. 

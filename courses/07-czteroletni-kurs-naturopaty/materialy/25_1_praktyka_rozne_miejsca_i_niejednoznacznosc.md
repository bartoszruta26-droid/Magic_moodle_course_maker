# 25.1 • Praktyka formująca: różne miejsca, wykrycie zmiany i niejednoznaczność

## Cel i bezpieczeństwo 🧩

Samodzielny materiał uzupełniający [temat 25.1](../25_1_propedeutyka_medycyny_klinicznej_i_wiedzy_felczerskiej.md) czteroletniego kursu naturopaty dotyczy jednej umiejętności: rozróżnienia wykrycia niezgodnego zapisu od jednoznacznego ustalenia jego możliwego pierwowzoru. Ćwiczenie jest matematycznym modelem papierowym, nie techniką przetwarzania danych, procedurą zabezpieczania dokumentów, instrukcją wdrożenia oprogramowania, rzeczywistym systemem komunikacji lub metodą medyczną. Wszystkie ciągi A i B są wymyślonymi znakami bez znaczenia użytkowego; nie opisują osób, leków, procedur, wyników, decyzji, dokumentów ani stanów zdrowia. Nie wolno używać jakiejkolwiek rzeczywistej informacji jako przykładu. Ćwiczenie jest nieoceniane, przeznaczone do samodzielnego utrwalenia rozumowania. 

Po wykonaniu stacji odróżnisz odległość dwóch ciągów znaków od liczby znaków, które pierwotnie zostały zmienione (gdy pierwowzór jest nieznany). Wyliczysz minimalną odległość słów w jawnie określonej rodzinie; rozpoznasz przykłady, gdzie zmiana jest zauważalna, ale nie można wskazać jednego oryginału. Odróżnisz jawnie brakujące miejsce od sytuacji, w której skrócony zapis nie wskazuje położenia braku. Sprawdzisz, jak zmiana rodzin dopuszczalnych słów wpływa na odpowiedź mimo identycznego odbieranego napisu. 

## 1. Dwie kartki, ta sama liczba pozycji

W fikcyjnej wystawie typograficznej przygotowano krótkie paski z pustymi oznaczonymi polami. W każdym polu można napisać A albo B. Nie jest to kod identyfikacyjny; znaki nie mają przypisanych dalszych znaczeń. Papierowy katalog C określa, które pełne napisy o ustalonej długości są dopuszczalne w zadaniu. Napis odbierany może należeć do katalogu albo nie. Nie odgadujemy brakujących informacji o świecie, a jedynie porównujemy wyraźnie zapisane litery.

Odległość Hamminga d(u,v) jest liczbą pozycji, na których dwa równej długości ciągi się różnią. Porównujemy pierwsze pole z pierwszym, drugie z drugim i tak dalej. Przykład: AAA i ABA mają różnicę w drugim polu, więc d=1. AAA i BBB różnią się na wszystkich trzech pozycjach, d=3. Nie jest to liczba różnych rodzajów liter ani różnica całkowitej liczby znaków A. W słowach ABB i BAB w obu przypadkach występuje jedna litera A, ale odległe są o dwa miejsca. Tożsamość rozkładu znaków nie oznacza identyczności ich uporządkowania.

Odległość jest symetryczna: liczba niezgodnych miejsc między napisami nie zależy od kierunku porównania. Równa się zeru tylko dla identycznych słów. Trzeci napis nie może jednocześnie znajdować się blisko dwóch innych o bardzo dużej wzajemnej odległości, w tym sensie, że d(u,v) nie przekracza d(u,w)+d(w,v). Każdą pozycję różną między u i v trzeci w może uzgodnić co najwyżej z jednym z tych dwóch napisów. Ta własność przyda się do zrozumienia granicy jednoznaczności.

Jeśli katalog C zawiera kilka równodługich napisów, minimalna odległość D jest najmniejszą d pomiędzy dwiema różnymi dopuszczalnymi pozycjami katalogu. Nie wybieramy największej ani średniej odległości. Wystarczy jedna bliska para, aby ograniczyć to, co można zagwarantować dla całej rodziny. Powtórzenie tego samego słowa w dwóch kopiach katalogu nie tworzy dwóch odrębnych słów w sensie tego zbioru.

W modelu błędu dopuszczamy jedynie zmianę pojedynczej litery na drugą przy zachowanej długości i tych samych numerach pól. Jeżeli pełny zapis nie należy do jawnego katalogu, można stwierdzić jego niezgodność z katalogiem. To jeszcze nie dowodzi, który pierwowzór został zmieniony, kto zmienił napis, ani ile zmian nastąpiło. Gdy pełny zapis należy do katalogu, nie wynika z tego, że w ogóle nie było zmian: możliwe, że jeden dopuszczalny napis zmienił się w inny. To zasadnicza różnica między wykryciem niezgodności a informacją o historii.

### 2. Warunki rozstrzygania

Przy minimalnej odległości D żadna dodatnia liczba zamian mniejsza od D nie zamieni jednego dopuszczalnego słowa w inne dopuszczalne słowo (przy założeniu, że liczymy pozycje różniące wersję końcową i początkową, nie wielokrotne przestawianie jednej litery). D=2 umożliwia więc zauważenie pojedynczej różnicy: zapis po takiej zmianie nie jest już w katalogu. Ale sam fakt, że powstał niepoprawny zapis, nie wskazuje jednego oryginału. Jeśli dwa dopuszczalne słowa różnią się w dwóch pozycjach, można stworzyć pośredni napis różniący się od każdego o jedną pozycję. Przy D=3 taki pośredni napis w odległości najwyżej jeden od dwóch różnych słów byłby niemożliwy: ich wzajemna odległość wynosiłaby co najwyżej dwa.

Ogólna granica w tym papierowym modelu jest następująca: jeżeli najwyżej t pozycji zmieniono, a D>2t, to co najwyżej jedno dopuszczalne słowo może znajdować się w odległości nie większej niż t od odbieranego napisu. Przy braku jakiegokolwiek takiego słowa nie wolno po prostu przyjąć najbliższego. Gdy ograniczenie liczby zmian nie zostało ustalone, samo znalezienie jednego najbliższego napisu nie dowodzi historii. Nie definiujemy systemu bezpieczeństwa lub techniki odtwarzania realnych danych. Granica jest wyłącznie dowodem matematycznym w zadanym modelu.

### 3. Miejsce znane i nieznane

Jeśli w napisie jest znak „?” w wyraźnie oznaczonej pozycji, porównujemy tylko zachowane litery na tych samych numerach miejsc. Każda znana niezgodność to jedna różnica. Miejsce „?” nie jest różnicą A względem B, nie jest też potwierdzoną zgodnością. Jeżeli dopuszczalne słowo zgadza się we wszystkich zachowanych polach, jest jednym z możliwych uzupełnień przy założeniu braku innych zmian. Przy f oznaczonych brakach i co najwyżej t zamienionych pozycjach wśród zachowanych liter warunek D>2t+f wyklucza dwóch dopuszczalnych kandydatów zgodnych w tym zakresie: wśród widocznych miejsc oba mogą od siebie różnić się o najwyżej 2t, a w brakujących o najwyżej f. Nie jest to gwarancja prawidłowości dla faktycznych zapisów, lecz własność zbioru fikcyjnych słów pod określonymi założeniami.

Z kolei gdy pasek jest krótszy i nie wiemy, gdzie zniknęło jedno z pól, nie mamy już ustalonego przyporządkowania pozycji. Nie liczymy odległości Hamminga na ciągach o różnych długościach. Zapis „ABA” oraz „A?BA” to różne rodzaje informacji. W drugim znamy miejsce braku; w pierwszym nie zawsze wiadomo, czy chodzi o trzy pola, czy o fragment dłuższego napisu. Konwencja dystansu jest częścią zadania.

| Informacja z kartki | Dopuszczalny wniosek w modelu |
|---|---|
| Odbierany napis nie należy do katalogu | Jest niezgodny z katalogiem |
| Napis należy do katalogu | Zgodny z listą, niekoniecznie pierwotny |
| Dwa możliwe początki przy zadanym ograniczeniu | Jednoznaczności brak |
| Jeden możliwy początek przy zadanym ograniczeniu | Jednoznaczność warunkowa |
| „?” na znanym polu | Miejsce braku, nie litera |
| Niezgodna długość bez metryki | Brak podstaw do porównania pozycyjnego |

![Mapa czterech kroków: różne miejsca, niezgodny napis, jeden lub dwóch kandydatów, jawny brak.](25_1_praktyka_rozne_miejsca_i_niejednoznacznosc.svg)

```mermaid
flowchart TD
 A["📄 Ustal katalog i długość"] --> B["Porównaj ponumerowane miejsca"]
 B --> C{"Napis jest na liście?"}
 C -->|Nie| D["⚠️ Niezgodność z listą"]
 C -->|Tak| E["Zgodność nie dowodzi historii"]
 D --> F["Sprawdź jawny zakres zmian"]
 E --> F
 F --> G{"Ilu kandydatów spełnia zakres?"}
 G -->|Jeden| H["Warunkowo jednoznaczny"]
 G -->|Więcej lub zero| I["❓ Bez rozstrzygnięcia"]
```
Alternatywa: najpierw ustal właściwą listę i numery pól. Sprawdź zgodność napisu z listą. Dopiero przy jawnej granicy zmian porównaj wszystkich kandydatów. Jeden kandydat daje rozstrzygnięcie wyłącznie pod tym założeniem; przy kilku lub żadnym zachowaj brak rozstrzygnięcia.

## Rozwiązany przykład W 🔍

Papierowy katalog W ma dwa napisy AAA i BBB. Odległość D=3. Odbieramy AAB. Od AAA różni się tylko trzecim polem; od BBB pierwszym i drugim. Odległości to jeden oraz dwa. Zapis AAB nie należy do listy, więc jest niezgodny z katalogiem. Jeśli w zadaniu wyraźnie przyjęto co najwyżej jedną zmianę położonej w dowolnym polu litery, AAA jest jedynym dopuszczalnym kandydatem. Jeśli jednak dopuszczono dwie zmienione pozycje, również BBB jest zgodny z ograniczeniem. Znaków AAB nie zastępujemy w opisie bez zachowania wersji otrzymanej. Podamy: „AAB — niezgodny; przy granicy jednej zmienionej pozycji jedyny kandydat AAA; przy granicy dwóch kandydaci AAA i BBB”. Widoczna niezgodność pozostaje taka sama, lecz zmienia się zakres jednoznaczności.

Drugi napis z przykładu to AAA, zgodny z katalogiem. Jeżeli założono najwyżej dwie różnice, nie może on pochodzić z BBB. Jeżeli nie ustalono ograniczenia, BBB mógłby różnić się w trzech polach. Zgodność z listą nie pozwala wnioskować o historii bez założenia.

W trzeciej kartce mamy A?B. Przy braku innych zmian żaden z dwóch kandydatów nie pasuje do obu zachowanych liter. AAA miałoby B na trzecim miejscu niezgodne z odbiorem, BBB miałoby A na pierwszym niezgodne z odbiorem. Gdy dopuszczamy jedną zmianę w widocznych polach, oba stają się możliwe. Jawny brak nie jest automatycznie rozstrzygnięciem. 

## Stacje samodzielne ✏️

Wszystkie obliczenia wykonaj długopisem: zrób tabelę z numerami pól, wpisz oba porównywane napisy i zaznacz kreską różnice. Nie używaj rzeczywistych dokumentów lub danych. Nie buduj programu. Po zakończeniu przeczytaj [oddzielny klucz](25_1_praktyka_rozne_miejsca_i_niejednoznacznosc_klucz.md).

### A. Zauważona zmiana

Katalog C1 = {AAA, ABB, BAB, BBA}.

A1. Policz odległości wszystkich sześciu różnych par w katalogu. Podaj D. Zwróć uwagę, że same liczby liter A i B nie wystarczają do rachunku pozycyjnego.

A2. Zapis odbierany to AAB. Policz d od wszystkich czterech słów. Czy należy do katalogu? Ilu kandydatów jest zgodnych z granicą jednej zmiany?

A3. Rozważ otrzymany ABB. Przy założeniu jednej zmiany lub jej braku, czy może pochodzić z AAA? A przy dopuszczeniu dwóch różnic? Rozróżnij zgodność z listą od potwierdzenia pochodzenia.

A4. Porównaj ABB i BAB. Podaj liczbę znaków A w każdym i odległość Hamminga. Wyjaśnij różnicę między histogramem liter i przyporządkowaniem pozycji.

A5. Ktoś dopisał do listy kolejną kopię AAA pod tym samym oznaczeniem słowa. Czy zmienia to D w zbiorze odrębnych słów? Gdyby dopisał inne słowo AAB, jaki stałby się D?

A6. Napisz dwa zdania do przykładu A2: jedno o zgodności z katalogiem, drugie o liczbie możliwych pierwowzorów przy granicy jednej zmiany. Nie modyfikuj samej otrzymanej kartki.

### B. Minimalna odległość i połowa drogi

Katalog C2 = {AAAA, BBBB}, wszystkie słowa czteropolowe.

B1. Wylicz D. Otrzymano AAAB. Policz obie odległości i wskaż kandydata przy najwyżej jednej różnicy. Czy zgodność z ograniczeniem pozostaje jednoznaczna także przy dwóch różnicach dla tego konkretnego zapisu?

B2. Otrzymano AABB. Policz odległości do obu słów. Przy jakiej najmniejszej granicy liczby różnic oba stają się możliwe? Czy przy granicy jednej różnicy pozostaje jakikolwiek kandydat?

B3. Zastosuj warunek D>2t do t=1 i t=2. Rozróżnij jednoznaczność ogólną przy każdym zapisie od wyniku konkretnego przykładu B1. Nie rozszerzaj gwarancji tylko dlatego, że jeden przypadek dał pojedynczego kandydata.

B4. Otrzymano BBBA, a zadany pierwowzór (znany nam w opisie demonstracyjnym) był AAAA. Policz różnice względem obu słów. Co wybrałoby błędnie zastosowane założenie o najwyżej jednej zmianie? Czy założenie zgadza się z jawnie podaną historią?

B5. Alternatywny katalog C3 = {AAAA, BBBB, ABBA}. Oblicz nowy D. Podaj dowolny napis różniący się od dwóch słów C3 o jedno miejsce. Sprawdź obie odległości ręcznie.

B6. Sformułuj krótkie ostrzeżenie dydaktyczne o różnicy pomiędzy granicą wykrywania i granicą rozstrzygania. Nie twierdź, że jedna lista papierowa jest rozwiązaniem rzeczywistego problemu bezpieczeństwa.

### C. Jawne braki i różnice

Katalog C2 z B pozostaje bez zmian. Znak zapytania oznacza miejsce o znanym numerze, którego litery nie podano.

C1. Odbieramy AAA?. Przy braku innych różnic ustal wszystkich kandydatów zgodnych ze znanymi trzema polami. Podaj liczbę braków f.

C2. Odbieramy A?A?. Policz liczbę braków i różnice w zachowanych miejscach dla obu kandydatów. Czy przy granicy t=0 jest wskazany jeden możliwy pierwowzór? Czy to zależy od dwóch nieznanych liter?

C3. Odbieramy AA?B. Policz dla obu kandydatów różnice tylko w zachowanych polach. Wyznacz zgodnych z t=1. Sprawdź warunek D>2t+f.

C4. Odbieramy A??B. Przy t=1 wyznacz obu kandydatów, porównaj z C3. Sprawdź, co zachodzi z warunkiem D>2t+f. Czy jego niespełnienie samo dowodzi, że każdy możliwy zapis jest wieloznaczny?

C5. Odbieramy ???? — wszystkie pola jawnie brakują. Wyjaśnij, jakie ograniczenie o długości pozostaje i ile różnic w widocznych polach można obliczyć. Czy zero takich różnic oznacza potwierdzoną zgodność z określonym słowem?

C6. Porównaj odbierany napis AAA (trzy pola bez wskazania miejsca, w którym skrócono napis) z AAA?. Przytocz, czemu nie liczymy tej samej odległości Hamminga. Zredaguj krótką metrykę utraconych informacji dla obu sytuacji.

### D. Katalog i wersja odniesienia

Katalog Z1 = {AAAA, BBBB}. Katalog Z2 = {AABB, BBAA}. Nie znamy, która lista obowiązywała przy odbieranym pasku AAAA.

D1. Sprawdź, czy AAAA należy do Z1 oraz Z2. Policz odległości od wszystkich słów obu list. Zapisz dwa odrębne wyniki zgodności.

D2. Przy granicy jednej różnicy wskaż kandydatów w Z1 i Z2. Czy znalezienie kandydata w Z1 potwierdza, że użyto tej listy? Jakie założenie jest potrzebne, aby wnioskować o wersji listy?

D3. Przy granicy dwóch różnic wskaż kandydatów w obu listach. Wyjaśnij, w której liście rozstrzygnięcie traci jednoznaczność albo pozostaje jednoznaczne. Nie traktuj zmiany granicy jako nowego odczytu.

D4. W fikcyjnym archiwum znaleziono dwie identyczne kopie AAAA z tym samym identyfikatorem obiektu. Czy są to dwie niezależne informacje o pierwowzorze? Podaj, ile różnych pozycji w każdej kopii różni się od BBBB.

D5. Załóż teraz, że wpis do katalogu Z2 omyłkowo zamieniono z AABB na AAAA, pozostawiając BBAA. Wylicz minimalną odległość nowej, jawnie oznaczonej listy Z3. Czy zgodność otrzymanego AAAA z Z3 potwierdza zgodność z wcześniejszą listą?

D6. Napisz metrykę postępowania z fikcyjną kartką: otrzymany napis, wersja listy, granica różnic, kandydaci, nieustalone elementy. W szczególności nie zamieniaj warunkowej jednoznaczności w bezwarunkowe twierdzenie o historii. Zakończ zdaniem, że przykład nie dostarcza metody zabezpieczania rzeczywistych danych.

## Powtórka i źródła

[Pakiet H5P](../h5p/25_1_praktyka_rozne_miejsca_i_niejednoznacznosc.h5p) pokazuje cztery hotspoty, cztery plansze, autorski czteroklatkowy GIF bez pętli, alternatywę tekstową i trzy pytania z feedback. Struktura według lokalnego wzorca, statyczna kontrola manifestu, ZIP/CRC oraz klatek; bez importu do Moodle i bez testowania renderowania. Obowiązuje pełna alternatywa tekstowa bez konieczności odtwarzania lub rozpoznawania samego koloru. [Zestaw 12 pytań samosprawdzenia](25_1_praktyka_rozne_miejsca_i_niejednoznacznosc_samosprawdzenie.gift) stanowi odrębny materiał nieoceniany w formacie GIFT.

Źródła pojęcia: [R. W. Hamming, Error Detecting and Error Correcting Codes, 1950](https://onlinelibrary.wiley.com/doi/abs/10.1002/j.1538-7305.1950.tb00463.x) (angielski, publikacja źródłowa; publiczna metryka); [University of Michigan, Error detecting and correcting codes](https://eecs.umich.edu/courses/eecs373.w05/lecture/errorcode.html) (angielski, materiał o odległości minimalnej); [University of Cambridge, wykład, § Coding](https://www.dpmms.cam.ac.uk/~twk10/Shan.pdf#page=25) (angielski UK, dostępny PDF, granice rozróżniania słów). W kursie ograniczamy się do abstrakcyjnych porównań napisów na papierze, nie stosujemy żadnych algorytmów lub rzeczywistych technik bezpieczeństwa.

Materiały multimedialne pomocnicze do samej definicji odległości: [Lecture 29: Error Detection and Correction Code, 2019](https://www.youtube.com/watch?v=dLJL4rts5FQ), angielski, materiał kursowy NPTEL, metadane regionalnych transkrypcji; [Detección y corrección de errores - Hamming, ok. 2019](https://www.youtube.com/watch?v=ay9LRC4IdpM), hiszpański, autor niezidentyfikowany w dostępnych metadanych; [Ryan O'Donnell, Carnegie Mellon University, 15-750 Lecture 31 Error Correcting Codes](https://lectern.tv/watch/error-correcting-codes), angielski USA, materiał ok. 2019, definicja różniących się pozycji. Nie wykonujemy żadnych instrukcji programowych z nagrań. Publiczne adresy i opisy sprawdzono 27.12.2026; nie odtwarzano materiałów. Brak potwierdzenia licencji do powielania lub modyfikacji, dlatego jedynie linki i własna grafika. Nie użyto cudzych nagrań, muzyki ani ilustracji.

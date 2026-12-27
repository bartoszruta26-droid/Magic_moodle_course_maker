# 🔎 4.10 — Wykryć niespójność, zlokalizować błąd, odtworzyć wartość

## Zakres pracowni

Materiał formujący, nieoceniany, bez progu zaliczenia, do samodzielnej pracy na papierze. Powiązanie: moduł 4, temat 4.10 Kontrola jakości i interpretacja badań. Ćwiczenie dotyczy ogólnego matematycznego rozróżnienia między wykryciem błędu, lokalizacją niespójności oraz możliwością jej jednoznacznej korekty. Nie zawiera danych medycznych, badań, urządzeń, procedur, rzeczywistych osób, parametrów lub progów klinicznych. Nie uczy implementacji kodów, programowania, kontroli aparatury ani poprawiania rzeczywistych wyników. Każda liczba jest wymyśloną liczbą żetonów papierowej wystawy. Nie stosujemy ich poza zamkniętym modelem. Przygotowując rzeczywiste zajęcia, prowadzący powinien zweryfikować materiał. [Oddzielny klucz](4_10_praktyka_kontrola_lokalizacja_odtworzenie_klucz.md) otwórz po ukończeniu zadań.

Przewidziany czas 155 minut: 25 minut poznawania pojęć i przykładu, 115 minut pracowni, 15 minut własnego sprawdzenia. Uczestnik może wykonać wszystkie czynności wyłącznie czytając i zapisując odpowiedzi. Nie ma potrzeby używania komputera.

## Cele

Po skończeniu uczestnik potrafi:
- zdefiniować odrębne zadania wykrycia, lokalizacji i odtworzenia na podstawie niezależnych informacji;
- obliczyć różnice pomiędzy zapisanym widocznym wykazem i podanymi sumami odniesienia;
- odtworzyć jedną wartość wyłącznie w modelu, w którym założenie o pojedynczej pomyłce jest ustalone;
- skonstruować dwa odmienne dopuszczalne zapisy, które mają równe sumy wierszy i kolumn;
- rozpoznać ograniczenie sprawdzenia samych sum końcowych;
- zapisać ograniczone uzasadnienie, które nie czyni z wykrytej niespójności dowodu, że ustalono konkretną przyczynę albo że znamy prawdziwy zapis.

## Teoria: niezależne informacje a prawdziwy wynik

Wyobraź sobie fikcyjną papierową kartotekę wystawy „Mozaika”. W dwóch wierszach i dwóch kolumnach zapisano liczby żetonów. W osobnej kopercie znajdują się podane wcześniej sumy wierszy i kolumn. Na potrzeby gry ustalono, że o ile zadanie wyraźnie nie zmienia tego założenia, sumy z koperty są poprawne. Nie próbujemy odkrywać, jak je obliczano w rzeczywistości. To ustalone informacje modelowe. Porównujemy je z sumami obliczonymi z widocznej tabeli.

Warto zauważyć, że istnieją tu dwa rodzaje informacji. Wartości w polach opisują ułożenie żetonów. Sumy wierszy i kolumn opisują własności tego ułożenia. Można je obliczyć z pełnej tabeli, ale z samych sum nie zawsze można odzyskać każdą wartość. Porównanie różnych sposobów przedstawienia tej samej tablicy może ujawnić, że przynajmniej jedno zdanie jest błędne. To zadanie wykrywania. Jeżeli dodatkowe informacje wykluczają alternatywne możliwości, możemy wskazać konkretne pole. To zadanie lokalizacji. Jeśli ponadto znamy dokładną wartość, której tam oczekujemy, i nie istnieje inna dopuszczalna interpretacja w granicach modelu, mówimy o jednoznacznym odtworzeniu. 

CS Unplugged oraz Computer Science Field Guide omawiają ogólne rozróżnienie wykrywania i korygowania błędów. W edukacyjnych materiałach znajdują się przykłady z parzystością. W naszej pracowni nie wykonujemy kodowania, nie przesyłamy informacji ani nie używamy urządzeń. Autorski model całkowitych liczb żetonów uczy analogicznej, lecz odrębnej własności matematycznej: zależności między sumami zwykłymi, różnicą i możliwymi tabelami.

### Trzy poziomy

| Poziom | Co rozstrzygamy | Co nie wynika automatycznie |
|---|---|---|
| W — wykrycie | Co najmniej jedna podana zgodność jest naruszona | Konkretne pole, przyczyna, poprawna wartość |
| L — lokalizacja | Przy ustalonych założeniach konkretne pole lub ograniczony zbiór pól | Odtworzenie wartości bez dodatkowych informacji |
| O — odtworzenie | W modelu istnieje jedna dopuszczalna wartość albo tablica | Prawdziwość danych poza tym modelem |

Jeżeli tabela ma sumy wierszy 5 i 4, a w kopercie widnieją 6 i 4, jedna suma jest niespójna. Bez dodatkowych informacji nie wiemy jeszcze, które z dwóch pól pierwszego wiersza odpowiada za różnicę. Gdy wiemy również, że suma pierwszej kolumny jest zgodna, a drugiej brakuje dokładnie jednego żetonu i w modelu założono pojedynczą błędną komórkę, wskazujemy przecięcie pierwszego wiersza i drugiej kolumny. Dopiero po uwzględnieniu założenia można dodać brakujący jeden żeton w tym polu.

Lokalizacja oparta na założeniu nie jest dowodem, że to założenie jest prawdziwe. Gdy w zadaniu nie określono liczby możliwych błędów, nie możemy bez dodatkowych dowodów uznać za pewne, że istnieje tylko jeden. W praktyce matematycznej często opisujemy zatem zbiór możliwych rozwiązań zamiast odgadnięcia pewnej odpowiedzi. 

Zgodność wszystkich sum również ma ograniczony zakres. Dwie różne tablice mogą dawać te same sumy wierszy i kolumn. Jeśli nie ma żadnego odchylenia, nie oznacza to automatycznie, że odzyskaliśmy pierwotny zapis. Oznacza jedynie zgodność w ramach wybranych kontroli. To różni się od dokładnego odtworzenia każdej liczby i każdego miejsca. 

![Wykrycie, lokalizacja, korekta i granica](../assets/4_10_praktyka_kontrola_lokalizacja_odtworzenie.svg)

*Autorski diagram. Trzy kroki rozpoznania z wyraźnym zaznaczeniem granicy modelu. Alternatywa: obliczamy różnicę sum, sprawdzamy dostępność warunków lokalizacji, odtwarzamy wartość tylko przy jednoznacznym rozwiązaniu.*

~~~mermaid
flowchart TD
    W["🔎 Wykrycie niespójności"] --> L{"Czy warunki lokalizują jedno pole?"}
    L -->|Tak| O{"Czy wartość jest jednoznaczna?"}
    L -->|Nie| G["📝 Zapisz możliwe pola"]
    O -->|Tak| E["✅ Rekonstrukcja w modelu"]
    O -->|Nie| G
~~~

## Rozwiązany przykład

| Pole | K1 | K2 | Suma widoczna | Suma z koperty |
|---|---:|---:|---:|---:|
| W1 | 2 | 3 | 5 | 6 |
| W2 | 1 | 3 | 4 | 4 |
| Suma widoczna | 3 | 6 | 9 | — |
| Suma z koperty | 3 | 7 | — | 10 |

W1 różni się o +1 (suma z koperty minus widoczna), W2 o 0. K1 różni się o 0, K2 o +1. W modelu z potwierdzonym pojedynczym błędem wewnątrz tabeli i poprawnymi sumami z koperty jedynym polem jest W1K2. Aby uzyskać oczekiwaną sumę, liczba w tym polu musi zmienić się z 3 na 4. Po tej zmianie wszystkie sumy są zgodne.

Uzasadnienie jest warunkowe. Gdyby nie ustalono pojedynczego błędu, tablica zawierająca W1 = (3,3), W2 = (0,4) także dałaby sumy wierszy 6 i 4 oraz kolumn 3 i 7. Nie jest dopuszczalnym rozwiązaniem w modelu jednej pomyłki, lecz jest dopuszczalnym matematycznie rozwiązaniem bez tego ograniczenia. Kontrprzykład pokazuje, dlaczego samo spełnienie sum nie wystarcza do ustalenia historii zapisu.

## ✍️ Pracownie papierowe

### 1. Sama suma wiersza nie lokalizuje błędu (20 min)

Otrzymujesz tablicę A:

| Pole | K1 | K2 | K3 | Suma z koperty |
|---|---:|---:|---:|---:|
| W1 | 2 | 4 | 1 | 8 |
| W2 | 3 | 0 | 2 | 5 |

a) Oblicz widoczne sumy wierszy. b) Ustal różnicę z kopertą zgodnie z konwencją: oczekiwana minus widoczna. c) Przy potwierdzonym jednym błędnym polu wewnątrz tabeli wskaż wszystkie możliwe jego pozycje. d) Zbuduj trzy tablice: w każdej popraw jedno inne dopuszczalne pole tak, by suma W1 wyniosła 8, W2 zaś pozostała 5. Podaj, dlaczego każde rozwiązanie spełnia podany warunek. 

e) W drugim wariancie do koperty dołączono dodatkowo sumy K1=5, K2=5, K3=3. Ustal widoczne sumy kolumn i ich różnice. Czy przy nadal potwierdzonym pojedynczym błędzie możliwe jest jednoznaczne odtworzenie? Wskaż dokładne pole i wartość. Porównaj to z poprzednimi trzema rozwiązaniami. Nie zmieniaj znaków różnicy. Jeżeli zapis wskazuje wartość większą o jeden, nie odejmuj jedynki tylko dlatego, że chcesz wyrównać obie strony. 

### 2. Różne rozbieżności: nie zawsze jeden błąd (25 min)

Tablica B i sumy z koperty:

| Pole | K1 | K2 | K3 | Suma z koperty |
|---|---:|---:|---:|---:|
| W1 | 2 | 3 | 1 | 7 |
| W2 | 4 | 2 | 2 | 9 |
| Suma koperty | 6 | 5 | 5 | — |

a) Oblicz różnice wszystkich wierszy i kolumn. b) Czy pojedyncza zmiana jednego pola może jednocześnie wyrównać dwie niezerowe różnice wierszy? Uzasadnij bez próbowania wszystkich pól. c) Przy założeniu, że zmieniły się dokładnie dwa pola wewnątrz tablicy, przygotuj jedną możliwą korektę. d) Zmień teraz sumę K2 z koperty na 6, K3 na 4 i pozostaw K1=6. Wskaż dwie różne korekty po dwóch polach, które dają wszystkie oczekiwane sumy. e) Wskaż, co pozostało jednoznaczne w drugim wariancie: istnienie niespójności, liczba błędów ustalona przez warunek zadania, konkretne pola czy wartość końcowa tablicy?

Zadanie nie prosi o decyzję na podstawie prawdopodobieństwa. Nie wybieraj po prostu bardziej symetrycznej tablicy jako prawdziwej. Jeżeli dwie tablice są zgodne z tymi samymi przesłankami, zapisz obie. 

### 3. Zgodność wszystkich sum nie gwarantuje identyczności (25 min)

Na kartce C widnieją dwie tablice:

| Tablica | W1K1 | W1K2 | W2K1 | W2K2 |
|---|---:|---:|---:|---:|
| C1 | 4 | 1 | 2 | 3 |
| C2 | 3 | 2 | 3 | 2 |

a) Oblicz wszystkie sumy dla C1 i C2. b) Czy można odróżnić je dzięki samym sumom? Podaj dokładnie, które wartości są różne. c) Narysuj tabelę różnic C2 minus C1 i wyjaśnij, dlaczego zmiany równoważą się we wszystkich wierszach i kolumnach. d) Zbuduj trzecią tablicę C3 o tych samych sumach oraz nieujemnych liczbach całkowitych. Nie kopiuj C1 ani C2. e) Załóż teraz, że podano dodatkowy potwierdzony wpis W1K1=4. Czy można wtedy ustalić pozostałe trzy wartości? Pokaż rozumowanie, używając sum. 

f) Opisz w jednym zdaniu różnicę między brakiem wykrytej rozbieżności a pewnością co do dokładnej tablicy. Celem jest odróżnienie informacji dostarczanej przez sprawdzenie sum od pełnego odwzorowania wszystkich pól, nie projektowanie systemu kontrolnego.

### 4. Co, jeśli suma z koperty jest niepewna? (25 min)

W modelu D celowo usuwamy wcześniejsze założenie, że sumy odniesienia są poprawne. Na kartce widzimy W1=(2,2), W2=(3,1). Koperta zawiera sumy wierszy 5 i 4 oraz kolumn 5 i 3.

a) Oblicz widoczne sumy. b) Ustal, czy suma sum wierszy z koperty jest równa sumie jej kolumn. c) Czy istnieje jakakolwiek dwuwierszowa i dwukolumnowa tablica spełniająca wszystkie tak podane sumy? Uzasadnij matematycznie. d) Zaproponuj dwa hipotetyczne warianty, które naprawiają niespójność koperty: W1=4 przy pozostałych wartościach bez zmian, albo K2=4 przy pozostałych wartościach bez zmian. W pierwszym sprawdź, czy widoczna tablica spełnia poprawione sumy. W drugim ustal, jak odtworzyłbyś tablicę przy dodatkowym założeniu pojedynczej pomyłki wewnętrznej.

e) Czy pierwszy albo drugi wariant dowodzi, że pierwotnie wpisano niewłaściwą sumę odniesienia w konkretnym polu? Odpowiedz bez przyjmowania, że koperta albo tablica musi być poprawna tylko dlatego, że jest nowsza lub przedstawiona jako odniesienie. Napisz, jakiej niezależnej informacji potrzebuje rozumowanie. 

### 5. Podsumowanie: cztery komunikaty (20 min)

Zredaguj krótkie notatki dla modeli A w pierwszym i drugim wariancie, B w drugim wariancie, oraz C1/C2. W każdym komunikacie umieść kolejno:
- widoczna rozbieżność lub zgodność i jej zakres;
- jawne założenie o poprawności sum i liczbie błędów;
- możliwa lokalizacja (jedno pole, kilka możliwości albo nieustalona);
- to, czy odtworzenie wartości jest jednoznaczne.

Następnie popraw dwa błędne komunikaty: „Jeżeli sumy się zgadzają, tablica jest na pewno pierwotna” i „Jeśli jedna suma wiersza jest niespójna, odnaleziono dokładne miejsce błędu”. Użyj konkretnej pary tablic lub karty z naszych przykładów. Na końcu podaj własny dwuwierszowy i dwukolumnowy kontrprzykład: dwie różne tablice o identycznych sumach, ale z określonymi różnymi polami W1K1. Nie wykorzystuj realnych danych. 

## H5P i źródła

[Pakiet interaktywny H5P](../h5p/4_10_praktyka_kontrola_lokalizacja_odtworzenie.h5p): cztery hotspoty, cztery ręcznie przełączane plansze, oryginalny jednokrotny GIF, trzy pytania z feedbackiem. Alternatywa tekstowa: W wykrywa różnicę, L zależy od informacji i założeń, O jest rekonstrukcją wyłącznie przy jednoznacznym rozwiązaniu, G wskazuje granicę. Nie trzeba oglądać animacji. Sprawdzono statycznie pakiet; import i działanie Moodle nie zostały potwierdzone.

- [CS Unplugged, Error detection and correction](https://www.csunplugged.org/en/topics/error-detection-and-correction/), Nowa Zelandia, EN.
- [Computer Science Field Guide, The parity magic trick](https://www.csfieldguide.org.nz/en/chapters/coding-error-control/the-parity-magic-trick/), Nowa Zelandia, EN. Tylko koncepcja odróżniania kontroli i korekty, nie kopiujemy ćwiczeń z parzystości.
- [Unplugged: The show, Part 11: Parity - Error detection](https://www.youtube.com/watch?v=gBPZOpT4DPU), UC Computer Science Education, Nowa Zelandia, ok. 2008, EN tytuł/opis.
- [Lecture 29: Error Detection and Correction Code](https://www.youtube.com/watch?v=dLJL4rts5FQ), NPTEL IIT Kharagpur, Indie, 2019-05-06, EN opis.
- [Error Detecting Code: Parity Explained](https://www.youtube.com/watch?v=Bwih7_AT1oI), ALL ABOUT ELECTRONICS, EN opis, 2021-08-28, kraj niepotwierdzony.

Sprawdzenie odsyłaczy i metadanych 27.12.2026. Nie odtwarzano materiałów, nie pobierano filmów ani muzyki, nie potwierdzano licencji do kopiowania. Linki są pomocą terminologiczną, nie poleceniem implementacji metod. Własne tablice, diagram i animacja odnoszą się wyłącznie do papierowego modelu.

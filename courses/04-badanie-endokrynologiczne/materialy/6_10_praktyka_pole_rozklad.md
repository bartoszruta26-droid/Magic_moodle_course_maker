# 6.10 🧩 Pracownia formująca: nacisk, powierzchnia i rozkład na papierowej planszy

**Cel powiązany z modułem 6.10:** rozróżnianie wielkości fizycznych oraz opisów ilościowych przed interpretacją informacji. Uczymy się zależności ilorazowej między fikcyjną liczbą żetonów a powierzchnią planszy. To samodzielny materiał dodatkowy, nie część oceniania, bez progu zaliczenia.

> Wszystkie liczby i obiekty są wymyślonymi elementami makiety drukarskiej. Nie przedstawiają organizmu, pomiaru medycznego, urządzenia diagnostycznego ani próby fizycznej. Nie wykonujemy żadnego działania na człowieku; nie wyprowadzamy wniosków o zdrowiu. Pojęcia z mechaniki służą wyłącznie do nauki rozumowania i komunikacji.

**Czas:** 155 minut, w tym 115 minut praktyki. Przygotuj kartkę, linijkę do rysowania linii na papierze, ołówek i gumkę; wszystkie zadania da się zrealizować także w zwykłym pliku tekstowym lub ustnie z pomocą poniższych tabel. Nie są potrzebne przyrządy, obiekty do obciążania ani doświadczenia fizyczne.

## 🎯 Efekty samodzielnej pracy

Po zakończeniu potrafisz:

- rozróżnić sumę przydzielonych żetonów, liczbę zajętych pól i iloraz opisujący umowny rozkład;
- uzasadnić, dlaczego zmiana wielkości planszy przy stałej liczbie żetonów różni się od zmiany liczby żetonów przy stałej planszy;
- przedstawiać rozkład lokalny i uśredniony na obszarach o różnej powierzchni;
- zrekonstruować możliwe układy po otrzymaniu niepełnej dokumentacji, nie przypisując nieznanej wartości zmyślonego szczegółu;
- odróżnić zmianę skali wydruku od zmiany modelu obiektu oraz zapisać wniosek z ustalonymi jednostkami;
- opracować krótką etykietę z jasnym mianownikiem i zakresem obserwacji.

## 📘 Idea fizyczna i jej granice

W mechanice ciśnienie jest wielkością opisującą składową siły prostopadłą odniesioną do powierzchni. Jeżeli opis dotyczy całej powierzchni, stosunek całkowitej składowej normalnej i jej pola reprezentuje średnią. Nie mówi jednak, jak rozkłada się oddziaływanie w każdym punkcie. To ważne rozróżnienie między wielkością całkowitą i intensywnością rozkładu. Zależność z podręczników fizyki jest tutaj jedynie punktem odniesienia do matematyki papierowej, a nie modelem narządu ani instrukcją praktyki klinicznej.

Wprowadzamy makietę składającą się z rozłącznych kwadratów. Na rysunku każdym kwadratem jest jedno pole umowne, a kolorowe kropki oznaczają żetony. Nie waloryzujemy kolorów ani nie nadajemy im znaczenia biologicznego. Oznaczenie N jest liczbą żetonów, A liczbą pól, a g=N/A gęstością żetonów w modelu. Żetony mogą występować wielokrotnie w jednym polu. Wartość g nie musi być całkowita. Wartość połowy żetonu na pole opisuje średnią z grupy pól, nie oznacza przecięcia żetonu.

Jeżeli przekształcenie zmienia oba składniki ilorazu w jednakowych proporcjach, jego wartość pozostaje stała. Jeżeli zwiększa wyłącznie mianownik, zmniejsza średnią. Jeżeli zmienia krotność tylko licznika, średnia zmienia się w tej samej proporcji co licznik. Każde z tych zdań wymaga ustalenia, czy mówimy o tym samym obszarze, tej samej jednostce i tej samej regule zliczania.

W makiecie suma żetonów jest cechą addytywną: można ją zsumować po rozłącznych polach. Średnia nie jest addytywna w podobny sposób. Przy połączeniu obszarów najpierw dodajemy liczniki i mianowniki, następnie dzielimy. Daje to średnią ważoną: każdy obszar ma wagę proporcjonalną do liczby należących do niego pól. Jeżeli wagi są równe, zwykła średnia obu ilorazów daje poprawny wynik. Jeżeli nie są, równe traktowanie obu obszarów może wywołać systematyczny błąd. W praktyce prezentacji informacji szczególnie łatwo o taki błąd, gdy dwie części planszy narysowano jako dwa prostokąty o podobnej wielkości, lecz ich etykiety reprezentują różne liczby pól.

### 🖼️ Cztery etapy

![Oryginalny schemat czterech etapów: N i A, obliczenie ilorazu, ważenie według obszaru, odróżnienie skali wydruku.](../assets/6_10_praktyka_pole_rozklad.svg)

Schemat oryginalny, przeznaczony do edukacji papierowej. Każdy etap ma opis tekstowy podany dalej. Kolor jest pomocniczy; znaczenie wynika z etykiet i wartości.

```mermaid
flowchart TD
 A["📦 Ustal liczbę N i zakres A"] --> B["🧮 Oblicz N/A dla obszaru"]
 B --> C["🧩 Porównaj rozłączne części po ważeniu"]
 C --> D["🔍 Sprawdź skalę, jednostkę i brakujące pola"]
 D --> E["📝 Zapisz wniosek z ograniczeniem"]
```

Alternatywa: najpierw zapisz licznik i mianownik, potem oblicz iloraz, następnie przy łączeniu części użyj rzeczywistych pól jako wag, sprawdź wersję i zakres danych, a na końcu opisz, czego wynik nie określa.

**Interakcja do wyboru:** [H5P cztery warstwy rozkładu](../h5p/6_10_praktyka_cztery_warstwy_rozkladu.h5p) zawiera mapę z punktami, cztery fazy do przewijania, opcjonalną jednokrotną animację i trzy pytania z feedbackiem. Dostępna alternatywa tekstowa jest w aktywności i poniżej. Pakiet zawartości sprawdzono statycznie, nie na działającym Moodle.

## 🔎 Rozwiązany przykład

Kartka K ma dwa pola w części L i sześć pól w części P. W L wydrukowano łącznie osiem żetonów, a w P dwanaście. Szkic przedstawia dwa prostokąty wyróżnione literami, lecz ich wielkości graficzne nie mają znaczenia.

| Obszar | N | A | g |
|---|---:|---:|---:|
| L | 8 | 2 | 4 |
| P | 12 | 6 | 2 |
| K | 20 | 8 | 2,5 |

Gdyby ktoś zapisał (4+2)/2=3, podałby średnią dwóch etykiet, traktując obie części jako równoważne. Wynik odpowiada innemu pytaniu, nie opisuje gęstości całej kartki. Po rozłożeniu średnich na pola otrzymamy dwa pola o średniej cztery i sześć o średniej dwa: (2×4+6×2)/8=2,5. Równość dwóch sposobów jest dobrym sprawdzeniem odwracalności rachunku. Z tych samych liczb nie znamy liczby żetonów w pojedynczym polu. W L możliwe są przykładowo rozkłady 4 i 4 albo 6 i 2. Kolejność przestrzenna jest w obu sytuacjach dodatkową informacją, której tabela nie zawiera.

W nowej wersji grafik powiększył rysunek w obu kierunkach dwukrotnie, ale nie dodał żadnego pola logicznego ani żetonu. Wciąż N=20 i A=8 w jednostkach modelu. Pole fizycznego obrazu na stronie zwiększyło się czterokrotnie. Gdyby mierzyć średnią względem powierzchni papieru, byłoby to inne pytanie z inną jednostką. Nie wolno zamieniać tych mianowników bez zaznaczenia zmiany definicji. W naszej pracowni pozostajemy przy polach logicznych.

Zapis poprawny: „Dla ośmiu pól modelu K iloraz wynosi 2,5 żetonu na pole; nie ustalono rozkładów wewnątrz części L i P. Zmiana wielkości wydruku nie zmieniła modelu”. Zauważ, że zdanie mówi zarówno o wyniku, jak i o jego zakresie. W ten sposób inny czytelnik może odtworzyć rachunek i nie pomyli grafiki z danymi.

## 🧪 Stacja 1 — trzy różne zmiany (20 min)

Otrzymujesz cztery karty projektu plakatu. Wiersze są odrębnymi wariantami, nie kolejnymi momentami obserwacji.

| Karta | żetony N | pola A |
|---|---:|---:|
| R | 24 | 6 |
| S | 24 | 12 |
| T | 36 | 9 |
| W | 48 | 6 |

Narysuj paski z odpowiednią liczbą pól albo opisz je długimi i krótkimi liniami. Rozpisz każdy rachunek przed podaniem wyniku. Na osobnej kartce uporządkuj warianty według N i według g. Sprawdź, czy obie kolejności się pokrywają. Jeśli nie, wskaż parę kart, która pokazuje różnicę relacji; sprawdź też, czy istnieje ścisłe odwrócenie kolejności. Nie używaj wyłącznie przymiotników większy lub mniejszy; dopisz, która wielkość jest przedmiotem porównania.

Następnie opisz trzy przekształcenia z punktu widzenia karty R: podwojenie A i pozostawienie N, zwiększenie obu wielkości półtora raza, podwojenie N przy stałym A. Obok każdego zapisz iloraz nowego g do początkowego g. Dopiero wtedy powiedz, czy warianty są równoważne w sensie g, czy w sensie pełnego opisu. Samo zachowanie średniej nie wystarcza do uznania dwóch plansz za identyczne.

Na zakończenie wymyśl jeszcze jeden wariant o g takim jak w R, lecz o N i A różnych od R i T. Uzasadnij go przez rozpisanie proporcji, bez zgadywania. Twoje rozwiązanie powinno być czytelne dla osoby, która nie widzi kolorów.

## 🧪 Stacja 2 — nierówne obszary ekspozycji (25 min)

Archiwum plakatów udostępnia trzy wydzielone części M, N i O. Nazwa N części nie oznacza zmiennej N używanej przy liczniku; w tabeli stosujemy pełną nazwę „żetony”.

| Część | żetony | pola |
|---|---:|---:|
| M | 6 | 2 |
| N | 10 | 5 |
| O | 4 | 1 |

Oblicz średnią każdej części, średnią całej ekspozycji i zwykłą średnią trzech etykiet. Pokaż, który wynik odpowiada pytaniu o pojedyncze pole wybrane spośród wszystkich ośmiu. Jeśli otrzymasz wartość niecałkowitą, nie próbuj przedstawiać części żetonów jako przedmiotów. Mów o średniej. Dodatkowo rozważ inny wybór losowy: najpierw wybieramy jedną z trzech części z równą szansą, potem pole wewnątrz niej. Jak zmienia się sens oczekiwanej wartości? Nie wykonuj rzeczywistego losowania; użyj rachunku.

Grafik zaproponował połączenie M i O w część X. Nie zmieniono rozmieszczenia żetonów. Wykonaj rachunek najpierw dla X, a potem dla X i N. Powinien dać poprzedni wynik dla całej ekspozycji. Jeśli różni się, sprawdź, czy zastosowano właściwe wagi lub zaokrąglono wartość pośrednią. Zachowuj ułamki, aż rachunek dobiegnie końca. Przygotuj krótką notatkę, jaka wielkość jest niezmiennikiem przy przegrupowaniu.

Zaprojektuj jeszcze alternatywne przedstawienie: trzy jednako wysokie kolumny dla części, lecz szerokości proporcjonalne do pól. Wpisz g wewnątrz każdej kolumny, a pod spodem N. Nie wyciągaj wniosków z samej szerokości lub samej wysokości schematu. Zaznacz, że kolumny są kodem graficznym opisującym znane liczby.

## 🧪 Stacja 3 — rozkład lokalny i jego utrata (25 min)

Trzy szkice sześciopolowej mozaiki mają następujące liczebności, odczytane w kolejności od lewej do prawej:

| Szkic | pole 1 | pole 2 | pole 3 | pole 4 | pole 5 | pole 6 |
|---|---:|---:|---:|---:|---:|---:|
| A | 2 | 2 | 2 | 2 | 2 | 2 |
| B | 0 | 4 | 0 | 4 | 0 | 4 |
| C | 4 | 0 | 4 | 0 | 4 | 0 |

Oblicz sumę, średnią, minimum i maksimum każdego wiersza. Następnie dla każdej planszy ustal liczbę pól pustych i liczbę pól niepustych. Opisz różnicę między B i C bez twierdzenia, że jeden jest bardziej skoncentrowany na podstawie samego maksimum. Zdecyduj, które cechy są niewrażliwe na zmianę kolejności, a które potrzebują informacji o położeniu.

Zgrupuj pola w trzy kolejne pary: 1–2, 3–4 i 5–6. Zapisz sumę każdej pary. Co stało się z możliwością odróżnienia trzech szkiców? Czy zachowana suma globalna pozwala odtworzyć indywidualne liczby? Wskaż przykładowy czwarty szkic, który ma takie same sumy par, ale jest odmienny od trzech danych. Wyjaśnij różnicę pomiędzy stwierdzeniem „identyczne dane po agregacji” i „identyczny obiekt przed agregacją”.

Na zakończenie zaproponuj zestaw dwóch dodatkowych etykiet umożliwiających odróżnienie A od B, oraz B od C w tej konkretnej rodzinie kart. Nie twierdź, że taki sam zestaw wystarczy do jednoznacznego odtworzenia dowolnego większego obiektu. Właściwy zakres jest ograniczony do tej podanej rodziny.

## 🧪 Stacja 4 — brakujące pole, niezerowy mianownik (20 min)

W zapisanym katalogu jest pięć pól. Znane są liczby 3, 5, 1 i 3 w polach 1–4. Piąte pole zasłonięto na fotografii. Autor kartki ustalił w tej grze, że w każdym polu może znaleźć się od zera do sześciu żetonów całkowitych.

Oblicz gęstość dla czterech widocznych pól. Następnie wyznacz możliwy zakres gęstości całej piątki. Wypisz wszystkie możliwe wartości, zwracając uwagę, że dane są dyskretne i nie każda liczba z przedziału jest możliwa. Opisz, które informacje pochodzą z zapisu, które z reguł gry, a które są wnioskiem obliczeniowym. Zaproponuj sposób przedstawienia brakującego pola bez sugerowania zera.

Drugie archiwum zawiera kartę całkowicie pustą pod względem powierzchni: definicja nowej karty przewiduje zero pól. Zapis N=0, A=0 nie daje liczbowego ilorazu. Porównaj z odrębną kartą z pięcioma polami i zerem żetonów. Czy można obie oznaczyć jako g=0? Sformułuj odpowiedź dla redaktora, który chce wszędzie wpisać zero dla zachowania estetyki tabeli.

Jeśli później katalog poda brakujące piąte pole jako 4, oblicz nową dokładną średnią całej planszy. Zachowaj wcześniejsze obliczenie jako opis stanu wiedzy przed uzupełnieniem. Nie przepisuj go tak, jakby informacja była znana od początku.

## 🧪 Stacja 5 — model i jego wydruk (25 min)

Projekt P obejmuje prostokąt z trzema kolumnami i dwoma wierszami pól modelu. Ma 12 znaczników. Wydruk W1 przydziela każdemu polu papierowy kwadrat o boku jednej jednostki rysunkowej. W2 przedstawia każdy kwadrat z bokiem trzy razy dłuższym. Logiczne punkty widoczne na tych dwóch wydrukach pozostają te same.

Ustal liczbę pól logicznych, pole graficzne W1 i W2 oraz iloraz N/A w jednostkach logicznych i w jednostkach powierzchni rysunku. Zapisz oba rodzaje mianowników pełnym słowem. Następnie wymyśl wariant W3 o tej samej powierzchni graficznej co W2, lecz z dziewięcioma razy większą liczbą pól modelu. Przyjmij jeden znacznik na każde nowe pole modelu. Oblicz trzy liczby dla W3: logiczne A, N i g. Czy W3 jest równoważny W2? Do odpowiedzi użyj rzeczywistych wartości.

Przygotuj podpis pod grafiką, który jasno rozróżnia „pole logiczne” i „obszar wydruku”. Zaznacz, czego porównanie obrazów bez podpisów nie rozstrzyga. Zaproponuj wersję tekstową dla czytelnika korzystającego z odczytu ekranu. Nie ujmuj wyniku w sposób, który wymagałby rozpoznania koloru. Na koniec opisz, co musiałoby pozostać stałe, aby dwie różne grafiki przedstawiały tę samą planszę.

## 🔁 Samosprawdzenie i dalsza praca

Otwórz [odrębny klucz z rubryką](6_10_praktyka_pole_rozklad_klucz.md) dopiero po samodzielnym wykonaniu stacji. [Dwanaście pytań samosprawdzenia](6_10_praktyka_pole_rozklad.gift) stanowi osobny plik GIFT, nie bank oceniania. Można je odczytać bez importu. Nie ma progu zaliczenia ani konsekwencji dla ocen.

## 📚 Źródła i multimedia

Źródła teorii, bez przenoszenia przykładów medycznych: [OpenStax College Physics, 11.3 Pressure](https://openstax.org/books/college-physics/pages/11-3-pressure) oraz [INTEF, La fuerza que deforma](https://descargas.intef.es/cedec/proyectoedia/fisica_quimica/contenidos/fuerzas_y_fluidos/la_fuerza_que_deforma.html) (Hiszpania, ES). Uzasadniają ogólne rozróżnienie siły, powierzchni i ilorazu; nasze przykłady są autorskie i papierowe.

Multimedia, weryfikacja publicznych opisów 27.12.2026, bez odtwarzania i bez kopiowania nagrań. Daty nieznane wskazano wprost:

- [Jak obliczyć ciśnienie](https://www.youtube.com/watch?v=UrW0KCVF1nI), Matfiz24.pl, Polska PL, około 2013 r. według metadanych wyszukiwania; licencja niepotwierdzona.
- [Tlak a tlaková síla](https://edu.ceskatelevize.cz/video/1634-tlak-a-tlakova-sila), Česká televize, CZ, data nieustalona; link do platformy, licencja ponownego użycia niepotwierdzona.
- [What is Pressure?](https://www.khanacademy.org/science/cambridge-o-level-physics-cie/x0e04e0cb682fb793%3Apressure/x0e04e0cb682fb793%3Awhat-is-pressure/v/what-is-pressure-ur?t=%7Bseek_to_second_number%7D), Khan Academy, USA/międzynarodowe, język urdu według adresu i wersji kursu, data nieustalona, strona wskazuje CC BY-NC-SA dla wideo YouTube. Nie wykorzystujemy materiału graficznego.
- [Effect of different force on same contact area](https://www.khanacademy.org/science/mh-grade-8-science/x0f256b8de9c7cf34%3Aforce-and-pressure/x0f256b8de9c7cf34%3Apressure/v/effect-of-different-force-on-same-contact-area), Khan Academy, międzynarodowy kurs EN, data nieustalona, warunki ponownego użycia niepotwierdzone dla tego odnośnika.

Publiczne linki służą do opcjonalnego poznania słownictwa; nie wykonujemy przedstawionych w nich doświadczeń. Wystarczającą podstawą rozwiązania są powyższe definicje i fikcyjne tabele.

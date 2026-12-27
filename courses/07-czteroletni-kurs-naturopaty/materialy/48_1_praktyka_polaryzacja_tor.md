# 48.1. Praktyka formująca: polaryzacja jako geometria opisu, nie moc oddziaływania

🧭 Temat programowy IV semestru czteroletniego kursu: fizykoterapia, światło, magnetyzm i dźwięk. W tym samodzielnym warsztacie ćwiczymy wyłącznie pojęcie fizyczne polaryzacji fali poprzecznej za pomocą fikcyjnych papierowych sekwencji strzałek. Nie projektujemy źródła światła ani techniki zabiegowej. Nie odtwarzamy dźwięków ani muzyki, nie posługujemy się źródłami promieniowania, urządzeniami, człowiekiem czy jego obrazem. Podane punkty są wymyślonymi współrzędnymi na kartce, bez jednostek fizycznych. Nie wolno ich traktować jako wartości terapeutycznych. Zarezerwuj około godziny i po własnym rozwiązaniu otwórz [klucz](48_1_praktyka_polaryzacja_tor_klucz.md) i [samotest](48_1_praktyka_polaryzacja_tor_samotest.md).

## Pojęcia

Polaryzacja fali poprzecznej dotyczy sposobu, w jaki zmienia się kierunek jej drgań. W elektromagnetyzmie konwencja odwołuje się do kierunku wektora pola elektrycznego; kierunek propagacji jest inną informacją. Polaryzacja nie jest automatycznie barwą, natężeniem, mocą ani częstotliwością. Jedna z najważniejszych umiejętności teoretycznych polega na tym, że nie wnioskujemy o jednej wielkości z etykiety, która opisuje inną. Podstawowe rozróżnienie między polaryzacją liniową, kołową i eliptyczną można przedstawić przez zachowanie końca wektora w ustalonej płaszczyźnie poprzecznej. Przy polaryzacji liniowej koniec porusza się po jednej linii, przy kołowej idealnej opisuje okrąg, a przy eliptycznej elipsę. W ogólności rozróżnienie wymaga informacji o składowych i ich zmianie w czasie. Teoria w źródłach jest znacznie bogatsza niż nasz model.

W modelu rysujemy strzałkę począwszy od ustalonego punktu O o współrzędnych (0,0). Jej koniec zapisujemy jako uporządkowaną parę (x,y). Papierowa plansza nie przedstawia pola elektromagnetycznego ani animacji rzeczywistej fali. Każdy punkt oznacza następną symboliczną klatkę. Kiedy w zadaniu mówi się o idealnym wzorcu liniowym, kołowym albo eliptycznym, narrator z góry definiuje odpowiadającą mu krzywą. Z samych czterech punktów bez informacji o przebiegu pomiędzy nimi nie można ustalić całego toru. Dlatego nie będziemy utożsamiać zgodności kilku próbek z dowodem rzeczywistej, idealnej polaryzacji.

| Kod | Pytanie | Znaczenie |
|---|---|---|
| O | Czy znany jest układ osi i początek? | Współrzędne wymagają odniesienia do tej samej planszy. |
| T | Jaki tor jest zgodny z kompletnym zapisem modelu? | Linia, okrąg, elipsa albo przebieg nieokreślony. |
| K | Czy znana jest kolejność klatek? | Zbiór punktów nie zachowuje kierunku obiegania. |
| G | Czego z rysunku nie można wnioskować? | Inne wielkości są poza zakresem; pojedyncza klatka to nie pełna historia. |

Słowo „kierunek” jest tu używane precyzyjnie. Linia współrzędnych może przebiegać przez punkt O, a strzałka może mieć kolejno przeciwny zwrot. Nadal porusza się po tej samej linii. Nie jest to obrót całej płaszczyzny o pół obrotu. Dla wzorca kołowego wektor zachowuje ten sam moduł, ale zwrot zmienia się wraz z kolejnością klatek. Dla wzorca eliptycznego osie mogą być różne; nie zawsze jednak pokrywają się z poziomą i pionową osią planszy. W naszych uproszczonych obrazach narrator jawnie podaje elipsy o osiach zgodnych z układem współrzędnych. Nie uogólniamy tej konwencji na każdy przypadek fizyczny.

Ważna jest też różnica pomiędzy oznaczeniem dwóch składowych a dwiema niezależnymi strzałkami. Para (x,y) opisuje w tej grze jeden wektor od O do punktu końcowego, a nie dwie osobne karty. Rysując obie składowe, trzeba zachować znak oraz moment. Jeżeli x pochodzi z pierwszej klatki, a y z trzeciej, złożona para może nigdy nie występować w pierwotnym zapisie. W zadaniach nie będziemy konstruować żadnych fal ani procedur; analizujemy dane już występujące w wymyślonym katalogu strzałek.

## Infografika

![Cztery pola: punkt początkowy, tor, kolejność i granica wnioskowania](../assets/48_1_praktyka_mapa_polaryzacji.svg)

*Diagram własny, abstrakcyjny. Układ osi, trzy możliwe wzorce toru, dwie kolejności obiegania i pytajnik przy nieznanym fragmencie.*

```mermaid
flowchart TD
 O["O: wspólne osie"] --> T["T: geometryczny tor"]
 K["K: kolejność klatek"] --> T
 T --> G["G: ograniczenie wniosku"]
 K --> G
```

Alternatywa tekstowa: wybierz właściwą planszę i jej osie, odczytaj punkty końcowe jako pary. Zbadaj, czy pełna zdefiniowana krzywa jest linią, okręgiem albo elipsą. Następnie sprawdź kolejność klatek i osobno wskaż nieznane wartości. Sam kształt nie rozstrzyga natężenia, częstotliwości ani wpływu jakiegokolwiek oddziaływania na człowieka.

## Przykład rozwiązany 🧩

Fikcyjna karta L opisuje wektor od O do kolejnych punktów (2,2), (0,0), (−2,−2), (0,0), a potem powrót do (2,2). W pełnej definicji narratora tor pomiędzy tymi punktami również pozostaje na prostej y = x. To wzorzec liniowy. Strzałka jest skierowana w dwie przeciwne strony tej samej linii. W punktach zerowych strzałka ma długość zero, więc jej zwrot nie jest określony. Nie interpretujemy punktu zerowego jako nowej osi.

Karta C zawiera (2,0), (0,2), (−2,0), (0,−2), powrót do (2,0); narrator definiuje idealny okrąg w tej płaszczyźnie. Zbiorem punktów końcowych opisanych w tabelce są cztery punkty na okręgu. Kolejność prowadzi od dodatniej osi x ku dodatniej osi y w ustalonym układzie. Gdy odwrócimy kolejność, uzyskamy przeciwny zwrot obiegania tego samego geometrycznego okręgu. Nie używamy etykiet „prawoskrętna” i „lewoskrętna”, które w fizyce wymagają jawnej konwencji obserwacji względem kierunku propagacji. W grze mówimy tylko o kolejności na płaskiej kartce. Obie karty mają w niektórych klatkach końce strzałki o różnych odległościach od O, jednak odległości te nie są natężeniem światła. Nie są także informacją o czasie fizycznym ani o skuteczności zabiegu.

## Stacja 1. Kształt toru a pojedyncza strzałka

Odczytaj modele narratora, każdy zawiera pełną definicję pomiędzy klatkami.

| Model | Klatki końca strzałki | Pełny tor |
|---|---|---|
| A | (3,0),(0,0),(−3,0),(0,0) | prosta y=0 |
| B | (0,2),(0,0),(0,−2),(0,0) | prosta x=0 |
| C | (2,2),(0,0),(−2,−2),(0,0) | prosta y=x |
| D | (3,0),(0,3),(−3,0),(0,−3) | okrąg |
| E | (4,0),(0,2),(−4,0),(0,−2) | elipsa |
| F | (3,0),(0,3) | reszta przebiegu nieznana |

Zaklasyfikuj każdy model z uzasadnieniem. Dla A–C wyjaśnij różnicę między osią linii a chwilowym zwrotem strzałki. Dla D i E porównaj długości na czterech podanych osiach; używając definicji pełnego toru, wyjaśnij różnicę między okręgiem oraz elipsą. Dla F zaproponuj dwa odmienne przebiegi zgodne z danymi.

Zapisz odpowiedź na stwierdzenie „F musi być modelem kołowym, bo ma dwie takie same długości strzałki”. Jakiego typu informacji brakuje? Czy dwa punkty F mogą należeć do toru D, a mimo to nie dowodzić tożsamości całych torów? Podaj własną ostrożną parafrazę, która zachowuje oba podane punkty, nie rozstrzygając reszty. Nie rysuj żadnego rzeczywistego sprzętu; wszystkie obiekty to strzałki na kartce.

## Stacja 2. Kolejność, odwrócenie i zmiana początku odczytu

Narrator definiuje trzy sekwencje na tym samym okręgu:

- S1: (2,0),(0,2),(−2,0),(0,−2), powrót do (2,0).
- S2: (2,0),(0,−2),(−2,0),(0,2), powrót do (2,0).
- S3: (0,2),(−2,0),(0,−2),(2,0), powrót do (0,2).

Przepisz każdą jako ciąg etykiet Wschód, Północ, Zachód, Południe, przyjmując, że dodatnie x oraz y to odpowiednio Wschód i Północ. Określ, które sekwencje mają tę samą kolejność cykliczną, lecz inny początek odczytu, a które przeciwną kolejność. Rysując odpowiedź, utrzymuj osie stałe. Porównaj S1 i S3: czy początkowe klatki są identyczne? Czy różnica pierwszej klatki wymaga innego toru? 

Redaktor katalogu przepisuje każdą sekwencję jako nieuporządkowany zbiór czterech punktów. Jakie informacje zachowa, a jakie utraci? Czy da się z takiego zbioru samodzielnie odtworzyć S1 zamiast S2? Co trzeba wiedzieć, by odróżnić zwrot obiegania od zmiany orientacji wydruku? Wystarcza tekstowa odpowiedź; nie generujemy pola ani fali.

## Stacja 3. Pary składowych i mylne zestawienie

W fikcyjnym modelu E zapisano cztery kolejne pary (4,0),(0,2),(−4,0),(0,−2). Narrator uzupełnia, że pełny tor to elipsa. Redaktor pomocniczy sporządził inną tabelę x: 4, 0, −4, 0 oraz y: 2, 0, −2, 0. Złożył je według miejsc w kolumnach i uzyskał (4,2),(0,0),(−4,−2),(0,0). W tej drugiej tabeli wiersze y omyłkowo przesunięto o jedną klatkę cyklu. 

Wypisz prawidłowe i błędne pary oraz wskaż, w których wierszach powstały pary niewystępujące w oryginale. Czy z drugiej tabeli punktowej można wiarygodnie nazwać pełny tor linią? Warto zauważyć, że błędnie złożone pary leżą na jednej prostej y=x/2, ale nie jest to obserwacja rzeczywistej zmiany geometrycznego toru. Nie mamy też opisu przebiegu pomiędzy błędnie złożonymi klatkami. Jak powinien brzmieć raport o różnicy? Rozważ, czy taka zamiana jest jedynie zmianą kolejności kompletnych par, czy narusza ich wewnętrzne powiązanie. Którą informację w katalogu należałoby zachować, aby sprawdzić, czy składowe dotyczą tej samej klatki?

## Stacja 4. Układ odniesienia i odbicie wydruku

Oryginalny plakat modelu D ma układ x dodatnie w prawo, y dodatnie w górę. Tekst kolejnych klatek to (3,0),(0,3),(−3,0),(0,−3). Kopia graficzna została odbita w poziomie, ale nie odbito osi i ich napisów. W kopii znaki x są przeciwne, y pozostają bez zmian. Druga kopia to obrót całej planszy, łącznie z osiami i napisami, o pół obrotu względem czytelnika. Narrator potwierdza w drugim przypadku, że współrzędne punktów względem obróconych osi nie zmieniły się.

Dla pierwszej kopii podaj nową kolejność punktów względem niezmienionych osi. Określ, czy pełny tor geometryczny pozostaje tym samym okręgiem i czy zmienił się zwrot jego obiegania na kartce. W drugim przypadku rozróżnij zmianę położenia fizycznego wydruku od zmiany współrzędnych względem jego własnego układu. Czy można traktować oba przekształcenia jako dowód innego stanu pierwotnego modelu? Wymyśl zapis z oznaczeniem wersji planszy, który pozwoli odróżnić oryginał, odbicie grafiki przy stałych osiach i obrót całej planszy z osiami.

## Stacja 5. Recenzja opisu czterech modeli

Redaktor wystawy napisał: „Modele liniowe mają tylko jeden zwrot strzałki, modele kołowe można rozpoznać po dowolnych dwóch klatkach, model eliptyczny ma większą moc niż kołowy, zaś odwrócona kolejność oznacza inny geometryczny okrąg”. Ma do dyspozycji wyłącznie dane A–F ze stacji 1, sekwencje S1–S3 oraz pełne definicje narratora. Nic nie mówi o fizycznej mocy, barwie, częstotliwości, czasie ani o zjawiskach medycznych. Popraw każde zdanie z uzasadnieniem.

Następnie przygotuj własny opis czterech typów informacji: o osi odniesienia, kompletnym torze, kolejności odczytu i brakach danych. Przy każdym podaj przykład z jednej ze stacji. Wskaż jawnie dwa przypadki, w których takie same długości strzałek albo same punkty końcowe nie rozstrzygają całego zapisu. Na końcu dodaj zastrzeżenie, że z tego modelu geometrycznego nie wynika żadne postępowanie w fizykoterapii. Jak zachować przydatność ćwiczenia, nie nazywając go badaniem rzeczywistej fali? 

## Interaktywna powtórka i źródła

[H5P](../h5p/48_1_praktyka_mapa_polaryzacji.h5p) przewiduje cztery odkrywane pola, cztery fazy, własną krótką animację graficzną i trzy pytania z feedbackiem. Uczestnik może zamiast animacji przeczytać tabelę i przykład; nie przeprowadzono importu ani renderu w Moodle.

- OpenStax, [Fizyka dla szkół wyższych, tom 3, 1.7 Polaryzacja](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-3/pages/1-7-polaryzacja), PL, podstawowy kontekst pojęciowy.
- MIT OpenCourseWare, [Lecture 17: Polarization, Polarizer](https://ocw.mit.edu/courses/8-03sc-physics-iii-vibrations-and-waves-fall-2016/pages/part-iii-optics/lecture-17/), EN, kurs z jesieni 2016, tylko rozróżnienie typów polaryzacji.
- MIT OCW, [17. Polarization, Polarizer](https://www.youtube.com/watch?v=TjxR7lAwWhI), EN, ten sam wykład kursu dostępny na YouTube, nie niezależne źródło.
- Studenci kursu FS0406, Universidad de Costa Rica, [¿Cómo funciona un polarizador de luz de rejillas paralelas?](https://www.youtube.com/watch?v=C9XzebPYTJE), ES, Kostaryka, projekt IIS-2025, opis potwierdza animacje różnych stanów polaryzacji; nie wykorzystujemy opisanego mechanizmu urządzeń.
- Universidad Miguel Hernández de Elche, [Cristales líquidos y moduladores espaciales de luz para óptica difractiva y control de…](https://www.youtube.com/watch?v=QxFfU75GtpY), ES, Hiszpania, data dzienna niepotwierdzona, publikacja około 2023 r.; kontekst słownictwa, nie wskazówki techniczne.

Metadane sprawdzono 27.12.2026; materiałów nie odtwarzano. Linki służą wyłącznie do orientacji w teorii. Nie potwierdzono swobodnych praw reprodukcji wszystkich nagrań. Niczego z nich nie kopiujemy, nie wykorzystujemy instruktaży aparatury i nie odtwarzamy żadnego chronionego dźwięku. Własne schematy są abstrakcyjne, bez procedur fizykoterapeutycznych.

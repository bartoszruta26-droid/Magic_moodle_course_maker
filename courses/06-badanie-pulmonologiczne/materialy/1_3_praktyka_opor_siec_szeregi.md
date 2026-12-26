# 1.3. Fizjologia oddychania — opór zastępczy w modelu połączeń szeregowych i równoległych

## 🎯 Samodzielna praktyka formująca

W nauce fizjologii spotyka się uproszczone modele, które pozwalają zrozumieć, dlaczego sposób połączenia elementów ma znaczenie dla własności całej sieci. Model nie jest tożsamy z układem oddechowym. Celem tego arkusza jest wyłącznie matematyczne rozróżnienie oporu pojedynczego elementu, oporu zastępczego szeregu i grupy równoległych gałęzi w fikcyjnej, idealizowanej sieci. Te same liczby wpisane na kartach mogą prowadzić do różnych wyników, jeśli zmieniają się jawne połączenia.

**Granice:** wszystkie żetony, sieci i wartości R są umowne i bezwymiarowe; nie oznaczają dróg oddechowych, ciśnień, parametrów wentylacji, wydolności, określonych urządzeń ani pomiarów osoby. Nie wykonujemy badań, nie prowadzi się prób oddechowych, nie operujemy aparaturą, nie dobieramy leczenia. Nie używamy rzeczywistych danych fizjologicznych, medycznych progów, kryteriów diagnostycznych ani zaleceń. Źródła dotyczą abstrakcyjnej algebry liniowych połączeń; analogia nie potwierdza, że płuca w konkretnym stanie zachowują się jak nasz papierowy schemat. Treść wymaga przeglądu merytorycznego specjalisty przed rzeczywistym wykorzystaniem w kształceniu.

Po pracy potrafisz:

- rozpoznać punkt początkowy, końcowy, kolejność i rozgałęzienia na podstawie jawnego opisu;
- policzyć opór zastępczy szeregowy i równoległy w ustalonym modelu;
- odróżnić sumę oporów od sumy ich odwrotności, bez mieszania jednostek;
- uprościć sieć mieszaną etapami z zachowaniem wspólnych końców;
- odróżnić wykluczoną gałąź od gałęzi o nieznanej wartości;
- jasno opisać, co wynika z oporu zastępczego, a czego nie można z niego ustalić.

Przygotuj kartkę i ołówek. Wszystkie schematy są podane w formie opisów i można je odczytać bez grafiki. Rozwiązania porównaj z osobnym kluczem. H5P stanowi pomoc formującą, nie narzędzie oceny klinicznej ani obowiązkowy sprawdzian.

## 📖 Wprowadzenie: topologia i reguły papierowego modelu

W fizyce układów liniowych opór zastępczy służy do opisu własności całej grupy między wskazanymi końcami. W połączeniu szeregowym sumuje się poszczególne opory, w równoległym sumuje się ich odwrotności, aby wyliczyć opór całej grupy [1, 2]. O tym, którą regułę stosujemy, nie decyduje sposób ułożenia prostokątów na kartce, tylko połączenia. W tej pracowni przyjmujemy te reguły jako definicje abstrakcyjnego modelu. Nie przedstawiamy ich jako równań klinicznych, nie stosujemy rzeczywistych wielkości elektrycznych ani pneumatycznych.

Dla dwóch lub większej liczby dodatnich wartości R₁, R₂, ... w szeregu:

Rsz = R₁ + R₂ + ...

W grupie równoległej wszystkie składowe mają tę samą parę końców. Definiujemy odwrotność r = 1/R. Sumujemy odwrotności i odwracamy wynik:

rgr = 1/R₁ + 1/R₂ + ... ; Rr = 1/rgr.

Zakładamy dodatnie, skończone wartości oraz połączenia bez dodatkowych nieopisanych elementów. W sieci szeregowej dane żetony stoją kolejno, a ich węzeł pośredni nie prowadzi do innej gałęzi. W grupie równoległej oba końce są wspólne. Jeśli węzeł pośredni ma dodatkowe połączenie, nie wolno po prostu połączyć dwóch sąsiadujących wartości jak szeregu. Przy redukcji sieci mieszanej zawsze zapisz, które końce zachowuje zastępowany fragment.

| Pojęcie | Znaczenie w arkuszu | Czego nie rozstrzyga |
|---|---|---|
| R elementu | Dodatnia umowna liczba wpisana na żetonie | Ani charakteru, ani rozmiarów rzeczywistej struktury |
| r = 1/R | Odwrotność liczby R | Nie jest rzeczywistą miarą kliniczną |
| Szereg | Kolejne elementy jednej gałęzi | Nie oznacza większej lub mniejszej wydolności człowieka |
| Równoległość | Gałęzie mające wspólne oba końce | Nie opisuje liczby rzeczywistych dróg oddechowych |
| R zastępczy | Wynik redukcji między danymi punktami | Nie rekonstruuje całej wewnętrznej sieci |

Dla dodatnich wartości szeregowa suma jest większa niż którakolwiek pojedyncza wartość, jeżeli grupa ma co najmniej dwa elementy. W przypadku co najmniej dwóch dodatnich skończonych gałęzi równoległych R zastępczy jest mniejszy niż każda z wartości indywidualnych. Można to sprawdzić, obserwując dodatnią sumę odwrotności. Stanowi to kontrolę rachunku, a nie normę kliniczną.

Ważne jest również rozdzielenie trzech stanów: gałąź jawnie obecna z podanym R, gałąź jawnie wyłączona z modelu oraz gałąź opisana jako obecna, ale bez podanej wartości. Przypadek „wyłączona” oznacza, że w tym zadaniu gałęzi nie liczymy. Przypadek „nieznana” nie pozwala obliczyć dokładnej sumy odwrotności. Nie możemy wpisać tam zera, gdyż zero nie spełnia założenia dodatniego R, a odwrotność zera byłaby nieokreślona. Nie nadajemy brakującej wartości arbitralnej interpretacji. Można wyrazić rozwiązanie symbolicznie, jeżeli brak jest jednego z danych. Nie jest ono jednak odczytem faktycznej liczby.

Dwa różne modele mogą mieć ten sam wynik między końcami. Na przykład jeden żeton 4 oraz dwa żetony połączone szeregowo 1 i 3 dają R zastępcze 4. To równość wartości według przyjętej reguły, nie dowód równej liczby elementów, identycznej struktury, reakcji na zmianę pojedynczej gałęzi lub właściwości biologicznych. To ograniczenie będzie ważne w ostatniej stacji.

## 🗺️ Infografika i schemat decyzji

![Cztery karty: dwa elementy R=2 i R=6 w szeregu dają R=8; te same w grupie równoległej dają R=1,5; redukcja fragmentu z zachowaniem końców; odrębne sieci mogą mieć R=4.](1_3_praktyka_opor_siec_szeregi.svg)

Autorski schemat umownych żetonów, nie obraz anatomii, obwodu użytkowego czy urządzenia. Wszystkie liczby bezwymiarowe.

```mermaid
flowchart TD
 A["Odczytaj końce i wartości żetonów"] --> B{"Znane połączenia i wartości?"}
 B -->|Nie| C["Zapisz zakres nieustalony"]
 B -->|Tak| D{"Szereg czy równoległość?"}
 D -->|Szereg| E["Suma R"]
 D -->|Równoległość| F["Suma 1/R i odwrócenie"]
 E --> G["Zachowaj końce zastępowanego fragmentu"]
 F --> G
 G --> H["Powtórz dla pozostałej sieci lub zapisz wynik"]
 C --> I["Opis bez wniosków klinicznych"]
 H --> I
```

Alternatywa: najpierw identyfikujemy końce i wartości elementów, następnie rozstrzygamy ich połączenie. Szereg oznacza sumę R, równoległość sumę odwrotności. Zastępujemy fragment, zachowując jego końce, i odnotowujemy ograniczenia.

## ✍️ Przykład rozwiązany krok po kroku

Karta A przedstawia żetony R=2 oraz R=6 połączone kolejno między końcami P i Q. Ich pośredni węzeł nie ma innych gałęzi. Obliczamy Rsz = 2 + 6 = 8. Karta B przedstawia te same wartości jako dwie odrębne gałęzie mające wspólne końce P i Q. Obliczamy 1/2 + 1/6 = 3/6 + 1/6 = 4/6 = 2/3. Odwrotność tej sumy to 3/2 = 1,5. Kontrola: wynik 1,5 jest mniejszy od 2 i 6, zgodnie z zachowaniem dodatnich wartości równoległych. Porównanie ma sens, ponieważ obie karty opisują te same dodatnie liczby, ale inną organizację połączeń. Nie nazywamy wyniku 8 „gorszym stanem” ani wyniku 1,5 „lepszym stanem”, gdyż żadna karta nie opisuje osoby lub aparatury.

Karta C zawiera najpierw pojedynczy żeton 2, po nim grupę równoległą z wartościami 4 i 4. W grupie rgr = 1/4 + 1/4 = 1/2, Rr = 2. Następnie dodajemy Rsz = 2 + 2 = 4. Zachowujemy w notatce końce grupy i informację, że zastąpiony został właśnie fragment, a nie dwa dowolne prostokąty. Ta sama wartość 4 może należeć do bardzo różnych sieci, więc nie odtwarzamy jej wewnętrznych elementów jedynie z wyniku.

## 🧩 Stacja 1. Te same liczby, inne połączenia

| Karta | Wartości | Jawne połączenie |
|---|---|---|
| D | 3, 6 | szereg P–a–Q |
| E | 3, 6 | dwie gałęzie P–Q |
| F | 4, 4, 4 | jeden szereg P–a–b–Q |
| G | 4, 4, 4 | trzy gałęzie P–Q |

1. Oblicz R zastępczy D i E. Dla E zapisz sumę odwrotności z jednym wspólnym mianownikiem, a potem odwróć wynik.
2. Tak samo oblicz F i G. Porównaj liczbę elementów, wartości pojedyncze i wyniki całych grup.
3. Jeżeli ktoś podaje dla G sumę 12, wskaż zastosowaną błędną regułę. Skontroluj prawidłowy wynik względem pojedynczego R=4.
4. Napisz dwa zdania o D i E: które dane są równe, które różne, oraz dlaczego sama lista liczb nie wystarcza do wybrania reguły rachunkowej.

Przed wykonaniem działań narysuj dla każdej karty dwie wspólne litery P–Q. W szeregu etykiety środkowych punktów pojawiają się kolejno, w równoległości każda gałąź zaczyna się i kończy w tej samej parze punktów. Nie zastępuj nieznanych połączeń przez domyślne połączenia szeregowe.

## 🧩 Stacja 2. Odwrotności i kontrola rachunku

Karta H ma dwie gałęzie P–Q z wartościami 2 i 3. Karta J ma dwie gałęzie P–Q z wartościami 2 i 6. Karta K ma trzy gałęzie P–Q z wartościami 2, 6, 3. Każda wartość jest dodatnią umowną liczbą, bez dodatkowych połączeń.

1. Dla H policz rgr, a potem Rr i podaj wynik w postaci ułamka. Wyjaśnij różnicę między rgr i Rr.
2. Dla J zrób analogiczny rachunek. Sprawdź, czy podanie 2/3 jako oporu zastępczego jest prawidłowe.
3. Dla K ustal sumę odwrotności. Zestaw wynik z H oraz J i wskaż, jak zmienia się R zastępczy po dodaniu trzeciej jawnej gałęzi.
4. Zaproponuj prostą dwuwierszową kontrolę dla siebie: przy dodatnich równoległych wartościach wynik powinien być mniejszy od minimalnego R, a stan pośredni musi być sumą odwrotności.

Nie wyciągaj na tej podstawie wniosków o konkretnej fizjologii. Rozpatrujemy tylko algebrę sieci idealizowanej. Jeżeli ktoś myli R i r, dobrym sposobem na korektę jest zapisanie każdego działania w oddzielnym wierszu, bez przeskakiwania z 1/R do R. Wzór jest poprawny wyłącznie w ustalonej konwencji.

## 🧩 Stacja 3. Redukcja sieci mieszanych

W karcie L żeton 3 leży między P i a; między a i Q są równoległe żetony 4 i 12. W M pomiędzy P i a są równoległe 4 i 12, między a i Q żeton 3. W N między P i Q występują dwie gałęzie: pierwsza składa się z żetonów 3 oraz 3 szeregowo, druga to pojedynczy żeton 6.

1. Rozrysuj L i zaznacz fragment, który można uprościć najpierw. Oblicz R zastępczy tej grupy i pełnej sieci.
2. Oblicz M. Które położenia zostały zamienione względem L, a jaki jest wynik między P i Q?
3. Oblicz N, najpierw redukując pierwszą gałąź szeregowo. Dlaczego nie wolno policzyć 3, 3 i 6 jako trzech równoległych żetonów?
4. Dla N przygotuj dwustopniowy zapis z zachowaniem końców po pierwszej redukcji. Porównaj wynik z L i M, nie sugerując identyczności wewnętrznej sieci.

Jeżeli trzech elementów nie można od razu potraktować jako jednorodnej grupy, należy odnaleźć fragment spełniający warunek połączenia szeregowego lub równoległego. W L i M grupa 4 oraz 12 zachowuje parę końców. W N pierwsza gałąź ma jeden pośredni węzeł bez rozgałęzienia. Nie usuwaj pośredniego punktu w innym modelu, jeśli jest do niego dołączony dodatkowy żeton, którego nie uwzględniono w redukcji.

## 🧩 Stacja 4. Wyłączona gałąź a brak wartości

Karty O–R są fikcyjnymi zapisami stanu sieci dwóch gałęzi, nie zmianami w rzeczywistym układzie.

| Karta | Pierwsza gałąź | Druga gałąź |
|---|---|---|
| O | R=4 | R=4, obecna |
| P | R=4 | wyłączona z modelu |
| Q | R=4 | obecna, R nieznane |
| R | R=4 | stan obecności i wartość nieustalone |

1. Wylicz R zastępczy O i P. Wyjaśnij, dlaczego w P liczymy tylko jedną gałąź, a nie wstawiamy R=0.
2. Dla Q zapisz równanie symboliczne z niewiadomą x>0. Czy można podać dokładną wartość liczbową?
3. Jak odróżnisz Q od R? Jeśli w R nie wiadomo, czy druga gałąź występuje, nie zakładaj nawet postaci sieci z dwóch aktywnych krawędzi.
4. Ułóż krótką etykietę pod każdą kartą z informacją, jaka jest znana wartość albo status nieustalenia. Użyj neutralnego języka bez wyjaśniania przyczyny.

Oznaczenie „nieznane” nie definiuje ani nieskończoności, ani zera. W zadaniu P wyłączenie jest jawnie wpisane i pozwala użyć tylko znanej gałęzi. W Q brak wartości uniemożliwia wyliczenie jednej liczby. Można wskazać symboliczną relację i jej podstawę, ale nie prezentować rozwiązania warunkowego jako rzeczywistego odczytu. W R brak również informacji o połączeniu; potrzebujemy najpierw ustalić stan sieci w modelu.

## 🧩 Stacja 5. Równość wyniku a inna budowa

Model S ma jeden element R=4. T ma dwa elementy szeregowe 1 i 3. U ma dwie gałęzie równoległe 8 i 8. V zawiera jedynie wpis „R zastępczy = 4”, bez opisu wewnętrznego.

1. Sprawdź rachunkiem wyniki S, T i U.
2. Porównaj liczbę elementów w znanych schematach. Wyjaśnij, dlaczego identyczny wynik nie wystarcza do rekonstrukcji budowy V.
3. W fikcyjnym wariancie U1 jedna z dwóch gałęzi 8 zostaje jawnie wyłączona z modelu. Oblicz nowy wynik. Czy analogiczna operacja ma określone znaczenie w V?
4. Napisz krótki raport o wszystkich czterech kartach, odróżniając znany wynik, opisaną budowę i brak wiedzy o wewnętrznych połączeniach. Zaznacz, że nie można z nich wyprowadzić informacji o stanie oddechowym osoby ani o działaniu urządzeń.

## 🔗 Źródła i materiały wielojęzyczne

1. OpenStax, [University Physics Volume 2, 10.2 Resistors in Series and Parallel](https://openstax.org/books/university-physics-volume-2/pages/10-2-resistors-in-series-and-parallel), EN, podręcznik akademicki, reguły algebraiczne i redukcja układów.
2. ZPE, Politechnika Warszawska Wydział Fizyki, [Jak obliczyć opór zastępczy układu oporników połączonych równolegle?](https://zpe.gov.pl/a/przeczytaj/D199FwsL2), PL, objaśnienia połączeń; opisy wskazują CC BY 4.0, linkujemy zamiast kopiować.

| Materiał | Język, wydawca, data | Rola dydaktyczna |
|---|---|---|
| [Film samouczek — opór zastępczy połączenia szeregowego](https://zpe.gov.pl/a/film-samouczek/Db8dUSzQr) | PL, ZPE/Politechnika Warszawska, data niepotwierdzona, CC BY 4.0 wg strony | Podstawy algebraicznej sumy |
| [Spojování rezistorů](https://cs.khanacademy.org/science/fyzika-elektrina-a-magnetismus/xe9fba794b097c46d%3Aelektricky-proud-a-obvody/xe9fba794b097c46d%3Azapojeni-rezistoru/v/ee-series-resistors) | CZ, Khan Academy, data niepotwierdzona, strona wskazuje CC BY-NC-SA | Rozróżnienie połączenia według węzłów |
| [Identifying resistors in series and parallel (Hindi)](https://www.youtube.com/watch?v=I64BKjz2I8w) | HI, Khan Academy India, ok. 2019 | Przykład innego języka opisu kategorii połączenia |

Adresy i publiczne opisy sprawdzono 26.12.2026; nagrań nie odtwarzano, napisów ani praw ponownego użycia nie potwierdzono poza wskazanymi opisami licencji. Nie wykonuj pokazów z aparatami lub obwodami; cały materiał można zrealizować na papierze.

- [Klucz i rubryka samooceny](1_3_praktyka_opor_siec_szeregi_klucz.md)
- [12 pytań samosprawdzenia](1_3_praktyka_opor_siec_szeregi_samosprawdzenie.md)
- [Interaktywny H5P](../h5p/1_3_praktyka_opor_siec_szeregi.h5p) — cztery punkty odkrywania, czterofazowa animacja, trzy pytania i alternatywa. Walidacja statyczna, render Moodle niepotwierdzony.
- Alternatywa bez animacji: A — szereg 2+6=8; B — równoległość 1/(1/2+1/6)=1,5; C — grupa 4 i 4 równolegle daje 2, plus szereg 2 daje 4; D — jeden żeton 4 i dwie różne sieci mogą dawać ten sam wynik.

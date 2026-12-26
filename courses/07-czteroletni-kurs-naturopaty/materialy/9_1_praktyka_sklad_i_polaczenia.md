# 9.1. Biochemia medyczna — skład, łączność i tożsamość modelu

## 🎯 Samodzielna praktyka formująca, semestr I

W biochemii zapis sumaryczny może informować o rodzaju i liczbie atomów w cząsteczce, lecz nie zawsze pozwala ustalić jej budowę ani właściwości. Właśnie dlatego w nauce o strukturach tak ważne są odrębne informacje o połączeniach oraz konfiguracji przestrzennej. W tej pracowni uczymy się rozpoznawać, kiedy dwa przedstawienia opisują tę samą organizację połączeń, kiedy różnią się łącznością mimo tego samego składu i kiedy dostępne dane nie wystarczają do porównania.

**Zakres bezpieczeństwa:** wszystkie modele składają się z abstrakcyjnych żetonów X i Y oraz kresek. X i Y nie oznaczają pierwiastków, substancji ani grup chemicznych. Kreski to umowne krawędzie, nie instrukcje tworzenia wiązań. Nie wyznaczamy واقعیcznych struktur molekularnych, nie przewidujemy ich reakcji, nie planujemy syntezy ani nie rozstrzygamy aktywności biologicznej, działania zdrowotnego lub właściwości toksykologicznych. Nie ma materiału biologicznego, urządzeń, badań ludzi ani danych rzeczywistych. Wszelkie źródła służą wyłącznie rozumieniu podstawowej terminologii nauki.

Przygotuj kartkę i ołówek. Po zakończeniu potrafisz:

- policzyć skład typów żetonów bez mylenia typu z identyfikatorem konkretnego wystąpienia;
- odtworzyć listę połączeń i stopnie węzłów z opisanej karty;
- rozpoznać, kiedy obrócenie rysunku albo zmiana etykiet nie zmienia jego łączności;
- podać jawne przyporządkowanie między dwoma grafami lub wskazać przeszkodę;
- odróżnić równość składu, zgodność łączności i brak informacji o układzie przestrzennym;
- napisać ostrożne porównanie bez dopisywania właściwości chemicznych lub biologicznych.

Uczymy się samodzielnie, nie na ocenę. Wyniki służą wyłącznie autorefleksji; kurs nie nadaje uprawnień medycznych. Przed wykorzystaniem w rzeczywistych zajęciach materiał wymaga przeglądu merytorycznego prowadzącego.

## 📖 Wprowadzenie: trzy warstwy reprezentacji

W słowniku IUPAC [1] pojęcie izomerii konstytucyjnej wiąże się z odrębnymi sposobami połączenia elementów przy zgodnym składzie. W materiałach OpenStax [2] izomeria omawiana jest w kontekście różnorodności struktur związków organicznych. Dla tej pracowni nie potrzebujemy żadnej rzeczywistej struktury: pojęcia inspirują rozróżnienie między składem, łącznością i geometrią w całkowicie abstrakcyjnym modelu. Żaden rysunek w naszym ćwiczeniu nie jest wzorem cząsteczki. Równa liczba żetonów nie oznacza równej funkcji biologicznej. Nie próbujemy ustalić, jakie rzeczywiste związki mogłyby odpowiadać tym modelom.

Przyjmijmy, że każda karta określa skończony graf: węzły reprezentują wystąpienia żetonów, a krawędzie wyłącznie jawne połączenia. Węzeł X1 i węzeł X2 mają ten sam typ X, ale są różnymi wystąpieniami. Zbiór krawędzi jest nieskierowany: X1–Y1 znaczy to samo co Y1–X1. Nie dopisujemy krawędzi w miejscu, gdzie dwie linie na rysunku przypadkowo się przecinają. Jeżeli w opisie występuje podwójna kreska, oznacza ona konkretną umowną cechę połączenia, nie dwa dodatkowe węzły. W tej pracowni nie przypisujemy kreskom miar energii, siły ani mechanizmu tworzenia.

| Warstwa | Pytanie | Dane wystarczające do odpowiedzi |
|---|---|---|
| Skład S | Ile żetonów danego typu jest na karcie? | Lista węzłów i ich typów |
| Łączność Ł | Które konkretne węzły są połączone? | Lista krawędzi lub jawny graf |
| Oznaczenie O | Czy połączenie ma dodatkową kategorię? | Jawna adnotacja dotycząca krawędzi |
| Geometria G | Gdzie znajdują się węzły w reprezentowanej przestrzeni? | Dane przestrzenne, nie sam zbiór krawędzi |

Stopień węzła w prostym grafie to liczba jego sąsiadów. Dla naszej konwencji stopień nie zależy od liczby dodatkowych oznaczeń przypisanych pojedynczemu połączeniu. Suma stopni w grafie nieskierowanym jest dwa razy większa od liczby krawędzi, gdyż każda krawędź ma dwa końce. To narzędzie kontroli rachunku. Nie jest równaniem stechiometrycznym. W grafie o czterech węzłach oraz trzech połączeniach może występować prosta ścieżka albo układ rozgałęziony; w obu przypadkach suma stopni będzie wynosiła sześć. Rozkład stopni jest jednak inny. Zgodność samej sumy nie dowodzi równości łączności.

Dwie karty nazywamy zgodnymi co do łączności, jeśli da się przyporządkować wszystkie węzły jeden do jednego, zachowując typy żetonów i połączenia. Identyfikatory wystąpień są etykietami lokalnymi karty. Nie zakładamy, że X1 na jednej karcie jest tym samym rzeczywistym obiektem co X1 na innej. Wystarczy jawnie określona bijekcja, czyli odpowiedniość, która przypisuje każdy węzeł do jednego innego, nie pomijając ani nie dublując żadnego z nich. Gdy adnotacje połączeń mają znaczenie, odpowiedniość musi również zachować ich kategorie. Sam wygląd rysunku nie przesądza wyniku; trzeba porównać jawne relacje.

W przypadku braku danych nie ustalamy relacji na podstawie atrakcyjności obrazu. Jeżeli karta zawiera znaki X, X, Y, ale nie opisuje połączeń, możemy policzyć S, nie Ł. Jeżeli podano łączność, ale brak przestrzennej konfiguracji, pozostaje ona nieustalona. To rozróżnienie jest ważne w nauce biochemii, ponieważ różne rodzaje reprezentacji zawierają różne informacje. Wyniku formalnego grafu nie wolno zamieniać w przewidywanie efektu zdrowotnego.

## 🗺️ Infografika i schemat decyzji

![Cztery karty: cztery żetony X; ścieżka trzech krawędzi; graf rozgałęziony o tym samym składzie; inny rysunek ścieżki zachowujący jej połączenia.](9_1_praktyka_sklad_i_polaczenia.svg)

Autorski schemat umownych grafów. Każda kreska jest relacją logiczną, nie wiązaniem chemicznym. W pierwszej karcie znamy tylko skład; druga i trzecia mają inny układ krawędzi; ostatnia jest inną reprezentacją ścieżki.

```mermaid
flowchart TD
 A["Policz typy żetonów S"] --> B{"Znane połączenia Ł?"}
 B -->|Nie| C["Ł nieustalone"]
 B -->|Tak| D["Porównaj sąsiadów i stopnie"]
 D --> E{"Istnieje bijekcja zachowująca typy i krawędzie?"}
 E -->|Tak| F["Zgodność w tym zakresie"]
 E -->|Nie| G["Wskaż konkretną różnicę"]
 C --> H["Oddzielnie opisz oznaczenia i geometrię"]
 F --> H
 G --> H
```

Alternatywa: najpierw skład, następnie krawędzie, odpowiedniość typów i sąsiedztwa. Na koniec osobno zapisuje się zakres oznaczeń i geometrii. Brak danych nie jest brakiem połączeń.

## ✍️ Przykład rozwiązany krok po kroku

We wzorcu A są cztery żetony X1, X2, X3, X4 oraz krawędzie 12, 23, 34 (skróty oznaczają połączenia żetonów X o wskazanych indeksach). Skład S to cztery X. Stopnie kolejno 1, 2, 2, 1. Karta B zawiera żetony X5, X6, X7, X8 i krawędzie 56, 57, 78. Rysunek może być inny, ale jest ścieżką 6–5–7–8. Proponujemy odpowiedniość: X1 → X6, X2 → X5, X3 → X7, X4 → X8. Każda krawędź A odpowiada jednej krawędzi B: 12 → 65, 23 → 57, 34 → 78. Wszystkie typy pozostają X i wszystkie cztery wystąpienia mają unikalne przyporządkowanie. Zatem A i B są zgodne co do łączności.

Karta C ma cztery X i połączenia 12, 13, 14. Rozkład stopni to 3, 1, 1, 1. Chociaż skład oraz liczba krawędzi są takie same, w A nie ma węzła o stopniu 3, więc nie istnieje odpowiadający mu węzeł. Nie możemy stworzyć zgodnej bijekcji. Różne połączenia w abstrakcyjnym grafie nie są jeszcze dowodem różnic właściwości rzeczywistych związków. Żadne z trzech przedstawień nie zawiera informacji o geometrii przestrzennej.

## 🧩 Stacja 1. Skład i liczba krawędzi

Otrzymujesz cztery karty z żetonami tego samego typu X:

| Karta | Węzły | Krawędzie |
|---|---|---|
| D | 1,2,3,4,5 | 12,23,34,45 |
| E | 1,2,3,4,5 | 12,13,14,15 |
| F | 1,2,3,4,5 | 12,23,34,45,51 |
| G | 1,2,3,4,5 | nie podano |

1. Oblicz S każdej karty i liczbę krawędzi w D–F. Karta G nie określa, ile połączeń zawiera.
2. Przygotuj tabelę stopni wszystkich węzłów w D–F, sprawdź ich sumę względem liczby krawędzi.
3. Porównaj D i E. Czy równa suma stopni i skład oznaczają tę samą organizację połączeń? Wskaż stopień, którego nie ma w drugiej karcie.
4. Porównaj D i F, a następnie opisz G: co wiemy z listy węzłów, czego nie możemy dopisać z braku krawędzi?

Spróbuj wykonać kontrolę ręcznie: jeden raz policz każdą krawędź jako całość, następnie każdy jej koniec w tabeli stopni. Jeżeli suma jest nieparzysta, prawdopodobnie pominięto jeden koniec lub podwójnie policzono krawędź. Nie uzupełniaj G jako grafu pustego, gdyż brak listy nie stwierdza braku połączeń.

## 🧩 Stacja 2. Inne nazwy, ta sama łączność

Karta H ma pięć żetonów X oznaczonych A, B, C, D, E oraz krawędzie AB, BC, CD, CE. Karta J ma żetony X oznaczone U, V, W, X, Y oraz krawędzie UV, VW, WX, WY. Użyte wielkie litery są identyfikatorami, a wszystkie żetony na obu kartach wciąż mają ten sam typ X. Karta K ma pięć X i krawędzie UV, UW, UX, UY.

1. Wskaż po jednym węźle H i J o stopniu 3. Porównaj ich sąsiadów, a następnie wyszukaj jedyny węzeł o stopniu 2.
2. Ustal bijekcję H → J, zachowując krawędzie, i przepisz wszystkie cztery odpowiadające sobie pary.
3. Zmień przyporządkowanie dwóch liści sąsiadujących z węzłem stopnia 3. Czy uzyskasz drugą poprawną odpowiedniość? Wyjaśnij.
4. Czy możesz wykonać podobną odpowiedniość H → K? Uzasadnij niezgodność, nie powołując się na wygląd narysowanej gwiazdy.

W zadaniu uczysz się wykazywać zgodność konstruktywnie: jeśli potrafisz podać mapowanie i skontrolować wszystkie krawędzie, masz podstawę wniosku. Gdy niezgodność wynika z różnicy stopni, nie trzeba próbować wszystkich rysunków. Samo podobieństwo kształtu na kartce bez sprawdzenia nie wystarcza.

## 🧩 Stacja 3. Typ węzła a jego miejsce

Wzorzec L ma ścieżkę czterech węzłów 12, 23, 34; typy w kolejności to X, X, Y, X. Karta M ma tę samą ścieżkę i typy X, Y, X, X. Karta N ma tę samą ścieżkę i typy Y, X, X, X. Na wszystkich kartach jest jeden Y i trzy X. Numeracja miejsc nie jest tożsamością obiektów: możemy obrócić model albo inaczej nadać numery, ale typy muszą pozostać przypisane do odpowiadających węzłów.

1. Porównaj S wszystkich trzech kart. Czy równość składu wystarcza do ustalenia miejsca Y?
2. Czy L i M mają zgodną łączność z zachowaniem typów? Podaj konkretne przyporządkowanie.
3. Porównaj stopień Y w L i N. Wyjaśnij, dlaczego samo porównanie globalnego rozkładu stopni nie ujawni tej różnicy, a porównanie typu i stopnia razem już tak.
4. Zapisz opis trzech kart w dwóch zdaniach, oddzielając skład, łączność bez typów i łączność z typami. Nie stosuj nazw rzeczywistych związków.

## 🧩 Stacja 4. Dodatkowe oznaczenie krawędzi

Wszystkie węzły P, Q i R mają typ X, a graf jest ścieżką 12, 23, 34. Karta P ma krawędź 12 oznaczoną literą a, pozostałe b. Q ma krawędź 34 oznaczoną a, inne b. R ma krawędź 23 oznaczoną a, inne b. Litery a i b to umowne kategorie relacji, nie nazwy wiązań chemicznych.

1. Policz skład typów węzłów oraz liczbę etykiet a i b na każdej karcie.
2. Ustal zgodność P i Q przy zachowaniu kategorii krawędzi. Podaj mapowanie wszystkich numerów.
3. Porównaj P i R. Jakie stopnie mają końce krawędzi a w każdej karcie? Dlaczego różnica jest przeszkodą dla odpowiedniości z zachowaniem oznaczeń?
4. Czy zdanie „P i R są różne” jest pełne? Rozszerz je, określając, że łączność bez oznaczeń jest zgodna, a z oznaczeniami nie, natomiast geometria pozostaje nieustalona.

W praktyce opis modelu zależy od tego, jakie cechy uznajemy za część porównywanej informacji. Jeśli porównamy wyłącznie połączenia bez oznaczeń, wszystkie trzy karty są ścieżkami. Jeśli oznaczenia należą do definicji, wyniki mogą się różnić. Nie twórz jednego wyniku łącznego dla obu zakresów bez wskazania reguły.

## 🧩 Stacja 5. Rysunek dwuwymiarowy i brak geometrii

Fikcyjna karta S opisuje cztery żetony X i krawędzie 12, 23, 34. Karta T zawiera identyczne informacje i pokazuje wszystkie cztery żetony na jednej prostej na papierze. Karta U ma te same krawędzie, lecz rysunek tworzy kąt między pierwszą i drugą krawędzią. Karta V nie pokazuje żadnego kąta, tylko liczbę czterech żetonów X. Nie podano, czy któryś schemat jest geometrycznym modelem przestrzennym. Ktoś pisze: „U jest inną cząsteczką, bo narysowano ją pod kątem; V na pewno jest ścieżką”.

1. Wskaż, które karty mają ten sam jawny skład i które mają kompletną listę krawędzi.
2. Ustal, czy S, T, U zachowują tę samą łączność; opisz, czy kąty rysunków są informacją o rzeczywistej geometrii.
3. Napisz, jaka informacja jest brakująca w V i dlaczego nie wolno dopisać krawędzi 12, 23, 34.
4. Popraw oba zdania fikcyjnego redaktora. W pierwotnej odpowiedzi zaznacz osobno skład, łączność i geometrię oraz końcowe ograniczenie, że modele nie są rzeczywistymi związkami.

## 🔗 Źródła i materiały wielojęzyczne

1. IUPAC, [Constitutional isomerism, Gold Book](https://goldbook.iupac.org/terms/view/C01285) oraz [Isomer](https://goldbook.iupac.org/terms/view/I03289), EN, aktualne wydanie terminologiczne na dzień sprawdzenia; inspiracja rozróżnienia składu i połączeń.
2. OpenStax, [Biology 2e, 2.3 Carbon](https://openstax.org/books/biology-2e/pages/2-3-carbon), EN, podręcznik akademicki, kontekst różnych reprezentacji struktur. Nie kopiowano wzorów, grafik ani przykładów.

| Materiał | Język, wydawca, data | Wartość edukacyjna |
|---|---|---|
| [Izomeria w węglowodorach](https://zpe.gov.pl/a/izomeria-w-weglowodorach/DU5V6VFHQ) | PL, ZPE, data niepotwierdzona | Kontekst animacji o połączeniach, bez wykonywania działań chemicznych |
| [Strukturní (konstituční) izomery](https://www.youtube.com/watch?v=aNd7QrBP3_o) | CZ, KhanAcademyCzech, ok. 2019 | Odróżnienie składu i układu połączeń |
| [Structural Isomerism in Organic Compounds](https://www.khanacademy.org/science/ka-chemistry-grade-11/x7b9df4d3282049b3%3Ain-in-organic-chemistry-some-basic-principles-and-techniques/x7b9df4d3282049b3%3Ain-in-isomerism/v/structural-isomerism-in-organic-compounds) | EN, Khan Academy, data niepotwierdzona, program edukacyjny Indii | Terminologia, strona wskazuje CC BY-NC-SA; link, bez kopiowania |

Sprawdzone publiczne opisy i adresy 26.12.2026; nagrań nie odtwarzano, nie potwierdzono napisów ani licencji poszczególnych materiałów poza wskazaniem na stronie Khan Academy. Nie dodano przypadkowych materiałów z innych regionów. Nie wykonujemy żadnych działań praktycznych z chemikaliami, a polski model papierowy jest samowystarczalny.

## 🧭 Materiały towarzyszące

- [Klucz i rubryka samooceny](9_1_praktyka_sklad_i_polaczenia_klucz.md)
- [12 pytań samosprawdzenia](9_1_praktyka_sklad_i_polaczenia_samosprawdzenie.md)
- [H5P — interaktywna mapa](../h5p/9_1_praktyka_sklad_i_polaczenia.h5p), cztery punkty odkrywania, cztery fazy, własna animacja i trzy pytania; statycznie zweryfikowany, render Moodle niepotwierdzony.
- Alternatywa H5P bez obrazu: cztery X — tylko skład; ścieżka 12, 23, 34; gwiazda 12, 13, 14 — różna łączność; obrócona ścieżka — ta sama łączność mimo innego wyglądu.

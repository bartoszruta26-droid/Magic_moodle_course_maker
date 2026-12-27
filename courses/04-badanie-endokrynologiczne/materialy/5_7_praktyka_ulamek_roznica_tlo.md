# 5.7. Praktyka formująca: stały ułamek, stała różnica i składnik odniesienia

🧭 Temat programowy: obrazowanie PET/CT i PET/MR, ogólne rozumienie zmienności informacji w czasie. Niniejszy niezależny, **nieoceniany** materiał służy wyłącznie lekturze matematycznych opisów fikcyjnego katalogu punktów. Nie przedstawia prawdziwych znaczników, rozpadu rzeczywistej substancji, radioaktywności, pomiarów obrazowych, ustawień skanera ani danych osób. Nie wykonujemy żadnej czynności klinicznej, obliczeń dawki, korekty rozpadu w rzeczywistym badaniu lub użycia aparatury. Umowne kroki i punkty nie mają jednostek fizycznych. Po samodzielnym wykonaniu stacji otwórz [klucz](5_7_praktyka_ulamek_roznica_tlo_klucz.md) i [samotest](5_7_praktyka_ulamek_roznica_tlo_samotest.md).

## Kontekst teoretyczny

Funkcje malejące nie są wszystkie tym samym rodzajem funkcji. W elementarnej matematyce stały ułamek pozostający po każdym równym kroku prowadzi do zależności wykładniczej; stała odejmowana wielkość prowadzi do zależności liniowej. Czas potrzebny na zmniejszenie dodatniej wielkości o połowę może mieć stałą wartość w modelu wykładniczym, natomiast w innych modelach zależy od miejsca rozpoczęcia opisu. W fizyce jądrowej określenie okres półtrwania ma precyzyjnie zdefiniowany kontekst. To pojęcie ogólne, nie wolno utożsamiać go z dowolnym zaobserwowanym spadkiem informacji. W ćwiczeniu nie obliczamy parametrów radioizotopów ani ich zachowania w realnych badaniach. Zajmujemy się wyłącznie niezależnym modelem matematycznym, który ułatwia rozpoznanie typów zmiany.

W modelu papierowego archiwum „Motyl” liczba Y to liczba umownych punktów na karcie statystycznej. Autor z góry definiuje nieujemne wartości kolejnych kroków o jednakowym rozmiarze. Nie są to zdarzenia losowe ani liczby fotonów. Dla modelu D narrator odejmuje od dotychczasowej liczby tę samą różnicę d, jedynie w podanym zakresie, bez przedłużania poza ustalony koniec. Dla modelu U mnoży każdą bieżącą liczbę przez ten sam ułamek q, pomiędzy zerem a jednością. Dla modelu T suma zawiera także umowny stały składnik B, który opisuje osobną kategorię punktów. Jeśli maleje tylko część zmienna, suma B+U nie zachowuje na ogół stałego ilorazu pomiędzy sąsiednimi krokami. Wymaga to rozdzielenia składników zamiast automatycznego traktowania sumy jako jednorodnego przebiegu.

| Kod | Pytanie | Znaczenie |
|---|---|---|
| D | Jaka jest różnica kolejnych wartości? | Stały ubytek bezwzględny w oznaczonym zakresie. |
| U | Jaki ułamek wcześniejszej wartości pozostaje? | Stały iloraz, jeżeli wartości są dodatnie i reguła obowiązuje. |
| T | Czy suma obejmuje składnik umownie stały? | Zmienna część oraz osobny składnik odniesienia. |
| G | Jaki fragment i początek opisujemy? | Granica wnioskowania oraz inność niepełnego zapisu. |

Jeżeli dwa modele mają taki sam pierwszy spadek, może on odpowiadać różnym regułom. Przy wartości początkowej 40 spadek do 20 można opisać zarówno odjęciem 20, jak i mnożeniem przez 1/2. Kolejny krok może już je rozróżnić, o ile jego przebieg zdefiniowano. Podana para wartości nie ustala pełnego modelu. Również niestały iloraz sumy nie rozstrzyga, czy zmienna część podlega stałemu ułamkowi: należy znać skład. W ćwiczeniu wartości składowe są umownymi, jawnie podanymi liczbami; nie uczymy się odejmować tła rzeczywistego obrazu lub interpretować bieżących parametrów medycznych. 

Wreszcie określenie początku obserwacji to osobny problem. Jeżeli fragment zaczyna się w trzecim kroku całej historii, pierwsza wartość fragmentu nie musi być pierwszą wartością całego przebiegu. Porównanie „po jednym kroku” wymaga zdefiniowania punktu odniesienia. W zapisie o nierównych odstępach nie wolno też automatycznie liczyć każdego sąsiedniego wiersza jako tego samego liczbowego kroku. W zadaniach autor wskazuje wszystkie odstępy. Nie przeliczamy ich na sekundy lub inne jednostki fizyczne.

## Mapa pojęć

![Mapa D, U, T i G: różnica, ułamek, skład i granica](../assets/5_7_praktyka_mapa_ulamek_roznica.svg)

*Diagram własny – cztery modele papierowych kart: stała różnica, stałe dzielenie, suma ze stałym składnikiem i niepełny zapis. Nie obraz medyczny ani rzeczywisty zanik radioaktywny.*

```mermaid
flowchart TD
 Y["Kolejne punkty katalogu"] --> D["D: porównaj różnice"]
 Y --> U["U: porównaj ilorazy"]
 Y --> T["T: odrębne składniki"]
 D --> G["G: zakres oraz punkt odniesienia"]
 U --> G
 T --> G
```

Alternatywa: rozpocznij od równych, jawnie opisanych kroków. W każdym przedziale porównaj różnicę oraz ułamek pozostający. Jeżeli narrator podał oddzielne składniki sumy, analizuj ich reguły osobno. Nie wyprowadzaj pełnej historii ani przyczyny z fragmentu tabeli.

## Rozwiązany przykład 📝

Model A: 48,24,12,6, każdy kolejny krok dzieli wartość przez 2. Kolejne spadki bezwzględne to 24,12,6, ale pozostają zawsze połowy poprzedniej wartości. Model B: 48,36,24,12, każdy krok odejmuje 12. Spadki wynoszą stale 12, lecz ułamki pozostające to 3/4,2/3,1/2. Obydwa przebiegi maleją. Nie są jednak tym samym typem reguły. W A wartości w kolejnych dwóch krokach razem mnożą się przez 1/4 w stosunku do wartości przed tymi krokami. W B różnica po dwóch krokach wynosi 24, mimo różnych ułamków.

Model C: podane przez narratora dwie kategorie, stała 12 oraz zmienna 36,18,9. Suma wynosi 48,30,21. Sama suma nie zmniejsza się o połowę, choć zmienna kategoria podlega dzieleniu przez 2. Ułamki sum to 30/48 oraz 21/30, a ułamki części zmiennej to 18/36 i 9/18. Wniosek: „W modelu C maleje określona część zmienna o stały ułamek, w sumie występuje także osobno podana stała kategoria”. Nie wnioskujemy, że każdy ciąg z podobnym przebiegiem ma dokładnie taki skład. W przykładzie skład jest dany przez narratora. W zadaniu nie definiujemy żadnego rzeczywistego sygnału ani techniki jego poprawiania.

## Stacja 1. Pierwsza różnica i dalszy przebieg

| Model | Krok 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| K | 64 | 32 | 16 | 8 |
| L | 64 | 32 | 0 | koniec |
| M | 64 | 48 | 36 | 27 |
| N | 64 | 48 | 32 | 16 |
| P | 64 | 40 | brak | brak |

Oblicz bezwzględne różnice i ilorazy kolejnych znanych wartości, gdy poprzednia wartość jest dodatnia. Ustal, które modele są zgodne z regułą stałego ułamka w pełnym podanym zakresie, a które ze stałą różnicą. W przypadku P wskaż co najmniej dwie reguły zgodne z pierwszym krokiem. Nie dopisuj ich wartości do źródłowej tabeli jako faktów; możesz zapisać osobne hipotetyczne przebiegi. 

Porównaj K i L, które mają ten sam pierwszy spadek, oraz M i N, które również zaczynają się identycznie. Jak późniejsze dane pozwalają rozróżnić reguły? Czy zero w L po drugim kroku oznacza konieczność dalszego odejmowania i powstania wartości ujemnych? Autor wyraźnie zaznaczył koniec modelu. Jak sformułować wniosek, by nie traktować braku kolejnego podczas kroku 3 jako zmierzonego zera? Przygotuj też neutralny komentarz do P, który zachowuje dokładną różnicę i iloraz z pojedynczego znanego przedziału, lecz nie rozstrzyga typu całej historii.

## Stacja 2. Stała kategoria w sumie

Narrator podaje niezależnie dwie kategorie punktów S i Z:

| Krok | S | Z | Y=S+Z |
|---|---:|---:|---:|
| 0 | 8 | 40 | ? |
| 1 | 8 | 20 | ? |
| 2 | 8 | 10 | ? |
| 3 | 8 | 5 | ? |

Uzupełnij Y. Oblicz ułamki pozostające i różnice dla Z oraz Y. Porównaj reguły. Czy y po pierwszym kroku jest połową y początkowego? Jaki jest ułamek Z po dwóch krokach względem Z w kroku 0, a jaki Y po dwóch krokach względem Y w kroku 0? Nie interpretuj tych obliczeń jako metody przetwarzania jakiegokolwiek obrazu. Czy z samego braku stałego ilorazu Y wynika, że żadna z jego składowych nie zmieniała się według stałego ułamka? 

W drugim fikcyjnym modelu autor podał odwrotny przykład: jedna kategoria stale rośnie o 2, druga stale spada o 2, a suma ich punktów jest jednakowa we wszystkich znanych krokach. Zaproponuj trzy matematyczne wiersze z dodatnimi wartościami obu kategorii. Wyjaśnij różnicę między stałą sumą a stałością każdego składnika. Nie dobieraj żadnych rzeczywistych cech materiału; to tylko papierowe liczby.

## Stacja 3. Jeden etap, dwa odrębne przeliczenia

W fikcyjnej grze dwa procesy porządkowania kart mają jawne reguły: U zachowuje 1/2 liczby punktów, a V zachowuje 3/4 aktualnie pozostałej liczby. Każdy etap składa się z U i V. Model rozpoczyna się od 64 punktów. Oblicz po jednym pełnym etapie i po dwóch pełnych etapach. Wypisz osobno wynik po U oraz po V w każdym etapie. Czy wynik po pełnym etapie można opisać jako odjęcie połowy oraz następnie 1/4 od **początkowej** liczby? Dlaczego zakres odniesienia ma znaczenie?

Następnie narrator rozważa inną regułę, w której U i V zachowują odpowiednio swoje ułamki, ale U i V działają na dwóch osobnych kategoriach o początkowych liczbach 64 i 64. Po jednym etapie podaj sumę obu pozostałych kategorii oraz jej ułamek względem początkowej sumy. Czy można traktować ten przypadek jak kolejno zastosowane przeliczenia do jednej kategorii? Wskaż, na czym polega różnica dwóch scenariuszy, bez przenoszenia ich do jakichkolwiek realnych procesów biologicznych czy izotopowych. 

## Stacja 4. Początek fragmentu i nierówne odstępy

Wersja A opisuje pełną historię modelu: wartości w krokach 0,1,2,3 to 80,40,20,10. Wersja B jest wyciągiem, obejmuje tylko kroki 1,2,3 i podaje 40,20,10. Wersja B lokalnie numeruje wiersze jako 0,1,2, lecz zachowuje informację o oryginalnym numerze kroku. Czy pierwszy wiersz B jest wartością początkową całej historii? Podaj spadek względem początku fragmentu do końca B oraz spadek względem początku pełnej A do jej końca. Użyj zarówno różnicy, jak i ułamka pozostającego. Co się zmieni, jeśli ktoś uzna lokalny wiersz 0 w B za oryginalny krok 0?

Wersja C podaje tylko kroki 0,2,4 i liczby 80,20,5, narrator jawnie definiuje tę samą regułę zachowania połowy po jednym kroku. Porównaj ułamek pozostający w dwóch kolejnych podanych wierszach z ułamkiem na jeden krok. Czy liczba dwóch przedziałów pomiędzy trzema wierszami odpowiada dwóm krokom w rozumieniu reguły? Podaj właściwy zakres. Następnie rozważ C′, w której narrator nie ujawnia reguły między wierszami. Zidentyfikuj, jaki iloraz można obliczyć z danych C′, i czego nie można ustalić bez założenia o przebiegu pośrednim.

## Stacja 5. Recenzja wykresu

Cztery deklaracje redaktora papierowego katalogu brzmią: „Każda obserwacja pokazuje połowiczny spadek”, „Każdy stały poziom sumy oznacza niezmienność wszystkich jej części”, „Dwa kroki zawsze pozostawiają 0 punktów, skoro spadek pierwszego wynosił połowę”, „Pierwsza wartość widocznego fragmentu jest początkiem całej historii”. Korzystając z modelu C z przykładu, kart K–P oraz stacji 2–4, popraw każdą deklarację. Podaj konkretne liczby, jeśli są potrzebne, ale nie mieszaj odrębnych modeli w jeden ciąg.

Ułóż własną metrykę dwóch przebiegów: wartość początkowa, liczba i długość kroków, podana reguła zmiany, znane składniki i ograniczenia. Dla jednego modelu wybierz pełny K, dla drugiego niepełny P. Wyjaśnij, które informacje pochodzą z narzuconej w ćwiczeniu reguły, a które z punktów tabeli. Czy do sprawdzenia jakości zapisu wystarczy atrakcyjna grafika? Podaj konkretną cechę dobrego wykresu: zachowuje właściwą skalę osi kroków i rozróżnia pomiędzy obserwowaną wartością oraz nieznaną dalszą częścią. Zakończ zdaniem o granicach przenoszenia abstrakcyjnego modelu do obrazowania rzeczywistego.

## Interaktywna powtórka i źródła

[H5P](../h5p/5_7_praktyka_mapa_ulamek_roznica.h5p) przewiduje cztery pola odkrywane, cztery fazy, własną krótką animację i pytania z feedbackiem. Pełny odpowiednik tekstowy to tabela D/U/T/G oraz rozwiązany przykład. Nie testowano renderu w Moodle.

- OpenStax, [Algebra and Trigonometry, 6.7 Exponential and Logarithmic Models](https://openstax.org/books/algebra-and-trigonometry/pages/6-7-exponential-and-logarithmic-models?modal=MH), EN, rozróżnienie zależności matematycznych.
- OpenStax, [Fizyka dla szkół wyższych, tom 3, 10.3](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-3/pages/10-3-rozpad-promieniotworczy), PL, wyłącznie ogólny kontekst terminologii półtrwania; nie wykorzystujemy realnych przykładów wartości.
- Daniel Jung, [Half-life, exponential decay](https://www.youtube.com/watch?v=3i0HbexKutc), 18.09.2016, kanał Mathe by Daniel Jung, DE/EN metadane angielskie, język ścieżki niezweryfikowany; matematyka.
- Khan Academy, [Exponential decay intro](https://en.khanacademy.org/math/algebra/x2f8bb11595b61c86%3Aexponential-growth-decay/x2f8bb11595b61c86%3Aexponential-decay/v/exponential-decay-intro?t=432), EN, data niepodana, ogólna matematyka.
- Khan Academy, [Exponential decay intro, IN accent](https://www.khanacademy.org/math/ka-math-class-12/x6f66cbee9a2f805b%3Acontinuity-and-differentiability-ncert-new/x6f66cbee9a2f805b%3Aexponential-and-logarithmic-functions/v/exponential-decay-intro-in-accent), EN, wariant indyjski, data niepodana; nie jest niezależnym źródłem teorii od poprzedniego, inna wersja dydaktyczna.

Metadane sprawdzono 27.12.2026; materiałów nie odtwarzano. Nie potwierdzono swobodnych praw reprodukcji, nie kopiujemy grafiki, audio, slajdów ani danych. Źródła służą wyłącznie ogólnym pojęciom matematycznym. Wszystkie wartości, modele, teksty i ilustracje są autorskie, nie stosujemy ich do rzeczywistej procedury.

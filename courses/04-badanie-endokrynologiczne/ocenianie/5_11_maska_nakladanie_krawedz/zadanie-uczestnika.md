# 5.11 — Zadanie oceniane: dwie papierowe maski, zgodność obszaru i różnica krawędzi

Moduł 5, temat 5.11 „Zasady interpretacji wyników badań obrazowych”. **Oryginalny pakiet praktyczno-teoretyczny do oceny i recenzji dydaktycznej.** Powiązanie edukacyjne polega na zrozumieniu odrębności zgodności dwóch abstrakcyjnych oznaczeń oraz poprawności opisu, nie na interpretacji badań medycznych. Wszystkie maski to fikcyjne wzory nadruku w katalogu plastycznym, narysowane na papierze. Nie przedstawiają anatomii, żadnego rzeczywistego obrazu, pomiaru, pacjenta ani urządzenia. Nie wykonujemy żadnych badań, nie dobieramy metod, parametrów lub progów, nie rozpoznajemy schorzeń i nie podejmujemy decyzji o leczeniu. Wyniki liczbowe nie mają zastosowania klinicznego i nie należy ich na takie zastosowanie przenosić.

Czas orientacyjny 145 minut, w tym 105 minut pięciu samodzielnych pracowni. Wystarczą papier i ołówek; oznaczenia literowe są równoważne kolorom. Oddaj pięć tabel z uzasadnieniami. Osobny klucz prowadzącego zawiera rubrykę 12 punktów dydaktycznych, bez ustalania progu zaliczenia. Dodatkowe 12 pytań GIFT służy powtórzeniu po rozwiązaniu. H5P jest opcjonalny; rozwiązania tekstowe wystarczają, nie trzeba korzystać z obrazu ani myszy.

## Cele kształcenia

- Zbudować dwa oznaczenia obszaru na tej samej siatce, bez mylenia ich z liczbą opisanych pól i rozmiarem całego widoku.
- Obliczyć wspólną część, unię, różnice kierunkowe i miary nakładania dla skończonych papierowych zbiorów.
- Rozpoznawać, czy liczbowo jednakowa zgodność oznacza taki sam kształt, położenie, zawieranie czy połączenie obszarów.
- Rozróżnić zgodność dwóch oznaczeń od poprawności względem osobno dostarczonego wzorca, nie ustanawiając wzorca na podstawie domysłu.
- Wyjaśnić wpływ korekty, zmiany okna, rozszerzenia tła oraz zmiany jednostki siatki na znaczenie porównywanych liczb.

## 📐 Teoria: co oznacza maska?

Na papierowej planszy złożonej z jednakowych kwadratów każde pole może być zaznaczone albo niezaznaczone. Maska A jest zbiorem zaznaczonych pól według pierwszej fikcyjnej kartki wzorcowej, maska B zbiorem zaznaczonych pól według drugiej. Oba zbiory dotyczą tej samej planszy, jej oznaczenia i poziomu szczegółowości. Kolor nie jest istotny: można używać liter A i B, a dla wspólnego pola AB. Termin „maska” w tym zadaniu oznacza wyłącznie zbiór współrzędnych papierowych kwadratów. To nie jest narzędzie do analizy obrazów medycznych ani instrukcja tworzenia oznaczeń klinicznych.

Pierwsze pytanie brzmi, ile pól należy do A, ile do B i ile jednocześnie do obu. To ostatnie oznacza się jako I, liczność przecięcia. Druga liczba to U, liczność unii, czyli pól należących do co najmniej jednej maski. Nie mylimy unii z sumą obu liczebności, ponieważ pola wspólne zostałyby policzone dwukrotnie. Dla skończonych zbiorów zachodzi U = |A|+|B|−I. Trzecia informacja to liczność pól wyłącznie A oraz wyłącznie B. Ich suma, oznaczona D, tworzy różnicę symetryczną; jest równa U−I. Warto opisać je oddzielnie, zanim zsumujemy, aby widzieć kierunek różnicy.

Przy planszy posiadającej N wszystkich pól występuje również tło wspólne obu oznaczeń, czyli N−U. Takie pole nie należy ani do A, ani do B. Jeżeli duży papier jest w większości pusty, zgodność ogólna liczona jako (I+N−U)/N może być wysoka nawet wtedy, gdy zaznaczone obszary mają niewiele wspólnych pól. Nie jest to błąd formuły: po prostu liczy inny aspekt. Ważne, żeby odbiorca umiał nazwać, co jest mianownikiem i czy są w nim pola tła. 

Współczynnik Jaccarda (J), używany w matematycznych zastosowaniach porównywania zbiorów, jest ilorazem I/U dla niepustej unii. NIST udostępnia pracę o porównywaniu zbiorów cech w kontekście procesów produkcyjnych; stosuje się tam takie odniesienie do unii. W tym zadaniu używamy wyłącznie matematycznego pojęcia zbiorów na papierze. Drugi przydatny iloraz zwany współczynnikiem Dice'a (S) definiujemy jako 2I/(|A|+|B|). Dla dodatniego mianownika można przekształcić wzór S=2J/(1+J). Obie miary są symetryczne: zamiana A i B nie zmienia wyniku. Nie oznacza to, że określają dokładnie to samo co dwa ilorazy kierunkowe I/|A| oraz I/|B|. 

| Wielkość | Formuła | Co opisuje |
|---|---|---|
| I | liczba wspólnych pól | wspólny fragment |
| U | liczba pól w co najmniej jednej masce | całość zaznaczeń |
| D | U−I | pola należące tylko do jednej maski |
| J | I/U | udział wspólnej części w unii |
| S | 2I/(|A|+|B|) | wspólna część z odniesieniem do obu liczebności |
| C_A | I/|A| | część A obejmowana przez B |
| C_B | I/|B| | część B obejmowana przez A |

Nasza reguła: jeżeli odpowiedni mianownik wynosi zero, zapisujemy „nieokreślone w zadaniu”, nie 0 ani 1. Dwie puste maski mogą zgadzać się na całej planszy, lecz iloraz wspólnych zaznaczeń przez unię jest 0/0. To odrębne pojęcia, nie sprzeczność. Nie ustanawiamy żadnego progu interpretacji J, S ani innej liczby; w praktykach rzeczywistych uzasadnienie wyboru miary byłoby odrębnym zadaniem ekspertów.

### Zgodność nie jest tym samym co prawidłowość

Dwie osoby mogą zaznaczyć ten sam błędny wzór w katalogu, a ich zgodność będzie pełna. Wzorzec W, jeżeli jest podany, nie może być automatycznie utożsamiony z A ani B. Porównanie A i B mówi tylko o ich relacji. Porównanie każdej z nich z W jest odrębnym zadaniem, jeśli W rzeczywiście ma uzgodnioną funkcję wzorca w grze. Nawet przy znajomości W jeden wskaźnik nie wyjaśnia kształtu wszystkich różnic. Współrzędne mogą ukazać, czy pola różnicy są skupione w jednym miejscu, czy rozmieszczone osobno. 

Wiele różnych par zbiorów daje ten sam iloraz. Na przykład dwie maski czteropolowe z dwiema wspólnymi komórkami mają ten sam J niezależnie od tego, czy ich wspólne pola są sąsiednie. Nie wyprowadzimy z liczby J topologii wzoru, orientacji, położenia ani przebiegu różnicy krawędzi. W zadaniach przyjmujemy proste sąsiedztwo czterokierunkowe: komórki sąsiadują przez krawędź, nie przez sam narożnik. W ten sposób można opisać układ na papierze. Nie jest to analiza rzeczywistych obrazów.

![Papierowe maski A i B: wspólne pola, różnice i margines tła](../../assets/5_11_maska_nakladanie_krawedz.svg)

*Diagram własny. Tekstowo: A obejmuje a1,a2,b1,b2; B obejmuje a2,a3,b2,b3,c2,c3. Część wspólna ma dwa pola; unia osiem; A ma cztery, B sześć; tło poza unią zależy od rozmiaru planszy.*

```mermaid
flowchart TD
 A[🟦 Maska A] --> C[🧩 Wspólna siatka]
 B[🟩 Maska B] --> C
 C --> D[📌 Przecięcie I]
 C --> E[📌 Unia U]
 C --> F[Różnice kierunkowe]
 D --> G[J i S]
 E --> G
 F --> H[📝 Opis przestrzenny]
 G --> H
```
Alternatywa: obie maski umieść na jednej siatce, policz przecięcie i unię, osobno opisz pola tylko A, tylko B, następnie podaj proporcje oraz przestrzenny opis różnic.

## Rozwiązany przykład

Plansza 4×4, kolumny 1–4, wiersze a–d. A={a1,a2,b1,b2}; B={a2,a3,b2,b3,c2,c3}. Obie maski mają pełną, jawną listę pól. Wspólne pola a2,b2 dają I=2. Tylko A: a1,b1, liczność dwa. Tylko B: a3,b3,c2,c3, liczność cztery. Unia ma osiem pól. D=6. J=2/8=1/4; S=4/10=2/5; C_A=2/4=1/2; C_B=2/6=1/3. Tło wspólne ma osiem pól, zatem zgodność ogólna wynosi (2+8)/16=10/16. Wszystkie proporcje są dokładne, bez zaokrąglania; żadna nie ma znaczenia klinicznego.

Jeżeli powiększymy planszę do sześciu wierszy i sześciu kolumn, dodając tylko niezaznaczone pola poza pierwotnym obszarem, maski nie zmieniają się. I, U, D, J, S i obie proporcje kierunkowe pozostają stałe. Tło wspólne wynosi teraz 36−8=28, zgodność ogólna 30/36. Powiększenie tła nie wytwarza nowych wspólnych pól oznaczenia. Przykład wyjaśnia, dlaczego liczba nie ma sensu bez definicji obszaru odniesienia.

## 🛠️ Pracownia 1. Dwie maski i mianowniki (20 minut)

Plansza 5×4 (wiersze a–d, kolumny 1–5). A={a1,a2,a3,b1,b2,b3,c2,c3}. B={a2,a3,b2,b3,c2,c3,c4,d3,d4}. 

Narysuj planszę tekstowo, w czterech wierszach po pięć pól. Każde pole opiszesz jednym symbolem A, B, AB lub kropka. Zapisz listy przecięcia, unii, pól wyłącznie A i wyłącznie B. Zlicz I, U, D oraz wspólne tło. Oblicz J, S, C_A, C_B i zgodność ogólną. Sprawdź równanie S=2J/(1+J), zachowując dokładne ułamki. Nie wprowadzaj żadnej granicy „dobrego wyniku”. 

Wyjaśnij różnicę pomiędzy zdaniami „A obejmuje większość B” oraz „B obejmuje większość A”. Jeżeli oba są zgodne z danymi, porównaj ich wartości. Następnie zamień nazwy A i B, bez przesuwania jakiegokolwiek pola; wypisz, które wskaźniki i listy zachowują się, a które zamieniają miejsca. 

## Pracownia 2. Ten sam J, inna geometria (25 minut)

Na planszy 6×4 porównaj dwie pary:

- P: A={a1,a2,a3,a4}, B={a3,a4,a5,a6}.
- Q: A={a1,a2,c1,c2}, B={a1,a3,c1,c3}.

Dla każdej pary wyznacz I,U,D,J,S oraz C_A,C_B. Zaznacz liczbę połączonych fragmentów przecięcia w przyjętej regule sąsiedztwa przez krawędź. Nie licz sąsiedztwa przez narożnik. Porównaj podobieństwo liczbowe oraz cechy przestrzenne. Ułóż dwa oddzielne zdania, jedno o proporcji wspólnej części, drugie o układzie pól wspólnych.

W trzeciej konfiguracji A={a1,a2,a3,a4}, B={a1,a2}. Oblicz J i obie proporcje kierunkowe. Zaproponuj czwartą parę, w której J jest taki sam jak w trzeciej, ale nie zachodzi zawieranie jednej maski w drugiej. Możesz zmienić liczebności masek, zachowując wspólną planszę. Uzasadnij, dlaczego mierzenie podobieństwa ilorazem nie pozwala ustalić zawierania. Jeśli trudno znaleźć przykład, zacznij od wyznaczenia U jako dwukrotności I i dobierz dwie niezerowe różnice kierunkowe.

## Pracownia 3. Tło, okno i puste maski (20 minut)

Na planszy 4×4 mamy A={b2,b3}, B={b3,c3}. Rozważ trzy widoki: pierwotny 4×4, rozszerzony 8×4 z pustym dodatkowym tłem oraz okno 2×2 obejmujące b2,b3,c2,c3. Dla każdego oblicz I, U, J, S, zgodność ogólną i liczbę pól wspólnego tła. W tym zadaniu wszystkie maski mieszczą się w każdym z widoków. Porównaj wyniki oraz wyjaśnij, dlaczego zmienianie widoku bez zmiany oznaczeń wpływa na niektóre wskaźniki, lecz nie na inne.

W czwartym widoku pozostają tylko b2,c2, czyli b3 i c3 znajdują się poza granicą widoku. Jakie są nowe maski ograniczone do tego okna? Oblicz ponownie I, U, J, S, obie proporcje kierunkowe i zgodność ogólną. Odróżnij przypadek niepustej unii z pustą maską B od przypadku, gdy obie maski są puste. 

W ostatnim wariancie rozważ widok a1,a2, w którym żadna maska nie ma zaznaczenia. Zapisz, które miary są nieokreślone według przyjętej reguły i ile wynosi ogólna zgodność pola tła. Napisz podpis do tego wyniku, który nie sugeruje rozpoznania właściwości obiektu spoza okna.

## Pracownia 4. Wzorzec podany oddzielnie (20 minut)

Plansza 5×4 ma wzorzec W={a1,a2,b1,b2,c1,c2}. W pierwszym katalogu A i B są identyczne: {a1,a2,b1,b2,d1,d2}. W drugim katalogu A'={a1,a2,b1,b2,c1,c2}, B'={a1,a2,b1,b2,c1,d1}. 

Zestaw J i S pomiędzy A/B, następnie pomiędzy każdą maską i W. Zrób to samo dla A'/B'. Wskaż, czy para o większej wzajemnej zgodności musi zawierać oznaczenie bardziej zgodne z jawnie podanym wzorcem. Nie utożsamiaj dwóch różnych porównań. Porównaj także dwie różnice kierunkowe dla B' względem W: które pole występuje tylko w B', które tylko w W. 

W trzecim, niezależnym przykładzie podano tylko maski A i B, bez żadnego wzorca W. Czy wolno uznać jeden z nich za prawidłowy na podstawie liczbowej zgodności? Zaproponuj tekstową odpowiedź oddzielającą to, co można policzyć, od tego, czego nie ustalono. Wymyśl dwa różne wzorce zgodne z samym brakiem dodatkowej informacji, pokazując, że nie ma podstawy do wyboru. Nie przedstawiaj tych wzorców jako ustalonych.

## Pracownia 5. Zmiana skali i korekta jednego pola (20 minut)

Plansza 4×4 ma A={a1,a2,b1,b2}, B={a2,b2,b3,c3}. Oblicz J, S i obie proporcje kierunkowe. W nowej wersji B1 zastąp pole c3 polem a1. Porównaj wartości przed i po korekcie. W trzeciej wersji B2 nie robimy zamiany, ale dodajemy do pierwotnej B pole a1, zachowując c3. B ma teraz pięć pól. Porównaj B1 i B2: czy oba mają to samo I? Czy to daje równe J i S? 

W oddzielnym wariancie każdą komórkę oryginalnej planszy zastąp blokiem 2×2 drobniejszych komórek, wszystkie z tą samą etykietą co pole wyjściowe. W nowym widoku liczba komórek ulega czterokrotnemu zwiększeniu. Ustal liczności |A|, |B|, I, U i D. Oblicz miary ilorazowe oraz zgodność ogólną. Wskaż, co pozostało takie samo, a co jest zmianą jednostki zliczania. Nie zakładaj, że zwiększenie liczby komórek wnosi nową informację o szczegółach.

Zapisz notatkę około 70 słów: zakres porównania, wersja, wielkość przecięcia i unii, poprawka jednej komórki, granica interpretacji. Powinna umożliwić innemu uczestnikowi odtworzenie, czy zmieniła się maska, czy tylko poziom reprezentacji.

## 🎬 Źródła i materiały uzupełniające

- [OpenStax Contemporary Mathematics, Set Operations with Two Sets](https://openstax.org/books/contemporary-mathematics/pages/1-4-set-operations-with-two-sets), EN, Rice University, definicje sumy i przecięcia.
- [NIST: Developing a Capability-Based Similarity Metric for Manufacturing Processes](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=922237#page=5), EN, definicja Jaccarda w pozamedycznym kontekście zbiorów cech.
- [Pi-stacja Matematyka: Suma zbiorów, część wspólna zbiorów, różnica zbiorów](https://www.youtube.com/watch?v=e7qkqtk1ZHw), PL, 2018, dokładny dzień niepotwierdzony, Katalyst Education, deklaracja CC BY.
- [UofU Data Science: k-grams and Jaccard similarity](https://www.youtube.com/watch?v=Um41Ew6dN80), EN, USA, 18.01.2023, od 58:17 przykład matematyczny z opisu.
- [Khan Academy Brasil: Union and Intersection of Sets](https://www.youtube.com/watch?v=CQWehXgQfgc), PT/EN metadane, Brazylia, 01.10.2014.

Metadane sprawdzono 27.12.2026, bez odtwarzania i bez kopiowania grafik lub filmów. Licencje poza deklaracją Pi-stacji niepotwierdzone; tylko linki. Nie są to materiały medyczne.

[H5P: cztery warstwy papierowych masek](../../h5p/5_11_cztery_warstwy_nakladania.h5p) — cztery hotspoty, cztery fazy przewijane, opcjonalna krótka jednokrotna animacja i trzy pytania ze sprzężeniem zwrotnym. Tekst i klucz stanowią pełną alternatywę bez grafiki ani myszy. Weryfikacja statyczna pakietu, bez importu do Moodle i bez potwierdzenia renderu.

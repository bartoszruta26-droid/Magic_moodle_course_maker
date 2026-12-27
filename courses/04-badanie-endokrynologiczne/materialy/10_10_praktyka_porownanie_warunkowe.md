# 10.10 • Praktyka formująca: ten sam poziom odniesienia, odmienna wersja znaku

## Cel i granica ćwiczenia 🧩

Materiał uzupełnia temat 10.10 kursu [Badanie endokrynologiczne](../10_10_psychologia_dzieci_i_mlodziezy_z_zaburzeniami_hormonalnymi.md) w zakresie ostrożności wobec porównywania informacji w edukacji i rozwoju. Nie jest narzędziem psychometrycznym, sprawdzianem zdolności, poradą dla opiekunów ani opisem postępowania medycznego. Nie zawiera danych, przypadków, wieku, tożsamości ani wyników rzeczywistych osób. Wszystkie karty, liczby i klasy odnoszą się wyłącznie do wymyślonych obiektów papierowych. Ćwiczenie jest nieoceniane; nie służy klasyfikacji kursantów. Wyniki z kart nie mogą stanowić dowodu o osobie, jej rozwoju lub stanie zdrowia.

Po wykonaniu stacji umiesz rozróżnić różnicę surową od różnicy przy wspólnej jawnej kategorii odniesienia, obliczyć kontrast warunkowy i opisać, czy zmienia się on w zależności od kategorii. Rozpoznasz, że porównanie wymaga pokrycia wspólnych kategorii, a wybór skali ma znaczenie dla opisu stałości różnicy. Nauczysz się uzasadniać granice zdania zamiast przypisywać obserwowaną przewagę całej grupie. Są to kompetencje czytania informacji, a nie oceny człowieka.

## 1. Papierowy katalog

Drukarnia fikcyjnego muzeum przygotowała kupony na dwóch typach kart X i Y. Każdy kupon ma ustaloną przed drukiem kategorię L, M lub H, która opisuje liczbę znaków pomocniczych przewidzianych w instrukcji katalogowej. Kategoria jest **jawnie przydzielona obiektowi**, nie oszacowana na podstawie uzyskanej odpowiedzi i nie określa umiejętności osoby. Znak J na kuponie oznacza spełnienie reguły drukarskiej; brak J przy potwierdzonym odczycie oznacza niespełnienie reguły. Na każdą kartę przypada dokładnie jeden wynik. Znak „?” to brak dokumentacji, nie wynik ujemny. X i Y są wyłącznie nazwami dwóch wariantów papieru, nie grup społecznych.

Zapisujemy kolejno typ papieru, kategorię, liczbę odczytanych kuponów n oraz liczbę J, oznaczoną j. Udział J w konkretnym zbiorze to q=j/n. Kontrast D w danej kategorii to q(Y) minus q(X). Wybieramy tę orientację raz i konsekwentnie. D dodatnie oznacza większy udział J na Y w danym wierszu, nie właściwość materiału poza tym modelem. Przeciwny kierunek odejmowania zmieni znak, lecz nie zmieni tego, która liczba była większa.

Gdy zestawiamy wszystkie kupony X i wszystkie Y, otrzymujemy udziały połączone. Zależą one zarówno od udziału J wewnątrz kategorii, jak i od liczby kuponów poszczególnych kategorii. Porównanie „przy tym samym L” odpowiada na inne pytanie niż „w całej dostawie”. Udział łączny nie jest z natury mniej prawdziwy. Jest inną wielkością. Błąd powstaje, kiedy odpowiedź na jedno pytanie zostaje podana jako odpowiedź na drugie.

W rzeczywistej literaturze o różnicowym funkcjonowaniu pozycji (DIF, differential item functioning) chodzi o zależność działania pojedynczej pozycji od grupy przy dopasowanym poziomie odniesienia. Dopasowanie przybliżające poziom ukryty wymaga odrębnych metod i założeń. Dla kart nie korzystamy z ukrytej cechy, prawdziwych testów, estymacji, progów, wnioskowania psychometrycznego ani decyzji o usuwaniu pozycji. Znana kategoria wystarcza do przedstawienia różnicy między porównaniem marginalnym i warunkowym.

### 2. Skala ma znaczenie

Kontrast na skali udziału obliczamy odejmując udziały. W innej skali można porównywać szanse: jeżeli q wynosi 1/4, szansa J względem braku J wynosi (1/4)/(3/4), czyli 1/3. Iloraz szans dwóch wariantów to iloraz tych dwóch wartości. Gdy w wierszach iloraz ten jest równy, różnica udziałów nie musi być równa. Nazywanie stałej różnicy udziału „jednostajnym DIF” byłoby nadmiernym uproszczeniem: termin zależy od przyjętego modelu reakcji i skali. W tym warsztacie mówimy wprost, czy stały jest D, iloraz szans, czy tylko kierunek. Nie dobieramy skali po obejrzeniu wyników, aby uzasadnić pożądany wniosek.

| Pytanie | Potrzebne informacje |
| --- | --- |
| Co pokazuje cała dostawa? | sumy J i sumy odczytanych kuponów osobno X oraz Y |
| Co pokazuje kategoria M? | oba udziały wyłącznie w M |
| Czy różnica jest stała? | kontrasty wszystkich wspólnych kategorii na określonej skali |
| Czy można porównać H? | odczytany, dodatni mianownik w obu wariantach |

![Mapa czterech kroków: najpierw wspólna kategoria, potem udziały, kontrast i zakres.](10_10_praktyka_porownanie_warunkowe.svg)

```mermaid
flowchart TD
 A["📦 Oddzielne dostawy X i Y"] --> B["🏷️ Wspólna jawna kategoria"]
 B --> C{"Czy oba mianowniki dodatnie?"}
 C -->|Tak| D["📏 Udział osobno w X i Y"]
 C -->|Nie| E["❓ Porównanie niedostępne"]
 D --> F["↔️ Kontrast na nazwanej skali"]
 F --> G["📝 Zakres: wiersz czy cała dostawa"]
 E --> G
```
Alternatywa: najpierw wybierz kategorię występującą w obu wariantach, sprawdź dostępność odczytów, oblicz dwa udziały i różnicę na zadeklarowanej skali; opisz, czy dotyczy wiersza czy całej dostawy. Brak danych nie jest równy zeru.

## Rozwiązany przykład W 🔍

| Kategoria | X: j/n | Y: j/n |
|---|---:|---:|
| L | 3/12 | 2/8 |
| M | 2/4 | 4/8 |
| H | 3/4 | 9/12 |

W L oba udziały wynoszą 1/4, w M oba 1/2, a w H oba 3/4. Trzy kontrasty warunkowe są zerowe. Łącznie X ma osiem J w dwudziestu odczytanych kuponach, czyli 2/5. Y ma piętnaście J w dwudziestu ośmiu, czyli 15/28. Różnica surowa wynosi 15/28 − 2/5 = 19/140. Obie informacje są zgodne: na Y większy jest udział kuponów H, a w H reguła częściej daje J niezależnie od wariantu.

Aby odpowiedzieć na nowe pytanie o identyczną strukturę kategorii, możemy policzyć średnią trzech udziałów, nadając każdej kategorii wagę 1/3. Otrzymamy 1/2 dla X i 1/2 dla Y. Jest to **umownie zrównany rozkład**, a nie udział w fizycznej dostawie. Samo zastosowanie wspólnych wag nie wykazuje żadnej przyczyny. Gdyby nie udostępniono wiersza H dla Y, wyliczenie tej zrównanej średniej wymagałoby dodatkowego założenia albo zawężenia porównania do L i M z ponownym określeniem wag. Nie można wstawić zera automatycznie.

Zapis końcowy: „W całej demonstracyjnej dostawie udział J jest wyższy dla Y o 19/140. W każdej z trzech jawnie określonych wspólnych kategorii odczytane udziały są równe. Przy równych wagach kategorii nie widać różnicy na skali udziału”. Nie twierdzimy, że Y jest lepsze; karta z J nie jest oceną kwalifikacji. Ograniczenie to zostaje również wtedy, gdy wszystkie działania arytmetyczne są poprawne.

## Stacje samodzielne ✏️

Pracuj na wydrukowanej kopii albo na kartce, zapisując ułamki przed zamianą na zapis dziesiętny. Uzupełnij sześć pól na stację. Po zakończeniu użyj [osobnego klucza](10_10_praktyka_porownanie_warunkowe_klucz.md), nie patrz do niego w trakcie. Nie potrzeba żadnych narzędzi lub pomiarów poza kartką. Kolory są opcjonalne: wszystkie pozycje mają podpisy.

### A. Odmienny skład, ta sama reguła

| Kategoria | X | Y |
|---|---:|---:|
| L | 8/40 | 2/10 |
| M | 10/20 | 10/20 |
| H | 8/10 | 32/40 |

A1. Oblicz udziały i kontrasty w każdym wierszu. Zapisz obok kierunek porównania; nie odwracaj odejmowania, gdy wynik okaże się niezgodny z oczekiwaniem.

A2. Zsumuj oddzielnie licznik i mianownik X oraz Y. Porównaj udziały całkowite. Wyjaśnij dokładnie, z czego pochodzi różnica, wskazując liczby w L i H.

A3. Przelicz oba warianty z wagami L=1/4, M=1/2, H=1/4. Podaj każdą składową i wynik. Czy otrzymany udział odpowiada faktycznej liczbie kuponów w dostawie? Wyjaśnij znaczenie nowej konstrukcji.

A4. Zamień nazwy L i H jednocześnie w obu tabelach, zachowując wszystkie liczby i wiersze przypisane do obiektów. Czy zmieni się porównanie łączne lub warunkowe? Czy zdanie „więcej J w H” nadal ma to samo znaczenie? Zaznacz różnicę między przemianowaniem a zmianą struktury.

A5. Drukarnia dodaje do Y dwadzieścia nowych kuponów L, cztery z J. Oblicz nowy udział łączny i sprawdź wynik w L. Czy jest to zmiana reguły w modelu, czy nowy skład? Nie dodawaj ich do X.

A6. Napisz dwa zdania do katalogu: jedno o pierwotnych pełnych dostawach, drugie o wspólnych kategoriach. Podaj, które zdanie nie przetrwa dodania nowych kart i dlaczego.

### B. Stały iloraz, zmienne różnice

| Kategoria | X | Y |
|---|---:|---:|
| L | 1/5 | 1/3 |
| M | 1/2 | 2/3 |
| H | 3/4 | 6/7 |

B1. Wylicz trzy kontrasty D na skali udziału. Podaj, który ma największą wartość. Nie porównuj samych liczników, bo liczba odczytów jest różna.

B2. Oblicz szansę J względem nie-J w X oraz Y dla każdego wiersza. Podziel szansę Y przez szansę X. Wypisz trzy ilorazy zamiast wybierać wiersz najlepiej pasujący do tezy.

B3. Sformułuj zdanie o tym, co jest stałe w tych danych, a co zależy od kategorii. Czy dodatni znak D we wszystkich wierszach oznacza stałe D? Rozdziel kierunek i wielkość.

B4. Alternatywny katalog zawiera w L X=1/5, Y=2/5; w M X=2/5, Y=3/5; w H X=3/5, Y=4/5. Porównaj trzy różnice udziałów, następnie trzy ilorazy szans. Czy zachodzi ten sam rodzaj stałości jak w pierwszym katalogu?

B5. W osobnym demonstracyjnym wierszu X ma 0/6, Y ma 2/6. Oblicz różnicę udziału. Uzasadnij, czemu nie wolno podać skończonego ilorazu szans zgodnie z przyjętym wzorem. Nie zastępuj zera arbitralną wartością.

B6. Zaproponuj podpis wykresu dla pierwszego katalogu, który nie sugeruje niezależności od skali. Wymień nazwę kontrastu, wspólne kategorie i granice jego interpretacji.

### C. Różnica zmienia kierunek

| Kategoria | X | Y |
|---|---:|---:|
| L | 2/10 | 4/10 |
| M | 5/10 | 5/10 |
| H | 8/10 | 6/10 |

C1. Oblicz D dla każdej kategorii. Naszkicuj trzy punkty D nad wspólną osią L, M, H. Zaznacz poziom zerowy i opisz, co oznacza punkt poniżej niego.

C2. Oblicz udziały łączne. Wyjaśnij, dlaczego jeden identyczny wynik całkowity nie dowodzi identycznego działania reguły we wszystkich kategoriach.

C3. Wspólny rozkład ma teraz wagi 1/2, 1/4, 1/4 dla L, M, H. Oblicz zrównany kontrast. Następnie zamień wagi L i H. Czy znak się zmienia? Co pozostaje niezmienne?

C4. Inny katalog obejmuje wyłącznie M. Zapisz dwa zdania, jedno dopuszczalne i drugie zbyt szerokie. Określ, czy brak różnicy w M wystarcza do ustalenia tego, co się dzieje w L i H.

C5. Sporządź alternatywną tabelę D, w której wszystkie wartości są dodatnie, lecz różnią się wielkością, korzystając z X w pierwotnym katalogu. Zmieniaj wyłącznie liczniki Y w zakresie od zera do dziesięciu. Uzasadnij, dlaczego ten wzór różni się od odwrócenia kierunku.

C6. Projektant twierdzi, że wystarczy porównać średnią trzech D i nadać jeden podpis wszystkim kuponom. Popraw podpis, wskazując osobno wspólne kategorie i wynik połączony. Nie przypisuj przyczyny do abstrakcyjnych etykiet X i Y.

### D. Niepełna wspólna kategoria

| Kategoria | X | Y |
|---|---:|---:|
| L | 2/8 | 3/8 |
| M | 4/8 | 5/8 |
| H | 6/8 | ?/0 |

D1. Wylicz dwa dostępne kontrasty. Wyjaśnij różnicę między liczbą nie-J i brakiem odczytanych kart w H.

D2. Czy można wyliczyć pełny zrównany kontrast z trzema wagami po 1/3? Podaj możliwy kontrast ograniczony do L i M, przy jawnie ustalonych równych wagach. Nie nazywaj go kontrastem wszystkich trzech kategorii.

D3. Z Y doszły cztery odczytane kupony H, jeden z J. Wylicz nowy kontrast H i pełny zrównany kontrast. Sprawdź, czy znak odpowiada temu, co wskazywały L i M. Nie zmieniaj danych X.

D4. Wersja druga raportu błędnie przeniosła jeden odczyt X z H do L, pozostawiając pierwotne liczniki. Wskaż, jak zmienią się mianowniki i dlaczego konieczny jest opis tej zmiany, nawet jeśli suma obu mianowników pozostaje stała. Jeżeli nie wiesz, czy przeniesiony kupon zawierał J, wymień oba możliwe scenariusze liczników zamiast uznać raport za potwierdzony.

D5. Wyobraź sobie, że kategoria w nowym modelu powstawałaby dopiero na podstawie obecności J, zamiast być przydzielona przed drukiem. Dlaczego porównania przy tak utworzonej kategorii nie rozwiązują pierwotnego pytania? Podaj przykład kategorii wymuszającej udział jeden w obu wariantach.

D6. Napisz krótkie zawiadomienie do fikcyjnego archiwum: co wiadomo z pierwszej wersji, czego nie wiadomo, co stało się dostępne po dostarczeniu kart. Odróżnij nową informację od zmiany definicji kategorii.

## Interaktywna powtórka i źródła

[Oryginalny pakiet H5P](../h5p/10_10_praktyka_porownanie_warunkowe.h5p): cztery hotspoty, cztery odsłaniane plansze, oryginalny czteroklatkowy GIF (bez pętli, alternatywa tekstowa) i trzy pytania z informacją zwrotną. Pakiet treści zgodny strukturalnie ze sprawdzonym lokalnym wzorcem; statycznie sprawdzono manifest, odwołania, ZIP/CRC oraz klatki. Nie wykonano importu ani renderu Moodle. W razie ograniczeń dostępu wykorzystaj tekst i klucz; żadne znaczenie nie zależy od koloru ani animacji. [Dwanaście pytań samosprawdzenia](10_10_praktyka_porownanie_warunkowe_samosprawdzenie.gift) stanowi osobny zestaw, nie bank egzaminacyjny, statyczny format GIFT bez importu.

Źródła metodologiczne do dalszej lektury: [ETS, Observed Scores as Matching Variables in Differential Item Functioning Under the One- and Two-Parameter Logistic Models, raport 2019](https://www.ets.org/research/policy_research_reports/publications/report/2019/jzzy.html) (angielski, USA; wskazuje, że dopasowanie obserwowanego wyniku może różnić się od dopasowania ukrytego poziomu), [Uniform DIF and DIF Defined by Differences in Item Response Functions, 1998](https://journals.sagepub.com/doi/10.3102/10769986023003244) (angielski, abstrakt publiczny; odróżnia różne znaczenia stałości). Nie przenosimy metod testowych do danych osób. [ETS, A DIF Primer](https://praxis.ets.org/on/demandware.static/-/Library-Sites-ets-praxisLibrary/default/pdfs/dif-primer.pdf) (angielski, PDF) jest źródłem terminologii, nie gotowym narzędziem dla kursanta.

Materiały multimedialne, wyłącznie linki: [Measurement Invariance/Differential Item Functioning, Jonathan Templin, University of Iowa, wykład 06 jesień 2025](https://www.youtube.com/watch?v=rtcTy_SqH3A), angielski USA; [Ronald K. Hambleton's Advances in Detecting Item Bias, Differential Item Functioning, sesja NCME 2023 z udziałem Bruno Zumbo](https://www.youtube.com/watch?v=1FX2PfZ3rBA), angielski, Ameryka Północna; [Assessment Materials Online, Oxford University Centre for Educational Assessment, wykłady o sprawiedliwości oceniania](https://www.education.ox.ac.uk/oucea/project/assessment-materials-online/), angielski UK, data poszczególnych nagrań niepotwierdzona. Zweryfikowano publiczne opisy i adresy 27.12.2026; nie odtwarzano materiałów, nie potwierdzono licencji ponownego użycia. Zasoby pozostają u wydawców. Wszystkie plansze kursu są oryginalne. Nie wykorzystano ochronionych nagrań ani grafiki.

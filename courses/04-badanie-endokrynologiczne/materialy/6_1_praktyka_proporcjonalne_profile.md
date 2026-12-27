# 6.1 | 🎴 Proporcjonalne profile: kiedy dwa różne zapisy niosą tę samą informację?

Samodzielna praktyka formująca do [tematu 6.1](../6_1_wprowadzenie_do_diagnostyki_roznicowej.md), odnosząca się do ogólnego pojęcia porównywania alternatywnych wyjaśnień. Nie jest egzaminem. Wszystkie przykłady to wymyślona gra z kopertami zawierającymi kolorowe papierowe znaki; nie opisują pacjentów, chorób, prawdziwych badań, urządzeń, danych biologicznych ani sytuacji zawodowych. Nie wolno przenosić ich liczbowych reguł na rozpoznawanie chorób czy podejmowanie decyzji klinicznych. Żadna osoba ani obiekt rzeczywisty nie jest oceniany. Nie przeprowadzamy losowania w rzeczywistości, ponieważ wszystkie wartości są podane w opisach fikcyjnych światów.

## Cel i sposób pracy

Zrozumiesz, że funkcja wiarygodności jest profilem względnym odnoszącym się do ustalonego zapisu i kilku możliwych scenariuszy, a nie gotową rozkładaną na scenariusze porcją prawdopodobieństwa. Wskażesz, kiedy dwa profile są proporcjonalne, mimo że składają się z różnych liczb. Przeliczysz udziały w obrębie jawnie podanego skończonego zbioru scenariuszy i wyjaśnisz, dlaczego identyczne wsparcie względne nie zawsze prowadzi do identycznego rozkładu końcowego. Uczysz się konkretnie niezmienniczości względem wspólnego dodatniego mnożnika, nie ogólnego wybierania hipotez. Następnie sprawdzisz wpływ drugiego zapisu, którego status jest dokładnie określony, i odkryjesz, kiedy nie można normalizować profilu. Ostatnia stacja łączy rozpoznawanie nieoznaczonych pól z kontrolą zakresu katalogu.

Potrzebujesz kartki, ołówka oraz prostych ułamków. Każde zadanie dotyczy tej samej fikcyjnej redakcji łamigłówek. Wykonaj cztery stacje samodzielnie po przeczytaniu przykładu W. Dla każdej stacji zachowaj własną tabelę przed odczytaniem [osobnego klucza](6_1_praktyka_proporcjonalne_profile_klucz.md). Nie przypisujemy punktów, nie sprawdzamy sytuacji osobistych uczestników. [Dwanaście pytań samosprawdzenia](6_1_praktyka_proporcjonalne_profile_samosprawdzenie.gift) stanowi odrębny materiał do powtórki.

## 🧠 Model trzech wersji koperty

W katalogu gry koperty mają trzy możliwe wersje A, B i C. Są to etykiety konstrukcji łamigłówki, nie cechy człowieka. Wersje są w opisie tego konkretnego katalogu rozłączne i wyczerpują wszystkie możliwości. Redaktor podaje tabelę prawdopodobieństwa wystąpienia określonego znaku X w każdej wersji. Liczbę przypisaną wersji oznaczymy L(A), L(B), L(C). To funkcja wiarygodności: symbol X jest ustalony, zmieniamy nazwę wersji, której przypisujemy podaną regułę. Ułamki mogą wynikać z różnych symulowanych opisów kopert, ale w zadaniu są **założeniem**, nie wynikami pomiaru ani rzeczywistego doświadczenia.

Na przykład dla X katalog definiuje wektor (1/8, 2/8, 3/8). Suma liczb wynosi 6/8: nie jest równa jeden, ponieważ składniki opisują alternatywne światy, a nie rozłączne znaki z jednej koperty. Dla innego zapisu Y można podać (2/8, 4/8, 6/8). Choć Y ma większą wartość niż X przy każdej wersji, stosunek L(B)/L(A) jest w obu przypadkach równy dwa, a L(C)/L(B) to trzy drugie. Właśnie to rozumiemy przez wspólny kształt profilu: mnożnik dwa nie zależy od wersji. Nie znaczy to, że X i Y są tym samym zdarzeniem lub że mają tę samą częstość. Przy dwóch odrębnych opisach gry nie zakładamy nawet, że znaki X i Y należą do jednego rozkładu zdarzeń.

Wprowadzamy osobną tabelę wag początkowych w(A), w(B), w(C), dodatnich i o sumie jeden. Wyobraź sobie regułę drukarni ustalającą udziały wersji w jej hipotetycznym katalogu, odrębną od reguły znaku. Przy w=(1/3,1/3,1/3) tworzymy produkty q(i)=w(i)·L(i). Suma q to łączna masa danego znaku w modelu. Jeżeli jest dodatnia, znormalizowane udziały to p(i)=q(i)/Σq. Nie są wynikiem pomiaru i pozostają zależne od wszystkich jawnych założeń katalogu. Zmiana wag początkowych nie musi zmieniać funkcji L, a jednak może zmienić wnioski o względnym udziale wersji po uwzględnieniu znaku.

Jeżeli L' = k·L dla **jednego** dodatniego k wspólnego wszystkim wersjom, wówczas q' = k·q i Σq' = k·Σq. Dzieląc licznik oraz mianownik przez k, otrzymujemy dokładnie p'=p dla tych samych wag. Jeżeli katalog ma wszystkie wagi dodatnie i oba profile są normalizowalne, zachodzi również odwrotny wniosek: równość udziałów oznacza proporcjonalność profili. Można to wykazać z równania q(i)/S = q'(i)/S', mnożąc obie strony i skracając dodatnie w(i). Przy zerowej wadze nie da się wykonać tego kroku: profil na takiej wersji nie wpływa na normalizację. Katalog ograniczony do części wersji nie usprawiedliwia więc twierdzenia o pełnym katalogu.

To elementarna algebra stojąca za zasadą wiarygodności w statystyce matematycznej. Chalmers i Duke przedstawiają proporcjonalność funkcji jako równoważność informacji o parametrze w odpowiednich ramach. Nie wszystkie metody wnioskowania statystycznego przyjmują silną wersję tej zasady: np. niektóre uwzględniają plan zbierania danych i inne możliwe obserwacje. Materiał nie rozstrzyga sporu metodologicznego i nie dostarcza algorytmu postępowania zawodowego. Badamy tylko ścisłe twierdzenie o wagach i skończonych profilach gry.

### 🧭 Jak czytać planszę

![Cztery panele: profil 1,2,3 przeskalowany do 2,4,6; zmiana wag; wspólny mnożnik znika po unormowaniu; zero całego profilu nie pozwala obliczyć udziałów](6_1_praktyka_proporcjonalne_profile.svg)

```mermaid
flowchart TD
 A["🎴 Ustalona lista wersji A B C"] --> B["Profil L i jawne wagi w"]
 B --> C["Produkty q"]
 C --> D{"Czy suma q jest dodatnia?"}
 D -->|Tak| E["Udziały q podzielone przez sumę"]
 D -->|Nie| F["Brak zdefiniowanego udziału"]
 E --> G["Porównaj przy tych samych wagach i zakresie"]
```

Alternatywa tekstowa: najpierw ustal identyczny zakres nazw i znaczenie wartości. Następnie pomnóż odpowiadające sobie składniki profilu i wag. Podziel każdy produkt przez sumę produktów, ale nie wykonuj dzielenia, jeżeli suma jest zerowa. Równość udziałów wymaga odpowiednich założeń o wagach i zakresie, a nie jedynie podobnego wyglądu wykresu.

## ✅ W. Przykład rozwiązany, krok po kroku

Redaktor porównuje dwa osobne opisy znaku, P=(1/10,2/10,3/10) i Q=(3/10,6/10,9/10), przy wagach (1/2,1/4,1/4). Zapisuje liczby w wygodnej postaci całkowitej, odpowiednio (1,2,3) i (3,6,9), podkreślając, że to proporcjonalne reprezentacje, a nie prawdopodobieństwa znaku.

| Wersja | w | L_P (licznik) | w·L_P | L_Q (licznik) | w·L_Q |
|---|---:|---:|---:|---:|---:|
| A | 1/2 | 1 | 1/2 | 3 | 3/2 |
| B | 1/4 | 2 | 1/2 | 6 | 3/2 |
| C | 1/4 | 3 | 3/4 | 9 | 9/4 |

W kolumnie P suma produktów to 7/4. Zatem A i B mają po 2/7, C ma 3/7. W kolumnie Q suma wynosi 21/4: po podzieleniu A i B mają ponownie 2/7, C ma 3/7. Stosunek skrajnych produktów C:A pozostał równy 3:2. Bez uwzględnienia wag można byłoby powiedzieć tylko, że L_C:L_A = 3:1. Nie należy zamieniać tego stosunku na końcowy udział 3/4, ponieważ istnieje jeszcze wersja B i nie wszystkie wagi są równe.

Teraz opisy P oraz Q porównujemy przy nowych wagach (1/6,1/6,2/3). Produkty dla P wynoszą 1/6, 1/3, 2, suma 5/2, więc udziały to (1/15,2/15,12/15). Q daje tę samą nową trójkę. Różnica względem wcześniejszej trójki nie narusza proporcjonalności profili: zmieniono początkowe założenie o rozkładzie wersji. Notatka końcowa powinna mówić jednocześnie o niezmienionej względnej informacji znaku i zmienionych założeniach katalogu. Nie mówi, że wskazano rzeczywistą wersję konkretnej koperty.

## 🧪 Stacja A. Kiedy dwa profile są proporcjonalne?

Nowe opisy znaku mają poniższą reprezentację licznikową. W każdym wierszu można przyjąć wspólny mianownik 20, aby otrzymać ułamki. Nie traktuj wierszy jako rozłącznych zdarzeń wspólnej gry; są to osobne opisy. Wagi początkowe są równe.

| Opis | A | B | C |
|---|---:|---:|---:|
| P | 2 | 4 | 6 |
| Q | 5 | 10 | 15 |
| R | 2 | 5 | 6 |
| S | 0 | 4 | 8 |
| T | 0 | 6 | 12 |
| U | 4 | 8 | 12 |

A1. Wyznacz wszystkie opisy z grupy równoważnej P, przyjmując tylko wspólne dodatnie mnożniki. Zapisz osobno każdy mnożnik i sprawdź trzy pozycje, nie wyłącznie pierwszą. Obok wypisz grupę równoważną S. Zastanów się, jak przeprowadzić dowód dla S i T bez wykonywania dzielenia przez pierwszą pozycję.

A2. Oblicz znormalizowane udziały dla P, Q i R. Przed obliczeniem spróbuj przewidzieć, czy udział C w R jest większy, taki sam czy mniejszy niż w P. Nie dochodź do odpowiedzi na podstawie wspólnej najwyższej liczby 6. Zapisz wzór porównania ułamków przez iloczyny krzyżowe.

A3. Rozważ twierdzenie autora „P i R są równoważne, gdyż C zajmuje pierwszą pozycję w obu profilach”. Wskaż, której wielkości twierdzenie dotyczy poprawnie, a której nie. Podaj jeszcze jeden profil o takim samym maksimum pod względem kolejności wersji, ale z innym udziałem A niż R. Wyjaśnij różnicę między rankingiem trzech składników a zachowaniem wszystkich proporcji.

A4. Przyjmij teraz opis V=(0,0,0). Zapisz, czy V może być dodatnią wielokrotnością S. Czy zdefiniujesz znormalizowany udział wersji? Odnieś odpowiedź do podanej sumy, nie rozumuj przez przypisanie równej liczby w każdej pozycji. Zaproponuj właściwy komunikat dla katalogu, w którym opis znaku jest niemożliwy według wszystkich uwzględnionych wersji.

A5. Utwórz nowy profil M z całkowitymi licznikami, proporcjonalny do P, o sumie liczników 18. Następnie zrób profil N o tej samej sumie, ale nieproporcjonalny. Sprawdź, czy takie samo maksimum i taka sama suma mogą wystarczyć do rozpoznania profilu. Użyj N z maksimum równym 9 i uzasadnij różnicę.

A6. Przygotuj dwuzdaniowy podpis pod planszą P–Q–R: w pierwszym wymień warunek, według którego porównujesz profile, w drugim odróżnij proporcjonalność od równości samych liczb. Podpis powinien pozostać poprawny, nawet gdy inny czytelnik widzi najpierw kolumnę C, a kolumnę A odczytuje na końcu.

## 🧪 Stacja B. Wagi, obszar i odwrotność twierdzenia

W osobnej grze profil V ma liczniki (1,2,4), W ma liczniki (2,4,8), Z ma (5,2,4). Początkowa tabela wag ma dwa warianty, I=(1/2,1/4,1/4) i II=(0,1/2,1/2). Wszystkie odwołania do wagi zero dotyczą celowo wyłączonej wersji fikcyjnego katalogu, nie brakującej obserwacji.

B1. Przy I oblicz trzy trójki udziałów dla V, W i Z. Zapisz najpierw produkty, potem ich sumę, wreszcie udziały. Wartości podaj jako proste ułamki; w ten sposób unikniesz pozornej równości wynikającej z zaokrąglenia.

B2. Przy II oblicz wszystkie trzy trójki. Wyjaśnij, dlaczego V i Z są w pełnym zakresie nieproporcjonalne, mimo że przy II udziały są identyczne. Użyj osobno pojęć „pełny profil” oraz „zakres dodatnich wag”; nie zakładaj, że zmiana zakresu katalogu jest operacją na samym znaku.

B3. Zredaguj krótkie wyjaśnienie odwrotnego twierdzenia: jeżeli wszystkie wagi są dodatnie, dwa dodatniosumowe profile dają te same udziały przy wspólnych wagach, zatem jeden jest wielokrotnością drugiego. Nie wymaga się odtwarzania formalnego tekstu twierdzenia; pokaż konkretne skracanie w równaniu dla A. Co dzieje się z tym krokiem przy wadze zero?

B4. Zbadaj nowy profil K=(2,0,0). Wariant II daje zerową sumę produktów, choć sam profil K ma dodatnią sumę liczników. Wskaż, jak odróżnić przypadek niemożliwego znaku w ramach aktualnej listy dopuszczonych wersji od przypadku profilu pustego dla wszystkich wersji.

B5. Redaktor zapisuje „A ma udział 0, więc A miało L(A)=0”. Skonstruuj dwie różne wersje profilu o dodatnim i zerowym L(A) prowadzące przy II do tego samego wyniku (0,1/3,2/3). Pokaż, który wniosek o profilu jest nieuprawniony bez wiedzy o wadze początkowej.

B6. Dołącz do fikcyjnego raportu dwie informacje, których musiałby dostarczyć autor, aby w obecności takiego remisu można było odtworzyć pełne porównanie. Jedna niech dotyczy listy rozważanych wersji, druga niech opisuje wartość i źródło wag. Nie wybieraj katalogu na podstawie preferowanego wyniku.

## 🧪 Stacja C. Dwa znaki i znaczenie reguły wspólnej

Gra aktualnie przyjmuje równe wagi. Pierwszy zapis ma L_X=(1/8,2/8,4/8). Dla nowego znaku Y opisy gry podają L_Y=(4/8,2/8,1/8). W wariancie D redaktor jawnie przyjął, że przy ustalonej wersji koperty dwa zdarzenia mają niezależne reguły i ich łączne prawdopodobieństwo jest iloczynem. W wariancie K drugi dokument jest wierną kopią zapisu X, nie odrębnym zdarzeniem. Nie wolno domyślnie przypisać niezależności, jeżeli opis jej nie podaje.

C1. Oblicz względny profil X:Y (czyli profil dwóch zaobserwowanych znaków łącznie) w wariancie D. Użyj najpierw ułamków z mianownikiem 64, a potem przelicz na udziały. Porównaj wynik z udziałami po samym X. Zastanów się, co w tej grze powoduje, że dwa odmienne profile dają równy profil łączny.

C2. W wariancie K istnieje jeden znak X zapisany dwukrotnie. Oblicz udziały poprawnie dla zdarzenia X i pokaż, jaki błędny profil powstałby po sztucznym podniesieniu wszystkich składników do kwadratu. Wyjaśnij, dlaczego ta operacja nie jest wspólnym przeskalowaniem, gdy składniki X są różne.

C3. W innym opisie niezależnego drugiego znaku redaktor zmienił jedynie jego wspólną skalę: Y'=(2/8,1/8,1/16). Porównaj profile łączne dla X i Y oraz X i Y', a także ich normalizacje. Ustal, czy inne bezwzględne prawdopodobieństwo pary znaków oznacza w tym modelu inny względny rozkład wersji.

C4. Opis D' ma jawnie podane wspólne ułamki pair=(1/64,3/64,2/64), mimo że jego marginalne profile znaków są takie same jak D. Czy jest to dopuszczalne w granicach prawdopodobieństwa dla każdej wersji? Sprawdź, że każde wspólne prawdopodobieństwo nie przekracza mniejszej z marginalnych wartości oraz nie jest ujemne i nie jest mniejsze od sumy marginesów pomniejszonej o jeden. Porównaj udziały z D.

C5. Twierdzenie „znaki są niezależne, bo osobno mają odwrócone profile” nie wynika z ich kształtu. Uzasadnij to, korzystając z D i D'. Zapisz, które z informacji są założeniem konstrukcyjnym gry, a które są rachunkiem wykonanym dopiero po przyjęciu założenia. Umieść te dwa zdania w różnych wierszach notatki.

C6. Przygotuj statyczny diagram przepływu dla jednego zdarzenia X i dwóch zapisów X1, X2 oraz dla hipotetycznych dwóch zdarzeń X, Y. Strzałka od zdarzenia do kopii oznacza odtwarzanie zapisu, nie kolejne źródło informacji. Wskaż, jakich nowych danych brakuje, jeśli podano jedynie dwa oddzielne wydruki bez ich relacji pochodzenia.

## 🧪 Stacja D. Niepełny profil i opis niejednoznaczny

Redaktor ma kompletny profil P=(2,4,6). Profil Q wygląda jak (3,6,?), przy czym znak „?” to brak liczby w wydruku, nie ustalone zero. Profile są licznikami ze wspólnym mianownikiem 20. W katalogu istnieją trzy wersje i równe wagi. Rozważymy osobno różne dozwolone uzupełnienia Q; żadne nie jest dodatkową obserwacją.

D1. Wyznacz wartość brakującego pola, przy której Q byłby proporcjonalny do P. Wyprowadź ją z dwóch znanych pozycji i zahacz o warunek wspólnego mnożnika. Wyjaśnij, dlaczego wyliczony kandydat jest warunkowy: nie jest to dowód, że w niekompletnym wydruku naprawdę znajdowała się ta wartość.

D2. Zaproponuj nieproporcjonalne uzupełnienie Q mieszczące się od 0 do 20, w którym kolejność pozycji pozostanie taka sama jak w P. Przelicz udziały dla obu uzupełnień. Zachowaj dokładną postać ułamków i zaznacz, że są to odpowiedzi na dwa różne założenia.

D3. Redaktor chce wyciąć trzecią kolumnę we wszystkich opisach i przeliczyć tylko A,B. Dla P i Q ten ograniczony wynik będzie taki sam. Czy uprawnione jest ogłoszenie pełnej równoważności? W odpowiedzi porównaj odczyt niepełnego wydruku, zawężenie zbioru wersji oraz warunkowe rozwiązanie D1.

D4. Przyjmij, że wspólny mianownik profilu Q to jednak 10, a nie 20, a brakujące pole wynosi 9. Porównaj pełne ułamki P i Q. Wyjaśnij, czy zmiana mianownika zależnego tylko od opisu narusza proporcjonalność, a następnie zapisz idealny podpis wskazujący obie skale.

D5. Ostatni profil E=(2,4,9) ma tę samą parę proporcji A:B co P, a mimo to trzecią inną. Oblicz proporcje C:B dla P i E, a potem zbuduj inną parę profili z identycznym C:B, ale odmiennym A:B. Zapisz, dlaczego z jednej zachowanej proporcji nie wynika zachowanie całego kształtu.

D6. Napisz notatkę z trzema polami: obserwowany fragment, warunkowa rekonstrukcja, granica wniosku. Osoba, która nie widzi żadnego wykresu, ma móc odtworzyć różnicę między liczbą z wydruku i liczbą przyjętą w rozumowaniu. Nie zastępuj nieznanego znaku zerem ani nie przemilczaj założenia o mianowniku.

## 🎬 Interaktywna infografika

[Pakiet H5P](../h5p/6_1_praktyka_proporcjonalne_profile.h5p) zawiera mapę czterech hotspotów, suwak czterech etapów, oryginalną niemą animację GIF 300×160 (cztery klatki po 1,8 sekundy, bez pętli), streszczenie tekstowe i trzy pytania z informacją zwrotną. Etapy odsłaniają kolejno wspólną skalę, zmienioną wagę, wspólny produkt i brakujące pole. Zamiast konieczności oglądania animacji można samodzielnie czytać tekst lub porównać nieruchomą planszę powyżej. Pakiet jest materiałem treściowym opartym na sprawdzonym lokalnym formacie, sprawdzonym statycznie; nie importowano go i nie testowano renderowania ani obsługi klawiaturą w Moodle.

## 📚 Źródła i materiały uzupełniające

- [Chalmers University of Technology, Statistical Inference Principles, wykład 2](https://www.math.chalmers.se/Stat/Grundutb/GU/MSF100/S12/Lect2.pdf), materiały kursowe EN, zasada proporcjonalnych funkcji. Publiczny PDF; brak potwierdzonej licencji do przedruku.
- [Duke University, Statistical Inference, wk13](https://www2.stat.duke.edu/courses/Spring06/sta215/lec/wk13.pdf), EN, 2006, omówienie granic mocnej zasady i procedur zależnych od planu obserwacji.
- [MIT OpenCourseWare, 18.05, Class 15 Problems](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_class15_pset.pdf), EN, 2022, wspólny rozkład po uwzględnieniu proporcjonalnego profilu przy tych samych założeniach.

Materiały multimedialne, wyłącznie linki do publicznych stron, zweryfikowane metadane, bez odtwarzania nagrań, kopiowania obrazów i sugerowania praw do ponownego użycia:
1. Baylor University Mediaspace, [The Likelihood Principle](https://mediaspace.baylor.edu/media/t/1_pixa2fah), EN, około 2020, wykład STA 5352, formalne ujęcia; licencja niepotwierdzona.
2. TU Delft OCW, [Maximum Likelihood Principle](https://ocw.tudelft.nl/course-lectures/maximum-likelihood-principle/), EN, data niepodana, publiczna strona z wideo; deklarowana CC BY-NC-SA 4.0, tutaj tylko link.
3. Universidad de la República, Uruguay, OpenFing, [Verosimilitud, Teorema Central del Límite, Intervalo de Confianza](https://open.fing.edu.uy/courses/pye-2022/20/), ES, 1.06.2022, publiczna strona wideo, portal deklaruje Creative Commons, dokładny wariant niepotwierdzony.

Wszystkie diagramy, zadania i animacja w tym pakiecie są oryginalne. Uczymy się języka matematyki w wymyślonym katalogu, nie zasad medycznej interpretacji.

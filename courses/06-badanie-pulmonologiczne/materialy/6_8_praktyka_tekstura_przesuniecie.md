# 🟦 6.8. Praktyka formująca: opis tekstury i kierunku współwystępowania symboli

**Kurs badania pulmonologicznego, moduł 6, temat 6.8 (idiopatyczne włóknienie płuc).** Materiał pomocniczy poświęcony wyłącznie czytaniu opisu cech przestrzennych na abstrakcyjnych siatkach kafelków. Nie uczy rozpoznawania włóknienia, nie przedstawia obrazu anatomicznego, nie jest ćwiczeniem radiologicznym ani procedurą pomiarową. Nie używamy obrazów medycznych, informacji o pacjentach, progów czy parametrów klinicznych. Znaki X i O są dowolnymi naklejkami; nie reprezentują tkanki, patologii, gęstości ani żadnego stanu biologicznego. Ćwiczenie samodzielne, nieoceniane, bez pomiaru czasu wykonania.

## 🎯 Efekt uczenia się

Po zakończeniu będziesz potrafił wyjaśnić, dlaczego identyczna liczebność dwóch kategorii nie gwarantuje identycznego ich rozmieszczenia. Stworzysz małą tabelę współwystępowania uporządkowanych par na papierze, zmienisz kierunek i odległość przesunięcia, porównasz wynik oraz wskażesz, co zostało utracone przy łączeniu kategorii par. Gdy zabraknie informacji o jednym polu, oddzielisz możliwe pary od par odczytanych. Będziesz umiał opisać metodę słowami tak, by inny uczeń odtworzył wynik w tej samej siatce. Jest to kompetencja krytycznej lektury opisu przestrzennego, a nie klasyfikacji obrazów pacjentów.

## 📖 Cztery niezależne własności opisu

Liczebność symboli to prosta odpowiedź na pytanie o zawartość siatki: ile jest X, ile O. Można je policzyć bez znajomości ich położenia. Dwie kolekcje o identycznym składzie mogą jednak mieć zupełnie inne uporządkowanie. Przy układaniu mozaiki łatwo to zauważyć: jeśli cztery naklejki X leżą obok siebie, wersja z tymi samymi naklejkami rozsianymi po planszy zachowuje skład, ale niekoniecznie zachowuje wzór. Aby przekształcić tę obserwację w jawny opis, wybierzemy jedną relację przestrzenną.

Para uporządkowana składa się z pola początkowego i docelowego. W naszej notacji R1 oznacza przesunięcie o jedno pole w prawo w tym samym wierszu, D1 o jedno w dół w tej samej kolumnie, L1 o jedno w lewo, a R2 o dwa w prawo. Nie przechodzimy przez krawędź planszy na przeciwległy brzeg. Zapis XO oznacza X jako początek i O jako koniec, natomiast OX ma odwrócone role. Przykład wiersza X X O zawiera w R1 pary XX oraz XO, ale nie OX. Jeśli odwrócimy kierunek, te same połączenia początek–koniec zmienią role.

Macierz współwystępowania uporządkowanych par opisuje liczebność XX, XO, OX i OO w ustalonym przesunięciu. To papierowa analogia idei macierzy współwystępowania (GLCM) opisanej w dokumentacji scikit-image, ale nie implementacja analizy medycznej. Można zsumować XO i OX, aby uzyskać liczbę par różnych, oraz XX i OO, aby otrzymać liczbę par jednakowych. Taka kompresja jest wygodna, lecz usuwa informację o kierunku zmiany. Przy odwrotnym kierunku wynik sumaryczny może się nie zmienić, mimo że uporządkowane kategorie się zamienią. Podobnie nie należy utożsamiać poziomu szarości rzeczywistego obrazu z naszymi dowolnymi znakami.

Zasięg obserwacji jest osobną cechą. Siatka trzy na trzy ma sześć możliwych par w prawo o jeden, sześć w dół o jeden i trzy w prawo o dwa. Każda para może być znana albo mieć znak zapytania. Pytajnika nie włączamy do XX ani OO i nie pomijamy go bez zaznaczenia. Jeśli w porównaniu jedna tabela opisuje sześć możliwych par, druga trzy, sama liczba XO może mylić. Można podać liczebności i proporcje w odniesieniu do dokładnie opisanego zbioru, ale nie da się z nich odzyskać utraconej geometrii. Niektóre pary mają wspólne pole, dlatego liczba par nie jest liczbą niezależnych jednostek obserwacji.

![Cztery działania na siatkach: skład, kierunek, przesunięcie, brak danych](6_8_praktyka_tekstura_przesuniecie.svg)

```mermaid
flowchart TD
 A["🟦 Kafelki X i O"] --> B["Ustal granice i kierunek"]
 B --> C["Wypisz pary początku i końca"]
 C --> D["Tabela XX, XO, OX, OO oraz ?"]
 D --> E["Porównaj wyłącznie opisane warunki"]
 E --> F["Wniosek o siatce, nie o zdrowiu"]
```

Alternatywa tekstowa: najpierw podajemy siatkę i jej granice, potem przesunięcie, wypisujemy tylko możliwe pary, zachowujemy oddzielną kategorię braku. Wynik dotyczy wzoru naklejek. Nie opisuje choroby ani rozpoznania.

## 🧪 Rozwiązany przykład

Rozważ miniaturową kolekcję A:

| Wiersz | Kol. 1 | Kol. 2 | Kol. 3 |
|---|---|---|---|
| 1 | X | X | O |
| 2 | X | X | O |
| 3 | O | O | O |

Są cztery X i pięć O. Pierwszy wiersz daje w R1 pary XX, XO; drugi identycznie; trzeci OO, OO. Tabela zawiera XX=2, XO=2, OX=0, OO=2, razem 6. Dwie spośród sześciu par zawierają różne znaki; cztery jednakowe znaki. Jeśli używamy skrótu „udział par różnych”, podajemy 2/6, nie 2/9, ponieważ mianownik dziewięć liczy pola, a nie przesunięcia. To tylko pomocnicza miara opisowa.

Zmiana kierunku na L1 daje XX=2, XO=0, OX=2, OO=2. Nie przestawiliśmy żadnej naklejki. Widzimy, że kierunek należy do definicji opisu. Jeśli zapomnimy o uporządkowaniu i złączymy XO z OX, obydwa wyniki będą miały po dwie pary różne, lecz szczegółowa tabela nie jest identyczna. W R2 czytamy wyłącznie końce każdego wiersza: XO, XO, OO. Razem trzy pary, wśród nich dwie różne. Nie wolno mylić tej liczby 2 z poprzednią liczbą 2, bo inny był dobór par.

Sprawdzenie odtwarzalności: inny uczeń powinien móc na podstawie tabeli A, definicji kierunku i zasady nieprzechodzenia przez krawędź otrzymać powyższe liczby. Gdyby dostał wyłącznie wynik 2/6, nie odtworzyłby rozmieszczenia. Wniosek „siatka A zawiera dwie pary XO w R1” jest precyzyjniejszy niż „A ma silny wzór”. Nie sugerujemy, że jakikolwiek wzór naklejek odpowiada obrazowi płuc.

## ✍️ Pięć stacji papierowych

Przygotuj kartkę i tabelki czteropolowe. Możesz liczyć pary bez rysowania, odczytując wiersz po wierszu. Nie używaj rzeczywistych zdjęć, programów analizy obrazów, danych klinicznych ani obrazów anatomicznych. Pole ? oznacza brak naklejki w dokumentacji, nie osobny rodzaj tkanki. Odpowiedzi a–d zapisuj przed otwarciem klucza. Ostatecznie sprawdź, czy inny uczeń może zweryfikować Twoją odpowiedź na tym samym papierowym modelu.

### Stacja 1. Identyczny skład, inne sąsiedztwo

Porównaj kolekcję A z przykładu z kolekcją B:

| Wiersz | A | B |
|---|---|---|
| 1 | XXO | XOX |
| 2 | XXO | OXO |
| 3 | OOO | XOO |

a. Policz X i O w obu kolekcjach. Napisz, która własność jest identyczna, i podaj jedną własność przestrzenną, której ten wynik nie rozstrzyga. Nie oceniaj, czy któraś kolekcja jest „zdrowsza” lub „lepsza”.

b. Wypisz wszystkie pary R1 kolekcji B w kolejności czytania. Zbuduj tabelę czterech kategorii w stałym porządku XX, XO, OX, OO. Sprawdź sumę, używając liczby możliwych par, a nie liczby pól.

c. Oblicz liczbę par różnych i jednakowych dla A oraz B. Podaj opis dwóch siatek w konkretnym przesunięciu: nie przypisuj przyczyny ich różnym wynikom, nie twierdź, że porównujesz rzeczywiste zdjęcia.

d. Gdy kolega zapisuje wyłącznie liczbę X jako identyfikator siatki, przedstaw kontrprzykład z obu kolekcji. Wyjaśnij, dlaczego również pełna tabela czterech kategorii nie jest kopią obrazu: nie zachowuje adresów poszczególnych par.

### Stacja 2. Kierunek nie jest tylko podpisem

Kolekcja C:

| Wiersz | 1 | 2 | 3 |
|---|---|---|---|
| 1 | X | X | O |
| 2 | O | O | X |
| 3 | X | X | O |

a. Wypisz pary R1 z każdego wiersza. Zapisz osobno uporządkowane liczności i połączony udział par różnych. Opis powinien wskazywać, że chodzi o kierunek poziomy, a nie przekątną.

b. Odczytaj teraz D1, kolumna po kolumnie. Zrób tę samą tabelę. Porównaj liczebność XX i OO w R1 oraz D1 i sformułuj ograniczony wniosek o wzorze przestrzennym C.

c. Dla tej samej C odczytaj L1. Porównaj XO i OX z R1. Zaproponuj prostą zasadę przewidywania wyniku po odwróceniu kierunku, a następnie sprawdź ją na konkretnych liczbach.

d. Ktoś ogłasza, że siatka C została „przebudowana”, bo liczba par różnych wzrosła po przejściu od R1 do D1. Zredaguj krótką korektę. Wskaż, czy zmieniła się siatka, czy opisujące ją ustawienie.

### Stacja 3. Odległość dwóch pól

Użyj C z poprzedniej stacji oraz A z rozwiązania. Przesunięcie R2 oznacza tylko pary między pierwszą i trzecią kolumną. Nie traktujemy środkowego pola jako trzeciego członu pary.

a. Dla A wypisz po jednej parze R2 z każdego wiersza. Obok wypisz sumę i liczbę różnych znaków. Podaj także odpowiednie liczby R1.

b. Powtórz dla C. Uzasadnij, dlaczego jednakowa liczba możliwych par R2 w A i C nie gwarantuje jednakowej tabeli kategorii. Zapisz, których par nie było w żadnej z siatek.

c. Odczytaj pierwszy wiersz C pod dwiema definicjami: R1 z początkiem w polu 1 oraz R2 z początkiem w polu 1. Co się stało z końcem pary? Wskaż, dlaczego nie wolno w takiej zmianie mówić o tym samym sąsiedzie.

d. Ułóż dwa krótkie opisy „liczba par różnych” i „udział par różnych” dla A w R1 i R2, zachowując obydwa mianowniki. Zaznacz, że różnica udziałów nie mówi o zmianie planszy ani o przebiegu choroby.

### Stacja 4. Pole nieodczytane

Kolekcja D:

| Wiersz | 1 | 2 | 3 |
|---|---|---|---|
| 1 | X | ? | O |
| 2 | O | X | X |
| 3 | X | O | O |

a. W R1 wypisz wszystkie pary możliwe do wskazania geometrycznie, z pytajnikiem, gdy zachodzi. Policz osobno liczbę potencjalnych, odczytanych i brakujących par. Wyjaśnij, jak jeden nieodczytany kafelek może wpłynąć na dwie pary.

b. Zbuduj tabelę czterech kategorii tylko dla par odczytanych. Oblicz udział różnych znaków wśród nich; obok zapisz, jaka część potencjalnych par R1 jest odczytana. Te dwie proporcje opisują różne informacje.

c. Rozważ dwie dopuszczalne hipotetyczne wersje: D-X zawiera X w miejscu ?, a D-O zawiera O. Wypisz pełne tabele R1 dla obu. Czy liczba par różnych wystarcza do rozstrzygnięcia, jaka naklejka znajdowała się w polu? Nie wybieraj wersji tylko dlatego, że wynik jest łatwy do policzenia.

d. Policz potencjalne, odczytane i nieodczytane pary D1 w wersji nieustalonej. Wyjaśnij, dlaczego brak jednego pola nie oznacza identycznej utraty par dla wszystkich przesunięć. Przygotuj zdanie do raportu, które informuje o braku bez domyślania się symbolu.

### Stacja 5. Skala wzoru i uproszczenie

Dwie czterowierszowe kolekcje:

| Wiersz | E | F |
|---|---|---|
| 1 | XXOO | XOXO |
| 2 | XXOO | XOXO |
| 3 | OOXX | OXOX |
| 4 | OOXX | OXOX |

a. Policz pełne kategorie R1 dla E i F; osobno wskaż liczby potencjalnych par. Rozpoznaj przypadek, w którym wszystkie poziome sąsiedztwa mają różne znaki.

b. Powtórz R2. Porównaj, co stało się z parą, dla której początek był X w pierwszej kolumnie. Czy siatka F w R1 i R2 daje ten sam udział par różnych? Podaj konkretną odpowiedź.

c. Oblicz tabelę D1 kolekcji E oraz F. Jeśli tabele są równe, wyjaśnij, dlaczego to nie dowodzi identyczności wzorów E i F; użyj wcześniejszych wyników R1 jako kontrprzykładu. Nie proponuj etykiety diagnostycznej.

d. Przygotuj trzyzdaniową notatkę metodyczną o porównaniu E i F: rozmiar planszy i symbole, jawne przesunięcie i pełne liczebności, granica wnioskowania. Jeżeli otrzymujesz tylko tabelę D1, napisz, co jest konieczne do odtworzenia porównania w R1. Nie myl siatki symboli z rzeczywistym obrazem medycznym.

## 🌍 Źródła i materiały uzupełniające

- [scikit-image: GLCM Texture Features](https://scikit-image.org/docs/stable/auto_examples/features_detection/plot_glcm.html), EN, dokumentacja otwartego projektu; koncepcja współwystępowania przy ustalonym przesunięciu. Nie używamy demonstracyjnych obrazów ani kodu.
- [scikit-image: graycomatrix i graycoprops](https://scikit-image.org/docs/stable/api/skimage.feature.html), EN, definicje uporządkowanych i symetrycznych liczebności; służą wyłącznie rozumieniu matematycznej idei.
- [Adrien Foucart, Image processing (28): Properties of the co-occurrence matrix](https://www.youtube.com/watch?v=NR3vrkZ9tyg), 30.11.2020, EN, materiał dla kursu Université Libre de Bruxelles, Belgia; według metadanych o właściwościach macierzy.
- [Universitat Politècnica de València, Textures Analysis techniques 1](https://www.youtube.com/watch?v=EuqmPRoeQq8), 12.07.2018, EN, Hiszpania, autor Miguel Valor Cerdá; według opisu materiał kursowy o teksturze tkaniny i statystycznym opisie obrazu, nie tkanki biologicznej.
- [EC ACADEMY, Pixel Relations & Connectivity](https://www.youtube.com/watch?v=AjFURMXJTbw), opis publiczny, EN, materiał o sąsiedztwie przy różnych konwencjach; nie wprowadzamy ćwiczeń z jego pozostałych tematów.

Linki sprawdzono na poziomie dostępnych metadanych i publicznych opisów. Nagrania nie zostały odtworzone, nie potwierdzono licencji uprawniających do kopiowania, języków dodatkowych ani napisów. Materiały nie są dowodami klinicznymi. Brak trafnych zweryfikowanych zasobów w PL/CZ/RU/ZH w tym przebiegu. Własne diagramy nie wykorzystują zdjęć. Dla ewentualnego użycia w kursie wymagana recenzja dydaktyczna i sprawdzenie renderu.

## 🔄 Własna kontrola

Po pracy otwórz [klucz](6_8_praktyka_tekstura_przesuniecie_klucz.md) i [12 pytań](6_8_praktyka_tekstura_przesuniecie_samosprawdzenie.md). [Pakiet H5P](../h5p/6_8_praktyka_tekstura_przesuniecie.h5p) pokazuje cztery fazy tej samej idei, z alternatywą tekstową. Nie jest importowany do Moodle, nie wpływa na oceny.

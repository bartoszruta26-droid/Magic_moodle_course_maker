# 34.1 — oceniana pracownia: zapis liczby, jednostka, zaokrąglenie i korekta raportu

🧩 **Zadanie uczestnika | 145 minut | papierowy model jakości danych**

Powiązanie: [34.1. Diagnostyka laboratoryjna – jakość danych, odczyt wyników i przekazywanie informacji](../../34_1_diagnostyka_laboratoryjna.md), szczególnie pracownie dotyczące raportu i jednostek oraz kontroli arytmetycznej. Wszystkie dane w zadaniu są abstrakcyjnymi liczbami z fikcyjnego archiwum kartek, nie wynikami badań ludzi ani rzeczywistymi jednostkami laboratoryjnymi. Symbole X, J, K oraz V1/V2 są nazwami umownymi. Nie używamy nazw analitów, rzeczywistych wartości referencyjnych, procedur pobierania lub oznaczania, aparatów, metod biologicznych ani decyzji klinicznych. Nie analizujemy plików z rzeczywistymi danymi. Zadanie ćwiczy sprawdzalność języka i rachunku, nie diagnozę.

## Cel i organizacja 📚

Uczestnik odróżni liczbę wyświetloną od zapisu źródłowego, regułę zaokrąglania od niepewności empirycznej, konwersję jednostki od zmiany samego opisywanego obiektu, a wersję raportu od nowej obserwacji. Obliczy zakres wartości zgodnych z fikcyjnym formatem wyświetlania, przeprowadzi prostą zamianę umownych jednostek z zachowaniem identyfikatora oraz wykaże, dlaczego kolejność działań może wpłynąć na rezultat. Przedstawi korektę notatki z podaniem źródła i limitu wniosku. Przygotuje równoważny opis tekstowy dla osoby, która nie widzi infografiki, i obroni sposób rozumowania.

Czas: 15 minut wprowadzenia, 20 minut przykładu, 25 minut A, 25 minut B, 25 minut C, 20 minut D i 15 minut obrony. Przynajmniej 105 minut to praktyka bezpośrednio związana z jakością raportu. Potrzebne są papierowe karty, długopis lub dostępny zapis tekstowy oraz opcjonalny kalkulator. Osoba ucząca się może odpowiadać słownie, tekstowo albo w tabeli. Nie ocenia się szybkości, znajomości języka obcego, doświadczenia medycznego czy sprawności fizycznej. Nie wykonuje się żadnych działań na osobie lub materiale biologicznym.

## Teoria: reprezentacja liczby to odrębna informacja

We wprowadzeniu do rzetelnej pracy z danymi ważne jest rozpoznanie jednostki i definicji opisywanej wielkości. Dwie wartości zapisane takim samym ciągiem cyfr niekoniecznie odnoszą się do tego samego obiektu albo do tej samej jednostki. Dwie wartości zapisane odmiennymi cyframi mogą natomiast być reprezentacjami jednej wartości, jeśli przeliczono je według jawnej reguły. W metrologii istotne jest odróżnienie wielkości od jej wartości liczbowej i oznaczenia jednostki. W tym ćwiczeniu nie wykonujemy metrologicznych czynności pomiarowych i nie przeliczamy wyników medycznych. Dajemy jedynie umowną regułę przeliczeniową, aby przećwiczyć sens zachowania metadanych. Jeżeli tej reguły brak, pozostawiamy powiązanie jednostek nierozstrzygnięte.

Drugą ważną kwestią jest rozdzielenie formatu wyświetlenia i informacji dostępnej w źródle. Arkusz może pokazać liczbę całkowitą, chociaż zapis źródłowy posiada dodatkowe cyfry. Uzupełnienie zer po przecinku nie odtwarza tych cyfr. Jeżeli wartość źródłowa jest dodatnia i przyjęto zaokrąglanie do najbliższej liczby całkowitej, z połówkami kierowanymi w górę, wyświetlenie 5 odpowiada źródłowemu przedziałowi od 4,5 włącznie do 5,5 wyłącznie. Zapisujemy go jako [4,5; 5,5). Nazwa „przedział” odnosi się tu do matematycznego zbioru liczb spełniających regułę kompresji zapisu. Nie jest to przedział referencyjny, przedział ufności ani ocena niepewności rzeczywistego pomiaru. Wszystkie granice pochodzą z umownego algorytmu gry, nie ze zdrowia lub fizjologii. Gdy format wykorzystuje inną regułę zaokrąglania, zbiór źródeł może być inny.

Trzecia kwestia dotyczy kolejności czynności arytmetycznych. Zapis „zaokrąglono i dodano” nie musi dać tego samego wyniku co „dodano i zaokrąglono”. Jeśli w pliku zredukowano dokładność reprezentacji każdego składnika, ponowne dodanie zer nie przywróci utraconego szczegółu. Nie dowodzi to błędu źródła; może oznaczać, że w dwóch arkuszach odpowiadano na odmienne pytania. Należy wskazać regułę i poziom przetworzenia danych, zamiast nazywać każdy wynik inny od oczekiwanego nieprawidłowym.

Ostatnim elementem jest tożsamość wersji. W archiwum modelowym jedna karta źródłowa może zostać przepisana na dwie karty prezentacyjne. Liczba kart zwiększy się, lecz nie nastąpi automatycznie nowa obserwacja. Jeśli jedna karta zawiera jawne sprostowanie wcześniejszego źródła, zostawiamy wcześniejszy zapis jako ślad, a sprawozdanie końcowe opatrujemy aktualną wersją. W odrębnym przypadku dwie karty mogą mieć identyczny zapis liczbowy, ale pochodzić z różnych zdarzeń. Samo podobieństwo nie wystarcza do ich połączenia. Pamiętaj, że cały model dotyczy raportu z kart, nie pomiarów zdrowotnych.

## Przykład rozwiązany — 5 J nie oznacza, że źródło równało się dokładnie 5

W grze zapis źródłowy X ma wartość 4,8 J. Ustalono, że jedna jednostka J odpowiada czterem jednostkom K dla tej samej umownej wielkości. Karta P1 wyświetla wartość zaokrągloną do liczby całkowitej J: 5 J. Karta P2 wyświetla wartość po przeliczeniu źródła na K, a następnie zaokrągleniu do liczby całkowitej: 4,8 × 4 = 19,2 → 19 K. Karta P3 powstała po przeliczeniu już wyświetlonej wartości P1: 5 × 4 = 20 K. Dwie liczby 19 i 20 są konsekwencją innej kolejności operacji na tej samej karcie źródłowej. Nie pochodzą z dwóch zdarzeń. Poprawne wyjaśnienie nie wymaga wymyślania dodatkowego pomiaru.

Jeżeli znamy jedynie P1, to źródło może należeć do [4,5; 5,5) J. Po przeliczeniu na K zbiór możliwych wartości wynosi [18; 22) K. 20 K jest przeliczeniem liczby przedstawionej, lecz nie rekonstrukcją dokładnego x. Jeżeli dodatkowo wiemy, że P2 jest dokładnie zaokrąglonym wynikiem z tego samego źródła, otrzymujemy ograniczenie K w [18,5; 19,5), które odpowiada J w [4,625; 4,875). Przecięcie z poprzednim zakresem zawęża możliwe źródło. To nadal nie ustala jednego dokładnego x bez karty źródłowej.

![Mapa czterech etapów raportowania liczby](../../assets/34_1_zapis_jednostka_i_korekta.svg)

**Rysunek 1.** Oryginalny schemat, nie raport laboratoryjny. Alternatywa: źródło 4,8 J daje 5 J po zaokrągleniu; 4,8 J po przeliczeniu daje 19,2 K, po zaokrągleniu 19 K; przeliczenie już wyświetlonych 5 J daje 20 K. Metryka musi ujawniać kolejność, a nie dopisywać nową obserwację.

## Stanowisko A — odwrócenie formatu wyświetlania

W papierowym archiwum obowiązuje reguła R: dodatnie liczby zaokrąglamy do najbliższej liczby całkowitej, a dokładne połówki kierujemy w górę. Reguła obowiązuje tylko w zadaniu. Cztery karty mają identyczne nazwy wielkości i jednostkę J.

| Karta | Liczba przedstawiona | Dostępność źródła |
|---|---:|---|
| A1 | 3 | nieznana |
| A2 | 4 | nieznana |
| A3 | 3 | źródło 2,7 |
| A4 | 4 | źródło 3,9 |

A1. Wyznacz zbiory źródłowych wartości dla A1 i A2. Dopisz, które granice są włączone, a które wyłączone. A2. Sprawdź zgodność znanych wartości źródłowych A3 i A4 z regułą R. Czy zapis źródłowy A3 jest identyczny z każdą możliwą wartością A1 tylko dlatego, że oba dają 3? A3. Wyjaśnij, dlaczego powtórzenie zapisu 3 nie dowodzi powtórzenia tej samej wartości źródłowej. Wymyśl dwie wartości z przedziału A1, które po wyświetleniu są równe, ale różnią się w kartach źródłowych. A4. Dla A1 i A2 wskaż, czy można ustalić porządek wartości źródłowych bez poznania ich dokładnej reprezentacji. Następnie rozważ przypadek dwóch kart wyświetlających 3 i uzasadnij, dlaczego w drugim przypadku nie można ustalić porządku. A5. Zredaguj krótkie zdanie dla osoby, która do liczby 3 dopisała przecinek i dwa zera, a potem uznała, że odzyskała źródłowe cyfry.

## Stanowisko B — jednostka i kolejność operacji

Używamy umownej reguły 1 J = 4 K. Źródłowe karty X, Y, Z odnoszą się do trzech odrębnych obiektów planszy. Podana jest dokładna liczba zapisana na karcie, a nie uzyskana w wyniku rzeczywistej czynności.

| Karta | Źródło J |
|---|---:|
| X | 3,4 |
| Y | 3,6 |
| Z | 4,1 |

B1. Dla każdej karty oblicz trzy liczby: zaokrąglone J według reguły R; K po przeliczeniu dokładnego zapisu i zaokrągleniu K; K po przeliczeniu wcześniej zaokrąglonego J. B2. Wypisz pary różniące się pomiędzy dwiema drogami. B3. Wyjaśnij, która wartość K jest przeliczeniem skróconej reprezentacji, a która prezentacją przeliczonego źródła. Nie oceniaj, czy jedna jest „lepszym wynikiem medycznym”. B4. W nowej wersji raportu dla X zmieniono opis z „przeliczono źródło” na „przeliczono wyświetlone J”. Czy zmiana wersji oznacza powstanie kolejnego źródła? Sporządź metrykę: identyfikator karty, jednostka, zapis wyjściowy, kolejność operacji, wersja, zakres. B5. Prowadzący zakrywa regułę relacji J/K. Jakiej informacji brakuje, aby kontynuować przeliczenie? Nie zastępuj nieznanego przelicznika przypadkowym mnożnikiem ani analogią do rzeczywistych jednostek laboratoryjnych.

## Stanowisko C — suma przed lub po redukcji zapisu

W oddzielnym modelu karta W zawiera cztery liczby 1,4 J; 1,4 J; 1,4 J; 1,4 J. Karta V zawiera cztery liczby 1,6 J każda. Wszystkie odnoszą się do różnych identyfikatorów w danym zestawie. Reguła R pozostaje taka sama. Uczestnik pracuje wyłącznie na liczbach zadanych przez prowadzącego.

C1. Oblicz sumę po zaokrągleniu każdego składnika oraz sumę źródłową zaokrągloną dopiero na końcu dla W i V. C2. Oblicz różnicę między metodami dla każdego zestawu, wybierając i podpisując kierunek odejmowania. C3. W nowym raporcie cztery składniki widnieją jako 1 J, ale nie znamy zapisów źródłowych. Wyznacz możliwy zbiór sumy źródłowej przy założeniu niezależnej możliwości wyboru każdej z czterech liczb z odpowiedniego przedziału. C4. Wyjaśnij, dlaczego granica górna nie należy do zbioru. Czy można powiedzieć, że źródłowa suma jest dokładnie 4 J? C5. Dodatkowo wiemy, że jedną kartę powtórzono w archiwum pod tym samym identyfikatorem. Jak zmienia się obiekt liczenia, jeżeli pytanie dotyczy sumy źródeł, a nie sumy zapisów? Oblicz zakres dla trzech różnych kart, nie traktując kopii jako czwartego niezależnego źródła.

## Stanowisko D — korekta raportu

Redaktor notatki napisał: „Wyświetlenie 3 J jest dokładnym źródłem 3,00 J. Zamiana już zaokrąglonej liczby i zaokrąglenie po zamianie to zawsze to samo. Jeżeli dwa raporty różnią się liczbą, oznaczają dwa różne zdarzenia. Cztery wyświetlone jedynki mają dokładną sumę 4 J, nawet po powtórzeniu jednej karty”. Rozdziel cztery tezy i przygotuj dla każdej korektę, odwołując się do obliczeń A–C. Utwórz tabelę: twierdzenie pierwotne, jednostka, błąd, poprawione zdanie, pozostałe ograniczenie. Nie usuwaj pierwszego dokumentu, ale zaznacz jego status jako wcześniejszej wersji. Nie proponuj sposobu wykonywania rzeczywistych pomiarów, laboratoriów czy badań.

```mermaid
flowchart TD
 A["Źródło i tożsamość karty"] --> B["Reguła wyświetlania"]
 B --> C["Jednostka i kolejność operacji"]
 C --> D["Suma oraz zakres możliwych wartości"]
 D --> E["Korekta wersji z ograniczeniem"]
```

Alternatywa: ustal źródło i identyfikator, następnie format, jednostkę, kolejność, sumę lub jej możliwy zakres. Zachowaj historię korekty i nazwij ograniczenie.

## Źródła i multimedia 🌍

Sprawdzono publiczne metadane 26.12.2026. Nagrania nie zostały odtworzone, pobrane ani skopiowane. Praw ponownego użycia nie potwierdzono; wykonujemy wyłącznie własne plansze.

- Khan Academy, [Zaokrąglanie ułamków dziesiętnych za pomocą osi liczbowej](https://pl.khanacademy.org/math/pre-algebra/pre-algebra-decimals/pre-algebra-rounding-decimals/v/rounding-decimals-on-the-number-line), PL, data i język audio nieustalone.
- Khan Academy, [Zaokrąglanie do 10](https://pl.khanacademy.org/math/arithmetic-home/arith-place-value/arith-rounding/v/rounding-to-the-nearest-10), PL, data nieustalona; ogólne ćwiczenie o formacie.
- Česká televize, [UčíTelka: Zaokrouhlování desetinných čísel](https://edu.ceskatelevize.cz/video/5982-ucitelka-5-tr-zaokrouhlovani-desetinnych-cisel), CZ, data nieustalona.
- Česká televize, [UčíTelka: Porovnáváme desetinná čísla](https://edu.ceskatelevize.cz/video/5992-ucitelka-5-tr-porovnavame-desetinna-cisla), CZ, data nieustalona.
- NIST, [Let's Teach the Metric System](https://www.nist.gov/video/lets-teach-metric-system), EN, ok. 2022 według indeksu; edukacja metrologiczna, nie przelicznik J/K.
- NIST, [SI Units](https://www.nist.gov/pml/owm/metric-si/si-units), źródło instytucjonalne EN do podstawowego rozróżnienia jednostki i wartości. Nie stosujemy rzeczywistych jednostek do liczb w zadaniu.

Jeżeli link okaże się niedostępny, warsztat pozostaje wykonalny na podstawie tabel i klucza. Oddaj obliczenia A–C, metrykę wersji, korektę D i alternatywę tekstową diagramu. Zaznacz, gdzie wynika coś z reguły formalnej, a gdzie brakuje informacji źródłowej.

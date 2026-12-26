# 9.1 — Klucz i rubryka samooceny: skład i połączenia

Wróć do [arkusza](9_1_praktyka_sklad_i_polaczenia.md) po samodzielnym wykonaniu stacji. Wszystkie żetony i relacje są fikcyjne. Nie przyznajemy sobie ocen związanych ze znajomością rzeczywistych związków ani właściwości biologicznych.

## Stacja 1. Skład i krawędzie

| Karta | Skład | Liczba krawędzi | Stopnie 1–5 | Suma |
|---|---|---:|---|---:|
| D | 5 X | 4 | 1,2,2,2,1 | 8 |
| E | 5 X | 4 | 4,1,1,1,1 | 8 |
| F | 5 X | 5 | 2,2,2,2,2 | 10 |
| G | 5 X | nieustalona | nieustalone | nieustalona |

D i E mają ten sam skład i cztery krawędzie. Jednak w E znajduje się węzeł stopnia 4, a w D żaden nie ma takiego stopnia. Nie istnieje bijekcja zachowująca krawędzie. Suma stopni osiem jest zgodna z regułą podwójnego liczenia czterech krawędzi, ale nie rozstrzyga ich układu. D i F mają również ten sam skład, lecz F ma o jedną krawędź więcej. W F każdy węzeł ma stopień 2, natomiast D ma dwa końce o stopniu 1. Karta G nie określa krawędzi, więc nie możemy nazywać jej ścieżką, gwiazdą ani grafem pustym. Zapis „brak danych o połączeniach” nie jest równoważny zapisowi „brak połączeń”. Jeśli uczeń otrzymał sumę siedem w D, powinien sprawdzić, czy każdą krawędź wpisał do dwóch wierszy: dla obu jej końców. Poprawnie rozpisany rachunek kontroli jest pomocniczym dowodem spójności.

## Stacja 2. Jawna odpowiedniość

W H najwyższy stopień 3 ma C; stopień 2 ma B; A, D i E mają stopień 1. W J stopień 3 ma W, stopień 2 V, a stopień 1 U, X i Y. Poprawne przyporządkowanie H → J jest następujące:

| H | J |
|---|---|
| A | U |
| B | V |
| C | W |
| D | X |
| E | Y |

Krawędzie AB → UV, BC → VW, CD → WX, CE → WY. Żadna krawędź nie została zgubiona lub dodana. Wszystkie typy pozostają takie same. Drugie poprawne mapowanie zamienia D i E: D → Y, E → X; pozostałe przyporządkowania nie zmieniają się. Oba liście mają takiego samego typu sąsiada W i nie różnią się innymi cechami w opisie. Nie należy jednak dowolnie zamieniać A z D, ponieważ A sąsiaduje z węzłem stopnia 2, a D z węzłem stopnia 3. K ma U o stopniu 4, czego H nie ma, mimo równej liczby węzłów i krawędzi. Odpowiedniość H → K z zachowaniem łączności jest niemożliwa. Podanie jednej prawidłowej bijekcji jest wystarczające do wykazania zgodności H i J; wykazanie niezmiennika, który się różni, wystarcza do niezgodności H i K.

## Stacja 3. Typ i położenie

We wszystkich kartach jest skład trzech X i jednego Y. Nie można z samej listy typów ustalić miejsca Y. L i M mają zgodny graf z typami po odwróceniu numeracji: 1 → 4, 2 → 3, 3 → 2, 4 → 1. Y w L znajduje się na 3, a Y w M na 2; obie pozycje mają stopień 2, a obrót ścieżki zachowuje wszystkie krawędzie. W N Y ma stopień 1, ponieważ znajduje się na końcu. W L Y ma stopień 2, będąc wewnątrz ścieżki. Rozkład globalny stopni w L i N to w obu kartach 1, 1, 2, 2, ale nie zawiera informacji, któremu typowi przypisano który stopień. Nie istnieje bijekcja zachowująca typy i połączenia między L i N. Trafny zapis: „L, M, N mają trzy X i jeden Y oraz taką samą beztypową ścieżkę. L i M są zgodne także z zachowaniem typów, N nie — żeton Y jest tam węzłem końcowym”. Odpowiedź nie powinna identyfikować rzeczywistych cząsteczek; w naszych modelach Y jest wyłącznie etykietą.

## Stacja 4. Zachowanie oznaczenia

W P, Q i R znajdują się cztery X, jedna krawędź a i dwie krawędzie b. Same liczniki etykiet nie ustalają, któremu połączeniu przypisano a. P i Q odpowiadają sobie po odwróceniu numeracji: 1 → 4, 2 → 3, 3 → 2, 4 → 1. Krawędź 12(a) w P przechodzi w 43(a) Q; 23(b) w 32(b); 34(b) w 21(b). Wszystkie typy i etykiety są zachowane.

W P końce krawędzi a mają stopnie 1 oraz 2; w R oba końce mają stopień 2. Każda bijekcja zachowująca krawędzie zachowuje też stopnie węzłów. Nie może przenieść połączenia o końcach ze stopniami 1 i 2 na takie, którego oba końce mają stopień 2. Stąd P i R są różne co do oznaczonej łączności. Są jednak zgodne, jeżeli zadanie każe porównywać jedynie graf bez dodatkowej etykiety. Żaden wynik nie określa geometrii przestrzennej. Poprawne zdanie zawsze wskazuje, który poziom informacji wzięto pod uwagę. W razie pomyłki usuń na chwilę litery a i b w swoim rysunku, policz same krawędzie, potem przywróć ich etykiety i wykonaj ponowne porównanie. Są to dwa różne pytania, obydwa dotyczą arkusza, a nie rzeczywistych struktur.

## Stacja 5. Rysunek i zakres

Wszystkie cztery karty mają skład czterech X. S, T, U jawnie określają krawędzie 12, 23, 34, więc zgodność ich łączności można sprawdzić przy tożsamościowym mapowaniu numerów. Sam fakt, że T przedstawiono jako odcinek prosty, a U jako układ zagięty, nie dowodzi różnej łączności. Nie ma informacji, że kąty odwzorowują geometrię przestrzenną poza papierem. Można więc porównać rysunek, ale nie konkretne geometryczne właściwości rzeczywistych cząsteczek. V podaje tylko skład; relacje krawędzi pozostają nieustalone. Nie dopisujemy krawędzi z innych kart ani nie zgadujemy, czemu służył taki brak.

Przykładowy raport: „S, T i U mają po cztery X i tę samą listę trzech krawędzi. Rysunki T i U różnią się wyglądem, lecz w podanym modelu zachowują łączność; geometria przestrzenna pozostaje nieustalona. V zawiera informacje o czterech X, bez opisu połączeń. Żadna z kart nie opisuje rzeczywistej cząsteczki ani jej skutków biologicznych”. Uczeń może sformułować to innym językiem, zachowując każdy zakres.

## 📋 Rubryka samodoskonalenia

| Kryterium | 0 | 1 | 2 |
|---|---|---|---|
| Skład i identyfikatory | Pomieszane | Część rozróżnienia | Jawny typ i wystąpienie |
| Krawędzie i mapowanie | Brak | Częściowe | Poprawny wynik i uzasadnienie |
| Zakres cech | Brak | Część ograniczeń | Skład, Ł, O, G rozdzielone |
| Komunikacja | Wniosek poza modelem | Częściowo jawny | Neutralny i ścisły |

Dla każdej stacji przypisz sobie 0–2 w czterech kolumnach. Suma nie jest oceną kompetencji ani progiem. Użyj jej, aby wybrać zagadnienie do poprawy. Jeśli błędnie utożsamiłeś równe liczby węzłów z równą strukturą, wróć do stacji 1. Przy poprawnej liczbie, lecz błędnym przyporządkowaniu, wróć do stacji 2 lub 3. Przy nieuzasadnionym wniosku o geometrii wróć do stacji 5. Zapisz pierwotne i poprawione rozumowanie, wskazując przesłankę, która zmieniła wynik. Nie testuj innych osób i nie porównuj modeli z rzeczywistymi wzorami związków.

Źródła terminologii: [IUPAC Gold Book](https://goldbook.iupac.org/terms/view/C01285) oraz [OpenStax Biology 2e, 2.3 Carbon](https://openstax.org/books/biology-2e/pages/2-3-carbon). Wszystkie karty i obliczenia są autorskie.

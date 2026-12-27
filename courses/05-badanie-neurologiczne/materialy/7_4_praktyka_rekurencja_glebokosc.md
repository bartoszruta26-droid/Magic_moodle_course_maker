# 7.4. Praktyka formująca: zdanie w zdaniu, iteracja i głębokość struktury

🧩 **Moduł 7, funkcje poznawcze i psychiczne; temat programu 7.4 — mowa i funkcje językowe.** Niezależny warsztat językoznawczy, nieoceniany, bez progu zaliczenia. Materiał nie jest testem mowy ani funkcji poznawczych, nie służy ocenie rozumienia, pamięci, uczenia się czy sprawności człowieka. Wszystkie konstrukcje są autorskimi formularzami fikcyjnego archiwum papierowych etykiet. Nikt ich nie czyta w ramach pomiaru, nie mierzymy czasu wykonania, nie formułujemy wniosków o osobach, klinice ani jakiejkolwiek procedurze. Zadania wykonuje się w dowolnym tempie, z wszystkimi regułami stale widocznymi na kartce.

**Czas orientacyjny całego warsztatu: 150 minut**, w tym 105 minut pięciu stacji praktycznych. Materiały: tekst, ołówek i ewentualnie wycięte papierowe znaczniki. [Klucz do samooceny](7_4_praktyka_rekurencja_glebokosc_klucz.md), [12 pytań samosprawdzenia](7_4_praktyka_rekurencja_glebokosc.gift).

## 🎯 Umiejętności
1. Odróżniam powtórzenie niezależnych członów na jednym poziomie od umieszczenia konstrukcji w konstrukcji.
2. Wyjaśniam różnicę między liczbą zapisanych członów a maksymalną głębokością osadzenia.
3. Rozpoznaję w jawnych przykładach osadzenie centralne i osadzenie na prawym skraju.
4. Przepisuję zagnieżdżony zapis do równoważnej tabeli zależności, zachowując poziomy, kolejność i granicę informacji.
5. Oddzielam rekurencyjną regułę tworzenia form od istnienia dowolnie wielu przykładów w skończonym zbiorze.

## 1. Od kolejności do budowy
Ciąg zapisanych części ma kolejność. Nie wynika z niej jednak automatycznie jego budowa hierarchiczna. Dwa wyrażenia mogą zawierać tyle samo słów lub członów, a mimo to mieć inną zależność między składnikami. Składnia opisuje właśnie relacje tworzące większe jednostki. Jedna fraza może zawierać następną frazę, która z kolei ma własne składniki.

W opisach językoznawczych rekurencja dotyczy między innymi możliwości ponownego użycia określonej reguły wewnątrz struktury utworzonej przez tę regułę. W niektórych ujęciach istotne jest zagnieżdżenie jednostki tego samego typu wewnątrz innej jednostki tego typu. Nie każda organizacja hierarchiczna jest sama przez się dowodem nieograniczonej rekurencji; widoczna konstrukcja o trzech poziomach mogła powstać według trzech odrębnych, skończonych reguł. Rekurencję jako własność reguły należy odróżniać od maksymalnej głębokości napotkanego dokumentu i od rzekomej zdolności konkretnej osoby do tworzenia lub odbierania struktur.

Iterację liniową będziemy w tym warsztacie rozumieć jako dopisywanie równorzędnych członów do listy, bez tworzenia kolejnego poziomu zależności między nimi. Jest to wąska definicja dydaktyczna; w logice i informatyce relacje między iteracją a rekurencją mogą być określane inaczej. Nie zajmujemy się tu programowaniem. Analizujemy drukowane konstrukcje i porównujemy ich relacje. Nie próbujemy też rozstrzygać z kilku autorskich przykładów wszystkich teorii gramatyki języka naturalnego.

Przykład naturalnego języka: „Katalog opisuje kartę i mapę” zawiera współrzędnie wymienione dwa obiekty. Natomiast „Katalog opisuje kartę, która zawiera opis mapy” wskazuje relację zależności: karta jest obiektem opisu katalogu, a wewnętrzny opis mapy należy do karty. Nie przesądzamy, czy zdanie z większą liczbą jednostek jest lepsze, trudniejsze lub bardziej poprawne. Interesuje nas jedynie budowa jawnie określona na fikcyjnych kartach.

W literaturze składniowej odróżnia się osadzenia położone na skraju większej struktury od osadzenia centralnego, w którym część zależna rozdziela dwa fragmenty struktury nadrzędnej. Na przykład w schematycznym zapisie „Arkusz [do którego dołączono kartę] ma pieczęć” fragment o karcie pojawia się pomiędzy początkiem i końcem konstrukcji nadrzędnej. W naszym modelu formalnym wszystkie klamry są jawne, a ich położenie odpowiada zdefiniowanej relacji. Nie wyprowadzamy z ich odczytywania wniosków o spontanicznej mowie. Badania lingwistyczne różnią się w ocenie roli rekurencji w językach naturalnych; artykuły o ograniczeniach wielokrotnego osadzenia centralnego pokazują, że nie należy utożsamiać potencjalnej postaci reguły z nieograniczonym występowaniem takich form.

## 2. Umowa kartoteki Orion
Wymyślony formularz ma człony jednostkowe A, B, C itd. Każdy człon oznacza fragment etykiety, a nie osobę ani zdarzenie świata rzeczywistego. Jeśli człon X zawiera człon Y, zapisujemy X⟨Y⟩. Jeżeli po wewnętrznym członie występuje także końcowy fragment X, zaznaczamy go jako x w zapisie X⟨Y⟩x. Mała litera jest wyłącznie sparowanym znacznikiem końca tego samego X, nie nowym członem. Przy wypisaniu obok siebie A; B; C mamy listę trzech niezależnych jednostek. Przy A⟨B⟩; C mamy dwie jednostki na poziomie głównym i jedną jednostkę wewnętrzną.

| Pojęcie | Umowa w ćwiczeniu | Co nie wynika z pojęcia |
|---|---|---|
| N | liczba jednostek A, B, C, niezależnie od poziomu | maksymalna głębokość |
| G | największa liczba przejść od jednostki głównej do jednostki wewnętrznej | liczba jednostek |
| R | główne jednostki bez rodzica | liczba wszystkich jednostek |
| P | osadzenie na prawym skraju, bez końcowego fragmentu nadrzędnego | brak hierarchii |
| C | osadzenie centralne, z końcowym fragmentem jednostki nadrzędnej | informacja o trudności odbioru |

Każdy główny człon ma poziom 0. Jego bezpośrednio wewnętrzny człon znajduje się na poziomie 1. Jeśli B zawiera C, a B jest na poziomie 1, C jest na poziomie 2. Zapis A⟨B⟨C⟩⟩ ma N=3, G=2, R=1. Osobny zapis A; B; C ma N=3, G=0, R=3. W tej notacji symbole kończące nie zwiększają liczby członów. Uporządkowana lista rodzeństwa może mieć wiele elementów na tym samym poziomie; każdy z nich może też sam zawierać kolejny człon.

### Rozwiązany przykład
Karta K1: A⟨B⟩; C⟨D⟩d. Rozpatrzmy A, B, C, D. Mała litera d nie jest w umowie poprawnym końcem C; końcowy znacznik musiałby być c. Nie poprawiamy samowolnie wydruku. Możemy jednak odczytać z nawiasów relację A zawiera B i C zawiera D. Liczba jednostek oznaczonych wielkimi literami wynosi 4, G wynosi 1, R wynosi 2. Forma końcowa C⟨D⟩d jest niespójna z regułą sparowania. Zapiszemy to jawnie, nie twierdząc, że zmieniła się relacja rodzica i dziecka. Karta K2 ma formę A⟨B⟩; C⟨D⟩c. Tutaj pierwsze osadzenie znajduje się na prawym skraju, drugie centralnie, ponieważ D rozdziela początek C i jego znacznik c. Obie karty mają te same N, G i R, choć różnią się zgodnością ostatniego symbolu z umową.

| Jednostka K2 | Rodzic | Poziom | Miejsce w zapisie |
|---|---|---:|---|
| A | — | 0 | główna, pierwsza |
| B | A | 1 | wewnętrzna, pierwsza u A |
| C | — | 0 | główna, druga |
| D | C | 1 | wewnętrzna, pierwsza u C, przed c |

![Różne układy tej samej liczby członów](../assets/7_4_praktyka_rekurencja_glebokosc.svg)

Autorska infografika: lista płaska, osadzenie skrajne, centralne i dwupoziomowe. Wersja tekstowa: liczba wielkich liter nie uwzględnia końcowych znaczników; nawiasy określają hierarchię; mała litera po nawiasie zamyka jednostkę centralną.

```mermaid
flowchart TD
 A["📄 Zapis jawny"] --> B["N: policz jednostki"]
 A --> C["R: policz główne"]
 A --> D["G: największy poziom"]
 D --> E{"Po członie wewnętrznym pozostał fragment rodzica?"}
 E -->|Tak, zgodny znacznik| F["C: centralne"]
 E -->|Nie| H["P: skrajne"]
 E -->|Niejasny zapis| I["J: zanotuj brak lub niespójność"]
```
Alternatywa: najpierw policz jednostki niezależnie od głębokości. Odtwórz rodziców i maksymalny poziom, a dopiero później klasyfikuj miejsce osadzenia. W razie niespójnego zapisu nie dopowiadaj brakującej informacji.

## 🧩 3. Pięć stacji praktycznych

### A. Równa liczba, różna głębokość (20 minut)
| Karta | Zapis |
|---|---|
| A1 | A; B; C; D |
| A2 | A⟨B; C; D⟩ |
| A3 | A⟨B⟨C⟨D⟩⟩⟩ |
| A4 | A⟨B⟩; C⟨D⟩c |

Dla każdej karty oblicz N, R i G. Podkreśl na kartce jednostki główne, napisz poziom każdej jednostki i odtwórz bezpośrednie zależności. Przy A2 sprawdź, czy C jest wewnątrz B, czy jedynie obok B wewnątrz A. Nie interpretuj przecinka ani odstępu jako osobnego poziomu; poziom ustalają nawiasy. Porównaj A1 z A3: uzasadnij, dlaczego identyczna liczba członów nie oznacza identycznej głębokości.

Następnie skonstruuj na papierze dwie różne karty o N=5 i G=1, ale różnych liczbach głównych członów. Zachowaj wszystkie pięć różnych nazw. Dodaj do listy trzy niezależne człony F, H, J i wyjaśnij, które wielkości zmieniły się bez zmiany G. Przedstaw odpowiedzi w postaci symboli i pełnego zdania, aby liczby nie przesłoniły relacji. Nie formułuj stwierdzeń o tym, którą konstrukcję ktoś łatwiej rozumie.

### B. Prawy skraj i środek (20 minut)
Rozważ cztery etykiety o tych samych nazwach jednostek:
- B1: A⟨B⟩
- B2: A⟨B⟩a
- B3: A⟨B⟨C⟩⟩
- B4: A⟨B⟨C⟩b⟩a

Dla każdej etykiety zaznacz, gdzie zaczyna się rodzic i gdzie występuje jego kontynuacja, o ile istnieje. Podaj N, G i rodzaj każdego osadzenia. Czy B3 i B4 mają różne G? Co sprawia, że B4 zawiera dwie centralne relacje? Wprowadź piątą etykietę B5, A⟨B⟨C⟩b⟩, i zaznacz odmienny typ relacji na poszczególnych poziomach. W B5 nie wybieraj jednego kodu dla całego zapisu, gdy różne jego relacje są innego rodzaju.

Porównaj także dwie formy fikcyjnego naturalnego opisu: „Katalog pokazuje kartę, która opisuje mapę” i „Katalog, który pokazuje kartę, ma indeks”. Wskaż jawny fragment nadrzędny oraz zależny; w drugim przykładzie odnotuj część głównego zdania po konstrukcji zależnej. To wyłącznie ilustracja różnicy położenia. Nie zakładaj, że wszystkie zdania języka naturalnego dają się sprowadzić do pięciu etykiet warsztatu.

### C. Reguła czy skończony katalog? (20 minut)
Autor formularza V1 dopuszcza dowolną liczbę niezależnych członów rozdzielonych średnikiem. V2 pozwala utworzyć człon podstawowy X, a następnie użyć go jako początku X⟨Y⟩, gdzie Y może być dowolnym członem utworzonym według tej samej reguły V2. Wewnątrz nawiasów można też umieścić uporządkowaną listę takich członów, a po zamknięciu nawiasu opcjonalną kontynuację rodzica oznaczoną dopasowaną małą literą. V3 zawiera wyłącznie trzy predefiniowane wzory: X, X⟨Y⟩ oraz X⟨Y⟨Z⟩⟩; żaden nie może być dalej rozszerzany w głąb na mocy reguł V3.

Porównaj V1, V2 i V3, podając, czy każda umowa dopuszcza nieograniczone w definicji dopisywanie członów, nieograniczone zagnieżdżenie czy skończoną listę form. Nie twierdzimy, że jakikolwiek nieskończony dokument istnieje. Określenie „dowolna skończona głębokość” opisuje brak zadanego maksimum w regule, a nie rzeczywiście zapisany nieskończony tekst.

W zbiorze druków widnieją wyłącznie X, X⟨Y⟩ oraz X⟨Y⟨Z⟩⟩. Czy można z niego ustalić, czy wydruki powstały na podstawie V2 czy V3? Zaproponuj jedną kartę, której zgodność z regułą V2 i V3 różni się. Zapisz, dlaczego fakt nienapotkania tej karty w dotychczasowym zbiorze nie dowodzi, że V2 jej zabrania. Porównaj też V1 i V2: oba modele mogą dopuszczać dowolną liczbę jednostek, ale tylko drugi jawnie określa możliwość osadzania kolejnej struktury wewnętrznej.

### D. Tabela i odtworzenie zapisu (20 minut)
| Jednostka | Rodzic | Kolejność u rodzica / na poziomie głównym |
|---|---|---:|
| A | — | 1 |
| B | A | 1 |
| C | B | 1 |
| D | A | 2 |
| E | — | 2 |

Uzupełnij poziomy i odtwórz zapis bez końcowych znaczników, zachowując kolejność główną oraz kolejność B przed D. Następnie odtwórz drugi możliwy zapis, który ma identyczną tabelę rodziców i kolejności, a w którym osadzenie u B jest centralne. Czy tabela pozwala ustalić, czy końcowy znacznik b występował w pierwotnym zapisie? Wyjaśnij, jakiego pola brakuje.

Wersja tabeli T2 usuwa kolumnę rodzic oraz pozostawia jedynie listę A, B, C, D, E. Napisz dwa zgodne z tą listą zapisy o różnych G. T2 przechowuje kolejność wypisania nazw, ale nie granice jednostek nadrzędnych. Nie wolno zastąpić utraconego pola rodzica przypuszczeniem opartym na kolejności. Zaproponuj odwracalne przedstawienie relacji w fikcyjnej karcie, podając minimalne niezbędne kolumny względem jawnie zdefiniowanej notacji. Zapisz dodatkowo, czy potrzebne jest pole końcowego znacznika dla odtworzenia miejsca osadzenia.

### E. Niespójność i granica poprawki (25 minut)
Otrzymujesz kartę E1: A⟨B⟨C⟩b; D⟩a. E2: A⟨B⟨C⟩c; D⟩a. E3: A⟨B⟨C⟩b; D⟩. E4: A⟨B⟨C⟩b; D. Każdy druk ma oznaczenie wersji V2, w której osadzenie centralne jest dozwolone, ale końcowy mały znacznik musi odpowiadać jednostce, której kontynuację opisuje. E4 nie ma ostatniego nawiasu.

Dla E1–E3 odtwórz relacje według widocznych nawiasów. Wskaż, czy zgodne są znaczniki końcowe oraz które osadzenia są centralne. Wyjaśnij różnicę między E1 i E3: brak a w E3 nie jest błędem, jeśli położenie skrajne jest dozwolone. E2 wymaga jawnego oznaczenia niesparowanego c; nie dopisuj b jako potwierdzonego znaku. Przy E4 oddziel to, co da się odczytać z jawnych fragmentów, od tego, czego nie można przyjąć jako potwierdzonej kompletnej struktury. Zapisz hipotetyczną poprawkę w dodatkowym polu, oddzielonym od oryginału. Nie ukrywaj niepełnego zapisu pod pozorem normalizacji.

Na koniec przygotuj dwie własne poprawne konstrukcje o N=4, G=2 i R=1. Jedna musi zawierać obie odmiany położenia osadzeń, druga może korzystać wyłącznie z osadzeń skrajnych. Odtwórz ich tabele, zaznacz poziomy i końcowe znaczniki. Zakończ zdaniem o granicy: wyniki odnoszą się wyłącznie do jawnych papierowych reguł konstrukcji, nie stanowią dowodu o jakichkolwiek osobach lub rzeczywistym użyciu języka.

## 4. 📚 Lektury i media
- [Norbert Hornstein, Labels, recursion and movement, Cambridge University Press, 2009](https://www.cambridge.org/core/books/abs/theory-of-syntax/labels-recursion-and-movement/5E8CBEF3373AD47BBB2943C34CF84D09): hierarchiczna budowa i osadzanie, zwięzłe streszczenie wydawcy; przyjęta tutaj notacja jest autorska.
- [Constraints on multiple center-embedding of clauses, Journal of Linguistics](https://www.cambridge.org/core/journals/journal-of-linguistics/article/abs/constraints-on-multiple-centerembedding-of-clauses/9FB5CD5B24A8742C7CD18D84BC656CB5): badanie korpusowe ograniczeń realizacji wielokrotnego osadzenia, nie test konkretnej osoby.
- [Branching direction in recursive structures, English Language and Linguistics](https://www.cambridge.org/core/journals/english-language-and-linguistics/article/abs/branching-direction-in-recursive-structures1/EAE70A95F877CD31A7BB6563435D2746): kierunek rozszerzania struktury jako osobny problem lingwistyczny.

Media (metadane odszukane 27.12.2026; bez kopiowania, odtwarzania i potwierdzania licencji reużycia):
- 🇩🇪 [Linguistic Micro-Lectures: Recursion](https://www.youtube.com/watch?v=yqyPPaiELyc), Victoria Galarneau, cykl Jürgena Handkego, ok. 2016, EN; data dzienna i licencja niepotwierdzone. Zwróć uwagę na definicję reguły, nie odtwarzaj przykładów.
- 🇪🇸 [Sintaxis: la oración compleja](https://canal.uned.es/video/5a6f732cb1111f046f8b46f3), Pilar Ruiz-Va Palacios, Canal UNED, publikacja katalogowa ok. 2000, ES; dokładna data nagrania i licencja niepotwierdzone.
- 🇪🇸 [Curso de Acceso a la Universidad y Estructura de la Oración Compleja](https://canal.uned.es/video/6a58b36a03f5d3b5100182e5), UNED, pozycja katalogowa ok. 2011, ES; indywidualne autorstwo, licencja i data dzienna niepotwierdzone.

[Interaktywny H5P](../h5p/7_4_praktyka_rekurencja_glebokosc.h5p): cztery hotspoty, cztery fazy suwaka, opcjonalny jednokrotny autorski GIF oraz trzy pytania z feedback. Tekstowa alternatywa jest pełna; animacji nie trzeba oglądać. Statycznie zweryfikowano pakiet i zależności lokalnego wzorca, nie wykonano importu ani renderu w Moodle.

# 1.8 — Praktyka formująca: wspólny słownik zespołów, przekład z zachowaniem znaczenia

**Powiązanie z tematem 1.8: znaczenie interdyscyplinarności w endokrynologii.** Materiał ćwiczy koordynację informacji między różnymi specjalnościami: rozpoznanie lokalnego znaczenia słowa, odróżnienie przekładu równoważnego od przybliżonego, zachowanie kontekstu i kierunku przekładu. Wszystkie słowniki, karty i zespoły poniżej zostały wymyślone. Dotyczą wyłącznie papierowego katalogu pracowni edukacyjnej, nie medycyny. Nie stosujemy rzeczywistych kodów medycznych, nie tworzymy mapowania pojęć klinicznych, nie prowadzimy badań, nie interpretujemy wyników osób, nie wydajemy zaleceń ani nie projektujemy oprogramowania.

## 🎯 Organizacja warsztatu

Przygotuj kartkę i ołówek, pracuj 60–80 minut. Najpierw zapoznaj się z przykładem, następnie rozwiąż sześć odrębnych stacji. Klucz i samokontrola znajdują się w [osobnym dokumencie](1_8_praktyka_kierunki_przekladu_klucz.md), a [12 pytań](1_8_praktyka_kierunki_przekladu_samosprawdzenie.md) daje informację zwrotną. Nie ma zaliczenia ani oceny kwalifikacji. Jeśli nie można bez utraty znaczenia zastosować lokalnego słowa z innego słownika, zapisz to wprost. Celem nie jest wymuszenie zastąpienia każdej etykiety.

## 🧠 Wprowadzenie: wspólne słowo nie musi mieć wspólnego znaczenia

Dwie specjalności mogą posługiwać się tak samo brzmiącym słowem, a mimo to odwoływać się do innych pojęć. Różne słowa mogą natomiast opisywać dokładnie ten sam stan w uzgodnionym zakresie. Słownik fachowy służy porozumieniu, jeżeli uczestnicy wiedzą, jakie warunki są częścią znaczenia, jaki jest kontekst wypowiedzi i co zostanie zachowane przy przeniesieniu jej do innego systemu pojęć. Nie wystarcza sam podobny wygląd napisu.

W3C w [SKOS Reference](https://www.w3.org/TR/skos-reference/) rozróżnia m.in. powiązania przybliżone, ścisłe i hierarchiczne pomiędzy pojęciami. [SKOS Primer](https://www.w3.org/TR/skos-primer/) stanowi wprowadzenie do tej idei. W standardzie [HL7 FHIR R5 ConceptMap](https://hl7.org/fhir/R5/conceptmap.html) istotne jest również określenie źródłowego i docelowego zbioru pojęć oraz kontekstu mapowania. Te dokumenty opisują formalne pojęcia. Nie wdrażamy ani nie konfigurujemy standardu i nie stosujemy mapowania do jakichkolwiek kodów opieki zdrowotnej. Korzystamy z rozróżnienia pojęciowego, tworząc własny, prosty papierowy model. Kategorie w poniższej tabeli są nazwami dydaktycznymi, nie formalną implementacją SKOS lub FHIR.

| Rodzaj zależności w ćwiczeniu | Co wolno zapisać | Ograniczenie |
|---|---|---|
| Równoważność | Dwie etykiety oznaczają te same karty w ustalonym kontekście. | Nie przenosimy automatycznie znaczenia do innych kontekstów. |
| Cel szerszy | Docelowa etykieta obejmuje wszystkie karty źródłowe i dodatkowe. | Przy powrocie nie da się odzyskać węższego znaczenia bez dopisku. |
| Cel węższy | Docelowa etykieta obejmuje część źródłowych kart. | Nie wolno przypisać jej każdej karcie źródłowej. |
| Przybliżenie | Znaczenia częściowo się pokrywają. | Należy zachować warunek i granice podobieństwa. |
| Brak dopasowania | Brakuje uzasadnionego wspólnego zakresu lub nie znamy definicji. | Nie utożsamia się tego z brakiem samego obiektu. |

![Mapa czterech kroków: słowo źródłowe, zakres znaczenia, kierunek przekładu, zachowany dopisek](1_8_praktyka_kierunki_przekladu.svg)

[Interaktywny H5P](../h5p/1_8_praktyka_kierunki_przekladu.h5p) przedstawia cztery odkrywane pola, przewijane fazy, własną krótką animację i pytania z feedbackiem. Pełny odpowiednik tekstowy to tabela i zadania poniżej. Sprawdzenie struktury pakietu nie jest sprawdzeniem działania w Moodle.

~~~mermaid
flowchart LR
 A["Etykieta z lokalnego słownika"] --> B["Definicja i wersja"]
 B --> C["Kierunek i granica dopasowania"]
 C --> D["Przekład + zachowane źródło"]
~~~

Alternatywa tekstowa: odczytaj etykietę z konkretnej wersji słownika, ustal jej definicję, porównaj ją z celem przekładu i zachowaj pierwotną informację wtedy, gdy docelowe słowo usuwa część znaczenia.

## 📐 Rozwiązany przykład

Zespół A kataloguje rysunki wystawowe. Jego słownik A1 zawiera pojęcie P: „plansza ukończona i przekazana do wspólnego archiwum”. Zespół B używa w słowniku B1 terminu G: „plansza ukończona”, niezależnie od tego, czy została przekazana. Rysunki numer 1 i 2 są ukończone i przekazane, numer 3 ukończony, lecz pozostaje w szkicowniku, numer 4 nieukończony.

W lokalnym słowniku A termin P obejmuje 1 i 2. B1 pojęcie G obejmuje 1, 2 i 3. Jeżeli tworzymy spis ukończonych plansz B, wszystkie plansze opisane P mogą otrzymać etykietę G w tym kontekście. Jednak z informacji G nie można następnie odzyskać informacji P, ponieważ w zbiorze G znajduje się również plansza 3. To przekład do szerszego pojęcia, nie ścisła równoważność. Jeśli chcemy zachować dane pierwotne, wpisujemy: A1:P, B1:G, zależność — cel szerszy, przekazanie — potwierdzone. Dla planszy 3 zapis G nie daje podstaw do przyjęcia przekazania.

Zauważ, co jest ważniejsze od nazwy: dwa określone warunki, które w jednym słowniku pojawiają się łącznie, w drugim tylko jeden. To pozwala dalej przeprowadzić uczciwy obieg informacji bez domyślania się statusu.

## 📝 Stacje praktyczne

### A. Identyczny napis, dwie odrębne definicje

Słownik zespołu R, wersja R1, używa słowa „gotowe”, gdy treść karty jest opracowana. Słownik zespołu W, wersja W1, używa takiego samego słowa, gdy kartę **opublikowano**. Na fikcyjnych rejestrach zapisano:

| Karta | Treść opracowana | Opublikowana |
|---|---|---|
| K1 | Tak | Tak |
| K2 | Tak | Nie |
| K3 | Nie | Nie |

Wypisz karty należące do obu pojęć, następnie określ relację z R1:gotowe do W1:gotowe w podanym polu. Czy wspólna pisownia uzasadnia automatyczne zastąpienie etykiety? Przygotuj komunikat dla współpracownika przyjmującego wyłącznie język W. Powinien opisywać K2 bez fałszywego twierdzenia, że karta została opublikowana. Zapisz, jakie dodatkowe pole pozwoliłoby zachować informację z R.

### B. Różne słowa, wspólny zakres

Zespół X określa „wzorzec” jako oryginalną kartę, którą zachowano w katalogu referencyjnym. Zespół Y nazywa ten sam zbiór „kartą bazową”. Oba słowniki zawierają dokładnie to samo kryterium w tej pracowni. Wypisz po dwie etykiety, które można przypisać oryginałowi oznaczonemu O, oraz takie, które nie przysługują kopii oznaczonej K.

Następnego dnia zespół Z używa słowa „wzorzec” dla dowolnej karty często kopiowanej, także kopii. Napisz, czemu równoważność X i Y nie może zostać automatycznie rozciągnięta na Z tylko dlatego, że Z używa tego samego słowa co X. Zaproponuj sposób dołączenia nazwy słownika do każdego zapisu oraz opis celu przekładu.

### C. Przecięcie dwóch różnych kryteriów

| Karta | Tekst zweryfikowany | Rysunek obecny |
|---|---|---|
| L1 | Tak | Tak |
| L2 | Tak | Nie |
| L3 | Nie | Tak |
| L4 | Nie | Nie |

W słowniku Tekst pojęcie A obejmuje karty o zweryfikowanym tekście; w słowniku Obraz pojęcie B obejmuje karty z rysunkiem. Zapisz zakres A i B, część wspólną, a także po jednej karcie stanowiącej kontrprzykład dla przekładu każdego typu na drugi. Wskaż, czy dowolne z pojęć zawiera się w drugim.

Ułóż krótki komunikat do zespołu Obraz dotyczący karty L2. Nie przypisuj obecności grafiki tylko dlatego, że tekst zweryfikowano. Odpowiedz również, czy brak etykiety A oznacza, że nie istnieje karta. Rozważ pojęcie „brak dopasowania” jako informację o relacji słowników, nie o istnieniu obiektu.

### D. Tłumaczenie tam i z powrotem

Słownik S ma trzy etykiety: zielona, granatowa i pomarańczowa. W słowniku T zielona i granatowa mają wspólne pojęcie „ciemna” (tak przyjęto w tym modelu), pomarańczowa odpowiada kategorii „jasna”. Rejestr pierwotny: D1 zielona, D2 granatowa, D3 pomarańczowa, D4 granatowa. Przenieś zapisy do słownika T, a następnie spróbuj odtworzyć S, dysponując wyłącznie kategorią T.

Ustal, dla których kart można jednoznacznie odzyskać pierwotną etykietę w tym zamkniętym katalogu. Zaznacz, gdzie powrót jest wieloznaczny. Opracuj rozszerzoną tabelę, która zawierałaby obie reprezentacje oraz pozwalała na pełny powrót informacji. Wyjaśnij różnicę między zbiorem możliwych źródeł i potwierdzonym konkretnym źródłem.

### E. Wersja i zmiana znaczenia

W słowniku B1 etykieta „przejrzana” oznacza kartę sprawdzoną przez jedną osobę. W B2 ta sama etykieta oznacza kartę sprawdzoną przez dwie różne osoby. Dokument papierowy z poprzedniej edycji zawiera tylko słowo „przejrzana” z numerem B1, a nowy zawiera słowo „przejrzana” z numerem B2. Oba dotyczą dwóch różnych kartek.

Wskaż, co można stwierdzić o starym dokumencie, a czego nie można dopisać z nowej definicji. Przygotuj dwie linie raportu, które zachowują datowane znaczenie. Następnie zaproponuj sposób opisania trzeciej karty, na której brakuje numeru wersji. Czy wolno automatycznie uznać ją za B2 z tego powodu, że przeglądamy katalog później?

### F. Wspólny raport bez utraty znaczenia

Otrzymujesz cztery karty do fikcyjnej redakcji:

| Karta | Źródło | Informacja |
|---|---|---|
| J | A1 | P: ukończona i przekazana |
| K | B1 | G: ukończona |
| L | W1 | gotowe: opublikowana |
| M | niewiadome | gotowe |

Celem raportu jest odrębne wskazanie ukończenia, przekazania i publikacji. Schemat nie ustanawia zależności między publikacją a ukończeniem lub przekazaniem: mogą być to różne pola tego umownego katalogu. Sporządź dla każdej karty trzy kolumny „potwierdzone / niepotwierdzone w tym zapisie”. Wskaż, które informacje zachowasz dosłownie, które możesz przenieść do wspólnego pola, i które wymagają wyjaśnienia. Unikaj zastępowania niewiadomego przez przeczenie. Przygotuj końcowy raport formułujący dokładnie, czego dotyczy wspólny katalog.

## 🌍 Materiały

W3C, [SKOS Reference](https://www.w3.org/TR/skos-reference/), [Primer](https://www.w3.org/TR/skos-primer/), 2009, EN; HL7, [ConceptMap R5](https://hl7.org/fhir/R5/conceptmap.html), EN — źródła pojęciowe, nie wdrożeniowe, bez użycia rzeczywistych kodów. Do fakultatywnego porównania:
- [Controlled vocabularies and SKOS LiSeH 2021](https://www.youtube.com/watch?v=DUlfC8NL0Bs), Ksenia Zaytseva, ACDH, Austria, EN, publikacja 6.05.2021, zajęcia 8.04.2021: rola kontrolowanych słowników.
- [Controlled Vocabularies and Authority Control](https://www.youtube.com/watch?v=DGT5Tmg-8Hs), Karen Anderson, Backstage Library Works, USA, EN, 19.06.2015: katalog biblioteczny.
- [405 Interoperabilidad Ejemplos](https://www.youtube.com/watch?v=WB8UE8COp40), kanał ViCoTAE według opisu, Hiszpania, ES, około listopada 2019 według daty względnej (dokładna data niepotwierdzona): pojęcie wymiany informacji w kontekście administracyjnym, nie bieżące porady prawne.

Metadane odsyłaczy sprawdzone 27.12.2026, odtwarzanie i otwarta licencja niepotwierdzone; tylko linki. Własne diagramy i przykłady nie kopiują zasobów. Materiał do recenzji dydaktycznej bez użycia w rzeczywistych procesach klinicznych.

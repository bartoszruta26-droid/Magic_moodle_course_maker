# 7.10.2. Using translation technology responsibly

*Rozdział szczegółowy (podrozdział) tematu 7.10 — Strategie komunikacyjne i kompensacyjne*


## 🎯 Dlaczego to ważne

Tłumaczenie automatyczne (machine translation, MT) może dostarczyć wstępnej wersji tekstu, ale płynne brzmienie i nawet pozornie doskonałe tłumaczenie zwrotne nie dowodzą, że zachowano konkretny sens. W komunikacji zawodowej ważna jest umiejętność rozpoznania stanu dokumentu, zwłaszcza gdy tekst w drugim języku był przygotowany maszynowo: odczyt, szkic tłumaczenia, kontrola treści i wersja zatwierdzona stanowią odrębne pojęcia.

Niniejszy rozdział rozwija język zawodowy MED.10 poprzez fikcyjne papierowe komunikaty o katalogu wystawy szkoleniowej. **Nie wykonujemy rzeczywistych tłumaczeń dokumentacji zawodowej, medycznej, prawnej, danych osób, zgód lub opisów terapii.** Nie korzystamy z rzeczywistych programów, aplikacji, kont, usług tłumaczeniowych ani danych osobowych. Wszystkie „wyniki maszynowe” podano z góry: są autorskimi przykładami poprawnych i błędnych przekształceń, nie wynikami pomiaru jakości konkretnego narzędzia. Nie dowodzą, że dany produkt popełnia taki błąd.

Po lekcji uczestnik potrafi:

- oddzielić tekst źródłowy, hipotetyczny wynik MT i hipotetyczne tłumaczenie zwrotne;
- wykazać na konkretnej parze kart, że powrót do pierwotnego sformułowania może nie ujawnić utraty kontekstu;
- odróżnić zgodność treści od zgodności powierzchniowej, a poprawienie stylu od potwierdzenia sensu;
- wskazać brakujący kontekst, warunek rozstrzygnięcia i granicę samodzielnego wnioskowania;
- zachować osobno stan szkicu i kontrolę dokonaną wobec właściwej wersji źródła;
- sformułować po angielsku neutralny, ograniczony komunikat o nierozstrzygniętym znaczeniu bez deklarowania nieposiadanych kompetencji.

## 1. Od tekstu źródłowego do tłumaczenia zwrotnego

Definiujemy trzy rubryki: S oznacza źródło (source), T oznacza zadany wynik tłumaczenia na język docelowy (target draft), R oznacza podany wynik tłumaczenia zwrotnego (round-trip result). W analizie mamy wszystkie trzy wiersze zapisane na papierze. Nie uruchamiamy tłumaczenia. Dodatkowa rubryka C podaje kontekst tekstu źródłowego. W naszym przykładowym katalogu oznacza ona funkcję eksponatu, rodzaj zestawu lub zakres nazwy. C nie jest komentarzem, który wolno bez uzasadnienia usunąć podczas porównywania znaczeń.

Komisja Europejska w materiale *DiscoverTranslation — Machine Translation* zwraca uwagę, że czytelny wynik tłumaczenia może nie ujawniać istotnych pomyłek i pominięć. W informacji o tłumaczeniu strony Europa zastrzega też zmienną dokładność wyników. Jest to oficjalne źródło edukacyjne o ograniczeniach, a nie deklaracja, że wszystkie możliwe narzędzia są nieprzydatne. Nie oceniamy ani nie rekomendujemy usług do danych rzeczywistych.

Tłumaczenie zwrotne oznacza tutaj hipotetyczne przejście S→T→R. Możemy badać podobieństwo S i R, jednak pytanie o treść T pozostaje odrębne. Najprostszy kontrprzykład tworzą dwa źródłowe wyrażenia z różnym sensem, które fikcyjny słownik kieruje do jednego wspólnego terminu. Drugi słownik przypisuje temu wspólnemu terminowi stale pierwszy odpowiednik. Wtedy dla pierwszego źródła powrót może być identyczny słownie, mimo że tekst pośredni nie przekazuje różnicy potrzebnej w kontekście. Dla drugiego źródła powrót nie będzie identyczny, mimo że tekst pośredni jest taki sam.

Zależność ta jest własnością zdefiniowanych tutaj funkcji językowych, nie opisem technologii konkretnego tłumacza. W literaturze istnieją także badania, w których metody tłumaczenia zwrotnego okazały się przydatne jako składowe automatycznej oceny jakości. Zhuo, Xu, He i Cohn (2023) opisują wyniki tego rodzaju dla nowoczesnych modeli tłumaczeniowych. Nie należy więc nauczać zasady „tłumaczenie zwrotne nigdy się do niczego nie nadaje”. Modelowa przydatność wskaźnika dla określonych zbiorów i metod nie daje jednak gwarancji znaczenia pojedynczego zdania. W ćwiczeniu interesuje nas możliwość wykazania braku takiej gwarancji, nie wybór algorytmu lub narzędzia.

### Słownictwo i granice

| EN | PL | Jak rozpoznać w papierowym zadaniu |
|---|---|---|
| source text | tekst źródłowy | Wersja S wraz z przypisanym C. |
| target draft | szkic tekstu docelowego | Wersja T do porównania, nie „zatwierdzony przekład”. |
| round-trip translation | tłumaczenie zwrotne | Wersja R: oddzielny przekształcony tekst. |
| fluency | płynność językowa | Naturalna składnia i słownictwo; nie dowód wierności. |
| adequacy | adekwatność przekładu | Zachowanie określonej treści w kontekście. |
| ambiguity | wieloznaczność | Co najmniej dwa możliwe sensy przy tym samym wyrażeniu. |
| review | przegląd | Zakres i wersja porównanych tekstów. |
| unresolved | nierozstrzygnięte | Właściwa etykieta, gdy dane nie wystarczają do oceny. |

Metoda S–T–R–C (źródło, szkic, powrót, kontekst) jest autorskim sposobem organizacji tej lekcji. Nie stanowi normy branżowej, reguły prawnej, procedury certyfikacji ani instrukcji przetwarzania danych. Przy rzeczywistych tekstach specjalistycznych potrzebne są właściwe kompetencje, zasady organizacji oraz odrębne ustalenia; lekcja nie orzeka o tym, kiedy można dopuścić konkretny dokument do użycia.

![Cztery etapy: źródło z kontekstem, wspólny niejednoznaczny termin w T, identyczny powrót w jednym wierszu, porównanie kontekstu i statusu szkicu.](../assets/7_10_2_translation_review.svg)

```mermaid
flowchart TD
  S["🗂️ S: tekst źródłowy i C"] --> T["T: podany szkic przekładu"]
  T --> R["R: podany wynik zwrotny"]
  S --> K["Porównanie treści i kontekstu"]
  T --> K
  R --> K
  K --> D{"Czy dostępne dane rozstrzygają sens?"}
  D -->|Tak| W["Zapis zgodności lub różnicy w danej wersji"]
  D -->|Nie| N["Nierozstrzygnięte; nie deklaruj zatwierdzenia"]
```

Alternatywa: źródło z kontekstem i szkic to podstawowa para do sprawdzenia. Wynik zwrotny jest dodatkowym tekstem, nie zastępuje źródła ani relacji sensu między językami. Jeżeli wykryto rozbieżność, trzeba ją nazwać; jeśli nie ma podstawy rozstrzygnięcia, zachowujemy tę informację zamiast stwierdzać pełną zgodność.

## 2. Rozwiązany przykład W

Katalog fikcyjnej wystawy zawiera dwie osobne karty o różnych obiektach. W1: „Pudełko na karty papierowe”. C1 opisuje opakowanie dla płaskich kart. W2: „Pudełko na kartony”; C2 oznacza pojemnik na złożone opakowania. Fikcyjna, umowna tablica T w obu przypadkach używa jednego słowa „card box”. W tablicy R oba wiersze otrzymują „Pudełko na karty papierowe”. Nie twierdzimy, że „card box” musi mieć w rzeczywistym angielskim dokładnie te sensy: ćwiczenie nadaje mu wprost niejednoznaczną rolę.

| ID | S | T | R |
|---|---|---|---|
|W1|Pudełko na karty papierowe|Card box|Pudełko na karty papierowe|
|W2|Pudełko na kartony|Card box|Pudełko na karty papierowe|

Dla W1 powrót jest zgodny słownie ze źródłem. Dla W2 nie jest. T w obu przypadkach ma identyczną formę, a więc bez C nie rozstrzyga, który typ opakowania opisano. Gdy komunikat docelowy pozostaje wspólny dla obu źródeł, nie da się odzyskać wszystkich informacji tylko z niego. R w W1 wygląda poprawnie z powodu ustalonego słownika powrotu, lecz nie gwarantuje zachowania kontekstu w T.

Przykładowe wyjaśnienie po angielsku: „The round-trip text matches the first source, but the English label does not distinguish the two types of box. The meaning is unresolved without the context.” Po polsku: zgodność powrotu nie rozwiązuje wieloznaczności etykiety, potrzebny jest zakres opisu.

Możliwe neutralne podpisy, w ramach modelu ćwiczenia: „Box for paper cards” i „Box for folded cartons”. W przeciwieństwie do wspólnego T zawierają odrębne informacje. To przykładowe tłumaczenia dydaktyczne, nie jedyne dopuszczalne formy angielskiego. Dla każdej z nich istotne jest zachowanie kontekstu odpowiedniego wiersza, a nie możliwość mechanicznego powrotu do polskiej wersji.

## 3. ✍️ Pracownia: cztery stacje papierowe

Użyj tabeli z ID, S, C, T, R, opisem różnicy i statusem. Wszystkie przekłady zostały wydrukowane na potrzeby zajęć. Nie korzystamy z platform ani rzeczywistych tekstów. Zapis „nieustalone” jest pełnoprawną odpowiedzią, jeżeli wskażesz jej podstawę. Klucz służy wyjaśnianiu, nie certyfikacji zawodowej.

### A. Powrót identyczny, środkowy etap nierozstrzygnięty

Fikcyjna tablica używa „stand” jako wspólnego terminu dla stojaka na plakaty oraz stoiska wystawowego. W każdym zadaniu C definiuje konkretną rzecz w opowiadaniu.

| ID | S | C | T | R |
|---|---|---|---|---|
|A1|Stojak|Przedmiot podtrzymujący plakat|Stand|Stojak|
|A2|Stoisko|Miejsce z wystawą|Stand|Stojak|
|A3|Stojak na plakaty|Przedmiot podtrzymujący plakat|Poster stand|Stojak na plakaty|
|A4|Stoisko wystawowe|Miejsce z wystawą|Exhibition stand|Stoisko wystawowe|

1. Podaj, które wiersze mają identyczne S i R. Nie nazywaj ich jeszcze zweryfikowanymi tłumaczeniami.
2. Znajdź parę, w której T jest identyczne, choć C się różni. Co traci odbiorca, gdy widzi tylko tę samą etykietę?
3. Porównaj A1 i A3, zachowując ich C. Jak dodatkowy element etykiety A3 różnicuje sens w obrębie tablicy?
4. Czy A2 może stać się odpowiednikiem A4 po zmianie T na „Exhibition stand”? Uzasadnij w odniesieniu do C, a nie powierzchniowej zgodności S i R.
5. Napisz dwa zdania do notatki „translation review”: jedno o zgodności powrotu A1, drugie o ograniczeniu etykiety. Nie przypisuj autorstwa ani błędu rzeczywistej usłudze.

### B. Różny powrót, zachowany sens

| ID | S | C | T | R |
|---|---|---|---|---|
|B1|Katalog jest gotowy do przeglądu|Przygotowany, niezatwierdzony|The catalogue is ready for review|Katalog można już przejrzeć|
|B2|Katalog jest gotowy do przeglądu|Przygotowany, niezatwierdzony|The catalogue has been approved|Katalog został zatwierdzony|
|B3|Szkic zawiera trzy rysunki|Tylko trzy|The draft contains three illustrations|W szkicu są trzy ilustracje|
|B4|Szkic zawiera trzy rysunki|Tylko trzy|The draft contains several illustrations|W szkicu jest kilka ilustracji|

1. Wskaż pary różniące się brzmieniem R od S. Które różnice są stylistyczne w zadanym C?
2. Porównaj B1 i B2: czy oba angielskie zdania można uznać za płynne? Co odróżnia ich treść w katalogu?
3. Porównaj B3 i B4: „several” nie zachowuje dokładnej liczby trzy. Jakiego typu informacja została utracona?
4. Napisz poprawione T dla B2 i B4. Zaznacz, że są to propozycje przekładu, nie odczytany wynik.
5. Zredaguj statusy czterech kart: „zgodne w podanym kontekście” albo „rozbieżne w określonym polu”. Nie utożsamiaj tego z zatwierdzeniem rzeczywistego dokumentu.

### C. Kiedy dwa powroty korzystają z jednego ograniczenia

Wyobraź sobie fikcyjny słownik, który dwie rubryki „numer karty” i „numer miejsca” przekłada wspólnie jako „number”. Tablica powrotna R1 zawsze drukuje „numer karty”. Druga tablica R2 daje ten sam wynik, gdyż według opisu ćwiczenia korzysta z dokładnie tego samego słownika. Wszystkie dane podano bez używania narzędzi.

| ID | S | T | R1 | R2 |
|---|---|---|---|---|
|C1|Numer karty|Number|Numer karty|Numer karty|
|C2|Numer miejsca|Number|Numer karty|Numer karty|
|C3|Numer karty|Card number|Numer karty|Numer karty|
|C4|Numer miejsca|Location number|Numer miejsca|Numer miejsca|

1. Dla każdej karty policz liczbę zgodnych słownie powrotów. Czy C1 i C3 mają taki sam wynik w tym zestawieniu?
2. Porównaj C1 i C3 z punktu widzenia zachowania typu numeru. Która wersja T identyfikuje konkretny typ w fikcyjnej przestrzeni katalogu?
3. Wskaż, dlaczego zgodność R1 i R2 nie jest tu dwiema niezależnymi podstawami potwierdzenia. Odwołaj się do jawnego opisu wspólnego słownika.
4. Czy niepowodzenie powrotu C2 dowodzi, że każdy możliwy odbiorca nie zrozumie tekstu T? Uzasadnij, czego nie wiemy o odbiorcy i C.
5. Zaproponuj neutralne zdanie PL/EN: „Two matching back-translations do not settle the meaning because ...” Uzupełnij je w odniesieniu do tej konkretnej planszy. Nie przedstawiaj wyniku jako porady dotyczącej systemów rzeczywistych.

### D. Kontrola wersji i granice statusu

| ID | Wersja źródła | S | T | Informacja o przeglądzie |
|---|---|---|---|---|
|D1|v1|Katalog zawiera trzy ilustracje|The catalogue has three illustrations|Sprawdzono v1|
|D2|v2|Katalog zawiera cztery ilustracje|The catalogue has three illustrations|Etykieta sprawdzenia z v1|
|D3|v2|Katalog zawiera cztery ilustracje|The catalogue has four illustrations|Brak informacji o przeglądzie|
|D4|?|Katalog zawiera kilka ilustracji|The catalogue has several illustrations|Brak numeru źródła|

1. Wskaż, dla których kart można porównać S i T w ramach jawnego identyfikatora wersji. Czy D4 nie ma żadnej treści, czy nie ma identyfikatora?
2. Odróżnij kartę D2, której wynik jest rozbieżny, od D3, która zachowuje podaną treść, lecz nie ma informacji o przeglądzie.
3. Czy etykieta „sprawdzono v1” przenosi się automatycznie na v2? Wskaż konkretną zmianę liczby.
4. Ułóż notatkę, która oddziela „content matches the stated source” od „review status not recorded”. Użyj obu w odniesieniu do D3.
5. Usuń z projektu notatki fikcyjnej nazwy „zatwierdzone automatycznie” i zastąp ją statusem, który ma podstawę. Wyjaśnij różnicę między własną obserwacją zgodności i formalnym uprawnieniem do zatwierdzania.

## 4. ✅ Klucz i wyjaśnienia

### A

**A1.** A1, A3 i A4 mają identyczne brzmienie powrotu, A2 nie. To wynik porównania dwóch zapisów w tym samym języku. Nie oznacza automatycznie, że środkowa wersja T zachowała każde rozróżnienie.

**A2.** A1 i A2 używają „Stand” dla dwóch różnych C. Sam wspólny napis nie wskazuje, czy chodzi o przedmiot czy miejsce. Nie twierdzimy, że każdy przypadek językowy jest zawsze wieloznaczny: tutaj drugi sens został jawnie określony w fikcyjnej tablicy.

**A3.** A3 zawiera „Poster stand”, co w zestawie odróżnia przedmiot podtrzymujący plakat od miejsca wystawowego. Nie uzasadniamy tego samym powrotem, tylko zgodnością z C. W zadaniu A1 i A3 odnoszą się do tego samego opisanego rodzaju obiektu.

**A4.** Tak, proponowana wersja T pasuje do C A2. Jednak jest nową propozycją, a nie pierwotnym odczytem przekładu. Zachowujemy osobno pierwotny T „Stand” oraz propozycję „Exhibition stand”. Nie przypisujemy wstecz poprawionego wyniku do poprzedniego wpisu.

**A5.** „The round-trip wording matches A1. However, the label Stand is also assigned to A2 in this table and therefore does not distinguish the two contexts.” Wniosek dotyczy wąskiej reguły planszy, a nie oceny realnego programu.

### B

**B1.** B1 i B3 oddają sens w C, choć słowa w R są odmienne. B2 i B4 zmieniają istotny element: stan akceptacji i dokładną liczbę. Powierzchniowe słowa w języku docelowym nie są jedynym kryterium wierności.

**B2.** Oba są poprawnymi gramatycznie zdaniami. Pierwsze oznacza gotowość do przeglądu, drugie stan po zatwierdzeniu. Różni je zdarzenie i stan dokumentu. Nie wybieramy wersji bardziej stanowczej jedynie dlatego, że brzmi profesjonalnie.

**B3.** B4 usuwa dokładną wartość liczbową. „Kilka” jest mniej szczegółowe niż „trzy”, więc w kontekście, który podaje dokładną liczbę, zmiana jest istotna. B3 zachowuje liczbę mimo różnicy słownictwa.

**B4.** B2: „The catalogue is ready for review.” B4: „The draft contains three illustrations.” To dopuszczalne autorskie propozycje, nie zapis faktycznej czynności tłumacza. Można użyć odmiennej składni przy zachowaniu tego samego sensu, np. „There are three illustrations in the draft.”

**B5.** B1 i B3: zgodność w podanym kontekście; B2: rozbieżność statusu; B4: rozbieżność dokładności liczby. Żaden wynik nie daje świadectwa formalnego zatwierdzenia rzeczywistej komunikacji.

### C

**C1.** Liczby zgodnych słownie powrotów: 2,0,2,2. C1 i C3 mają taki sam wynik powierzchniowy. To nie jest jednak miara pełnego zachowania znaczenia w T.

**C2.** „Card number” odróżnia numer karty od numeru miejsca w tym fikcyjnym modelu. „Number” nie zawiera tej cechy. Oba powroty C1 drukują konkretny polski termin, ale źródłem tego doprecyzowania jest zadana tablica, nie zachowana informacja w T.

**C3.** R1 i R2 korzystają z tego samego słownika, jak podaje zadanie. Zgodność wyniku jest więc zgodna z jednym wspólnym ograniczeniem. Dwa identyczne odczyty nie stają się przez samą liczebność dwiema niezależnymi podstawami. Nie uogólniamy tego na wszystkie narzędzia.

**C4.** Nie. Może istnieć C znany odbiorcy, którego nie ma w samej etykiecie. Zadanie nie opisuje żadnej realnej osoby. Ustalono tylko, że „Number” nie rozróżnia dwóch przypadków na podstawie wspólnego zapisu. Nie mylimy nierozstrzygnięcia modelu z rzeczywistym niezrozumieniem przez odbiorcę.

**C5.** „Two matching back-translations do not settle the meaning because both are based on the same limited dictionary in this paper example.” Po polsku: oba powroty podają ten sam wynik na podstawie wspólnego ograniczenia, nie dodając informacji o typie.

### D

**D1.** D1–D3 mają jawne wersje źródła. D4 ma podany tekst i można porównać jego literalne znaczenie, ale nie ma określonego identyfikatora. Brak wersji nie usuwa całej treści, a jedynie ogranicza powiązanie z konkretnym wydaniem.

**D2.** D2 podaje trzy zamiast czterech. D3 poprawnie zachowuje cztery w zakresie literalnego porównania, lecz status przeglądu nie jest zapisany. Te dwie osie należy zapisywać oddzielnie. Brak zapisu przeglądu nie jest dowodem błędu treści, poprawna treść nie jest dowodem zakończonego przeglądu.

**D3.** Nie. W v2 zmieniono liczbę z trzech na cztery. Poprzedni status dotyczył innego tekstu. Nie wiemy, czy powstał nowy wpis; nie przedstawiamy poprzedniego jako nowego.

**D4.** „The content matches the stated source v2 in the paper example; review status not recorded.” Wypowiedź dotyczy określonej pary tekstów, nie daje uprawnienia do zatwierdzenia rzeczywistego materiału.

**D5.** „Paper comparison completed; no approval status provided.” W polskiej wersji: wykonano porównanie papierowej pary, status zatwierdzenia nie został podany. Lekcja nie zastępuje właściwej organizacji pracy i nie orzeka o dopuszczeniu dokumentu.

## 5. Samoocena i aktywność H5P

| Umiejętność | Samodzielnie | Z pomocą | Do powtórki |
|---|---|---|---|
| Rozpoznanie S,T,R,C | Zachowuję cztery pola | Przykład W | Definicje |
| Identyczny powrót | Podaję kontrprzykład | A1/A2 | W |
| Różne słowa i sens | Rozróżniam B1/B2 | B3/B4 | Tabela pojęć |
| Zależność dwóch powrotów | Wyjaśniam wspólny słownik | C1/C3 | Stacja C |
| Wersja i status | Formułuję precyzyjną notę | D2/D3 | Stacja D |

[Interaktywna mapa H5P](../h5p/7_10_2_translation_review.h5p) pozwala odkryć cztery punkty S,T,R,C, porównać stopniowo odsłaniane plansze i odpowiedzieć na trzy pytania ze sprzężeniem zwrotnym. Zawiera własny GIF (cztery odsłonięcia) i wersję tekstową. Odpowiednik statyczny: powyższa infografika oraz przykład W. Nie wymaga oglądania animacji. Pakiet sprawdzono statycznie w miejscowym formacie; render w Moodle nie był testowany. Praktyczne zadanie końcowe: napisz notę z D4 i porównaj ją z kluczem bez używania rzeczywistych narzędzi.

## 6. 📚 Źródła i materiały uzupełniające

- [Komisja Europejska — DiscoverTranslation: Machine Translation](https://commission.europa.eu/system/files/2021-02/discovertranslation-info-sheet-machine-translation.pdf), 2021, EN, kontekst ograniczeń i roli kontroli treści.
- [Komisja Europejska — korzystanie z tłumaczenia maszynowego w portalu Europa](https://commission.europa.eu/languages-our-websites/use-machine-translation-europa_pl), publiczny tekst PL o ograniczeniach, nie gwarancja dla innych usług.
- Zhuo, T.Y., Xu, Q., He, X., Cohn, T., 2023, [Rethinking Round-Trip Translation for Machine Translation Evaluation](https://aclanthology.org/2023.findings-acl.22/), ACL, 319–337. Przydatność metody jako wskaźnika w określonych warunkach; nie gwarantuje indywidualnej treści.
- [Experts, Errors, and Context: A Large-Scale Study of Human Evaluation for Machine Translation](https://aclanthology.org/2021.tacl-1.87/), 2021, naukowy kontekst roli oceny błędów i kontekstu. Nie przenosimy wyników na nasze fikcyjne karty jako dowodu empirycznego.

Materiały multimedialne, publiczne metadane odczytane 28.12.2026; bez weryfikacji odtwarzania i bez licencji na reprodukcję. Nie pobieramy nagrań, nie uruchamiamy opisywanych narzędzi. Linki wyłącznie do dalszego kontekstu językowego:

| Materiał | Autor/instytucja, język, data | Znaczenie |
|---|---|---|
|[Hvordan bruges eTranslation i Kommissionens Oversættelsestjeneste?](https://www.youtube.com/watch?v=AzALzBkOjws)|Translating for Europe, Claus Thornby Larsen, Komisja Europejska, DA, 2.06.2023|Kontekst pracy tłumaczeniowej; nie instrukcja zadania.|
|[Post-editing Machine Translation Output within a Speech-enabled CAT Tool](https://www.youtube.com/watch?v=2rzIbtStbzs)|Centre for Translation, Hong Kong Baptist University, Dragoș Ciobanu, EN, opublikowano 2.05.2023|Kontekst badań o rozróżnieniu płynności i adekwatności, Austria/Hongkong; bez odtwarzania procesu.|
|[Diventare traduttori — Machine Translation e Post editing](https://www.youtube.com/watch?v=JMBmbTOgp3g)|STL Formazione per traduttori, Claudia Lecci, IT, 29.08.2021|Publiczny fragment materiału szkoleniowego; pełna oferta może być płatna. Terminologia do porównania ze źródłami naukowymi.|

Wyłącznie własne ilustracje i fikcyjne karty. Nie obiecujemy bezpieczeństwa usług, dokładności przekładów ani zgodności rzeczywistego dokumentu. Materiał do recenzji, nie zastępuje kompetencji tłumacza i weryfikacji w rzeczywistym kontekście zawodowym.

---

**Pamiętaj:** prawda — opieraj się na aktualnej wiedzy i nie obiecuj rzeczy spoza kompetencji; piękno — czyń dotyk służbą godną drugiego człowieka; sprawiedliwość — ten sam standard bezpieczeństwa i troski dla każdego klienta, bez względu na cenę usługi, wiek, płeć, pochodzenie czy stan zdrowia.

<!-- subch-v2 -->

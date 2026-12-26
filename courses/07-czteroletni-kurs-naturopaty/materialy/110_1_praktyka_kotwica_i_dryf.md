# 110.1. 🎯 Praktyka formująca: zakotwiczenie interpretacji kryterium

Kurs naturopaty **czteroletni**, semestr VIII: egzaminy końcowe i walidacja kompetencji. Materiał do samodzielnej nauki, nie bank egzaminacyjny, nie rzeczywista ocena uczestników i nie modyfikacja zasad zaliczenia. Pracujemy na wymyślonych kartach odpowiedzi dotyczących neutralnego szkolnego katalogu: nie ma danych osób, działań klinicznych, diagnoz, oceny kwalifikacji zdrowotnych, progów dopuszczenia do zawodu ani procedur badań. 

## Cel warsztatu

Rozpoznanie tego, że dobrze zapisane kryterium może być różnie interpretowane w kolejnych odczytach, jest ważną umiejętnością dydaktyczną. Uczymy się nie projektowania nowego egzaminu ani oceniania kompetencji medycznych, lecz sprawdzania **stabilności interpretacji niezmienionego kryterium**. 
W praktyce porównania papierowych odpowiedzi można wykorzystać jawne przykłady wzorcowe, które pokazują różnicę między kategoriami. NAEP i ETS opisują takie podejście w szkoleniu osób oceniających odpowiedzi otwarte i w badaniach nad zmianami interpretacji standardu w czasie. Istotą jest zachowanie znaczenia kryterium, a nie mechaniczne uzyskanie takiej samej liczby odpowiedzi oznaczonych określoną kategorią. 

W naszym modelu kategorie są literami, nie stopniami i nie odnoszą się do wartości osoby. Karta jest fikcyjnym opisem obiektu, a zadanie dotyczy jego kompletności. 

| Warstwa | Pytanie | Nie dowodzi |
|---|---|---|
| Kryterium K | Jakie elementy muszą wystąpić? | Że interpretujący rozumie je identycznie |
| Przykład wzorcowy W | Jaką kategorię reprezentuje konkretna karta i dlaczego? | Że wszystkie możliwe odpowiedzi wyglądają podobnie |
| Odczyt O | Którą kategorię przypisano tej karcie? | Że kryterium wciąż jest stosowane tak samo |
| Ponowne porównanie P | Czy ten sam tekst oceniono według tego samego kryterium? | Że uzyskano pełną walidację programu |

W modelu stosujemy trzy kategorie: C (komplet obu wymaganych elementów), J (jeden wymagany element), B (brak obu elementów). Jeżeli karta nie jest dostępna do odczytu, zapisujemy N (nieustalona); nie jest to kolejna kategoria kompletności. Oceniającym przypisujemy neutralne symbole R i S. Liczymy jedynie porównywalne pary odczytów, nie cechy rzeczywistych osób.

![Cztery warstwy stabilności kryterium: reguła, przykład, odczyt i ponowne porównanie](110_1_praktyka_kotwica_i_dryf.svg)

```mermaid
flowchart TD
 K[Kryterium K] --> W[Przykład wzorcowy z uzasadnieniem]
 W --> O1[Odczyt 1]
 W --> O2[Odczyt 2]
 O1 --> P[Porównaj tę samą kartę i tę samą regułę]
 O2 --> P
 P --> R{Rozbieżność?}
 R -->|Tak| D[Ustal przyczynę i opisz ograniczenie]
 R -->|Nie| S[Zgodność w sprawdzonym zakresie]
```

Alternatywa: najpierw ustalamy kryterium i wzorzec z uzasadnieniem. Dwa odczyty odnosimy do tej samej karty i reguły. Rozbieżność wymaga ustalenia przyczyny. Zgodność potwierdza jedynie zakres sprawdzonego przykładu.

## 1. Rozwiązany przykład

Kryterium K1: opis katalogowy powinien zawierać kod broszury oraz jednoznaczną nazwę broszury. Tekst „D3 — Atlas” zawiera oba elementy; „D3” tylko jeden; „Nie wiem” żadnego. Karta X zawiera „Atlas”; karta Y „D3 — Atlas”; karta Z „D3”. Dwa odczyty przedstawia tabela.

| Karta | Odczyt R | Odczyt S | Uzasadnienie według K1 |
|---|---|---|---|
| X | J | C | tylko nazwa |
| Y | C | C | kod i nazwa |
| Z | J | J | tylko kod |

Dwa z trzech odczytów są zgodne, ale zgodność nie dowodzi poprawności obu odczytów. W X reguła wymaga dwóch elementów, więc przypisanie C nie odpowiada kryterium K1. W Y zgodność jest jednocześnie zgodnością z wzorcem, a w Z kategoria J ma uzasadnienie. W wyniku nie należy ukrywać różnicy X pod wspólną średnią albo uzgadniać kategorii przez umowne „pośrodku”. Należy odszukać brakujący kod, wskazać przesłankę i porównać tekst z konkretnym kryterium. 

Jeśli po kilku kolejnych kartach R przypisze kategorii C tekst „Atlas”, którego wcześniej uznał za J, to mamy obserwację zmienionej interpretacji na niezmienionej karcie. Nie dowodzi ona od razu przyczyny rozbieżności: może być błędem odczytu, nieuwagą, zmianą interpretacji lub nieudokumentowaną zmianą kryterium. Sprawdzamy jawne zapisy o zastosowanej wersji K1. To ćwiczenie o stabilności standardu, nie o osobistej jakości pracy osoby oceniającej.

## 2. Sześć stacji pracy papierowej 🗂️

Przygotuj zeszyt z sześcioma częściami. Najpierw wykonaj każdy miniwarsztat, dopiero potem przeczytaj klucz. Wszystkie teksty, odczyty i nazwy są wymyślone. Kategorie służą wyłącznie opisowi kart, nie klasyfikowaniu uczestników.

### A — kotwice i zasada rozróżnienia

K1 wymaga kodu oraz nazwy. W zestawie wzorców W1 napisano „A1 — Mapa”, W2 „A1”, W3 „Mapa”, W4 „brak opisu”. Zestaw wzorcowy autor ograniczył do W1, W2 i W4, uznając W3 za duplikat. Ustal kategorię każdej karty i zaproponuj krótkie uzasadnienie, które wskazuje konkretny element treści. Następnie zapisz, dlaczego oba przykłady J są potrzebne, mimo że należą do tej samej kategorii. Zbuduj nową kartę W5 o odmiennym szyku słów, lecz tej samej kategorii co W1. Wyjaśnij różnicę między przykładami równoważnymi i identycznymi. Nie rozszerzaj kryterium o piękno zapisu, długość tekstu, konkretny kolor ani kolejność słów, jeśli K1 tego nie wymaga. Twój wynik to pięć krótkich kart z przyporządkowaniem.

### B — wspólna niezgodność z kryterium

Dwaj fikcyjni odczytujący R i S otrzymali cztery karty. P1 „B2 — Słownik”, P2 „B2”, P3 „Słownik”, P4 „—”. R przypisał C, J, C, B; S przypisał C, J, C, B. Zapisz liczbę zgodnych par, następnie liczbę odczytów zgodnych z K1 dla każdej osoby. Ustal, czy doskonała zgodność między R i S jest równoznaczna z doskonałą zgodnością z kryterium. Wskaż kartę, przy której obaj zastosowali wspólną niezgodną interpretację. Zaproponuj uzasadnienie korekty dotyczące wyłącznie rekordu i kryterium, nie domysłów o kompetencjach człowieka. Przygotuj drugi kontrprzykład, w którym R i S nie zgadzają się co do kategorii, lecz co najmniej jeden odczyt ma uzasadnienie w K1. 

### C — kryterium niezmienione, lecz odczyt późniejszy

W czasie T1 oceniono karty A, B i C zgodnie z K1; A ma kod i nazwę, B tylko kod, C tylko nazwę. Przy T2 te same trzy karty zostały ponownie przedstawione jako A', B', C' w nowym układzie druku, ale ich tekst jest identyczny. T1 daje C, J, J. T2 daje C, C, J. W zapisie T2 nie wskazano nowej wersji reguły. Opracuj tabelę par, zaznacz zmianę kategorii i wskaż, w którym miejscu powstała rozbieżność. Napisz krótki wniosek, odróżniając obserwowaną niespójność od jej niepotwierdzonej przyczyny. Dodatkowo przedstaw sytuację, w której tekst B' zmienił się z samego kodu na kod i nazwę. Jak zmieniłoby to znaczenie różnicy T1–T2? Uzasadnij, dlaczego potrzebujemy identyczności treści oraz wersji kryterium, zanim określimy rozbieżność jako zmianę standardu.

### D — zmieniona reguła a zmieniony wynik

Wersja K2 wymaga kodu, nazwy i języka broszury. Definicje modelowe są inne niż w K1: C oznacza trzy elementy, J jeden lub dwa, B zero. Karta Q „A1 — Mapa” ma kategorię C przy K1 oraz J przy K2. Karta R „A1 — Mapa — PL” ma C przy obu kryteriach. Karta S „Mapa — PL” ma J przy obu. Sporządź dwa zestawy przypisań i tabelę, która jasno rozróżnia wersje. Czy zmiana Q z C na J oznacza spadek jakości tekstu? Czy niezmieniony wynik S oznacza, że K1 i K2 sprawdzają to samo? Zredaguj krótką uwagę do tabeli porównawczej, aby czytelnik nie traktował identycznych liter jako identycznej treści kryterium. To ważne szczególnie przy przenoszeniu kart do innego ćwiczenia szkolnego.

### E — brak odczytu i zakres porównania

Dwie serie zawierają po pięć kart: M1, M2, M3, M4, M5. R zapisał kolejno C, J, B, C, J. S zapisał C, J, N, J, N. W tej stacji N oznacza, że karta nie była dostępna do odczytu, nie oznacza braku obu elementów. Ustal, ile par można porównać i ile z nich jest zgodnych. Policz odrębnie liczbę brakujących odczytów S oraz liczbę niezgodnych par. Zredaguj dwa opisy: pierwszy o zgodności wśród dostępnych par, drugi o pokryciu całego zestawu. Wytłumacz, co się zmieni, gdy ktoś zakoduje N jako B. Podaj konkretną kartę, na której takie przekształcenie stworzy pozorną zgodność, oraz kartę, gdzie stworzy pozorną niezgodność. Nie używaj wyniku do oceny ludzi; opisujemy kompletność papierowych zapisów.

### F — omówienie rozbieżności bez ukrywania historii

Przygotowano trzy zestawy kart P (przed wyjaśnieniem), Q (po doprecyzowaniu uzasadnienia K1 bez zmiany jego treści) i Z (po zmianie samej reguły na K2). P zawiera kartę A1 przypisaną C mimo samego kodu. Q zawiera tę samą kartę z J oraz krótką informację, że wymagano również nazwy. Z zawiera tę samą kartę z J na podstawie reguły trójelementowej. Ułóż oś czasu z trzema niezależnymi wersjami odczytu. Zapisz, która zmiana jest korektą interpretacji, a która zmianą podstawy porównania. Dopisz przykład rzetelnej informacji zwrotnej dla autorów makiet: wskazuj brakujący element, nie charakter osoby. Wyjaśnij, dlaczego warto zachować pierwszy odczyt wraz z korektą, zamiast usuwać go bez śladu. Przygotuj końcowe zdanie ograniczające wynik do trzech fikcyjnych kart, nie do walidacji całego egzaminu ani kompetencji klinicznych.

## 3. Mapa interaktywna

[H5P: kryterium i kotwice](../h5p/110_1_praktyka_kotwica_i_dryf.h5p) — cztery punkty odkrywania, cztery fazy, oryginalna animacja bez dźwięku i trzy pytania. Alternatywa: 1. K1 wymaga kodu i nazwy. 2. Wzorzec C ma oba elementy, wzorce J mają tylko kod lub nazwę. 3. Dwa zgodne odczyty nie muszą odpowiadać K1. 4. Powtórny odczyt wymaga sprawdzenia niezmiennej treści i wersji kryterium; brak N to osobny stan. Rozwiń każdy etap i podaj jedno uzasadnienie, następnie odpowiedz na trzy pytania. Korzystanie z animacji nie jest wymagane, tekst i rysunek zachowują relacje. Pakiet sprawdzono statycznie, nie zaimportowano ani nie uruchomiono w Moodle.

[Klucz z pełnym uzasadnieniem](110_1_praktyka_kotwica_i_dryf_klucz.md) • [12 pytań samosprawdzenia](110_1_praktyka_kotwica_i_dryf_samosprawdzenie.md)

## 4. Źródła i materiały audiowizualne

- [NCES/NAEP, Anchor Papers](https://nces.ed.gov/nationsreportcard/tdw/scoring/training_scorers_guide_anchors.aspx) i [Calibration](https://nces.ed.gov/nationsreportcard/tdw/scoring/scoring_calibration.aspx) — opis wykorzystania wzorców i kalibracji, USA, angielski.
- [ETS, Examining the Calibration Process for Raters of the GRE General Test](https://www.ets.org/research/policy_research_reports/publications/report/2019/kaab.html), 2019 — badanie stabilności interpretacji kryteriów w ocenianiu odpowiedzi otwartych; wyników nie przenosimy na walidację tego kursu.
- [University of Groningen, Using assessment rubrics](https://www.youtube.com/watch?v=MYuOjKXhMW4), 22.09.2022, angielski, Holandia — kontekst rubryk.
- [Centrum Edukacji Obywatelskiej, Cele i kryteria sukcesu w nauczaniu, Webinarium programu SUS](https://www.youtube.com/watch?v=fZ_7dYUPJro), 05.12.2016, polski, Polska — cele, reguły i informacja zwrotna.
- [Centrum Edukacji Obywatelskiej, Ocena, która pomaga się uczyć](https://www.youtube.com/watch?v=azjN5NKtbTg), 12.06.2015, polski, Polska — kształtujący charakter informacji zwrotnej, nie wystawianie stopnia.

Metadane i opisy publiczne sprawdzono 26.12.2026; nie potwierdzono pełnego odtworzenia ani praw do reprodukcji. Nie kopiujemy filmów, muzyki, grafik. Własny diagram i ćwiczenia stanowią niezależny model edukacyjny, nie rzeczywistą procedurę egzaminowania zawodowego ani zapewnienie o uprawnieniach.

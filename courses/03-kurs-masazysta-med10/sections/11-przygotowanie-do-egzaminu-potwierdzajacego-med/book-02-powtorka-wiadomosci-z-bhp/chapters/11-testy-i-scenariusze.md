# 11.2.10. Testy i scenariusze

*Rozdział szczegółowy (podrozdział) tematu 11.2 — Powtórka wiadomości z BHP*


## 🎯 Dlaczego to ważne

Rozwiązywanie zadań powtórkowych z bezpieczeństwa wymaga dokładnego przeczytania pytania, a nie odruchowego przypisania słów do jednej z kategorii. W teorii zarządzania ryzykiem istotna jest różnica między działaniem mającym zapobiec określonemu zdarzeniu a działaniem ograniczającym jego następstwa po wystąpieniu. O tym, do której grupy należy dana czynność, rozstrzyga między innymi sposób zdefiniowania zdarzenia centralnego na diagramie. Jeśli podczas czytania modelu przesuniemy ten punkt bez zaznaczenia zmiany, możemy dojść do pozornie sprzecznych odpowiedzi.

W rozdziale ćwiczymy wyłącznie czytanie i interpretowanie gotowych umownych diagramów. Wszystkie dane, teksty, role i wyniki dotyczą fikcyjnej wystawy papierowych kart. Nie omawiamy prawdziwych zagrożeń w miejscu pracy, nie planujemy środków ochrony, interwencji, czynności ratunkowych ani klinicznych, nie używamy urządzeń, nie pracujemy na osobach i nie kwalifikujemy nikogo do rzeczywistych zadań zawodowych. Nie jest to instrukcja bezpieczeństwa ani podstawa prawnej oceny sytuacji. Materiał do recenzji dydaktycznej; wynik dotyczy rozumienia modelu i nie jest egzaminem kwalifikacyjnym.

Po zakończeniu uczestnik potrafi:

- wskazać zdarzenie centralne w odczytywanym diagramie;
- odróżnić warunek poprzedzający to zdarzenie od następstwa;
- rozpoznać, czy podana kontrola ma według opisu zapobiec zdarzeniu, czy ograniczyć jego następstwo;
- wyjaśnić, dlaczego identyczna czynność może otrzymać inną kategorię przy innej definicji zdarzenia centralnego;
- nie mylić celu kontroli z rzeczywistym potwierdzeniem jej działania;
- rozwiązać zadania warunkowe na papierze, nie przenosząc wyników na rzeczywiste bezpieczeństwo.

## 1. 📖 Metoda bow-tie jako sposób przedstawienia relacji

W materiałach brytyjskiego [Civil Aviation Authority](https://www.caa.co.uk/safety-initiatives/working-with-industry/bowtie/about-bowtie/introduction-to-bowtie/) metoda bow-tie jest przedstawiana jako graficzna metoda analizy ryzyka. Jej kształt przypomina kokardę: po stronie lewej znajdują się możliwe drogi prowadzące do centralnego zdarzenia i związane z nimi kontrole zapobiegawcze, a po stronie prawej drogi prowadzące od zdarzenia do następstw i kontrole ograniczające te następstwa. Centralne zdarzenie (top event) ma w rzeczywistym zastosowaniu określone znaczenie utraty kontroli nad zagrożeniem. Literatura odróżnia je od końcowego skutku. Nie każde zdarzenie jest skutkiem i nie każdy skutek stanowi wybraną granicę utraty kontroli.

Przytaczamy wyłącznie abstrakcyjne rozróżnienie funkcji elementów, nie instrukcję tworzenia rzeczywistego diagramu bezpieczeństwa. Podobny układ przywołuje brytyjski [Health and Safety Executive](https://www.hse.gov.uk/regulating-major-hazards/assets/docs/major-hazards-regulatory-model.pdf), jednak przykłady sektorowe nie są częścią niniejszych zajęć. W kursie nie przekładamy tych dokumentów na normy prawne dotyczące zawodu masażysty. Wykorzystujemy fikcyjne analogie organizacyjne do sprawdzenia, czy uczestnik rozumie podstawę przypisania elementu do jednej strony modelu.

Przykład: w fikcyjnej wystawie przygotowany napis może najpierw zostać błędnie połączony z rysunkiem w szkicu, następnie pojawić się na makiecie tablicy, a potem zostać powielony na schematycznej karcie archiwum. Zaznaczamy, że są to trzy odrębne wyniki, określone na papierowych kartach. Nie dochodzi do publikacji, działania na rzeczywistym systemie informatycznym ani wykorzystania prawdziwych dokumentów. W zależności od zadania zdarzeniem centralnym może być błędne połączenie w szkicu lub późniejsze pojawienie się błędu na planszy. Fikcyjna karta porównania umieszczona po szkicu, ale przed planszą, będzie mieć różną funkcję względem tych dwóch punktów.

To nie oznacza, że w rzeczywistych analizach można dowolnie zmieniać przedmiot oceny. Wręcz przeciwnie: dobrze określona centralna granica jest konieczna, aby porównanie miało sens. Dwa modele dotyczące różnych zdarzeń można zestawiać jedynie z wyraźnym zaznaczeniem ich odmiennych definicji. Bez tej informacji odpowiedź „kontrola zapobiegawcza” może być niepełna, choć w jednym modelu była trafna.

### 1.1. Cztery pola C–L–P–G

| Pole | Pytanie do gotowego diagramu | Zapis w fikcyjnym modelu |
|---|---|---|
| C — centrum | Co dokładnie zdefiniowano jako zdarzenie? | E1: błędne połączenie napisu w szkicu |
| L — lewa strona | Co według tekstu ma ograniczać dojście do C? | karta kontroli poprzedzająca E1 |
| P — prawa strona | Co według tekstu ma ograniczać następstwo po C? | karta porównania szkicu przed makietą |
| G — granica | Czego sam schemat nie potwierdza? | wykonania, skuteczności, rzeczywistego prawdopodobieństwa |

Pola C–L–P–G są autorskim ułatwieniem lektury. Nie są oficjalną procedurą egzaminacyjną ani narzędziem zatwierdzania realnych warunków pracy. Rozróżnienie L/P jest funkcjonalne, nie wyłącznie czasowe: element położony przed C nie jest kontrolą, jeśli podany model nie przypisuje mu odpowiedniego działania na drogę do C. Podobnie element późniejszy nie stanowi automatycznie kontroli następstwa. W ćwiczeniu nie projektujemy takich działań, tylko czytamy ich umowne znaczenia.

```mermaid
flowchart LR
 A["📄 Przygotowanie szkicu"] --> L["📝 L: umowna kontrola przed E1"]
 L --> C["🔎 C: E1 — błędne połączenie"]
 C --> P["📝 P: umowna kontrola przed makietą"]
 P --> O["🗂️ E2 — błąd na makiecie"]
 O --> G["🧭 G: granice wniosku"]
```

**Tekstowy odpowiednik:** w modelu, w którym centrum jest E1, pierwsza umowna kontrola ma funkcję poprzedzającą E1, druga ogranicza dojście od E1 do E2. Zmiana centrum na E2 zmienia położenie drugiego elementu w rozpatrywanym diagramie, o ile jego przypisana funkcja pozostaje taka sama. Oznaczenia nie są potwierdzeniem skuteczności.

![Mapa centrum, lewej i prawej strony oraz zakresu wniosku](../h5p/11_2_10_mapa_zdarzenia_centralnego.svg)

## 2. 🧩 Przykład rozwiązany W — dwa pytania o tę samą kartę

Wymyślony katalog ma trzy momenty. T0: przygotowanie tekstu; T1: zapis tekstu w szkicu; T2: przeniesienie szkicu na makietę tablicy; T3: przeniesienie gotowej makiety na kartę archiwum. Z definicji przyjętej w zadaniu E1 oznacza błędne połączenie nazwy i symbolu w chwili T1. E2 oznacza pojawienie się błędnego połączenia na makiecie w chwili T2. E3 oznacza przeniesienie błędnego połączenia na kartę archiwum w T3.

Prowadzący przygotował trzy wyłącznie papierowe karty z gotowymi znaczeniami. Nie proponujemy ani nie wykonujemy wskazanych działań:

| Karta | Umowne znaczenie wydrukowane na karcie | Miejsce |
|---|---|---|
| A | Oznaczenie zgodności przed sporządzeniem szkicu | T0–T1 |
| B | Oznaczenie porównania szkicu, zanim powstanie makieta | T1–T2 |
| D | Oznaczenie sprawdzenia makiety przed kartą archiwum | T2–T3 |

Model M1 przyjmuje E1 jako centrum, E2 jako jedno z możliwych następstw. Zgodnie z jawnym opisem A ma ograniczać dojście do E1, B ograniczać przeniesienie błędu do E2. D położona jest jeszcze dalej: wiąże się z drogą do późniejszego E3, nie potwierdza zapobieżenia E1. Nie nazywamy jej automatycznie kontrolą E2. W tym ćwiczeniu uwzględniamy dokładnie te związki, które zostały podane.

Model M2 przyjmuje E2 jako centrum, E3 jako możliwe następstwo. B ma teraz funkcję ograniczającą dojście do E2, a D funkcję ograniczającą przeniesienie błędu do E3. A jest wcześniejszym elementem dotyczącym drogi do E1; model M2 może rozpatrywać go dalej w łańcuchu, ale nie przedstawiono dowodu, że obejmuje wszystkie drogi do E2. W każdym zadaniu wskazujemy tylko relację zdefiniowaną w treści.

Zauważ, co pozostało takie samo: nie zmieniły się T0–T3, położenie B, treść jej karty ani konkretne zdarzenia E1, E2 i E3. Zmienił się przedmiot pytania. Dlatego poprawna odpowiedź dotycząca B może brzmieć „P względem E1” i „L względem E2”. Gdyby samo zadanie podawało literę B i nie określało centrum, kategoryczna odpowiedź byłaby za wczesna. Należałoby najpierw rozpoznać brakującą definicję.

Wariant M3 dodaje w T1 karteczkę N „wydrukowano tytuł”. Nie podaje żadnego związku między N i E1 lub E2. N nie staje się kontrolą tylko dlatego, że leży z lewej strony diagramu M2. Właśnie dlatego w rozpoznawaniu funkcji należy uwzględnić nie tylko moment, ale też jawnie wskazany związek. Pokaz modelu nie stanowi dowodu, że jakiekolwiek działanie zostało przeprowadzone ani że było skuteczne.

## 3. ✍️ Sześć stanowisk powtórkowych

Na każdym stanowisku nazwij C, L, P i G lub zaznacz brak danych. Zadania odnoszą się wyłącznie do przeczytania umownej karty. Nie stosuj ich do rzeczywistych sytuacji, nie dokonuj oględzin stanowisk, nie określaj czynności ochronnych i nie oceniaj realnych osób. Jeśli nie zgadzasz się z proponowanym rozwiązaniem, wskaż konkretne zdanie definicji i funkcji; uzasadnienie jest ważniejsze niż odtworzenie litery z klucza.

### A. Zmiana centrum

W fikcyjnym katalogu w etapie T1 może znaleźć się napis Q zamiast P w szkicu. W T2 ten sam błędny napis może pojawić się na makiecie. W T3 może zostać przepisany na papierowe zestawienie. Karta K umieszczona pomiędzy T1 i T2 według opisu ogranicza przeniesienie błędnego napisu ze szkicu na makietę. W modelu A1 centralne jest E1 — błąd w szkicu. W modelu A2 centralne jest E2 — błąd na makiecie. Przypisz K do L lub P w obu modelach i zapisz, które zdarzenie poprzedza, a które następuje. Czy zmiana przypisania dowodzi, że K ma inną treść? Podaj dwuzdaniowy wniosek zawierający odwołanie do definicji C.

### B. Karta bez funkcji

Model B zawiera papierowe oznaczenia w następującej kolejności: przygotowanie wzoru, karta W, powstanie szkicu E1, karta X, przeniesienie na makietę E2. O W podano wyłącznie, że znajduje się przed E1. O X napisano, że według przyjętej analogii ogranicza przeniesienie błędu do E2. Centrum stanowi E1. Wskaż, o której karcie możemy powiedzieć więcej i dlaczego. Czy wcześniejsze położenie W wystarcza do nazwania jej kontrolą? Wypełnij G, wymieniając brakującą informację o związku W ze zdarzeniem. Następnie przesuń centrum na E2 i ponownie rozpatrz X. Wyjaśnij różnicę między kolejnością a funkcją.

### C. Następstwo inne niż centrum

Fikcyjna sekwencja składa się z E1 błędnego połączenia koloru w spisie, E2 tego samego błędu na makiecie oraz E3 błędnego podpisu w zestawieniu. Centrum określono jednoznacznie jako E1. Karta A według opisu dotyczy ograniczenia przeniesienia błędu do E2; karta D dotyczy E3 po pojawieniu się E2. Ktoś przypisał obie do „zapobiegania błędowi”, ponieważ obie występują przed końcem ćwiczenia. Skoryguj opis, zachowując różnicę dwóch następstw i dwóch funkcji w modelu. Następnie odpowiedz na drugie pytanie: gdy centrum zmieniamy na E3, czy D staje się elementem lewej strony? Wyjaśnij, dlaczego potrzebny jest zakres określony jako E3, a nie ogólne słowo „błąd”.

### D. Wynik pozornie rozstrzygający

W hipotetycznym arkuszu D1 napisano „K umieszczono w schemacie”; D2 „nie wystąpiło E2”; D3 „K skutecznie zapobiegła E2”. Rozpoznaj różnicę między narysowaniem elementu, podanym wynikiem i twierdzeniem przyczynowym. Nie ma informacji o wykonaniu K ani o innych warunkach. Czy z D1 i D2 wynika D3? Ułóż alternatywną, rzetelną notatkę, która zachowuje dostępne dane, ale nie potwierdza działania. Wskaż, czego w tym modelu nie próbujemy ustalać i dlaczego. Przedstaw odrębne pole G, aby nie pomylić przypisania funkcji z dowodem wyniku.

### E. Dwa schematy, jeden ślad

Na schemacie X podano tylko „L: B”, na schemacie Y „P: B”. Oba dotyczą tych samych papierowych kart, lecz X używa E2 jako centrum, Y — E1. Treść B mówi o ograniczeniu przeniesienia błędu z T1 do T2. Uczestnik ma uznać jedno oznaczenie za błąd bez odczytania reszty. Zamiast tego sporządź dwa pełne zdania, każde z jawnym centrum i funkcją B. Czy oznaczenia są sprzeczne? Wymień element, który w dokumentacji porównawczej należałoby zawsze zachować. Następnie rozważ schemat Z, w którym brakuje centrum: czy możesz przypisać B jedną kategorię? Uzasadnij odpowiedź bez projektowania żadnych nowych kontroli.

### F. Kontrprzykład dotyczący zakresu

Model F rozpatruje tylko drogę od E1 do E2. Karta F1 opisuje B jako umowne ograniczenie tej drogi. Karta F2 rozszerza zdanie: „B ogranicza wszystkie możliwe drogi do E2 oraz wszystkie następstwa E2”. W danych nie ma innych dróg ani informacji o następstwach poza jednym. Zapisz pierwsze twierdzenie, które jest zgodne z zakresem modelu, i drugie, którego nie można uzasadnić. Podaj hipotetyczny kontrprzykład czysto papierowy: osobna karta makiety z błędnym napisem, który nie pochodzi ze szkicu. Nie przypisujemy B zdolności rozpoznania tej nowej drogi bez jawnego opisu. Wzbogacenie modelu o nową możliwość nie oznacza, że taka sytuacja kiedyś wystąpiła.

## 4. ✅ Klucz i informacja zwrotna

**A.** W A1 K znajduje się po E1 i ma według opisu ograniczać jego przejście do E2: P. W A2 K poprzedza E2 i ma ograniczać dojście do E2: L. Zmiana klasyfikacji wynika ze zmiany zdefiniowanego centrum, nie zmiany samej karty.

**B.** W nie ma podanego związku z E1; nie możemy nadać jej funkcji na podstawie kolejności. X ma określoną funkcję P względem E1, a przy centrum E2 funkcję L. Wniosek opiera się na treści X, nie tylko jej położeniu w szeregu.

**C.** A ogranicza wskazane następstwo E1 w postaci E2. D dotyczy dalszej drogi do E3; nie należy przypisywać jej zapobieżenia E1. Gdy centrum jest E3, D poprzedza je i według opisu ogranicza określoną drogę, zatem ma funkcję L. Nie wolno scalać wszystkich trzech zdarzeń w jedno hasło.

**D.** D1 potwierdza obecność symbolu, D2 podaje wynik, D3 jest dodatkowym twierdzeniem o przyczynowości. D1 i D2 nie wystarczają do potwierdzenia D3. „K jest narysowana w modelu, E2 nie odnotowano; brak potwierdzenia wykonania i związku z wynikiem”. Nie badamy skuteczności rzeczywistej kontroli.

**E.** X: B jest L względem E2; Y: B jest P względem E1. Oba zdania mogą być prawdziwe w odmiennych modelach. Obowiązkowo należy zachować jawne oznaczenie C wraz z przypisaną funkcją. Bez C w Z odpowiedź pozostaje niedookreślona.

**F.** F1 mieści się w granicach opisanej drogi. F2 przypisuje B zakres nieobecny w danych. Samodzielny błąd na innej fikcyjnej makiecie pokazuje możliwy kontrprzykład dla rozszerzenia; nie wynika z tego nic o realnych sytuacjach. Nie należy uznawać nieopisanej drogi za niemożliwą.

Rubryka: 1 punkt za rozpoznanie jawnego centrum i funkcji opisanej karty, 1 punkt za poprawne uzasadnienie ograniczenia wnioskowania. Po 2 punkty za stanowisko, 12 punktów informacyjnych, bez progu kwalifikacyjnego i bez oceny rzeczywistych kompetencji zawodowych. Jeśli druga osoba zapisała inną literę, porównaj najpierw centra obu modeli, nie przypisuj jej niekompetencji. Następnie sprawdź, czy podana racja dotyczy funkcji, czy tylko chronologii.

### Zadanie końcowe: dwie odpowiedzi bez pozornej sprzeczności

Na jednej kartce narysuj sekwencję E1, B, E2, D, E3 z przykładu W. Pod nią umieść kopię wyłącznie opisową dwóch umownych modeli, zaznaczając w pierwszym centrum E1, w drugim E2. Odczytaj B i D we właściwym zakresie. Następnie zapisz zdanie, które będzie czytelne bez oglądania diagramu: nie tylko literę L albo P, lecz również definicję centrum i cel wskazanej karty. Sprawdź w kluczu do A i C, czy zachowano ten sam przedmiot porównania. Jeżeli w zdaniu pominiesz centrum, druga osoba może słusznie odczytać je inaczej. Celem jest precyzyjny opis gotowego modelu, a nie projektowanie środków ochrony.

## 5. 🎞️ Samokontrola i materiały uzupełniające

[Interaktywna mapa H5P](../h5p/11_2_10_mapa_zdarzenia_centralnego.h5p) zawiera oryginalną infografikę z czterema punktami odkrywania, cztery slajdy, jednorazową animację czterech faz i pytania z feedbackiem. Otwórz C, L, P, G i odczytaj przypadek zmiany centrum. Równoważną wersję tekstową stanowią tabela, przykład W i zadania A–F. Nie jest wymagane odtwarzanie animacji ani użycie samego koloru. Pakiet sprawdzono statycznie, bez importowania do Moodle i bez potwierdzenia pracy odtwarzacza.

### Źródła i multimedia 🌍

- [Civil Aviation Authority, Introduction to bowtie](https://www.caa.co.uk/safety-initiatives/working-with-industry/bowtie/about-bowtie/introduction-to-bowtie/), EN, publiczne źródło instytucjonalne, data nieustalona; definicja centralnego zdarzenia i funkcji kontroli. Nie przenosimy wskazówek tego sektora do rzeczywistych miejsc pracy.
- [CAA, How does bowtie work](https://www.caa.co.uk/safety-initiatives/working-with-industry/bowtie/about-bowtie/how-does-bowtie-work/), EN, publiczny opis metody; do lektury wyłącznie definicje pojęć.
- [Health and Safety Executive, Major hazards regulatory model](https://www.hse.gov.uk/regulating-major-hazards/assets/docs/major-hazards-regulatory-model.pdf), EN, około 2026, oficjalny materiał ilustrujący graficzną konwencję. Nie jest to przepis dotyczący zawodu masażysty.
- [OpenLearn, Risk Management, Session 8](https://www.open.edu/openlearn/mod/oucontent/view.php?id=89001&section=3), EN, Open University, publiczny cyfrowy materiał dydaktyczny, data nieustalona; kontekst sposobu wizualizacji relacji.
- [Wolters Kluwer, Expert Talks, Elise Roovers: Why Use a Bowtie as a Risk Management Tool](https://www.youtube.com/watch?v=3QFntEraiiY), EN, około 2022, publiczna metadana wykładu branżowego; porównaj ideę diagramu, nie stosuj praktycznych wskazówek.
- [Campden BRI, BowTie risk assessment, video part 1](https://www.campdenbri.co.uk/videos/bowtie-risk-assessment-part1.php), EN, publiczny opis i transkrypcja specjalistycznego materiału, data nieustalona; jedynie fragment wyjaśniający dwie strony diagramu. To źródło sektorowe, nie instrukcja dla MED.10.

Publiczne linki/metadane zweryfikowano 28.12.2026. Nie odtwarzano materiałów, nie pobierano ani nie kopiowano chronionych nagrań. Publiczna dostępność nie stanowi licencji na ponowne wykorzystanie. Własne zasoby graficzne nie przedstawiają prawdziwych urządzeń i nie są schematami wykonywania czynności. Materiały z innych języków pominięto, gdy nie ustalono trafnego i weryfikowalnego źródła.

**Podsumowanie:** aby rozwiązać zadanie, najpierw ustal, które zdarzenie jest centrum, następnie odczytaj podaną funkcję elementu i nazwij właściwą stronę diagramu. Nigdy nie zastępuj rzeczywistego dowodu działania samą obecnością symbolu. Te ćwiczenia nie uprawniają do prowadzenia realnej analizy ryzyka.

---

**Pamiętaj:** prawda — opieraj się na aktualnej wiedzy i nie obiecuj rzeczy spoza kompetencji; piękno — czyń dotyk służbą godną drugiego człowieka; sprawiedliwość — ten sam standard bezpieczeństwa i troski dla każdego klienta, bez względu na cenę usługi, wiek, płeć, pochodzenie czy stan zdrowia.

<!-- subch-v2 -->

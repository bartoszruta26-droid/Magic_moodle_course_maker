# 24.6. Egzamin teoretyczny – dwa opisy tego samego zestawu zadań

> **Zakres edukacyjny:** analiza wyłącznie fikcyjnych papierowych arkuszy zawierających symbole. Materiał nie jest egzaminem zawodowym, nie dostarcza klinicznych pytań, progów, zasad zaliczenia ani procedur ustalania ocen. Nie analizujemy wyników rzeczywistych osób, nie klasyfikujemy kompetencji medycznych. Przed wykorzystaniem w rzeczywistym nauczaniu wymagana recenzja specjalisty.

## 🎯 Odrębny cel

Uczestnik odróżnia łatwość pozycji testowej (udział odpowiedzi zgodnych z kluczem) od jednego z prostych opisów jej różnicowania (różnicy udziałów w dwóch wcześniej zdefiniowanych zbiorach odpowiedzi). Potrafi wyjaśnić, dlaczego identyczna ogólna częstość nie oznacza identycznej różnicy w podzbiorach, a znak różnicy zależy od konwencji kolejności. Rozpoznaje ograniczenia modelu: wartości zależą od danego zbioru, klucza, kompletności i sposobu zdefiniowania grup.

Nie stosujemy tych pojęć do oceny ludzi, uznawania czyjejś wiedzy, ustalania progu zaliczenia lub projektowania aktualnego egzaminu. Wszystkie dane to arbitralnie napisane ciągi znaków na kartach fikcyjnej wystawy. Grupy A i B są po prostu podanymi etykietami kart, bez związku z wiekiem, zdrowiem, zdolnościami lub rzeczywistym wynikiem.

## 1. Dwie wartości opisowe

W edukacyjnej analizie pozycji testowej instytucje, takie jak University of Washington i University of Illinois, rozróżniają statystyki częstości odpowiedzi zgodnych z kluczem od miar związku odpowiedzi na pozycję z innymi wynikami. Termin *item difficulty* bywa używany dla udziału poprawnych odpowiedzi, mimo że większa wartość oznacza większą łatwość w danym zbiorze. W polskiej pracowni przyjmujemy nazwę **łatwość p**, a nie miarę trudności o odwróconym kierunku. Nie mieszamy jej z czasem zadania, trudnością deklarowaną przez uczestnika lub oceną ważności treści.

Nie wszystkie miary różnicowania są takie same. Istnieją m.in. korelacyjne wskaźniki w teorii testów. W lekcji nie liczymy ich i nie utożsamiamy z różnicą udziałów. Zamiast tego rozpatrujemy przejrzysty model dwóch zbiorów papierowych kart: D = pA − pB. O tym, które karty należą do A i B, decyduje treść zadania, nie wynik egzaminu; nie nazywamy grup „słabymi” ani „dobrymi”.

Niech C oznacza zgodność wpisanego symbolu z umownym kluczem. W danym arkuszu liczymy:

- p – liczba kart z symbolem C / liczba wszystkich kart z ustaloną odpowiedzią i wspólnym kluczem;
- pA – analogiczny udział w zbiorze A;
- pB – analogiczny udział w zbiorze B;
- D – pA minus pB, z jawnie ustaloną kolejnością.

W tym modelu, jeśli pA = pB, D wynosi zero nawet przy umiarkowanej wartości p. Jeśli wszystkie karty mają C, p wynosi jeden, a obydwa udziały wynoszą jeden, pod warunkiem że oba zbiory są niepuste. Rozbieżność p i D nie jest błędem arytmetycznym: opisują inne własności układu.

| Pole | Co oznacza w pracowni? | Czego nie oznacza? |
|---|---|---|
| P – udział ogólny | Ile zapisów zgadza się z kluczem w zadanym katalogu | Właściwości wszystkich możliwych kart |
| A/B – udziały | Jak rozkłada się zgodność w podanych zbiorach | Zdolności rzeczywistych osób |
| D – różnica | Kontrast pA − pB | Ogólna łatwość ani korelacja punktowa |
| G – granice | Klucz, mianowniki, kompletność i kolejność | Progu zaliczenia ani decyzji o usunięciu pytania |

### 1.1. Równe i nierówne mianowniki

Jeśli grupy mają po tyle samo kart, p jest średnią arytmetyczną pA i pB. Gdy grupy mają różną liczebność, ogólny udział pochodzi z liczby wszystkich zgodnych kart i liczby wszystkich kart. Zwykła średnia dwóch udziałów będzie wtedy inną wielkością. Liczebność grup nie może pozostać ukryta za wykresem z dwoma paskami.

Jeżeli nie ma kart w jednym zbiorze, odpowiedni udział, a więc również D, nie został określony. Nie podstawiamy zera za nieokreślony mianownik. Dla każdej wartości wskazujemy zbiór, aby czytelnik mógł odróżnić wyliczenie dla zestawu kompletnych odpowiedzi od wyliczenia obejmującego inne karty. Nie tworzymy reguły postępowania z brakującymi wynikami na rzeczywistym egzaminie.

### 1.2. Od opisu do granicy

Zmiana etykiet A i B bez zmiany zawartości odwraca znak D, ale nie zmieni p. Odwrócenie umownego klucza dla dwuwartościowego symbolu zmienia udział p na wartość dopełniającą i odwraca znak różnicy. To własność papierowej konwencji, a nie zalecenie odwracania kluczy w egzaminie. W rzeczywistej ocenie takie decyzje mają konsekwencje i pozostają poza zakresem materiału.

Źródła dydaktyczne podkreślają, że analiza pozycji nie zastępuje znajomości celów i treści egzaminu. Nawet przy hipotetycznej zerowej różnicy znaczenie merytoryczne zadania może pozostawać ważne. Nie będziemy orzekać, które zadania zachować, usunąć albo kto ma zdać egzamin. Naszą kompetencją jest poprawna interpretacja dwóch liczb w obrębie fikcyjnego arkusza.

![Dwa arkusze z takim samym udziałem ogólnym i odmiennym kontrastem A minus B](assets/24_06_mapa_latwosci.svg)

```mermaid
flowchart TD
 K["📄 Karty i jawny klucz"] --> P["P – udział ogólny"]
 K --> AB["A/B – dwa udziały"]
 AB --> D["D = pA minus pB"]
 P --> G["G – zachowaj mianowniki i granice"]
 D --> G
```

Alternatywa: obliczenie ogólnego udziału i różnicy między podzbiorami ma wspólne dane, ale inne znaczenie. W obu przypadkach opis zachowuje mianowniki, klucz i zakres. Diagram nie przedstawia procedury egzaminacyjnej.

## 2. Przykład rozwiązany

Fikcyjny arkusz Z1 zawiera po cztery karty A i B, z kluczem „■”. W A są trzy kwadraty i jeden okrąg; w B jeden kwadrat i trzy okręgi. Udział ogólny p = 4/8 = 1/2. Udziały podzbiorów: pA = 3/4, pB = 1/4, a więc D = 1/2. Arkusz Z2 zawiera po dwa kwadraty w każdym z dwóch zbiorów po cztery karty. Ogólnie p = 4/8 = 1/2, ale D = 0. Nie jest możliwe rozpoznanie D na podstawie samego p.

Prawidłowy opis: „W obu arkuszach połowa kart pasuje do umownego klucza. W Z1 udziały A i B są różne, w Z2 takie same. Otrzymane wartości odnoszą się wyłącznie do tych kart”. Nie twierdzimy, że Z1 jest lepszym egzaminem lub że karty odpowiadają ludziom.

## 3. Sześć stacji papierowych

**Instrukcja:** wszystkie karty zostały z góry zapisane przez autora. Nie wykorzystuj arkuszy z rzeczywistych ocen, nie zbieraj odpowiedzi od ludzi. Ułamki są bezwymiarowymi relacjami symboli; nie stanowią norm, progów, procentów kompetencji medycznych ani skali klinicznej.

### Stacja A. Ta sama łatwość, różne kontrasty

W tabeli podano liczbę znaków zgodnych z kluczem w dwóch zbiorach po cztery karty.

| Arkusz | A (z 4) | B (z 4) |
|---|---:|---:|
| A1 | 4 | 0 |
| A2 | 2 | 2 |
| A3 | 1 | 3 |
| A4 | 3 | 1 |

**Zadania:** dla każdego wiersza oblicz p, pA i pB oraz D. Ustal, które arkusze mają wspólne p. Porównaj znaki D w A3 i A4. Dla każdej pary odpowiedzi sporządź dwa paski symboliczne (cztery pola w każdym) i podpisz je, aby odróżnić łączny udział od udziału w grupie. Wyjaśnij, dlaczego jedna liczba p nie pozwala odtworzyć rozmieszczenia znaków. Napisz zdanie ograniczające interpretację do umownego klucza i podanych arkuszy. Nie projektuj rankingu pozycji ani nie wybieraj „najlepszego” zadania.

### Stacja B. Różne p, wspólne D

Trzy arkusze B1, B2 i B3 zawierają po cztery karty A i B. W B1 liczby zgodnych symboli wynoszą 1 i 0, w B2 – 3 i 2, w B3 – 4 i 3.

**Zadania:** oblicz udziały oraz D, następnie uporządkuj arkusze wyłącznie według p i porównaj to z wartościami D. Czy taki sam kontrast oznacza ten sam udział ogólny? Wymyśl jeszcze jeden układ z jednakowymi udziałami w obu grupach i p innym niż w A2. Napisz przykładowy podpis pod tabelą, w którym nie myli się łatwości z różnicą. Zaznacz, że kolejne arkusze są osobnymi modelami, a nie pomiarem w czasie. Nie wyprowadzaj z nich wniosków o uczeniu się lub zmianie wiedzy.

**Wariant B4.** Dla dwóch zbiorów po cztery karty podano p = 1/4. Zapisz wszystkie możliwe pary liczb zgodnych kart A i B, pamiętając, że ich suma wynosi dwa. Z każdej pary wyprowadź D. Czy dla tego udziału da się uzyskać D = 1? Wytłumacz odpowiedź przez liczbę dostępnych znaków. Jest to własność skończonego, umownego katalogu, nie granica psychometryczna ani próg jakości pozycji. Zestawienie ma wskazywać możliwe rozkłady, a nie rzeczywiste zachowanie uczestników.

### Stacja C. Nierówne liczebności

Zbiór A ma cztery karty, z których trzy są zgodne z kluczem. Zbiór B ma osiem kart, z których dwie są zgodne z kluczem. Redaktor K napisał: „p to średnia 3/4 i 2/8, czyli 1/2”. Redaktor L zapisał p = 5/12.

**Zadania:** sprawdź oba zapisy, wskaż poprawny udział wszystkich kart. Oblicz D i opisz, dlaczego nie zależy od zwykłego sposobu liczenia średniej ogólnej. Następnie rozważ katalog C2, w którym A został powielony na papierze jeden raz (8 kart, 6 zgodnych), B pozostaje bez zmian. Oblicz nowe p i D. Porównaj zakres C1 i C2; nie utożsamiaj większej liczby kopii z nowym źródłem informacji. Ustal, jaka informacja o liczebności musi pozostać w podpisie pasków. Nie ustalaj wag dla rzeczywistych grup.

### Stacja D. Odwrócenie konwencji i klucza

Początkowy arkusz D1 ma w A trzy znaki „■” i jeden „●”, w B jeden „■” i trzy „●”. Klucz w pierwszym wariancie wskazuje „■”. W drugim wariancie pozostaje ten sam klucz, ale zamieniono wyłącznie nazwy zbiorów A i B. W trzecim wariancie pozostają pierwotne nazwy, a umownym kluczem zostaje symbol „●”.

**Zadania:** oblicz p i D dla każdego wariantu. Wskaż, kiedy zmienił się klucz, a kiedy tylko nazwy zbiorów. Porównaj znak D z kolejnością pA − pB. Napisz dwa poprawne zdania, które pozwalają odtworzyć zastosowaną konwencję. Wariant czwarty: w A są cztery kwadraty, w B dwa; oblicz jedynie p przed i po odwróceniu klucza. Wyjaśnij, dlaczego w pierwszym układzie udział ogólny nie zmienił się, ale w czwartym już się zmienia. Nie proponuj modyfikowania klucza istniejącego egzaminu.

### Stacja E. Brak mianownika i brak pola

W arkuszu E1 A ma dwie karty zgodne i dwie niezgodne; B nie zawiera żadnej karty. W E2 A pozostaje bez zmian, B ma dwie zgodne i dwie niezgodne. W E3 dostarczono tylko informację „A ma cztery karty, B ma cztery karty”, bez treści i klucza.

**Zadania:** rozróżnij obliczalność p i D dla E1 i E2, a następnie wskaż, których przesłanek brakuje dla E3. Czy pB w E1 jest zerem? Czy D w E1 może mieć ten sam zapis co D w E2? Napisz trzy etykiety, które odróżnią obliczoną wartość zero od wartości nieokreślonej i nieustalonego wyniku. Nie ustalaj ogólnej reguły traktowania opuszczonych pytań na prawdziwym egzaminie; w scenariuszu B jest zbiorem pustym, a nie zbiorem ludzi, którzy otrzymali pytanie i na nie nie odpowiedzieli.

### Stacja F. Granica interpretacji

Redaktor przygotował trzy zdania o A2: „p = 1/2, D = 0”; „D = 0 dowodzi, że zadanie nie ma żadnego znaczenia”; „p = 1/2 oznacza, że połowa wszystkich możliwych uczestników zda egzamin”. Dostępny jest wyłącznie arkusz A2.

**Zadania:** wskaż zdanie arytmetycznie uzasadnione. Dwa pozostałe popraw, nie rozszerzając zakresu. Następnie sporządź krótki dwuwierszowy podpis z mianownikami i zastosowanym kluczem. Dodaj jedno zdanie o tym, czego nie wiemy o znaczeniu merytorycznym pozycji. Porównaj D i p z A1, ale nie nadaj im wartości normatywnej. Na koniec opisz, która informacja jest matematyczna, a która byłaby oceną użyteczności zadania wymagającą innych przesłanek.

---

## 4. Klucz i wyjaśnienia

**A.** W każdym arkuszu p = 4/8 = 1/2. A1: pA = 1, pB = 0, D = 1. A2: 1/2 i 1/2, D = 0. A3: 1/4 i 3/4, D = −1/2. A4: 3/4 i 1/4, D = 1/2. D w A3 i A4 ma tę samą wartość bezwzględną i przeciwny znak, zgodnie z kolejnością zbiorów. Rysunki pasków mają zachować etykiety A i B; po zsumowaniu zawsze cztery pola zgodne. Jedna częstość nie pozwala przypisać znaków do zbiorów.

**B.** B1: p = 1/8; B2: 5/8; B3: 7/8. We wszystkich pA − pB = 1/4. Różnica udziałów nie określa średniego położenia. Możliwy dodatkowy układ: obie grupy mają po jednej zgodnej karcie, wtedy p = 2/8, D = 0. Nie jest to analiza rozwoju, ponieważ każdy wiersz jest niezależnie zadanym arkuszem.

**B4.** Możliwe pary to (0,2), (1,1), (2,0), a kontrasty odpowiadają kolejno −1/2, 0, 1/2. D = 1 wymagałoby czterech zgodnych kart w A i żadnej w B, co przeczy zadanej sumie dwóch. Nie da się osiągnąć każdego kontrastu przy dowolnym udziale ogólnym; to ograniczenie wynika z kombinatoryki ustalonego arkusza.

**C.** p = 5/12. pA = 3/4, pB = 1/4, D = 1/2. Średnia nieobciążona (1/2) jest średnią dwóch udziałów, nie udziałem kart o nierównych mianownikach. W C2 p = 8/16 = 1/2, D pozostaje 1/2. Zmiana liczby papierowych kopii zmienia udział całkowity, mimo zachowania proporcji w obu zbiorach. Kopie nie dodają niezależnych informacji. Podpis powinien jawnie określać nA i nB.

**D.** Pierwszy wariant: p = 1/2, D = 1/2. Drugi: p = 1/2, D = −1/2. Trzeci: p = 1/2, D = −1/2. Choć wynik kontrastu w drugim i trzecim jest identyczny, przyczyna inna: zamiana etykiet lub klucza. Czwarty: p = 6/8 dla kwadratów i 2/8 dla okręgów. Dopełnienie 1/2 pozostaje 1/2, dopełnienie 3/4 wynosi 1/4. To model dwóch rozłącznych symboli, nie zalecenie dotyczące pytań.

**E.** W E1 p = 2/4, pA = 1/2, pB nieokreślone (mianownik zero), dlatego D nieokreślone. W E2 p = 4/8, D = 0. W E3 znamy tylko liczebności; nie możemy ustalić p ani D bez klucza i znaków. „Nieokreślony” nie jest synonimem „zero”, a „nieustalone” oznacza brak podstaw do obliczenia na udostępnionych kartach. Nie wprowadzamy umownych zastępczych wartości.

**F.** Pierwsze zdanie jest prawdziwe dla A2. Druga i trzecia wypowiedź rozszerzają zakres bez danych. Poprawka: „Udziały zgodnych znaków w obu zbiorach są równe, po 2/4; udział wszystkich kart wynosi 4/8. Nie określono znaczenia merytorycznego zadania, ani nie ma informacji o jakichkolwiek osobach”. A1 ma takie samo p i inny D; żadne nie pozwala orzekać o wartości prawdziwego egzaminu.

## 5. Rubryka i słownik

| Kryterium | Potrafię samodzielnie | Wrócę do stacji |
|---|---|---|
| Udział | Podaję licznik i mianownik | A lub C |
| Różnica | Rozpoznaję kolejność i znak | A, B lub D |
| Zakres | Nie mylę kopii z nowym materiałem | C |
| Nieokreślone | Rozumiem pusty mianownik | E |
| Interpretacja | Nie wydaję oceny osób lub egzaminu | F |

Nie ma progu zaliczenia ani formalnych punktów.

- **Łatwość p:** udział umownej zgodności z kluczem w zdefiniowanym katalogu.
- **Kontrast D:** różnica dwóch udziałów w przyjętej kolejności, nie współczynnik korelacji.
- **Mianownik:** liczba kart uwzględnionych w danym udziale.
- **Klucz:** podany w zadaniu symbol odniesienia, nie decyzja egzaminacyjna.
- **Interpretacja:** znaczenie liczby ograniczone przez sposób jej obliczenia i dane.
- **Trafność:** odrębna kwestia uzasadnienia interpretacji i użycia wyniku; nie wynika automatycznie z p lub D.

## 6. Interaktywny materiał i źródła

[H5P: mapa P/A-B/D/G](modul-24/24-06/latwosc_i_kontrast.h5p) – cztery hotspoty, cztery fazy ujawnienia mapy, krótka jednokrotna cicha animacja i trzy pytania samosprawdzające. Alternatywa statyczna: SVG, przykład i klucz. Pakiet sprawdzono statycznie, nie zaimportowano do Moodle i nie testowano z klawiaturą.

Źródła ogólnej edukacji statystycznej:
- [University of Washington, Understanding Item Analyses](https://www.washington.edu/assessment/scanning-scoring/scoring/reports/item-analysis/), EN, rozróżnienie pozycji, udziału i różnicowania; nie stosujemy wskazówek do rzeczywistych osób.
- [University of Illinois, Item Analysis](https://citl.illinois.edu/item-analysis), EN, odrębność statystyki i celów treściowych.
- [Louis Rocconi, University of Tennessee, Making the Most of Your Survey Items: Item Analysis](https://cehhs.utk.edu/elps/making-the-most-of-your-survey-items-item-analysis/), EN, 2023, definicje; nie wykorzystujemy kwestionariuszy.

🎬 Publiczne multimedia, metadane odczytano 28.12.2026:
1. [Andrew Ho, Psychometrics mini course – Part 2, University of Michigan](https://fordschool.umich.edu/video/2016/andrew-ho-psychometrics-mini-course-part-2), EN, 2016, ogólna terminologia.
2. [Item Analysis, MedEdPORTAL](https://www.mededportal.org/doi/10.15766/mep_2374-8265.9210), EN, 2012, opis dydaktycznego filmu; format może być niedostępny.
3. [Carlo Excels – Item Discrimination Index Explained](https://www.youtube.com/watch?v=DyN4BXoxtKY), EN, ok. 2022, pomoc w zrozumieniu znaczenia kontrastu, nie autorytet kliniczny.

Źródła mogą pokazywać rzeczywiste przykłady i inne metody statystyczne. W pracowni używamy jedynie ogólnych definicji, nie ocen osób, progów, zaleceń ani danych źródłowych. Odtwarzania i licencji ponownego użycia nagrań nie potwierdzono; podano wyłącznie adresy publiczne. Własne obrazy zawierają tylko symboliczne arkusze.

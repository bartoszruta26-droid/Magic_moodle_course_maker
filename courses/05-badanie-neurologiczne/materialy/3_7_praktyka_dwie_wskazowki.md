# 🧩 3.7 — Dwie wskazówki i wspólne zdarzenie: papierowy model informacji obustronnej

**Samodzielna praktyka formująca, nieoceniana.** Cel: odróżnić różnicę między dwiema umownymi etykietami czasu od różnicy między dwiema umownymi etykietami poziomu, sprawdzić, czy porównywane dane dotyczą tego samego zdarzenia, i zachować odrębne wyniki w sytuacji niepełnej lub sprzecznej informacji.

Powiązanie z tematem: wprowadzenie do wiedzy o nerwie przedsionkowo-ślimakowym wymaga rozumienia, że informacje związane ze słuchem mogą mieć więcej niż jeden wymiar. W tej lekcji nie przeprowadzamy żadnej próby słuchowej, przedsionkowej ani neurologicznej. Nie wytwarzamy i nie odtwarzamy dźwięku, nie korzystamy ze słuchawek, urządzeń, bodźców, danych osób lub rzeczywistych poziomów. Nie określamy kierunku źródła dźwięku w rzeczywistym otoczeniu. Liczby są wyłącznie dowolnymi znakami na papierowych kartach fikcyjnego punktu korespondencji.

## 📖 Znaczenie rozróżnienia dwóch informacji

W neurobiologii ogólnej do opisania lokalizacji dźwięku wykorzystuje się między innymi wskazówki związane z różnicą czasu dotarcia informacji do obojga uszu (ITD, interaural time difference) oraz różnicą poziomu informacji akustycznej (ILD, interaural level difference). Wskazówki te mają odmienne własności i mogą współdziałać z innymi informacjami. Rzeczywista interpretacja zależy od wielu czynników, takich jak właściwości sygnału i otoczenia. Nie da się sprowadzić całej funkcji słuchowej do jednej różnicy lub dwóch liczb. W naszym ćwiczeniu nie rekonstruujemy mechanizmu neuronalnego i nie wnioskujemy o stanie narządu czy osoby. Korzystamy z ogólnego rozróżnienia dwóch niezależnych wymiarów opisu.

Pracownia ilustracji otrzymuje wpisy z fikcyjnego archiwum. Każde zdarzenie ma identyfikator oraz dwie karty L i R, które zawierają liczbę t (etykieta kolejności w papierowej osi) i p (umowny poziom wyróżnienia znaku w katalogu). L i R są tylko nazwami dwóch kolumn. Nie są uszami, stronami ciała czy lokalizacją obiektu. Nie mają jednostek czasu ani natężenia dźwięku. Nie konstruujemy rzeczywistego bodźca. W tabeli wolno porównywać wyłącznie karty z takim samym ID zdarzenia i zgodną wersją etykiet.

| symbol | działanie na papierze | znaczenie |
|---|---|---|
| tL, tR | odczyt dwóch etykiet t | kolejność względem wspólnego początku gry |
| pL, pR | odczyt dwóch etykiet p | umowny poziom w tej samej wersji skali |
| DT | tR − tL | różnica etykiet kolejności; znak określa tylko porządek w tabeli |
| DP | pR − pL | różnica etykiet poziomu; znak określa tylko relację wartości |
| ? | brak danej | nie jest zerem i nie potwierdza równości |

Wszystkie liczby w t i p w poszczególnych tabelach są dowolne. Znak DT dodatni oznacza wyższą etykietę t po stronie R, a nie jakikolwiek kierunek fizyczny. Znak DP dodatni oznacza wyższy p w kolumnie R. Nie należy dodawać DT i DP, gdyż pochodzą z dwóch różnych wymiarów, a reguła łącznej interpretacji nie została podana. Można je zapisać jako uporządkowaną parę (DT,DP). Dwie wartości równe zero w parze oznaczają równość w obrębie obu znanych wymiarów; nie oznaczają braku zdarzenia, całkowitego braku informacji ani identyczności wszystkich właściwości.

Istotne jest również oddzielenie wspólnego przesunięcia etykiet od różnicy między nimi. Jeżeli w obu kartach t zmienimy o tę samą stałą, różnica DT pozostanie taka sama. Jeśli zmiana dotyczy tylko jednego pola, wynik może być inny. Podobnie dotyczy to p przy wspólnej wersji skali. W prawdziwych danych takich działań nie wolno przyjmować bez uzasadnienia; tutaj są jawnie wpisanymi fikcyjnymi przekształceniami tabeli. Nie są instrukcją kalibracji lub synchronizacji urządzenia.

![Autorska infografika: dwa wiersze z jednym ID, osobna różnica DT i DP, brak wyniku jeśli brakuje odpowiedniej karty.](3_7_praktyka_dwie_wskazowki.svg)

```mermaid
flowchart TD
 A["ID zdarzenia"] --> L["Karta L: tL i pL"]
 A --> R["Karta R: tR i pR"]
 L --> W{"Zgodne ID i wersje etykiet?"}
 R --> W
 W -->|Tak| D["DT = tR − tL; DP = pR − pL"]
 W -->|Nie| B["Porównanie nieuprawnione"]
 D --> C["Zapisz parę wyników i braki"]
 C --> E["Nie wyprowadzaj lokalizacji ani oceny osoby"]
```

Alternatywa: obie karty muszą dotyczyć tego samego zdarzenia i używać zgodnej wersji etykiet. Wtedy liczymy DT oraz DP osobno. Jeżeli brakuje jednej z liczb, odpowiednia różnica pozostaje nieustalona, nawet gdy druga jest policzalna. Nie obliczamy miejsca zdarzenia ani stanu człowieka.

## 🔍 Przykład rozwiązany krok po kroku

Archiwum K ma dwa wpisy K1 i K2:

| ID | tL | tR | pL | pR |
|---|---:|---:|---:|---:|
| K1 | 4 | 7 | 9 | 5 |
| K2 | 9 | 12 | 6 | 2 |

1. Sprawdzamy ID: tL i tR K1 dotyczą tej samej karty zdarzenia K1, analogicznie pL i pR. Nie bierzemy tL z K1 i tR z K2.
2. Dla K1 obliczamy DT=7−4=3, DP=5−9=−4. Zapisujemy uporządkowaną parę (3,−4). Etykieta czasu R jest w grze większa, lecz etykieta poziomu R mniejsza. Jedna różnica nie unieważnia drugiej.
3. Dla K2: DT=12−9=3, DP=2−6=−4. Równa para różnic nie oznacza identycznych wartości bezwzględnych. Identyfikatory również nie są takie same. Tę równość wolno opisać wyłącznie jako zgodność dwóch obliczonych różnic.
4. Redakcja kopiuje K1 i dodaje 10 do obu t oraz 2 do obu p. W kopii K1a tL=14, tR=17, pL=11, pR=7. DT nadal wynosi 3 i DP nadal −4. Przesunięcie wspólne nie zmienia różnicy. Jeżeli jednak kopia zmieniłaby wyłącznie pR z 5 na 7, wówczas DP wynosi −2, a DT pozostaje 3.
5. Druga redakcja zakrywa pR. Nadal można obliczyć DT=3, ale DP należy oznaczyć ?, nie zero ani −4 odtworzone z innej wersji K1. Odbiorcy można przekazać ograniczoną informację, że różnica pierwszego wymiaru jest znana i druga nieustalona.

Wnioski są ograniczone do jawnego modelu. Nie określamy, czy któreś zdarzenie rzeczywiście było po jednej stronie, w ruchu, o większej głośności lub rozpoznane przez człowieka.

## ✍️ Pracownia pięciu stacji

Pracuj na kartce, w edytorze tekstu lub w rozmowie wyłącznie o fikcyjnej tabeli. Nie odsłuchuj żadnych plików, nie używaj bodźców i nie wykonuj badań siebie lub innej osoby. Przygotuj tabelę z ID, wersją, tL/tR, pL/pR, DT, DP i krótkim uzasadnieniem. Każda stacja zawiera cztery decyzje. Gdy nie jest możliwe obliczenie, nazwij dokładne brakujące pole. Nie zastępuj nieznanych danych wnioskami z innych kart. Po samodzielnej pracy przeczytaj klucz.

### A. Nie jeden wskaźnik, lecz para

| ID | tL | tR | pL | pR |
|---|---:|---:|---:|---:|
| A1 | 2 | 5 | 7 | 7 |
| A2 | 6 | 6 | 2 | 8 |
| A3 | 9 | 4 | 9 | 2 |
| A4 | 4 | 7 | 1 | 1 |
| A5 | 3 | 3 | 5 | 5 |

A1. Oblicz DT i DP dla wszystkich ID i wypisz pary w tej samej kolejności. Używaj znaku minus, gdy R ma mniejszą wartość niż L.
A2. Wskaż wszystkie karty, na których DT jest zerem, oraz wszystkie karty, na których DP jest zerem. Wyjaśnij różnicę między równością w jednej kolumnie a równością w obu wymiarach.
A3. Porównaj A1 i A4. Czy identyczne pary różnic świadczą o identycznych etykietach bezwzględnych? Uzasadnij przez podanie konkretnych wartości.
A4. Oceń zdanie „A5 ma oba wyniki zero, zatem nie ma zdarzenia”. Zastąp je zdaniem, które podaje, co dokładnie wiadomo z tabeli, a czego nie można wywnioskować.

### B. Wspólne przesunięcie i zmiana tylko jednej kolumny

Archiwum B ma wpis B0=(tL=5,tR=9,pL=7,pR=3). Kopia B1 dodaje 6 do obu t. Kopia B2 dodaje 6 wyłącznie do tR. Kopia B3 dodaje 2 do obu p. Kopia B4 odejmuje 2 wyłącznie od pL. Każda kopia powstaje bezpośrednio z B0.

B1. Wypisz cztery pola wejściowe B0 i każdej kopii. Nie mieszaj wierszy między sobą. Oblicz DT i DP osobno.
B2. Wskaż, które kopie zachowują oba wyniki, które zmieniają tylko DT i które tylko DP. Przedstaw uzasadnienie wspólnego przesunięcia jako odejmowanie tej samej stałej po obu stronach.
B3. W której kopii zmniejszono wartość pL, a mimo to DP wzrosło? Wyjaśnij, czemu „zmniejszyć jedną liczbę” nie oznacza automatycznie „zmniejszyć różnicę”, jeżeli jest ona odejmowana.
B4. Otrzymujesz samą parę z B1 bez informacji o wersji. Czy potrafisz odtworzyć wszystkie cztery liczby wejściowe? Zaproponuj alternatywną, nieidentyczną parę kart z takim samym DT i DP.

### C. Nie należy łączyć cudzych zapisów

| ID | karta | t | p |
|---|---|---:|---:|
| C1 | L | 3 | 7 |
| C2 | R | 5 | 8 |
| C1 | R | 8 | 4 |
| C2 | L | 2 | 6 |
| C3 | L | 4 | 3 |
| C4 | R | 6 | 3 |

C1. Połącz właściwe karty C1 oraz C2 według ID, niezależnie od kolejności wierszy. Oblicz obie różnice dla tych dwóch kompletnych zdarzeń.
C2. Wyjaśnij, dlaczego proste połączenie pierwszego wiersza L z najbliższym wierszem R może dać inne wyniki. Oblicz taki błędny komplet i wskaż, które ID połączono nieprawidłowo.
C3. Co można policzyć dla C3 oraz C4? Wyjaśnij, dlaczego z jednej L i jednej R pochodzących z różnych zdarzeń nie powstaje komplet. Wypisz osobno brakujące pola dla obu ID.
C4. Przygotuj propozycję metadanych wspólnej tabeli, która zachowuje ID zdarzenia, nazwę strony i wersję etykiet. Nie zapisuj wymyślonych wartości. Wyjaśnij, jak umożliwia to znalezienie źródła rozbieżności.

### D. Nieznana różnica i rozbieżność wskazówek

| ID | tL | tR | pL | pR |
|---|---:|---:|---:|---:|
| D1 | 3 | 8 | 2 | ? |
| D2 | ? | 5 | 7 | 1 |
| D3 | 7 | 3 | 2 | 8 |
| D4 | 5 | 1 | 9 | 3 |

D1. Uzupełnij wszystkie możliwe różnice. Dla D1 i D2 zaznacz brak jednej różnicy oraz uzasadnij, dlaczego nie wolno jej odtwarzać na podstawie drugiego wymiaru.
D2. Zaproponuj dwie różne hipotezy dotyczące pR w D1, jedna daje DP dodatnie, druga ujemne. Zachowaj pozostałe liczby. Oblicz wyniki i wyjaśnij, że obie hipotezy są zgodne z tym, co wiadomo.
D3. Porównaj D3 i D4. W obu DT jest takie samo, natomiast DP ma różny znak. Czy każda karta spełnia definicję poprawnej pary? Wskaż, dlaczego różny znak nie jest sam przez się sprzecznością.
D4. Popraw zdanie „D3 ma DT ujemne, więc DP również musi być ujemne”. Uzasadnij przykładem z tabeli oraz wyjaśnij, dlaczego nie można automatycznie łączyć obu wymiarów w jeden wynik kierunkowy.

### E. Projekt papierowego kontrprzykładu

Przygotujesz dwie pary kart J1 i J2. Chcemy zachować identyczne DT i różne DP. Wszystkie wartości mają być nieujemnymi liczbami całkowitymi, dowolnie wybranymi w tej grze. 

E1. Skonstruuj J1 z DT=2 i DP=0, jawnie podając cztery liczby wejściowe. Następnie zaproponuj J2 z DT=2 i DP=−3, zachowując odpowiednie ID.
E2. Utwórz kopię J2a, która od J2 różni się wspólnym dodaniem 4 do obu t. Sprawdź, czy obie różnice pozostają niezmienione. Następnie utwórz alternatywną kopię J2b, zmieniając tylko pR, aby DP wynosiło +3.
E3. Wymyśl jeszcze jedną kartę, dla której zachowamy DP, lecz nie możemy obliczyć DT. Podaj brakujące pole w t oraz wartości obu p. Uzasadnij, jakie informacje odbiorca może wykorzystać, a których nie powinien dopowiadać.
E4. Przygotuj tekstowy podpis pod planszą: jakie są dwie porównywane różnice, co może pozostać wspólne, co się różnić i czego nie ustalimy z tych liczb. Dołącz tabelę lub listę odpowiednią dla odbiorcy niekorzystającego z animacji. Podpis musi podkreślać brak rzeczywistego zastosowania diagnostycznego.

## 📚 Źródła i materiały uzupełniające

- [OpenStax – Psychologia, 5.4 Słuch](https://openstax.org/books/psychologia-polska/pages/5-4-sluch), PL, otwarty podręcznik; ogólne pojęcia dwóch wskazówek.
- [OpenStax – Introduction to Behavioral Neuroscience, 7.3 How Does the Brain Process Acoustic Information?](https://openstax.org/books/introduction-behavioral-neuroscience/pages/7-3-how-does-the-brain-process-acoustic-information), EN, podręcznik, kontekst różnych źródeł informacji.
- [MIT OpenCourseWare – Sound localization 1: Psychophysics and neural circuits](https://www.youtube.com/watch?v=Z937cqa--P8), EN, 28.10.2014, Chris Brown, wykład, deklarowana w opisie licencja CC BY-NC-SA.
- [MIT OpenCourseWare – Auditory cortex 1: Physiology and sound localization](https://www.youtube.com/watch?v=A0KpTR_Ujks), EN, 28.10.2014, Chris Brown, drugi wykład uzupełniający.
- [Universitat Politècnica de València – Location in the horizontal plane (I)](https://www.youtube.com/watch?v=SZV9wL1aTA8), EN, Hiszpania, ok. 2015, wykład akademicki o pojęciu wskazówki czasowej. Nie odtwarzamy prezentowanych bodźców lub doświadczeń.

Materiały są odsyłaczami do nauki teorii, a nie instrukcją badania. Linki i metadane sprawdzono 27.12.2026; filmów nie odtwarzano w tym przebiegu, praw ponownego użycia nie potwierdzono. Nie skopiowano muzyki, dźwięków ani chronionych grafik. Oryginalna infografika i animacja bez dźwięku mają pełny odpowiednik tekstowy. Ponieważ w strukturze kursu brak zweryfikowanego zgodnego pakietu H5P, dołączono [nieoperacyjną specyfikację](3_7_praktyka_dwie_wskazowki_storyboard.md), a nie gotowy plik H5P. Nie potwierdzono importu lub renderu Moodle.

Następnie otwórz [klucz](3_7_praktyka_dwie_wskazowki_klucz.md) i [samosprawdzenie](3_7_praktyka_dwie_wskazowki_samosprawdzenie.md).
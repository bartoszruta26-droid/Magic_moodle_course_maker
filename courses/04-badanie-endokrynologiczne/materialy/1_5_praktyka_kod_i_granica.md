# 🧩 1.5 — Liczba, zaokrąglenie i znacznik granicy zapisu

**Praktyka formująca, nieoceniana.** Cel: odróżnić dokładny zapis fikcyjnej liczby od zaokrąglonego zapisu oraz znacznika informującego jedynie o granicy przedziału. Uzasadnij, jakie wartości wejściowe są zgodne z każdym zapisem i kiedy nie można odtworzyć pełnej liczby.

Powiązanie z tematem: wprowadzenie do metod diagnostycznych wymaga krytycznego czytania formatu informacji i rozróżnienia liczby prezentowanej od tego, co wiadomo o jej pochodzeniu. W tej lekcji nie analizujemy rzeczywistych raportów ani oznaczeń medycznych. Wszystkie dane są wymyślonymi kartami papierowej drukarni. Liczby nie mają jednostek fizycznych i nie odpowiadają hormonom, normom, stężeniom, pomiarom, warunkom oznaczeń lub progom klinicznym. Nie wykonujemy badań, nie weryfikujemy urządzeń, nie podejmujemy decyzji dotyczących osoby. Nie wykorzystujemy tej gry jako instrukcji opracowywania raportu medycznego.

## 📖 Trzy rodzaje zapisu

Międzynarodowy słownik metrologii JCGM/BIPM rozróżnia wskazanie i wielkość mierzoną oraz pojęcia dotyczące zakresu wskazań. Wskazanie może mieć postać liczby, oznaczenia lub kodu. Nie należy bezrefleksyjnie utożsamiać wszystkich zapisów liczbowych. W matematyce funkcja przypisuje każdemu wejściu jedno wyjście, ale relacja odwrotna nie musi być jednoznaczna: kilka różnych wejść może prowadzić do tego samego wyniku. Te dwa ogólne pojęcia pomagają dostrzec, że wygląd napisu nie przesądza, jaka informacja została zachowana.

W fikcyjnej drukarni katalog zawiera wyłącznie całkowite kody od 0 do 20 włącznie. Są to numery napisane na kartach, nie miary. Wersja dokładna E drukuje ten sam kod. Wersja Q grupuje kody po trzy, drukując najmniejszą liczbę w grupie. Wersja C drukuje pełny kod tylko w określonym zamkniętym zakresie umownym; poza nim umieszcza jawny znacznik. Wszystkie trzy instrukcje są arbitralnymi zasadami papierowej gry.

| instrukcja | reguła dla kodów 0…20 | przykłady |
|---|---|---|
| E | wydruk wartości wejścia x | 4→4, 17→17 |
| Q | grupy 0–2→0, 3–5→3, 6–8→6, 9–11→9, 12–14→12, 15–17→15, 18–20→18 | 4→3, 17→15 |
| C | 0–3→„<4”, 4–14→dokładny kod, 15–20→„>14” | 2→<4, 17→>14 |
| ? | brak informacji o określonym polu | nie jest zerem ani znacznikiem granicy |

Q nie jest standardowym zaokrąglaniem do najbliższej liczby, lecz specjalnie zdefiniowanym zaokrąglaniem w dół do początku trójki. Nie należy zastępować tej instrukcji szkolną regułą zaokrąglania. Daną wejściową 4 można przypisać do grupy 3–5, drukując 3. Z samej etykiety Q=3 wynika zbiór możliwości {3,4,5}, a nie dokładne 3. W instrukcji C zapis „>14” jest znacznikiem, a nie dokładną liczbą 14 lub 15. Ograniczony zbiór gry pozwala wypisać zgodne wejścia 15…20; poza zakresem gry nie przyjmujemy żadnych dodatkowych założeń.

Ważne jest również odróżnienie pustego pola od ograniczonej informacji. Znacznik >14 zawiera konkretną relację i pozwala wykluczyć kody 0…14. Znak zapytania przy wydruku nie dostarcza tej relacji. Brak wersji instrukcji może sprawić, że ten sam napis ma inne znaczenie w kilku katalogach. Sposób zapisu i numer reguły są zatem częścią informacji.

![Infografika: dokładny wydruk E, grupowany Q, znacznik C oraz odwrotne zbiory zgodnych kodów.](1_5_praktyka_kod_i_granica.svg)

```mermaid
flowchart TD
 A["Kod x z katalogu 0…20"] --> B["Reguła E, Q albo C"]
 B --> D["Wydruk: liczba lub jawny znacznik"]
 D --> F{"Czy znamy regułę?"}
 F -->|Tak| G["Zbiór zgodnych wartości wejścia"]
 F -->|Nie| H["Zbiór możliwych par: reguła, kod"]
 G --> I["Nie wymuszaj jednej liczby bez podstawy"]
 H --> I
```

Alternatywa: najpierw kod i instrukcja, potem wydruk. Z wydruku oraz znanej reguły odtwarzamy zbiór zgodnych kodów, który może zawierać więcej niż jeden element. Gdy nie znamy reguły, opisujemy możliwe pary kodu i instrukcji. Nie uzupełniamy brakującej informacji domysłem.

## 🔍 Przykład rozwiązany krok po kroku

Cztery karty drukarni mają ID K1, K2, K3, K4 i wejścia odpowiednio 2, 5, 14 i 18. Powstają trzy katalogi E, Q i C.

| ID | wejście | E | Q | C |
|---|---:|---|---|---|
| K1 | 2 | 2 | 0 | <4 |
| K2 | 5 | 5 | 3 | 5 |
| K3 | 14 | 14 | 12 | 14 |
| K4 | 18 | 18 | 18 | >14 |

Krok 1. Sprawdzamy każdy wiersz z osobna. W E wpis 14 odtwarza kod 14, natomiast w Q 12 reprezentuje trzy kody 12,13,14. W C zarówno 14 jako dokładna liczba, jak i >14 jako znacznik, mają inne znaczenie; nie wolno podmienić jednego drugim.

Krok 2. Zakrywamy kolumnę wejścia K4. Z E=18 wyprowadzamy {18}; z Q=18 wyprowadzamy {18,19,20}; z C=>14 wyprowadzamy {15,16,17,18,19,20}. Trzy wyniki dotyczą tej samej karty, ale dostarczają różnego zakresu informacji. Wspólna część zbiorów wynosi {18}. Ten wniosek jest prawdziwy przy jawnym założeniu, że wszystkie trzy wydruki pochodzą z identycznego wejścia i ID.

Krok 3. Jeżeli otrzymaliśmy wyłącznie Q=18 i C=>14 bez E, wspólna część nadal zawiera trzy kody 18,19,20. Znacznik C nie dostarcza nowego zawężenia w tej konkretnej kombinacji. Nie można liczyć liczby dokumentów jako liczby niezależnych potwierdzeń określonej wartości.

Krok 4. Inny dokument ma Q=12 oraz C=13. Wspólna część {12,13,14} oraz {13} wynosi {13}. W tej zamkniętej grze można odtworzyć jedną wartość dzięki dokładnemu C. Gdyby jednak były to wydruki dwóch różnych kart, nie można byłoby użyć przecięcia zbiorów. Najpierw należy potwierdzić identyfikator wejścia.

Krok 5. Zapisujemy ograniczenie: na podstawie różnych formatów można odtworzyć pewną informację tylko wtedy, gdy ich instrukcje, pochodzenie i powiązanie z tym samym wejściem są znane. W świecie rzeczywistym sama arytmetyka gry nie wystarcza do interpretacji pomiarów, ich niepewności ani decyzji dotyczącej człowieka.

## 📝 Pracownia pięciu stacji 

Korzystaj wyłącznie z poniższych tabel i instrukcji E/Q/C, bez dodatkowych danych. W każdej stacji przygotuj cztery odpowiedzi. Zawsze oznaczaj, czy dana liczba jest znana jako dokładne wejście, wyprowadzona jako możliwość, czy stanowi zaokrąglony lub ograniczony wydruk. Jeśli dwa wyniki mają być porównane, zachowaj ich ID i regułę. Odpowiedź tekstowa jest równoważna rysunkowi. Po własnej próbie przejdź do klucza.

### A. Dokładna liczba i grupa

W redakcji A istnieje sześć kart A1…A6, których kody wejścia to 0, 3, 4, 11, 15, 20. 

A1. Uzupełnij tabelę trzech wydruków E, Q i C dla każdego ID. Zapisz znacznik granicy dosłownie, nie jako wartość liczbową.
A2. Dla każdej z sześciu kart ustal, w których formatach wydruk sam pozwala jednoznacznie odtworzyć wejście. Dla Q wypisz zbiór odwrotny, nawet jeśli wydruk jest taki sam jak kod.
A3. Porównaj A1 i A2 w C: czy te same znaczniki pozwalają stwierdzić, który kod jest większy? W tym podpunkcie nie korzystaj z informacji o wejściach, ale jedynie z C i znanej reguły.
A4. Ktoś napisał „A5 i A6 mają >14, więc ich kody wynoszą 15”. Zbuduj przynajmniej dwa różne pełne rekordy zgodne z tym znacznikiem i popraw komunikat tak, aby pozostawić jawne ograniczenie zamiast jednej liczby.

### B. Rola wersji formularza

| ID | wydruk | instrukcja |
|---|---|---|
| B1 | 6 | E |
| B2 | 6 | Q |
| B3 | 6 | C |
| B4 | 0 | ? |
| B5 | >14 | ? |
| B6 | 7 | Q |

B1. Dla B1–B3 wypisz zbiory zgodnych wejść. Wyjaśnij różnicę między tym samym napisem a tą samą informacją. Nie wykorzystuj samego wyglądu liczby jako dowodu jej dokładności.
B2. Dla B4 wypisz wszystkie pary (instrukcja, wejście), zgodne z wydrukiem 0. Wyklucz C za pomocą jego tabeli.
B3. Dla B5 ustal możliwą instrukcję i wszystkie wejścia, przy założeniu, że dozwolono wyłącznie trzy znane wersje. Wskaż, czy można wnioskować o dokładnym wejściu.
B4. Rozpoznaj sprzeczność B6. Dlaczego Q nie może drukować 7? Zaproponuj dwie hipotezy wyjaśniające różnicę bez nadpisywania pierwotnego dokumentu. Wskaż, których niezależnych danych potrzebujesz.

### C. Dwa wycinki jednej informacji

C1 ma Q=3 i C=<4. C2 ma Q=12 i C=13. C3 ma Q=15 i C=>14. C4 ma Q=9 i C=<4. Dla tej stacji zakładamy, że oba wydruki pod danym ID dotyczą dokładnie tego samego kodu wejścia.

C1. Dla każdego ID wypisz osobno dwa zbiory rozwiązań i ich część wspólną. Zastosuj pełne zbiory z reguł Q/C, nie skracaj ich do środkowej liczby.
C2. Wskaż, gdzie drugie źródło zawęża zbiór z Q do jednej wartości, gdzie go nie zawęża, a gdzie powstaje sprzeczność. Podaj konkretne liczby jako dowód.
C3. W C4 zaproponuj dwie zależne od zmiany jednego pola hipotezy naprawy. Uzasadnij, że nie wolno wybrać jednej bez dodatkowej informacji z pierwotnej księgi lub dokumentacji reguły.
C4. Opracuj zwięzły opis warunku, przy którym przecięcie zbiorów ma sens: wymień identyfikator wejścia, wersję reguły i to, czy oba wydruki odnoszą się do tego samego wpisu. 

### D. Co da się porównać, a co pozostaje nieokreślone

W fikcyjnym archiwum istnieją dokumenty D1: Q=9; D2: Q=12; D3: C=>14; D4: E=16; D5: C=<4; D6: ?. Każdy dotyczy innej karty.

D1. Wypisz zbiory możliwych kodów. Porównaj D1 i D2: czy każda możliwość pierwszego jest mniejsza od każdej możliwości drugiego? Podaj skrajne elementy obu zbiorów.
D2. Porównaj D3 i D4. Zaproponuj trzy zgodne komplety wejść dla tych dwóch ID: D3 mniejsze od D4, równe D4 i większe od D4. 
D3. Porównaj D5 i D6. Czy można wywnioskować, że D5 jest mniejszy, ponieważ D6 ma nieznany wydruk? Uzasadnij, tworząc dwa dopuszczalne komplety wartości.
D4. Przygotuj komunikat dla czytelnika o różnicy między przedziałem możliwych kodów a pojedynczym kodem. Nie obliczaj średniej zbioru jako rzekomego odczytu. Wyjaśnij, dlaczego w tym zamkniętym modelu ograniczenie zbioru nie jest wyznaczeniem prawdopodobieństwa każdej możliwości.

### E. Nowy katalog i kolejność przekształceń

Wprowadzamy nową umowną regułę P: dodaje 1 do kodu w dziedzinie 0…19, jej wynik należy do 1…20. Nadal porównujemy wyłącznie papierowy format. Rozważ kolejność P→Q oraz Q→P, stosowaną do kodów 2, 5, 8, 11. Wszystkie kody mieszczą się w wymaganej dziedzinie obu przekształceń. 

E1. Oblicz wyniki P→Q dla czterech kodów; podaj wartość pośrednią i końcową w osobnych kolumnach. 
E2. Oblicz wyniki Q→P. Porównaj każdy końcowy zapis z E1 i wyjaśnij, czy zmiana kolejności daje ten sam rezultat.
E3. Nowy wydruk wynosi 6 i pochodzi z P→Q. Wypisz wszystkie zgodne wejścia w zakresie 0…19. Następnie oceń, czy ten sam wydruk można uzyskać przez Q→P w tej dziedzinie. Nie utożsamiaj dwóch złożeń na podstawie podobnych nazw.
E4. Zaprojektuj podpis pod przykładem: jaka jest dziedzina, jaka kolejność reguł, jaki zbiór możliwych wejść odpowiada etykiecie 6, co pozostaje nieznane. Dodaj zdanie o ograniczeniu gry, w szczególności że nie jest sposobem rekonstrukcji ani korekty rzeczywistych badań.

## 📚 Źródła i materiały uzupełniające

- [JCGM/BIPM, VIM3 – Indication](https://jcgm.bipm.org/vim/en/4.1.html), EN oraz [Measuring interval](https://jcgm.bipm.org/vim/en/4.7.html), EN; słownik metrologiczny, jedynie rozróżnienie pojęć. Nie wyprowadzamy z niego instrukcji pomiarowej.
- [OpenStax – College Algebra 2e, Inverse Functions](https://openstax.org/books/college-algebra-2e/pages/3-7-inverse-functions), EN, podręcznik otwarty; ogólna relacja funkcji i odwrotności.
- [Pi-stacja Matematyka, Monotoniczność funkcji](https://www.youtube.com/watch?v=TQQu1H-7c_A), PL, ok. 2025, film pojęciowy; opis ogranicza ponowne użycie elementów, tylko link.
- [Khan Academy, Rounding whole numbers example 1](https://www.youtube.com/watch?v=_qzs1zozTBo), EN, 30.07.2010, materiał edukacyjny. Stosuje inną regułę niż nasze Q; obejrzenie ma pomóc odróżnić konwencje, nie kopiować wyników.
- [Česká televize, Zaokrouhlování](https://edu.ceskatelevize.cz/video/3655-zaokrouhlovani), CZ, film szkolny o zaokrąglaniu, data niepotwierdzona; odróżnij standardową regułę od grupowania w naszym modelu.

Linki i metadane sprawdzono 27.12.2026; pełne filmy nieodtwarzane, prawa ponownego użycia niepotwierdzone. Nie skopiowano żadnych grafik ani nagrań. Autorska infografika i H5P (cztery punkty odkrywania, cztery fazy, własny GIF, trzy pytania i feedback) posiadają pełny odpowiednik tekstowy. Nie potwierdzono renderu lub importu w Moodle. Przed wykorzystaniem w nauczaniu wymagana recenzja dydaktyczna.

Po pracy otwórz [klucz](1_5_praktyka_kod_i_granica_klucz.md), a następnie [samosprawdzenie](1_5_praktyka_kod_i_granica_samosprawdzenie.md).
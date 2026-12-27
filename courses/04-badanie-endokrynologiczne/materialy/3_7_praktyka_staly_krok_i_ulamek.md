# 3.7 — Praktyka formująca: stały krok czy stały ułamek w regule papierowej?

**Powiązanie:** [3.7 temat kursu](../3_7_badanie_konczyn.md), samodzielna praktyka nieoceniana. Cel jest wyłącznie matematyczny: porównanie dwóch konkurencyjnych przepisów na oznaczenie zmiany w katalogu kart. Nie badamy człowieka, kończyn, odczuć, percepcji, zdolności rozróżniania bodźców ani urządzenia; nie wykonujemy żadnych rzeczywistych testów. Wszystkie liczby są umownymi punktami drukowanymi na fikcyjnych kartach, nie parametrami klinicznymi, progami czułości, ekspozycjami ani sygnałami medycznymi. Nie wolno ich interpretować w takich kategoriach. Termin „ułamek” ma tu znaczenie wyłącznie matematyczne.

## 🔍 Teoria: warunek zapisu a wielkość zmiany

Karta ma wpisaną dodatnią liczbę A i liczbę B nie mniejszą od A. Nie jest to wartość żadnej rzeczywistej wielkości fizycznej. Katalog określa różnicę D=B−A i może oznaczyć kartę symbolem T (warunek spełniony) albo N (warunek niespełniony). T nie oznacza poprawności, zdrowia, wykrycia bodźca ani bezpieczeństwa. Jest wyłącznie literą przypisaną według ustalonego przepisu na liczbach. W zadaniu chcemy rozróżnić dwa przepisy, a nie ustalić normę dla żadnego realnego obiektu.

Pierwsza reguła S (stały krok) wymaga D≥c, przy czym c jest wymyśloną dodatnią stałą. Druga reguła U (stały ułamek) wymaga D≥kA, gdzie k jest dodatnią wymyśloną stałą. Przy A>0 druga nierówność jest równoważna D/A≥k. W obu przypadkach równość z granicą jest włączona do T; gdyby w legendzie zamiast ≥ zapisano >, odpowiedzi na kartach leżących dokładnie na granicy mogłyby się zmienić. Nie zmieniamy tej definicji między wierszami.

Wzór proportionalnego kroku jest matematycznie podobny do formy ułamka Webera, opisywanej w psychofizyce, gdzie stosunek wielkości przyrostu do podstawy może być przy pewnych założeniach przybliżony stałą. Nie wyprowadzamy z tego modelu żadnej funkcji percepcji, nie wykorzystujemy realnych wartości ułamka Webera, nie testujemy ludzi i nie traktujemy takiego przybliżenia jako uniwersalnego prawa. Literatura rozróżnia prawo Webera od prawa Fechnera i od innych hipotez o sposobie opisywania doznań. Nasze T i N są tylko deterministycznymi kategoriami wpisów. Nie mówią o zjawisku psychologicznym: podobna postać algebraiczna nie oznacza równoważności dziedziny.

Przy regule S najmniejsza wymagana różnica na karcie nie zależy od A. Przy U najmniejsza różnica jest proporcjonalna do A. Jeżeli wybierzemy c=4 i k=1/4, dla A=16 obie reguły wymagają D≥4. Przy A=8 reguła U wymaga D≥2, a S nadal D≥4. Przy A=32 reguła U wymaga D≥8. Widać, że istnieją takie podstawy i różnice, przy których obie reguły dają identyczną etykietę oraz takie, przy których się rozchodzą. Wspólna zgodność w jednym punkcie nie identyfikuje przepisu. Kluczowe jest dobranie papierowych kart po obu stronach wspólnej podstawy lub przynajmniej znalezienie jednego wiersza, w którym ich przewidywania są przeciwne.

Ustalmy, że A i D mogą być dodatnimi liczbami całkowitymi, jeśli dana stacja tak mówi. Przepis U może dawać wartość kA niecałkowitą. Wtedy najmniejsza dopuszczalna całkowita D spełniająca warunek jest sufitem z kA, czyli najmniejszą całkowitą liczbą nie mniejszą od kA. To nie jest zaokrąglenie do najbliższej liczby: jeśli kA=2,25, D=2 nie spełnia nierówności, choć 2 leży bliżej 2,25 niż 3. Dyskretny minimalny krok zależy od alfabetu dostępnych D. Wspólny wydrukowany krok 3 dla kilku podstaw może być zgodny z różnymi ciągłymi regułami, dlatego do wnioskowania potrzebna jest jawna domena. Mówimy o granicy przepisu na karcie, nigdy o fizjologicznej lub klinicznej granicy.

Zestaw zapisów T/N bez znajomości przepisu pozwala wyznaczyć ograniczenia parametru. Przy S etykieta T oznacza c≤D, etykieta N oznacza c>D. Przy U etykieta T oznacza k≤D/A, N oznacza k>D/A. W kilku kartach nakładamy te warunki: największe D oznaczone N jest dolną otwartą granicą dla c, najmniejsze D oznaczone T górną domkniętą. Analogicznie stosujemy udziały D/A dla k. Brak etykiety nie jest zapisem N i nie wnosi tej nierówności. Gdy dolna otwarta granica jest co najmniej tak duża jak górna domknięta, nie istnieje wspólna stała danego typu zgodna z całym katalogiem. Nie wynika z tego, który wpis jest błędny, ani że inny przepis automatycznie jest prawdziwy. Możliwa jest odmienna wersja reguły, inna domena lub niepełne dane o podstawach.

## 🧩 Rozwiązany przykład W

Dwie hipotetyczne reguły S i U mają wspólną kartę odniesienia A=16, D=4. S używa c=4, U używa k=1/4. W tabeli dodajemy inne przygotowane wcześniej karty, bez zmieniania reguł.

| Karta | A | B | D | S | U |
|---|---:|---:|---:|---|---|
| W1 | 16 | 20 | 4 | T | T |
| W2 | 8 | 11 | 3 | N | T |
| W3 | 32 | 36 | 4 | T | N |
| W4 | 12 | 14 | 2 | N | N |

W1: w obu modelach wymagana różnica wynosi 4. Na podstawie samego W1 z etykietą T nie można wybrać między modelami. W2: S wymaga 4, U wymaga 2; 3 jest mniejsze od 4, większe od 2, więc odpowiedzi są przeciwne. W3: S wymaga 4, U wymaga 8; różnica 4 wystarcza jedynie dla S. W4: S wymaga 4 i U wymaga 3; 2 nie wystarcza żadnej regule. Wartość D, jej iloraz względem A i etykieta to trzy różne informacje.

Gdyby katalog odnotował dla W2 T, a dla W3 N, zawęzilibyśmy model na podstawie dwóch przeciwstawnych przewidywań. Nie jest to jednak dowód, że w ogóle istnieje tylko jeden przepis. Na przykład reguła trzeciego typu D≥(A/8+1) także może w wielu wierszach zgadzać się z U. Jej granice wynoszą przy A=8:2, przy A=16:3, przy A=32:5. Dla W1 z D=4 daje T, W2 z D=3 daje T, W3 z D=4 daje N, W4 z D=2 daje N. Zatem wszystkie cztery karty w tabeli zachowują zgodność z U i z tym trzecim przepisem, mimo odmiennych granic. Wniosek musi wskazać zbiór rozpatrywanych reguł oraz ograniczenie identyfikacji.

![Cztery plansze: przy 8 reguła U wymaga 2 a S4; przy 16 obie 4; przy 32 U8 a S4; brak etykiety nie pozwala dodać nierówności](3_7_praktyka_staly_krok_i_ulamek.svg)

Alternatywa: A podstawa8, granice S4 i U2; B podstawa16, obie 4; C podstawa32, S4 i U8; D katalog zawiera znak zapytania zamiast T lub N, więc nie dodajemy warunku na c ani k.

```mermaid
flowchart TD
    A["📝 Karta A i B, zdefiniuj D"] --> B["Reguła S: stałe c"]
    A --> C["Reguła U: stałe k razy A"]
    B --> D["Przewidywana etykieta S"]
    C --> E["Przewidywana etykieta U"]
    D --> F{"Czy przewidywania są różne?"}
    E --> F
    F -->|Tak| G["Karta rozróżnia tę parę reguł"]
    F -->|Nie| H["Jedna karta nie rozstrzyga"]
```

Alternatywa: porównaj D osobno z obiema granicami, zachowaj przewidywane etykiety i sprawdź, czy dana karta rozróżnia określoną parę przepisów. Nie twierdź, że wyczerpano wszystkie możliwe modele.

## ✍️ Cztery stacje praktyczne

Przy każdej stacji przygotuj tabelę, obliczenia oraz krótką notatkę o ograniczeniu wnioskowania. Nie wykonuj rzeczywistych testów i nie odtwarzaj przykładów empirycznych z materiałów źródłowych.

### A — rozbieżności na różnych podstawach

Użyj S z c=6 i U z k=1/4.

| Karta | A | B |
|---|---:|---:|
| A1 | 12 | 16 |
| A2 | 24 | 30 |
| A3 | 40 | 47 |
| A4 | 20 | 24 |
| A5 | 40 | 50 |

A.1. Dla wszystkich kart oblicz D, D/A, granice S i U oraz obie etykiety. Zwróć uwagę na wiersze z równością.

A.2. Wskaż kartę poniżej wspólnej podstawy, dla której U daje T a S N. Następnie kartę powyżej wspólnej podstawy, dla której S daje T a U N. Wyjaśnij różne kierunki rozbieżności bez odwoływania się do rzeczywistych wartości.

A.3. Znajdź podstawę A, przy której granice S i U są równe. Dla tej podstawy zaproponuj kartę z etykietą T w obu modelach i inną z N w obu. Wyjaśnij, dlaczego żadne z tych dwóch zdań nie rozstrzyga reguły w tym punkcie.

A.4. Dla podstawy 40 podaj wszystkie całkowite D, dla których S i U dają różne etykiety. Zapisz zakres z prawidłowym włączeniem lub wyłączeniem końców.

A.5. Powtórz A4 dla podstawy 12. Porównaj długość zakresu liczbowego oraz kierunek etykiet. Napisz, czy każda różnica względem wcześniejszej karty jest oznaką zmiany przepisu.

A.6. Przy zamianie przepisu z ≥ na > na której z A1–A5 zmieni się przewidywanie S albo U? Nie zmieniaj c,k ani danych. Wskaż wszystkie zmiany i rozdziel je dla obu reguł.

### B — dyskretne granice i drukowane kroki

Reguła U ma k=1/4, A należy do dodatnich liczb całkowitych, D może być tylko całkowite. Porównuj z S o c=3.

B.1. Dla A=9,10,11,12 i 13 wyznacz ciągłą granicę U oraz najmniejszy całkowity D oznaczany T. Porównaj te wartości z S.

B.2. Dla A=9 i D=2 zapisz wynik U. Pokaż, dlaczego zaokrąglenie granicy 2,25 do najbliższej liczby całkowitej zmieniałoby etykietę. Podaj poprawny najmniejszy D.

B.3. Dla A=13 porównaj D=3 i D=4. Czy S i U można rozróżnić na pierwszej z tych kart? A na drugiej? Uzasadnij przez obie nierówności.

B.4. Załóż teraz, że dopuszczalny alfabet D ma kroki co dwa (0,2,4,6...). Oblicz minimalny dopuszczalny D dla podstaw A=9 oraz A=13 w obu regułach. Wyjaśnij, dlaczego ta zmiana domeny może usunąć rozbieżność obserwowaną przy D=3.

B.5. Przywróć całkowite kroki co jeden. Wskaż zestaw co najmniej trzech kolejnych A, dla których minimalny całkowity D reguły U pozostaje identyczny. Porównaj z przepisaną ciągłą granicą. Czy identyczny wydrukowany krok dowodzi stałej ciągłej granicy?

B.6. Napisz krótkie streszczenie: jak różnią się granica ciągła, minimalny dopuszczalny krok i zaokrąglenie? Podaj konkretną kartę, dla której niepoprawne zaokrąglenie zmieni etykietę.

### C — odtwarzanie ograniczeń, a nie zgadywanie parametru

| Karta | A | D | Etykieta |
|---|---:|---:|---|
| C1 | 8 | 2 | T |
| C2 | 16 | 3 | N |
| C3 | 16 | 4 | T |
| C4 | 24 | 5 | N |
| C5 | 24 | 6 | T |

C.1. Z każdej karty wyprowadź ograniczenie dla c, gdy nieznana reguła jest S. Oblicz część wspólną warunków. Jeżeli jest pusta, wskaż dwa konkretne wiersze, które już powodują sprzeczność.

C.2. Wyprowadź ograniczenia dla k przy U. Oblicz ich część wspólną z poprawnym uwzględnieniem końców. Czy wartość k=1/4 jest zgodna? Czy k=1/5?

C.3. Zaproponuj inną wartość k niż 1/4 zgodną z całym katalogiem. Oblicz etykietę dodatkowej papierowej karty A=40, D=9 dla tej wartości i dla k=1/4.

C.4. Przyjmij trzeci model V o granicy A/8+1. Oblicz jego etykiety dla wszystkich C1–C5. Czy zgodność z W pociąga za sobą zgodność z C? Który wiersz rozróżnia V od U z k=1/4?

C.5. Zmień wyłącznie etykietę C5 na znak ? (nieznana). Oblicz na nowo ograniczenia dla k. Porównaj poprzedni i nowy przedział. Wskaż, czy brak etykiety w tym konkretnym wierszu zmienia górną granicę i dlaczego.

C.6. Dodaj kartę A=20, D=4 z etykietą T. Sprawdź wspólny warunek dla k. Jeżeli nie istnieje, opisz dokładnie sprzeczne ograniczenia, bez przypisywania przyczyny dowolnemu wpisowi.

### D — zmiana odniesienia i wersji słownika

Źródłowa karta D0 ma A=16, B=20 i wynik T w obu regułach c=4 i k=1/4.

D.1. Pomnóż A oraz B przez 2 w nowej jednostce zapisu, zachowując c=4 i k=1/4 dosłownie. Oblicz etykiety obu reguł. Czy otrzymany wynik dowodzi zachowania całego przepisu S?

D.2. Powtórz D1, ale w nowej jednostce przelicz również c na 8. Wyjaśnij, jaka transformacja zachowuje warunek S dla wszystkich kart, nie tylko D0.

D.3. Dodaj 10 do A i B (zmieniamy punkt zerowy słownika, nie wielkość różnicy). Oblicz etykiety dla niezmienionych parametrów S i U. Wskaż, dlaczego reguła ilorazowa wymaga zachowania właściwego punktu odniesienia.

D.4. Porównaj dwie hipotetyczne karty zapisane tylko jako D=4, bez A. Czy można wyznaczyć ich etykietę w S? Czy w U? Podaj dwa możliwe A dające różne odpowiedzi U przy takim D.

D.5. Zapisz odwrotną kolejność D0: A=20, B=16. W przyjętej domenie B≥A nie jest to dozwolona karta. Zaproponuj jawnie nową definicję różnicy bez znaku, gdyby interesowało nas porównanie symetryczne, lecz pokaż, że podstawa A nadal wpływa na iloraz. Nie nazywaj nowej konwencji dawnym przepisem bez oznaczenia.

D.6. Zredaguj metadane papierowej tabeli: identyfikator, źródłowe A,B, wersja legendy, domena D, znak nierówności, parametr i etykieta. Wskaż, które informacje pozwalają odtworzyć etykietę, a które zapobiegają fałszywemu porównaniu różnych słowników.

## 📱 Interaktywny odpowiednik

[Pakiet H5P](../h5p/3_7_praktyka_staly_krok_i_ulamek.h5p) przewiduje cztery hotspoty, cztery fazy odkrywania plansz, czteroklatkową oryginalną animację GIF (1,8 sekundy na klatkę, bez pętli) i trzy pytania z feedbackiem. Pełny odpowiednik tekstowy dostępny jest wyżej i w kluczu. Zgodność potwierdzono statycznie, nie testowano renderu w Moodle.

## 📚 Źródła teoretyczne

- American Psychological Association, [Weber's law](https://dictionary.apa.org/webers-law), EN, terminologia; data aktualizacji niepotwierdzona.
- Daniel Algom, [The Weber-Fechner Law: A Misnomer That Persists But That Should Go Away](https://pubmed.ncbi.nlm.nih.gov/34242050/), 2021, Psychological Review, EN. Rozróżnienie formuł i ograniczeń.
- Rochester Institute of Technology, [Weber's Law](https://www.cis.rit.edu/people/faculty/montag/vandplite/pages/chap_3/ch3p1.html), EN, materiał akademicki, data publikacji niepotwierdzona; wykorzystywane wyłącznie rozumienie matematycznej formy.
- Khan Academy, [Weber's law and thresholds](https://www.khanacademy.org/test-prep/mcat/processing-the-environment/sensory-perception/v/webers-law-and-thresholds), EN, USA, data niepotwierdzona.
- David Devonis / Trevor Denton, ByPass Publishing, [Sensation & Perception: Weber's Law](https://www.youtube.com/watch?v=-1e0uIS5j2Q), EN, 2014-03-07.
- [La Ley de Weber: Así funciona tu percepción](https://www.youtube.com/watch?v=8513ZIWjnmQ), ES, pomocniczy materiał, 2025 wg metadanych, autor kanału i dokładna data niepotwierdzone.

Metadane sprawdzono 27.12.2026. Nie odtwarzano nagrań, nie pobierano chronionych fragmentów; licencje i regionalna dostępność odtwarzania niepotwierdzone. Nie wykonujemy żadnych doświadczeń przedstawianych w materiałach. Wszystkie ilustracje autorskie.

Po samodzielnej pracy przejdź do [klucza](3_7_praktyka_staly_krok_i_ulamek_klucz.md) i [samosprawdzenia](3_7_praktyka_staly_krok_i_ulamek_samosprawdzenie.gift).

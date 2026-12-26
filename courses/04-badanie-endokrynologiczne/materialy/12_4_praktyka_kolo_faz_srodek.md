# 12.4 | 🧩 Pracownia formująca: koło faz, odległość i środek kierunkowy

Materiał niezależny dla tematu 12.4 „Sen i rytmy okołodobowe” kursu badania endokrynologicznego, dotyczący wyłącznie matematycznego rozumowania o powtarzalnych fazach. Wszystkie przykłady to papierowe modele obrotowych dysków z fikcyjnej wystawy. Symbole nie oznaczają godzin rzeczywistego dnia, snu, wartości biologicznych ani parametrów klinicznych. Nie ma zaleceń dotyczących stylu życia, diagnoz, badań, leczenia ani interwencji. Nie wykonuje się żadnych obserwacji osób lub pomiarów urządzeń. Ćwiczenie formujące, nieoceniane, bez progu kwalifikacyjnego, do samodzielnej pracy.

**Czas:** 155 minut, w tym 115 minut praktyki. Materiały: papier, ołówek, koło z ośmioma ponumerowanymi pozycjami; dla osób preferujących tekst wystarczy tabela. Nie potrzebujesz oprogramowania. [Klucz](12_4_praktyka_kolo_faz_srodek_klucz.md) otwórz po własnym rozwiązaniu.

## 🎯 Cele

Uczestnik odróżnia liniową kolejność od położenia w cyklu, oblicza pozycję po przesunięciu, rozpoznaje niedookreślenie liczby pełnych obrotów. Umie rozróżnić odległość na krótszym łuku od kierunku ruchu i wskazać przypadek równej długości obu łuków. Potrafi wyznaczyć środkowy kierunek zbioru prostych położeń, określić przypadek znoszenia wektorów i odróżnić skupienie od samego kierunku. Zna znaczenie punktu odniesienia i rozpoznaje wpływ braku zapisu w cyklicznej serii. Rozumie, że matematyczny model wzoru nie upoważnia do twierdzeń o rzeczywistych rytmach osób.

## 📘 1. Cykl i pełny obrót

Przyjmijmy, że fikcyjne koło wystawy ma osiem równomiernie rozłożonych pozycji P0, P1, ..., P7. Po P7 następuje P0. Każdy krok naprzód oznacza ruch o jedno pole w ustalonym kierunku. Numery są etykietami położeń, a nie liniowym licznikiem wszystkich wykonanych kroków. Po jednym pełnym obrocie wracamy do tego samego oznaczenia, chociaż przemieściliśmy znacznik o osiem kroków. Jeżeli wystawa pokazuje tylko końcową pozycję, nie wiemy, czy znacznik pozostawał w miejscu, czy krążył i wrócił.

W zapisie matematycznym p oznacza numer pozycji, a k umowną liczbę kroków. Następna pozycja to reszta z dzielenia p+k przez osiem. Przyjmujemy reszty od 0 do 7. Dla p=7 i k=2 otrzymamy P1, ponieważ dziewięć daje resztę jeden. Dla p=0 i k=−1 otrzymamy P7. Możemy po prostu odejmować lub dodawać osiem, aż otrzymamy poprawną etykietę. W matematyce takie położenia opisuje arytmetyka modularna. W niniejszym modelu nie stosujemy jednostek czasu ani rzeczywistych cykli. Wszystkie liczby odnoszą się do kroków na dysku.

Rozróżniamy podpisaną zmianę na prostej i różnicę w cyklu. Położenia P7 i P1 są sąsiednie względem P0 (dwa kroki krótszym łukiem), chociaż bezwzględna różnica ich numerów wynosi sześć. Zapis „odległość=6” bez określenia sposobu liczenia jest zatem wieloznaczny: może być poprawny dla jednego modelu liniowego, lecz nie dla krótszego łuku na kole. Nie oznacza to, że każdy ruch pomiędzy nimi przebiegł krótszą drogą. Znacznik może wykonać pełny obrót, zawrócić, albo przejść dłuższym łukiem. Krótsza odległość jest własnością położeń, a przebyty tor jest własnością historii ruchu.

Dla dwóch położeń a,b przesunięcie w ustalonym kierunku na najbliższe wystąpienie b wynosi d=(b−a) modulo 8, czyli od 0 do 7. Najkrótsza odległość to mniejsza z liczb d oraz 8−d. Przy d=4 oba łuki są równie długie. Nie ma wtedy jednego krótkiego kierunku. Przy d=0 najkrótsza odległość wynosi zero. Nie jest to dowód, że w rzeczywistości żaden ruch nie nastąpił. Potrzebne byłyby pośrednie zapisy, kierunek oraz pełny licznik kroków, gdybyśmy chcieli odtworzyć historię.

## 📘 2. Środkowy kierunek i skupienie

Średnia arytmetyczna dwóch etykiet P7 i P1 dałaby 4, ale na kole obie są blisko P0, a nie P4. Zatem mechaniczne uśrednianie numerów nie zawsze przedstawia typowe położenie. Jednym ze sposobów podsumowania danych kierunkowych jest reprezentacja punktów jako wektorów jednostkowych na okręgu. Każdy punkt ma dwie współrzędne, opisujące poziomą i pionową składową od środka koła. Dodajemy składowe osobno, a potem rozpatrujemy kierunek wektora sumy. Podzielenie sumy przez liczbę punktów zmienia długość wektora, ale nie jego kierunek, jeśli suma jest niezerowa. Pozycja, ku której zwraca się taki wektor, jest środkiem kierunkowym w określonym sensie matematycznym. To inna statystyka niż średnia z numerów.

W zadaniach przyjmujemy P0 na prawo, P2 na górę, P4 na lewo, P6 na dół. Pozycje pośrednie mają symetryczne składowe ±s, gdzie s to pierwiastek z jednej drugiej, czyli około 0,707. Tabela umożliwia obliczenia bez znajomości trygonometrii.

| Pozycja | x | y |
|---|---:|---:|
| P0 | 1 | 0 |
| P1 | s | s |
| P2 | 0 | 1 |
| P3 | −s | s |
| P4 | −1 | 0 |
| P5 | −s | −s |
| P6 | 0 | −1 |
| P7 | s | −s |

Jeśli suma składowych wynosi (0,0), kierunek wektora sumy jest nieokreślony. Nie wolno traktować zera jako pozycji P0; to dwie zupełnie różne informacje. Wektory mogą się znosić przy wielu odmiennych rozkładach. Na przykład dwa przeciwległe punkty P0 i P4 dają sumę zerową. Tak samo cztery punkty P0, P2, P4, P6. W pierwszym przypadku rozkład ma dwie przeciwległe grupy, w drugim rozkłada się na cztery kierunki. Sam wynik zerowej sumy nie odtwarza rozkładu ani liczby obserwacji. Dlatego zawsze zachowujemy źródłową tabelę.

Długość wektora średniego pokazuje, w jakim stopniu punkty wskazują wspólny kierunek w tym modelu. Jeśli wszystkie pozycje są jednakowe, wektor średni ma długość jeden. Jeśli składowe znoszą się całkowicie, długość jest zerowa. Istnieją wartości pośrednie, lecz w tej pracowni nie wprowadzamy żadnych progów klasyfikacji ani decyzji. Kierunek i długość są odrębnymi informacjami. Przykładowo zbiór trzech P0 ma kierunek P0 i długość jeden, zaś P0, P2, P6 również ma kierunek P0, ale długość tylko jednej trzeciej. Ten sam kierunek nie oznacza identycznego skupienia ani identycznej historii.

![Koło ośmiu faz, dwa łuki, wektor średni i zerowa suma](../assets/12_4_praktyka_kolo_faz_srodek.svg)

Rysunek 1. Autorski schemat. Alternatywa: P7 i P1 znajdują się po dwóch stronach P0; odległość krótkim łukiem to dwa kroki, ich kierunki sumują się w stronę P0. P0 i P4 są przeciwległe, a ich wektory znoszą się.

```mermaid
flowchart LR
 A["Pozycje od P0 do P7"] --> B["Odległość krótszym łukiem"]
 A --> C["Wektory jednostkowe"]
 C --> D["Suma składowych"]
 D --> E{"Suma niezerowa?"}
 E -->|tak| F["Kierunek i długość"]
 E -->|nie| G["Kierunek nieokreślony"]
```

Alternatywa: pozycje można porównywać odległością lub rzutować na wektory. Dla sumy niezerowej rozpatrujemy kierunek i długość, dla sumy zerowej kierunku nie wyznaczamy.

## 🧩 Rozwiązany przykład

Na dwóch kartach wypisano P7 oraz P1. Dla ruchu naprzód od P7 do P1 różnica wynosi −6 modulo 8, czyli dwa; drugi łuk ma sześć kroków. Najkrótsza odległość wynosi dwa, ale nie wiadomo, ile kroków rzeczywiście wykonano. Wektory tych położeń to (s,−s) oraz (s,s), więc suma ma składowe (2s,0). Kierunek odpowiada P0. Wektor średni ma długość s (około 0,707). Średnia etykiet numerowych 4 jest odległa od obu punktów na kole. Ponieważ znamy tylko dwa położenia, nie wiemy, jaki był stan przed nimi, ile pełnych obrotów nastąpiło ani jaka była kolejność. Gdyby na kartach oznaczono P0 oraz P4, składowe znosiłyby się i kierunku nie dałoby się wyznaczyć. Nie należy go zastępować etykietą P2 otrzymaną z przypadkowej średniej numerów.

## 🛠️ Pracownia 1. Krok i odległość (20 minut)

| Para | Początek | Koniec |
|---|---|---|
| A | P7 | P2 |
| B | P1 | P6 |
| C | P2 | P6 |
| D | P5 | P5 |
| E | P0 | P7 |

1. Dla każdej pary oblicz przesunięcie w przyjętym kierunku (d), długość drugiego łuku (8−d) i najkrótszą odległość. Dla d=0 wyjaśnij różnicę między zerowym przesunięciem a pełnym obrotem.
2. Wskaż parę z równą długością łuków. Wyjaśnij, dlaczego w tej parze sam wybór najkrótszej odległości nie rozstrzyga kierunku.
3. Dla A i E podaj po dwie różne liczby kroków naprzód, które prowadzą do tego samego końca. Nie interpretuj ich jako zaobserwowanych zdarzeń.
4. Redaktor podał dla A różnicę bezwzględną etykiet równą pięć. Wyjaśnij, co matematycznie liczy to wyrażenie i dlaczego nie jest najkrótszą odległością.
5. Przygotuj krótkie objaśnienie dla czytelnika, który widzi wyłącznie tabelę, czym różnią się odległość, kierunek i liczba przebytych kroków.

## 🛠️ Pracownia 2. Środek kierunkowy (25 minut)

Zbiór K zawiera P7,P1. L: P0,P2,P6. M: P0,P4. N: P0,P0,P0. O: P2,P2,P6.

1. Oblicz średnią arytmetyczną numerów dla każdego zbioru. Porównaj ją z sumą wektorów i środkiem kierunkowym.
2. Dla L, M, N oraz O podaj sumę składowych x,y, a następnie wektor średni (dzieląc przez liczbę kart).
3. Wskaż, które zbiory mają ten sam kierunek, a różne długości wektora średniego. Wyjaśnij, dlaczego nie można na tej podstawie powiedzieć, że ich rozkłady są identyczne.
4. Który zbiór ma kierunek nieokreślony? Zbuduj drugi rozkład kart o zerowej sumie, lecz innej liczebności. Wyjaśnij, czego nie można ustalić ze wspólnej zerowej wartości.
5. Zapisz opis zbioru M bez podawania fikcyjnego kierunku zastępującego brak rozstrzygnięcia.

## 🛠️ Pracownia 3. Zmiana punktu odniesienia (25 minut)

Druga tarcza przypisuje starej P6 nową Q0. Każda kolejna pozycja naprzód zwiększa numer Q o jeden modulo 8. Kierunek i odstępy na geometrycznym kole pozostają takie same.

1. Przygotuj słownik P0–P7 na Q0–Q7. Odtwórz K i M z pracowni 2 w nowym kodowaniu.
2. Oblicz dla K najkrótszą odległość w obu kodowaniach. Wykaż, że zmiana nazwy początku nie zmieniła relacji geometrycznej. Podaj nową nazwę kierunku średniego.
3. Dla M wyznacz parę naprzeciwległą w drugim słowniku. Co stało się z przypadkiem nieokreślonej sumy?
4. Połącz dwa katalogi: stary zawiera P7 i P1, nowy Q0 i Q2. Przepisz wszystko do jednego słownika przed obliczeniem wektora średniego. Jeśli po przeliczeniu cztery pozycje nie rozkładają się symetrycznie, wykaż to liczbowo.
5. Opisz, dlaczego mechaniczne łączenie numerów z obu wersji mogłoby dać inny rozkład. Zapisz krótkie nagłówki umożliwiające rozróżnienie słowników, nie nadpisuj pierwotnych wartości.

## 🛠️ Pracownia 4. Próbkowanie papierowej sekwencji (25 minut)

Fikcyjna tarcza wykonuje osiem kolejnych kroków i ponownie wraca do P0. W tabeli X zapisano po jednym odczycie na każdy kolejny krok od t0 do t7: P0,P1,P2,P3,P4,P5,P6,P7. W tabeli Y pozostawiono jedynie pozycje z t0,t4: P0,P4. W tabeli Z zapisano t0,t1,t2 i t6: P0,P1,P2,P6. Nie są to dane czasowe osoby; t to indeks papierowej sekwencji.

1. Oblicz sumę wektorów w X, Y i Z. Porównaj kierunki oraz liczbę zachowanych pozycji.
2. Wyjaśnij, dlaczego dwie obserwacje z Y nie dają równie kompletnego opisu całego koła co osiem w X, nawet jeśli wektor sumy jest identyczny.
3. Sporządź alternatywną ośmiokartową historię zgodną z dwoma odczytami Y, ale o niezerowym wektorze sumy. Nie zakładaj w alternatywnej historii równego kroku pomiędzy kolejnymi indeksami: to właśnie dodatkowa reguła, której samo Y nie potwierdza.
4. W wersji V2 dodano odczyt t2=P2, nadal bez innych wpisów. Sprawdź, czy Twoja alternatywa pozostaje możliwa. Jeśli nie, zbuduj nową.
5. Wyjaśnij, jak możliwość odtworzenia pełnej sekwencji zależałaby od niezależnego potwierdzenia reguły jednego kroku naprzód między indeksami. Nie traktuj jej jako faktu w historii, w której mamy tylko Y.

## 🛠️ Pracownia 5. Recenzja komunikatu (20 minut)

Fikcyjny opis wystawy: „P7 i P1 dzieli sześć kroków, zatem są oddalone na kole. Średnio wskazują P4. Gdy dwa przeciwległe punkty mają średnią wektorową zero, ich kierunek to P0. Zbiory L i N mają ten sam kierunek, więc są identyczne. Odczyty t0 i t4 wystarczają do potwierdzenia pełnego obrotu”. Popraw pięć wniosków, odwołując się do konkretnych obliczeń oraz wskazując ich zakres. Następnie zaproponuj nową parę kart, która pokazuje, że odległość po kole i liniowa różnica etykiet nie są równoważne. Zaproponuj też parę przeciwległą o nieokreślonym kierunku średnim przy innym punkcie odniesienia.

Zbiorczy poprawiony komunikat powinien rozróżniać zaobserwowane pozycje, umowny słownik, regułę matematyczną, założenia dotyczące pełnej sekwencji i rzeczywiście uzasadniony wniosek. Nie przenosimy żadnego z wniosków na śledzenie snu, ocenę osoby czy decyzję medyczną.

## Źródła i multimedia

- [OpenStax, Contemporary Mathematics, 3.7 Clock Arithmetic](https://openstax.org/books/contemporary-mathematics/pages/3-7-clock-arithmetic), EN, podręcznik; arytmetyka modularna.
- [SciPy, Circular mean](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.circmean.html), EN, dokumentacja matematycznej definicji, a nie instrukcja używania oprogramowania. W zadaniu obliczamy ręcznie.
- [Socratica, Congruences & Modular Arithmetic](https://www.youtube.com/watch?v=5_tvw_3l-RI), Michael Harrison, USA/EN, 2024-02-06, wideo o klasach reszt.
- [Socratica, Modular Arithmetic in Mathematica & the Wolfram Language](https://www.youtube.com/watch?v=XlmApYr4FBQ), USA/EN, 2022-11-21, wideo dotyczące wizualizacji arytmetyki na kole; nie wykonujemy kodu.
- [Isibalo, Kongruence čísel](https://www.youtube.com/watch?v=KHRX5SwR4Eo), CZ, 2019-03-19, materiał wideo.
- [Isibalo, Tipy a triky (MAT – Modulární aritmetika)](https://www.youtube.com/watch?v=4vK9o21LYUA), CZ, 2019-03-22, materiał wideo; przykład obliczeń modularnych.
- [Khan Academy, Operator modulo](https://pl.khanacademy.org/computing/computer-science/cryptography/modarithmetic/e/modulo-operator), PL, interaktywne ćwiczenie, data publikacji niepodana.

Publiczne metadane i opisy zweryfikowano 26.12.2026. Nie potwierdzano odtworzenia nagrań ani licencji do ich kopiowania. Materiały jedynie linkujemy; grafika i ćwiczenia są autorskie. [Samosprawdzenie](12_4_praktyka_kolo_faz_srodek.gift) stanowi odrębny zestaw, bez importu do Moodle.

# 4.11 — Ćwiczenie formujące: orientacja zapisu, dopasowanie par i pozycja odniesienia

**Moduł 4, temat 4.11: diagnostyka onkologiczna w endokrynologii — badania genetyczne jako kontekst edukacyjny.** Samodzielna praktyka czytania orientacji i położenia symboli, nieoceniana, 60–80 min. Wszystkie paski zawierają fikcyjne papierowe znaki W,X,Y,Z, które nie są sekwencjami DNA, kodonami, rzeczywistymi wariantami, danymi osób lub materiałem do syntezy. Nie opisują żadnego genu ani organizmu, nie wykonujemy analizy biologicznej, nie interpretujemy ryzyka chorób ani wyników medycznych. Nie jest to instrukcja badania genetycznego. Materiał wymaga recenzji dydaktycznej i specjalistycznej przed użyciem w kursie.

## 🎯 Czemu kolejność i orientacja mają znaczenie?

Temat 4.11 obejmuje między innymi badania genetyczne w nowotworach endokrynnych. Żeby w ogóle zrozumieć język opisu sekwencji, trzeba umieć odróżniać odniesienie do pozycji, orientację zapisu i komplementarność. OpenStax w rozdziale dotyczącym kwasów nukleinowych opisuje komplementarne zasady oraz przeciwną orientację dwóch nici DNA. National Human Genome Research Institute wyjaśnia pojęcie pary zasad. Dokumentacja HGVS odnosi się do konieczności wskazania sekwencji odniesienia i konwencji jej zapisu. Te pojęcia stanowią ogólne tło. Nie wykorzystujemy standardów klinicznej oceny wariantów ani nie tworzymy rzeczywistych oznaczeń HGVS. Ćwiczenie polega wyłącznie na obracaniu na papierze abstrakcyjnych symboli, a nie na operacjach z DNA. Posługujemy się własnym alfabetem papierowym, nie alfabetem nukleotydów.

| Pole | Znaczenie w grze papierowej | Na co zwrócić uwagę? |
|---|---|---|
| O — orientacja | czytanie od wyznaczonego końca p do q | ta sama kartka może mieć odwróconą prezentację |
| P — parowanie | W↔X, Y↔Z, zgodnie z umową | zmiana symbolu to osobna operacja od odwrócenia |
| R — odniesienie | numer pozycji na wskazanym pasku | numer bez ID i kierunku jest niepełny |
| G — granica | nieczytelny znak lub brak etykiety | nie zastępuj nieznanego domysłem |

Symbole p i q są tu wyłącznie nazwami końców pasków. Umowa gry mówi, że symbole W i X tworzą parę, a Y i Z drugą parę. Jeśli zamieniamy W na X, zachowujemy położenie kolumny. Jeśli odwracamy orientację, zmieniamy kolejność czytania tych samych liter, nie same litery. Jeżeli wykonamy oba działania na papierowej reprezentacji, otrzymamy odwrócony zapis partnera. Te dwie operacje można rozróżnić i osobno sprawdzić. Nie są instrukcją wytwarzania materiału genetycznego ani techniką badania.

Identyfikator paska i długość są potrzebne, aby powiedzieć, że pozycja na jednym końcu odpowiada pewnej pozycji od drugiego końca. W pasku sześciopozycyjnym indeks 2 od p oznacza indeks 5 od q (6+1−2=5). Nie ma żadnego przeliczania pozycji rzeczywistego genu. W grze numer jest jedynie indeksem od wskazanego brzegu kartki. Zmiana numeru w innej orientacji nie oznacza samoczynnie zmiany treści.

Jeśli odczyt ma brakujące ID albo jeden znak nieczytelny, zapisz to jawnie. Równa długość pasków nie dowodzi ich identyczności. Dwa paski o tych samych symbolach, lecz innych etykietach mogą dotyczyć tego samego układu albo niezależnych kart, czego nie rozstrzygamy bez metadanych. W tym zadaniu zweryfikowany podpis jest częścią modelu, nie dodatkiem do wyniku.

![O/P/R/G: orientacja, parowanie, odniesienie i granica odczytu](../assets/4_11_praktyka_mapa_orientacji.svg)

[H5P: cztery pola O/P/R/G](../h5p/4_11_praktyka_mapa_orientacji.h5p) — cztery hotspoty, cztery fazy nawigacji z autorską animacją jednokrotną oraz trzy pytania z feedbackiem. Dostępny bez animacji odpowiednik stanowią tabela, przykład i klucz. Pakiet zapisano oraz sprawdzono statycznie, nie potwierdzono renderu ani importu do Moodle.

## ✍️ Przykład rozwiązany: partner a odwrócenie papierowego paska

Pasek A0 ma sześć kolumn. Przyjmujemy, że napis „p” stoi po lewej, a „q” po prawej. Zapis od p do q:

| kolumna od p | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| A0 | W | Y | Z | X | Y | W |
| partner w tej samej kolumnie | X | Z | Y | W | Z | X |

Pod symbolem W w kolumnie 1 partnerem jest X, pod Y w kolumnie 2 — Z, pod Z w kolumnie 3 — Y i tak dalej. Dolny pasek został umieszczony w przeciwnym kierunku względem górnego: jego własne p znajduje się po prawej, q po lewej. Dlatego jeśli czytamy partnera od jego własnego p do q, kolejność to **X Z W Y Z X**. Górny pasek od q do p brzmi **W Y X Z Y W**. To odwrócenie kolejności, bez zmiany tożsamości symboli. Rozróżnij te odczyty od poziomej listy partnerów w tej samej kolumnie: **X Z Y W Z X**.

```mermaid
flowchart TD
 A[A0: jawny pasek i etykieta p, q] --> B[O: ustal kierunek czytania]
 A --> C[P: dopasuj parę w tej samej kolumnie]
 B --> D[R: sprawdź indeks względem właściwego paska]
 C --> D
 D --> E[G: zapisz tylko potwierdzony odczyt]
```

Alternatywa: najpierw sprawdza się ID i położenie końców p/q. Paski można odczytać z przeciwnych końców, a partnerów przypisać w odpowiadających kolumnach. Indeks odnosi się do wybranego paska i jego końca. Nieczytelną literę pozostawia się jako niewiadomą.

W kolumnie 2 od p górnego paska jest Y. Na dolnym pasku bezpośrednio pod nim znajduje się Z. Dolny pasek ma własne p po prawej, więc ta kolumna jest jego pozycją 5 od p. Zmiana opisu „kolumna 2” na „pozycja 5 partnera” wynika ze sposobu indeksowania, nie z fizycznego przemieszczania znaku. Komunikat do autora ćwiczeń: „W A0 górna pozycja 2 od p ma symbol Y; jej papierowy partner Z znajduje się w tej samej kolumnie, w dolnej pozycji 5 od p”. Nie przenosimy tego opisu na rzeczywistą numerację nukleotydów.

## 🧩 Pięć stanowisk

### 1. Odwrócenie i parowanie jako osobne działania

Przepisz na papier trzy paski, z p po lewej i q po prawej:

| ID | odczyt p→q |
|---|---|
| B1 | W W X Y Z X |
| B2 | Y Z W X Z Y |
| B3 | X Y W Z W X |

Dla każdego z nich przygotuj odczyt od q do p, listę partnerów w tych samych kolumnach od lewej do prawej oraz odczyt partnera od jego własnego p (po prawej) do q (po lewej). Wpisz wyniki w tabelę czterech kolumn: ID, odwrócenie, partner, partner od własnego p. Podkreśl trzeci znak w B1 w pierwotnej orientacji i znajdź go na odwróconym zapisie. Wskaż odpowiadający mu symbol partnera i jego pozycję liczoną od własnego p.

Zastanów się, czy odwrócenie paska dwukrotnie prowadzi do oryginału. Czy dwukrotne przypisanie partnera w tej samej kolumnie również prowadzi do oryginału? Wskaż, która z tych operacji zmienia pozycję znaków w zapisie, a która zmienia same znaki. Jeśli w wyniku pojawia się inny znak niż W,X,Y,Z, sprawdź umowę gry. Nie używaj konwencji znaków z biologii; nasze symbole nie są nukleotydami.

### 2. Numer od jednego brzegu a numer od drugiego

Na fikcyjnym pasku C0 od p do q jest osiem kolumn:

| indeks | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| C0 | W | X | Y | W | Z | Z | X | Y |

Uzupełnij tabelę odwzorowań dla indeksów 1,3,5,8 od p: podaj indeks od q, symbol górnego paska oraz symbol partnera w tej samej kolumnie. Partner ma własne p po prawej. Zapisz odpowiadające mu indeksy od własnego p. Następnie narysuj strzałkę nad pierwszym paskiem i pod drugim, kierując je od ich odpowiednich p do q. Czy strzałki mają ten sam kierunek na kartce? Czy zapisując „pozycja 3” bez nazwania paska i końca, można jednoznacznie ustalić symbol?

Przygotuj drugą fikcyjną kopię C1 z tą samą treścią, lecz prezentowaną odwrotnie. Nie zmieniaj nazw końców względem treści. Który znak będzie pierwszy od lewej po odwróceniu prezentacji? Czy położenie p na kartce jest wtedy po lewej czy po prawej? Zapisz alternatywę tekstową dla czytelnika, który nie widzi Twojej strzałki.

### 3. Różnica zapisu bez automatycznego wniosku o zmianie

Na wystawie pojawiają się cztery kartki z sześcioma papierowymi znakami. Dwie należą do jednego ID, pozostałe są niezależnymi fikcyjnymi zapisami.

| karta | ID paska | sposób prezentacji | znaki od lewej do prawej |
|---|---|---|---|
| D1 | D0 | p po lewej | W Y X Z W Y |
| D2 | D0 | q po lewej | Y W Z X Y W |
| D3 | E0 | p po lewej | W Y X Z W X |
| D4 | F0 | p po lewej | X W Z Y X W |

Przepisz D2 w orientacji p→q i porównaj z D1 pozycja po pozycji. Czy surowe napisy od lewej są takie same? Czy po ujednoliceniu orientacji są takie same? Porównaj D3 z D1 w orientacji p→q: wskaż różniące się pozycje i znaki, bez nazywania ich wariantami biologicznymi. Czy D4 jest po prostu odwróconą prezentacją D1? Sprawdź obie listy na papierze. Nie zakładaj tożsamości obiektu na podstawie podobnej kompozycji znaków.

Po porównaniu napisz trzy oddzielne zdania dla D1/D2, D1/D3, D1/D4, zastrzegając, że dotyczy to jedynie zapisów fikcyjnej wystawy. Licz różne pozycje, nie osoby, jednostki biologiczne ani ryzyko. Żadna różnica nie pozwala wnioskować o chorobie czy funkcji znaku.

### 4. Brak etykiety i niewiadomy symbol

Na pasku E1 umieszczono p po lewej oraz sześć znaków W,X,?,Y,Z,X. Jego papierowy partner jest widoczny jako X,W,?,Z,Y,W od lewej do prawej; jego własne p po prawej. Wypisz pięć znanych par i wskaż brakującą kolumnę. Czy partner w nieczytelnej kolumnie daje podstawę do odtworzenia górnego znaku? Oblicz liczbę kolumn, w których parowanie można potwierdzić, i liczbę kolumn nieustalonych.

Następnie autor zadania podaje dodatkową kartę E2: potwierdza w dolnej kolumnie 3 znak Z. W ramach umowy parowania wyprowadź, jaki górny znak byłby jego papierowym partnerem. Odróżnij wyprowadzony symbol od bezpośrednio odczytanego symbolu. Czy możemy bez dodatkowego oglądu napisać, że górny napis stał się bezpośrednio czytelny? W tym modelu są to dwie różne kategorie wiedzy. W późniejszym E3 autor potwierdza niezależnie, że górna kolumna 3 to Y. Zaktualizuj opis liczby kolumn potwierdzonych obustronnie. Zadaj autorowi pytanie, które pozwoli ustalić, czy brak etykiety p wynika z uciętego rysunku, czy nie została nigdy zapisana. Nie wstawiaj domyślnego kierunku, gdy jest niewiadomy.

### 5. Odniesienie: ta sama liczba pozycji, inny pasek

W fikcyjnym zbiorze F1, F2 znajdują się dwa paski z różną długością, a w notatkach występuje identyczny napis „pozycja 3”. 

| ID | długość | orientacja prezentacji | od lewej |
|---|---:|---|---|
| F1 | 6 | p po lewej | W X Y Z W X |
| F2 | 8 | q po lewej | W Y X Z W Y Z X |

Przy F1 podaj symbol pozycji 3 od p i od q. Przy F2 określ pozycję 3 od p, uważając na orientację prezentacji, a następnie od q. Zapisz indeksy od lewej, które odpowiadają tym pozycjom. Ustal, czy obydwa symbole w notatkach oznaczają ten sam element papierowego zbioru. Nie da się utożsamić dwóch pasków tylko dlatego, że oba mają pozycję 3 w swojej notacji. Własny komunikat musi zawierać ID, kierunek oraz symbol, zamiast samotnej liczby.

W osobnej notatce do F2 występuje zapis „X na pozycji 6” bez kierunku. Sprawdź obie interpretacje; czy jedna jest zgodna z listą? Nie próbuj na tej podstawie samodzielnie wybierać prawdziwej intencji autora. Napisz pytanie: „Czy pozycja 6 jest liczona od p czy q?”. Na koniec skonstruuj własny neutralny pasek pięciopozycyjny z alfabetem W/X/Y/Z, odwróć samą prezentację i rozpisz trzy pary kolumn. Pokaż, że zmiana reprezentacji nie zmienia pierwotnej tożsamości kartki. Nie wprowadzaj rzeczywistych danych genetycznych.

## 🔗 Źródła i multimedia

- [OpenStax — Biology 2e, 3.5 Nucleic Acids](https://openstax.org/books/biology-2e/pages/3-5-nucleic-acids), EN, ogólne pojęcia komplementarności i antyrównoległości, bez wykonywania procesów biologicznych.
- [NHGRI — Base Pair](https://www.genome.gov/genetics-glossary/Base-Pair), EN, podstawowe pojęcie pary zasad, bez interpretacji wyników.
- [HGVS Nomenclature — Reference Sequences](https://hgvs-nomenclature.org/main/background/refseq/), EN, ogólne znaczenie wskazania sekwencji odniesienia i konwencji zapisu. Nie przenosimy fikcyjnych liter na ten standard, nie generujemy opisów rzeczywistych wariantów.
- [Khan Academy — Antiparallel structure of DNA strands](https://www.youtube.com/watch?v=0CQ5ls3Uc2Q), 2015, EN.
- [KhanAcademyEspañol — Antiparallel Structure of DNA Strands](https://www.youtube.com/watch?v=x4yC2cPsKSA), 06.12.2015, ES.
- [KhanAcademyRussian — Антипараллельность цепей ДНК](https://www.youtube.com/watch?v=rMvH6flFcBY), 12.04.2019, RU (dubbing).

Trzy filmy to materiały językowe jednego dostawcy edukacyjnego, nie trzy niezależne źródła wiedzy. Zweryfikowano metadane 26.12.2026, nie potwierdzono odtworzenia, kompletności napisów ani licencji do ponownego użycia nagrań. Podano jedynie linki; ilustracja i animacja w ćwiczeniu są oryginalne. Nie pobieramy nagrań ani sekwencji; całość można wykonać z opisem tekstowym. Nie używamy materiałów jako instrukcji biologicznej lub klinicznej.

Po wykonaniu stanowisk przejdź do [klucza](4_11_praktyka_orientacja_pary_odniesienie_klucz.md) i [samotestu](4_11_praktyka_orientacja_pary_odniesienie_samotest.md). Brak ocen, punktów i progu zaliczenia.

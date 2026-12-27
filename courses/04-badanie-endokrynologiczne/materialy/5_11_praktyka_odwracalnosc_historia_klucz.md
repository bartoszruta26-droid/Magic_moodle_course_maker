# 5.11. Klucz samokształceniowy — odwracalność i historia

Do materiału [praktyki](5_11_praktyka_odwracalnosc_historia.md). Wszystkie odpowiedzi dotyczą fikcyjnych liter na kartkach. Nie oceniamy rzeczywistych badań ani nie wprowadzamy zmian w dokumentacji. Rozwiązanie z innym sposobem zapisu jest dopuszczalne, jeśli zachowuje wszystkie umowne zasady. Porównaj przede wszystkim tok rozumowania, nie tempo wykonania.

## Stacja 1. Grupy sąsiadujące

| ID | R | Liczba par | Umowne pola | Odtworzenie |
|---|---|---:|---:|---|
| A1 | A6 B2 | 2 | 4 | AAAAAABB |
| A2 | A1 B1 A1 B1 A1 B1 A1 B1 | 8 | 16 | ABABABAB |
| A3 | A3 B3 C2 | 3 | 6 | AAABBBCC |
| A4 | A2 B2 A2 B2 | 4 | 8 | AABBAABB |

W pierwszej i trzeciej karcie zapis jest krótszy niż oryginalnych osiem pól; czwarta zajmuje tyle samo; druga zajmuje dwa razy tyle. Wszystkie cztery są odwracalne. Nie ma sprzeczności: ekonomia miejsca jest odrębną własnością od zachowania treści. Jeżeli w naszym modelu liczymy osiem par jako osiem pól, zapominamy, że każda para ma dwa składniki. Liczba grup i liczba pól to różne miary, które trzeba opisać.

Przykład własny: CCDAAAAA, zapis C2 D1 A5, trzy pary i sześć umownych pól, po odtworzeniu C,C,D,A,A,A,A,A. Inny poprawny przykład ma prawo używać odmiennych liter. Istotna jest liczba grup sąsiadujących i całkowita długość osiem. Gdy uczestnik zastosuje C2 A5 D1, odtworzy inny porządek; liczebności liter się zgadzają, ale nie zachował źródła.

Spis zlicza wszystkie wystąpienia danej litery, niezależnie od tego, czy litery leżą obok siebie. W A4 można więc podać A4 B4 jako spis. Jednak odczytanie tych dwóch grup jako zapisu odwracalnego da AAAABBBB, nie AABBAABB. Błąd wynika z niejawnej zmiany umowy, a nie z zastosowania samoistnie złej metody. Obie metody mają inne cele i należy odróżniać ich opisy.

## Stacja 2. Uproszczone kategorie

| Karta | Źródło | Po zamianie A/B na X | X | C | A | B |
|---|---|---|---:|---:|---:|---:|
| B1 | AABCCB | XXXCCX | 4 | 2 | 2 | 2 |
| B2 | BBACCA | XXXCCX | 4 | 2 | 2 | 2 |
| B3 | ABACCB | XXXCCX | 4 | 2 | 2 | 2 |

Wszystkie uproszczone ciągi są dokładnie identyczne. W źródłach w tym szczególnym zestawie również liczebności A i B są równe, ale ich kolejność jest inna. Dostęp do uproszczonej karty nie pozwala stwierdzić, że liczebności A i B są równe. To przypadkowa własność wybranych trzech źródeł, której nie zawiera sam ciąg XXXCCX. Kto odpowiada „po dwa A i B, bo tak było w trzech źródłach”, korzysta z dodatkowej wiedzy. Właściwe pytanie dotyczy informacji dostępnej wyłącznie w obecnym zapisie.

Długość sześć jest znana. Liczba C wynosi dwa, ponieważ reguła pozostawia C bez zmiany. Liczba A może przyjąć od zera do czterech w różnych dopuszczalnych źródłach. Jeśli dodatkowo znamy rzeczywiste źródło, możemy odczytać dokładną liczbę; bez niego nie wpisujemy arbitralnej wartości. Zamiana każdego X na A da AAACCA. To jedna możliwa karta, ale nie udowodnione źródło.

Dwa inne przykłady to AAACCB i BBBCCA. Oba zawierają cztery znaki z grupy A/B na pozycjach pierwszej, drugiej, trzeciej oraz szóstej. Każda z nich ma niezależnie dwa warianty, zatem 2×2×2×2=16 możliwych źródeł zgodnych z regułą. To liczba możliwości matematycznych, a nie inwentarz archiwum. Nie można z niej wyprowadzić częstości występowania którejkolwiek rzeczywistej karty. Nie znamy także rozkładu prawdopodobieństwa: niezależność wyboru w konstrukcji kombinatorycznej nie oznacza, że wszystkie warianty powstają równie często.

## Stacja 3. Odwracalność zależy od pary kart

C1 jest bezpośrednio określonym źródłem modelu. C2 zachowuje je w formie grup; C1 odtwarzamy wprost jako A,A,B,B,C,C. C3 powstała po odtworzeniu C2 i połączeniu A/B w X. Jej treść nie wskazuje już, gdzie dokładnie znajdowały się A i B. C4 zachowuje bieżącą treść C3, ale nadal nie zawiera rozróżnienia dawnej karty C1. C5 posiada ten sam jawny ciąg znaków co C4. Możemy, przy znanej umowie grupowej, rozwinąć go do XXXXCC, lecz wejście i faktyczne działanie nie zostały udokumentowane. Nie można więc stwierdzić, czy to rzeczywiście potomna karta C3, czy obiekt powstały inaczej.

| Karta | Odtworzenie bezpośredniej podstawy | Historia |
|---|---|---|
| C1 | nie dotyczy wcześniejszego źródła w modelu | pierwotna |
| C2 | tak, C1 | zachowana treść |
| C3 | nie z samego uproszczonego ciągu | połączenie A/B |
| C4 | tak, C3 | wcześniejsze połączenie A/B pozostaje faktem |
| C5 | brak podstaw do stwierdzenia pochodzenia | nieudokumentowana |

Przy dostępie do C1 lub C2 możemy poznać pierwotny ciąg AABBCC. To korzystanie z odrębnie zachowanego źródła. Nie jest to dowód, że C4 zawierała tę informację samodzielnie. Tę różnicę łatwo przeoczyć, jeżeli archiwista jednocześnie ogląda kilka kart i bezwiednie przenosi wiedzę z jednej do drugiej. Dlatego nazywamy źródło każdego twierdzenia.

Przykładowy wpis o C4: „Z grupowego zapisu X4 C2 można odtworzyć bezpośrednią kartę C3; rozróżnienia A/B utracone wcześniej, przy utworzeniu C3, wymagają odrębnego źródła”. O C5: „Treść ma postać X4 C2, lecz brak zapisu podstawy i potwierdzonego działania; proszę ustalić pochodzenie”. Nie wpisujemy „brak zmian” ani „zrobiono z C3” na podstawie podobieństwa treści.

## Stacja 4. Spis a kolejność

D1 AABBCD, D2 ABCABD i D3 DCBBAA zawierają dwa A, dwa B, jedno C i jedno D. Spis jest wspólny dla wszystkich trzech. Nie utrwalił kolejności. Dla D2 rzeczywisty zapis grup sąsiadujących to A1 B1 C1 A1 B1 D1. Zapis A2 B2 C1 D1 miałby przy umowie grupowej inne znaczenie i dawałby D1, nie D2.

| Pytanie | Spis | D1 | D2 | D3 |
|---|---|---|---|---|
| Ile B? | 2 | 2 | 2 | 2 |
| Pierwszy znak? | nieznany | A | A | D |
| Czy dwa B są obok siebie? | nie rozstrzyga | tak | nie | tak |

Kiedy odbiorca pyta o długość lub liczbę wybranych liter, spis może być całkowicie wystarczający. Jeśli zapyta o układ sąsiedztw, nie ma podstawy do odpowiedzi. Przy tym samym spisie D2 i D3 różnią się pod względem sąsiedztwa. Informacja o kolejności nie znika tylko dlatego, że liczby w tabeli wyglądają poprawnie: po prostu nie została w niej zapisana. Odpowiedź „nie rozstrzyga” jest w tych warunkach rzetelna, a nie błędem uczestnika.

## Stacja 5. Kompletność katalogu

W pierwszym raporcie M występuje dla E1,E2,E3,E5 = 4/6, R dla E1,E2,E4,E5 = 4/6, T dla E1,E2,E3,E4 = 4/6. Wszystkie trzy pola mają jednocześnie E1 i E2, a więc 2/6 = około 33,3%. Łącznie 12 z 18 pól zawiera informacje, czyli około 66,7%. Jest to inna miara niż odsetek kart w pełni uzupełnionych.

W drugim raporcie M ma dodatkowo E4 (5/6), R dodatkowo E3 (5/6), T pozostaje 4/6. Łącznie 14/18, około 77,8%. Pełne karty E1,E2,E3,E4: 4/6 = około 66,7%. Takie dane mówią wyłącznie o pokryciu informacją. Nie znamy jeszcze jakości, prawdziwości ani kompletnej treści historii w poszczególnych polach. Odpowiedź na pytanie o pierwotny ciąg wymaga wystarczających danych. Stacja C pokazała, że pełny rejestr działań może prawidłowo dokumentować utratę rozróżnień bez ich przywrócenia.

Zapytanie E5: „Podstawa i metoda są odnotowane, ale nie ma dostępu do treści; proszę ustalić, czy jest zachowana odrębnie”. E6: „W katalogu nie wpisano podstawy, metody ani dostępności treści; status tych pól pozostaje do ustalenia”. Podsumowanie: „Uzupełniono dwa pola, a w pełni opisane karty wzrosły z dwóch do czterech; to nie jest potwierdzenie odtworzenia dawnych treści”. W praktyce edukacyjnej warto pozostawić oba raporty, aby było widać zakres korekty.

## 🧭 Samoocena bez punktów

| Umiejętność | Jeszcze ćwiczę | Potrafię samodzielnie |
|---|---|---|
| Odwracalny zapis | mylę spis z grupą znaków | odtwarzam wszystkie pozycje |
| Długość reprezentacji | utożsamiam skrót z odwracalnością | wyjaśniam dwie różne cechy |
| Uproszczenie | odgaduję utracone znaki | wskazuję zakres nieoznaczoności |
| Historia | podobne treści uznaję za wspólne pochodzenie | nazywam podstawę albo jej brak |
| Kompletność | liczę pola jak pełne karty | porównuję oba mianowniki |

Wybierz jedną umiejętność do powtórzenia i stwórz własną neutralną kartę z trzema literami. Przepisz ją odwracalnie i upraszczająco; poproś drugą osobę, aby na podstawie opisu wskazała, co jest nadal możliwe do odczytu. Nie wymaga to żadnych danych z prawdziwego archiwum ani wglądu w cudze pliki. Celem jest precyzyjny język o ograniczeniach informacji, nie ocena kompetencji zawodowych.

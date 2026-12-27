# 5.1 — Papierowy kod drukarski: grupowanie znaków, pozycja odniesienia i wersja słownika

🧩 Czteroletni kurs naturopaty, rok I, semestr I, moduł 5 „Genetyka, epigenetyka i biologia molekularna”. **Samodzielny pakiet formujący, nieoceniany.** Powiązanie edukacyjne: zrozumienie, że w opisie informacji sekwencyjnej kolejność znaków, granice jednostek odczytu, reguła przypisania znaczenia i wersja reprezentacji są odrębnymi elementami. W pojęciach biologii molekularnej kodon oznacza trójkę nukleotydów, a ramka odczytu określa grupowanie kolejnych trójek. W niniejszym materiale nie używamy alfabetu nukleotydów, żadnej rzeczywistej ani wymyślonej sekwencji biologicznej, tabeli kodonów, danych genetycznych, instrukcji laboratoryjnych lub modyfikacji biologicznej. Wszystkie liczby i symbole poniżej to fikcyjny alfabet drukarski służący oznaczaniu katalogu obrazków. Nie ustalamy skutków biologicznych, diagnozy, leczenia, procedur ani progów. Nie należy przenosić reguł gry na genomy lub ludzi.

Czas orientacyjny 155 minut, w tym 115 minut pięciu samodzielnych pracowni. Nie potrzeba żadnego sprzętu poza papierem i ołówkiem. Rysunki, tabele oraz H5P mają równoważne tekstowe odpowiedniki. Samoocena ma charakter informacyjny bez progu i zaliczenia.

## Cele kształcenia

- Rozróżniać samą listę znaków, jej podział na jednostki i słownik przypisujący jednostkom umowne nazwy.
- Zapisywać jawnie pozycję początku i kierunek czytania, bez utożsamiania zmiany reprezentacji ze zmianą zawartości.
- Porównywać skutki podmiany pojedynczego znaku, dołożenia znaku oraz dołożenia całej jednostki w papierowym kodzie, zachowując pozycje odniesienia.
- Rozpoznawać, czy jednakowe nazwy w dwóch wersjach słownika wynikają z identycznych jednostek, czy z kilku dopuszczalnych zapisów dających jedną nazwę.
- Odróżniać wniosek warunkowy przy niepełnym zapisie od faktu potwierdzonego oraz wskazywać, kiedy odtworzenie ciągu jest niemożliwe.

## 📘 Teoria: znak nie jest tym samym co jego znaczenie

Wymyślona pracownia plastyczna opisuje serię drukowanych emblematów znakami 1,2,3. Instrukcja mówi, że kolejno po trzy znaki tworzą jednostkę kodu. Każda jednostka może otrzymać nazwę obrazka, zgodnie ze słownikiem. Nie jest to kod komputerowy ani genetyczny, tylko papierowa zabawa, której reguły są całkowicie dowolne. Zapis 123231312 można podzielić na jednostki 123|231|312, ale jeśli odczyt rozpoczyna się od drugiej pozycji, podział będzie 232|313|12. Ostatnie „12” nie tworzy pełnej jednostki. Bez podanego początku i długości jednostki nie wiemy, która interpretacja grupowania jest właściwa.

W biologii słownik NHGRI oraz podręcznik OpenStax wyjaśniają pojęcie kodonu i ramki odczytu. Ogólna obserwacja, iż podział tekstu na trójki ma znaczenie, jest wystarczająca dla celów tego zadania. Nie stosujemy biologicznych kodów ani zasad translacji, nie uczymy sekwencjonowania lub projektowania zmian genomowych. Papierowy słownik nie ma żadnego odpowiednika w materiale genetycznym i służy wyłącznie czytaniu struktury tekstu.

Pierwsza warstwa to **znaki źródłowe**: ciąg cyfr na kartce, zapisany w ustalonej kolejności. Każda cyfra ma pozycję, a pozycje numerujemy od 1. Druga to **grupowanie**: początek odczytu i długość jednostki określają, w jaki sposób znaki przypisują się do bloków. Trzecia to **słownik**: dokładnie podany zestaw przypisań bloków do umownych obrazków. Czwarta to **rezultat reprezentacji**: lista obrazków otrzymana przez zastąpienie każdej pełnej jednostki jej nazwą według wybranej wersji słownika. Niepełny blok oznaczamy jawnie jako niepełny, a pełny blok nieobecny w słowniku jako „brak przypisania”. To dwa odrębne przypadki. 

### Słownik wersji D1

| Jednostka drukarska | Nazwa obrazka D1 |
|---|---|
| 111 | Słońce |
| 112 | Słońce |
| 121 | Fala |
| 123 | Fala |
| 211 | Liść |
| 213 | Liść |
| 231 | Góra |
| 312 | Góra |
| 321 | Koło |
| 333 | Koło |

Wszystkie inne pełne jednostki są nieopisane w słowniku D1. Zapisane przypisania wybrano arbitralnie; nie odnoszą się do żadnej biologii. Każda opisana jednostka ma dokładnie jedną nazwę w D1, jednak niektóre pary jednostek otrzymują tę samą nazwę. Z faktu, że wynik brzmi „Słońce”, nie można ustalić, czy źródłem było 111 czy 112. Kierunek jednostka→nazwa jest jednoznaczny dla opisanych jednostek, kierunek nazwa→jednostka nie jest. W matematyce nazywa się to mapowaniem wielu elementów na jeden wynik. Używamy tej obserwacji do zrozumienia, dlaczego samo porównywanie nazw nie wystarcza do ustalenia identyczności źródłowego zapisu.

Brak przypisania w D1 nie jest nazwą nowego obrazka. Oznacza, że w dostarczonym fragmencie słownika nie ma opisu danej pełnej jednostki. Nie wprowadzamy na tej podstawie kolejnych reguł. W przypadku niepełnej jednostki nie próbujemy natomiast stosować słownika pełnych trójek. Odróżnienie obu sytuacji pozwala uniknąć powstawania zmyślonych odpowiedzi. Jeśli w źródłowym napisie mamy symbol ?, musi być jasne, czy jest to literalny znak w alfabecie, czy zapis brakującej informacji. W naszej grze ? zawsze oznacza nieznaną cyfrę spośród 1,2,3, nie czwartą cyfrę. 

### Zmiana tekstu a zmiana podziału

Podmiana cyfry na tej samej pozycji zachowuje długość tekstu i położenie kolejnych granic, ale może zmienić przypisanie nazwy dla określonego bloku. Dwie różne jednostki mogą jednak mieć tę samą nazwę. Wstawienie pojedynczego znaku przed jakimś blokiem zmienia położenie dalszych znaków względem pierwotnego początku. Jeśli nadal grupujemy od tego samego pierwszego znaku, dalsze granice nie muszą odpowiadać tym samym jednostkom jak wcześniej. Wstawienie pełnych trzech znaków na istniejącej granicy może dodać jeden nowy blok i zachować kolejne pierwotne jednostki. Każda z tych operacji dotyczy tylko fikcyjnego napisu drukarskiego. Nie ustalamy skutków zmian biologicznych. Nie wszystkie dalsze nazwy muszą się zmienić, nawet gdy podział jest inny, ponieważ część słownika ma powtarzające się nazwy.

Zależność grupowania od punktu odniesienia dotyczy także reprezentacji. Jeśli zmieniamy oznaczenie pierwszej pozycji na zero, ale czytamy nadal te same znaki i granice, nie zmieniamy samej treści. Jeżeli zmieniamy faktyczne miejsce rozpoczęcia odczytu, otrzymujemy nowe grupowanie. Rozróżnienie między zmianą identyfikatora pozycji a zmianą rzeczywistego początku jest jednym z podstawowych celów tego ćwiczenia. 

![Cztery warstwy papierowego odczytu: znaki, granice, słownik i nazwa](../assets/5_1_praktyka_granice_slownik_odczyt.svg)

*Diagram własny: ciąg 111123231; trzy bloki 111|123|231; słownik D1 daje Słońce|Fala|Góra. Odczyt od drugiej pozycji daje 111|232|31. Ostatnie dwie cyfry to blok niepełny. Grafika przedstawia wyłącznie podział od pierwszej pozycji.*

```mermaid
flowchart TD
 A[🗂️ Ciąg cyfr] --> B[📏 Początek i granice]
 B --> C[🧩 Pełne jednostki]
 C --> D[📖 Wersja słownika D1]
 D --> E[🖼️ Lista obrazków]
 C --> F[? Brak przypisania lub niepełny blok]
 E --> G[📝 Opis źródła i ograniczeń]
 F --> G
```

Alternatywa: najpierw zachowaj tekst cyfr, ustal rzeczywisty początek odczytu, podziel na pełne trójki, użyj właściwego słownika, zapisz nazwy oraz odrębnie oznacz brak przypisania i niepełny blok. 

## Rozwiązany przykład

Ciąg drukarski P = 111123231, początek od pierwszej pozycji. Trzy jednostki 111|123|231 dają według D1 Słońce|Fala|Góra. Po podmianie ostatniej cyfry pierwszej jednostki z 1 na 2 otrzymujemy 112|123|231. Pierwsza jednostka się zmieniła, ale jej nazwa w D1 nadal jest Słońce. Lista nazw nie zmieniła się. Nie wynika z tego, że zapisy źródłowe są identyczne.

Kiedy zamiast podmiany po pierwszym bloku wstawimy pojedynczą cyfrę 2, ciąg będzie 1112123231, podział 111|212|323|1. Dwie pełne jednostki 212 i 323 nie mają przypisania w D1. Ostatnia cyfra jest niepełnym blokiem. To nie są trzy identyczne przypadki „nie wiadomo”. Pełna nieopisana jednostka jest znana jako konkretna trójka, lecz słownik nie nadaje jej nazwy; ostatni fragment ma długość jeden i nie podlega tej regule.

Gdy wstawimy cały blok 213 po pierwszej jednostce, podział da 111|213|123|231. Lista nazw Słońce|Liść|Fala|Góra jest obszerniejsza o jedną nazwę, a trzy pierwotne bloki zachowują kolejność. Wyniki opisują wyłącznie regułę drukarską.

## 🛠️ Pracownia 1. Trzy początki tej samej taśmy (20 minut)

Taśma X to 123211312333. Numeruj znaki od 1 do 12. Napisz pod nią trzy wiersze grupowania, pierwszy od pozycji 1, drugi od pozycji 2, trzeci od pozycji 3. Zapisz pozostałe niepełne fragmenty. Dla każdej pełnej jednostki znajdź przypisanie D1 albo oznacz „brak przypisania”. Podaj liczbę pełnych jednostek i jednostek opisanych w słowniku osobno. 

Porównaj początek od pozycji 1 z sytuacją, w której ten sam znak otrzyma numer 0 zamiast 1, a pozostałe numery zmniejszą się o jeden. Czy jednostki ulegają zmianie, jeżeli czytamy nadal od tego samego fizycznego znaku na papierze? Zapisz trzy przykładowe granice według obu numeracji. 

Na zakończenie odpowiedz, czy zmiana listy nazw w wierszach zaczynających się od pozycji 2 albo 3 dowodzi zmiany znaków źródłowych. Wskaż dokładny element reguły, który się zmienił. Zaproponuj krótki podpis dla każdego wiersza zawierający początek, wersję słownika D1 i liczbę niepełnych bloków na końcu.

## Pracownia 2. Trzy operacje na jednej taśmie (25 minut)

Początkowy ciąg Y = 112121213321, od pierwszej pozycji i z D1. Zapisz cztery bloki, znajdź ich nazwy. Następnie każdą z poniższych operacji rozpatruj osobno względem początkowej taśmy:

- podmiana cyfry z 2 na 1 na pozycji 3;
- dołożenie cyfry 3 pomiędzy pozycjami 3 i 4;
- dołożenie całej jednostki 231 pomiędzy pozycjami 3 i 4.

W każdym przypadku wpisz cały zmieniony ciąg, długość, podział od pierwszej pozycji, listę nazw oraz ewentualne braki i niepełny blok. Porównaj końcową część ciągów. Wskaż, które pierwotne znaki zachowały kolejność, ale mogą zmienić miejsce w blokach. Uzasadnij, dlaczego przy podmianie jednej cyfry granice nie zmieniają się, a przy dołożeniu całej jednostki na granicy dalsze bloki zachowują strukturę. 

Wymyśl własną podmianę jednej cyfry w pełnym bloku z D1, która zmieni nazwę obrazka na inną opisaną w D1. Następnie podaj odrębny przykład podmiany prowadzącej do jednostki nieopisanej. Wyraźnie zaznacz, że są to operacje na cyfrze w napisie drukarskim, nie zmiany w rzeczywistych materiałach biologicznych.

## Pracownia 3. Dwa ciągi, ta sama lista obrazków (25 minut)

W katalogu znajduje się tylko lista nazw: Słońce | Fala | Liść | Góra. Wersja słownika D1 jest podana i wiemy, że każdy blok przypisuje dokładnie jedną nazwę, nie ma niepełnych bloków. Wyznacz liczbę różnych ciągów drukarskich zgodnych z odczytem. Możesz skonstruować tabelę dwuwariantowych opcji dla każdego bloku. Wypisz co najmniej cztery konkretne pełne ciągi, które różnią się na różnych pozycjach, ale dają tę samą listę.

Teraz dostajesz informację o pierwszym bloku: jego ostatnia cyfra to 2. W drugim bloku ostatnia cyfra to 3. Trzeci blok ma nadal jedną z dwóch możliwych jednostek, czwarty także. Ile pełnych ciągów pozostaje zgodnych? Czy informacja o liczbie obrazków ustala długość tekstu w danym modelu? Czy ustala sam tekst? Rozdziel liczebność opcji od ich konkretnych zapisów.

Następnie spróbuj odtworzyć ciąg, jeśli znasz tylko ostatnią nazwę „Góra” i nie podano długości taśmy. Wskaż, jakie ograniczenie przepada względem zadania pierwotnego. Zapisz zdanie wyjaśniające różnicę między tożsamością listy nazw i tożsamością ciągu.

## Pracownia 4. Nieznana cyfra, możliwe przypisania (25 minut)

Mamy trzy pełne bloki tekstu w formie: 11? | 2?1 | ?12. Znak ? oznacza zawsze dokładnie jedną nieustaloną cyfrę 1, 2 albo 3. Dla każdego bloku wypisz trzy możliwe uzupełnienia. Ustal, które są opisane w D1 i jakie otrzymują nazwy. Osobno zaznacz możliwość „pełna jednostka bez przypisania”. Nie zakładaj, że wszystkie kombinacje mają równą szansę; nie podano żadnego rozkładu.

Ile łącznie pełnych ciągów można uzyskać bez dodatkowych ograniczeń? Ile z nich składa się wyłącznie z jednostek opisanych w D1? Przedstaw argument poprzez pomnożenie liczby niezależnych wyborów dla każdej pozycji. Podaj przykładową listę trzech nazw, która może wyniknąć ze zgodnych opisanych jednostek, oraz taką, która nie ma żadnego dopuszczalnego ciągu.

W drugiej kopercie dodatkowo zapisano, że pierwszy obrazek jest Słońcem, drugi Górą, trzeci również Górą, a słownik nie zmienił się. Wyznacz wszystkie zgodne pełne uzupełnienia. Czy można odzyskać każdą cyfrę ? jednoznacznie? Podaj konkretnie, które jednostki nadal nie są ustalone. Zapisz wynik jako ograniczenie warunkowe, zależne od poprawności dodatkowej kartki.

## Pracownia 5. Zmiana słownika i komunikat o wersji (20 minut)

Utworzono D2, w którym zmieniono wyłącznie dwie reguły: 112 otrzymuje nazwę Koło zamiast Słońce; 312 otrzymuje nazwę Liść zamiast Góra. Wszystkie pozostałe wpisy są takie same jak w D1. Dla tekstu Z=112123312321, od pierwszej pozycji, utwórz dwie listy nazw, według D1 i D2. Sprawdź, czy zmieniły się bloki i ich liczba.

Teraz masz nową taśmę Z2=111123231321. Przy tym samym D2 oblicz jej nazwy. Porównaj wynik z poprzednim odczytem Z w D1. Czy identyczność listy nazw pomiędzy dwiema wersjami słownika daje dowód identyczności taśmy? Napisz trzy zdania: co zmieniło się w regule, co zmieniło się w źródłowej taśmie, co pozostało takie samo na poziomie nazw. 

Na koniec przygotuj notatkę edukacyjną w około 70 słowach: „Ten sam ciąg, różne początki, różne konteksty słownika”. Powinna wyjaśnić znaczenie odrębności warstw, zaznaczyć że pracujemy na papierowych cyfrach i nie daje to żadnego wniosku o sekwencji biologicznej, genetycznej funkcji lub zdrowiu człowieka.

## 🎬 Materiały uzupełniające

- [NHGRI: Open Reading Frame](https://www.genome.gov/genetics-glossary/Open-Reading-Frame), EN, oficjalny słownik pojęć, dla ogólnej definicji ramki odczytu.
- [OpenStax Biology 2e: The Genetic Code](https://openstax.org/books/biology-2e/pages/15-1-the-genetic-code), EN, podręcznik; wyłącznie pojęcie kodonu oraz grupowania.
- [Khan Academy: The Genetic Code](https://www.youtube.com/watch?v=DvgHLz7aoSg), EN, USA, 2013, dokładny dzień niepotwierdzony.
- [Biologiczny Jednorożec: P3-02 Kod genetyczny](https://www.youtube.com/watch?v=5aoo6xbF7h8), PL, 24.09.2023, edukacja szkolna.
- [Eduard Kejnovský: Genetický kód (Tajemství genů 8)](https://www.youtube.com/watch?v=SvhDj02KdhY), CZ, 20.07.2022, ogólna edukacja biologiczna.

Metadane sprawdzono 27.12.2026, bez odtwarzania i bez kopiowania nagrań lub rycin. Licencje filmów niepotwierdzone; wyłącznie publiczne linki. Nie wykorzystujemy opisów rzeczywistych sekwencji ani technik biologicznych.

[Klucz i samoocena](5_1_praktyka_granice_slownik_odczyt_klucz.md) • [12 pytań samosprawdzenia](5_1_praktyka_granice_slownik_odczyt.gift) • [H5P cztery warstwy odczytu](../h5p/5_1_praktyka_cztery_warstwy_odczytu.h5p).
Cztery hotspoty, cztery fazy przewijane, opcjonalna krótka jednokrotna animacja i trzy pytania ze sprzężeniem zwrotnym. Tekst i klucz są pełną alternatywą bez grafiki ani myszy. Weryfikacja statyczna pakietu, bez importu do Moodle i bez potwierdzenia renderu. Materiał do recenzji dydaktycznej.

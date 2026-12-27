# 📡 12.7 — Mapa odwracalna, skrót i utracona informacja

## Status i zakres

Ćwiczenie formujące, nieoceniane, bez progu zaliczenia, do samodzielnej nauki. Powiązanie programowe: moduł 12, temat 12.7 Telemedycyna i zdalne monitorowanie. To wyłącznie wprowadzenie do pojęć reprezentacji i zachowania treści, na kartkach z wymyślonymi znakami. Nie omawia się rzeczywistych danych osobowych, zdrowotnych, obrazów, sprzętu, transmisji, monitorowania ani decyzji medycznych. Nie projektujemy programu, algorytmu użytkowego ani ustawień usług. Wszystkie litery i liczby są elementami fikcyjnej kolekcji papierowej. Do ćwiczenia potrzebna jest kartka i ołówek, nic więcej. Przewidywany czas: 155 minut, w tym 115 minut samodzielnych pracowni. Rozwiązania i rubrykę znajdziesz w [oddzielnym kluczu](12_7_praktyka_mapa_skrot_odwracalnosc_klucz.md).

## 🎯 Cele

Po zakończeniu pracowni uczestnik potrafi:
- zdefiniować odwracalność przedstawienia względem określonej dziedziny znaków;
- odróżnić długość nowego zapisu od zachowania jego treści;
- wykazać na dwóch konkretnych kartach, że nieodwracalna mapa usuwa rozróżnienie;
- porównać skrót przydatny do jednego pytania z zapisem wystarczającym do całkowitego odtworzenia;
- wskazać, dlaczego dodatkowa legenda lub zachowanie wersji może być konieczne do odtworzenia;
- napisać krótkie, dowodliwe oświadczenie o tym, czego można się dowiedzieć z opisu, a czego nie można odtworzyć.

## 🧩 Teoria: niezależne pojęcia

Wyobraź sobie katalog papierowych kartek wystawy „Splot”. Na każdej są znaki z małego alfabetu: A, B, C i D. Katalog opisuje ich kolejność, ale nie mówi niczego o osobach ani świecie poza kartką. Wydawca chce zapisywać kartki inaczej: czasami krócej, czasami czytelniej dla innego czytelnika. Zmiana formy jest możliwa bez zmiany samej treści, jeśli reguły pozwalają odtworzyć wszystkie znaki w ich kolejności. Można także uprościć opis, aby pozostawić tylko jedną wybraną cechę. Wtedy zachowanie pełnej treści nie jest gwarantowane, nawet jeśli uproszczenie spełnia pewien cel.

W informatycznej terminologii kompresja bezstratna pozwala odzyskać pierwotną reprezentację, a kompresja stratna usuwa pewne elementy informacji. W tej lekcji pracujemy jedynie z papierowymi przykładami matematycznymi, bez plików i narzędzi. Wzorzec rozróżnienia zaczerpnięto z Computer Science Field Guide i zasobów Library of Congress dotyczących zachowania dokumentów cyfrowych; nie przenosimy ich wniosków na zasady pracy klinicznej.

Rozróżniamy cztery obiekty:

| Symbol | Znaczenie w katalogu | Pytanie |
|---|---|---|
| O | Oryginał, określona sekwencja | Co jest zapisane? |
| M | Mapa, przyporządkowanie do postaci pośredniej | Jakich rozróżnień nie wolno zgubić? |
| L | Legenda, informacja o interpretacji nowej postaci | Na podstawie czego odwracamy zapis? |
| R | Rekonstrukcja lub rodzina możliwych oryginałów | Czy wynik jest jednoznaczny? |

Zapis bezstratny oznacza możliwość odwrócenia **całej** zmiany w określonym zbiorze, przy ustalonej legendzie. Nie wystarczy, że dwie znane kartki mają różne skróty. Trzeba wiedzieć, czy reguła rozróżnia wszystkie dopuszczalne oryginały. Z kolei przy przedstawieniu stratnym można zachować informację potrzebną do pewnego zadania, nawet jeżeli nie można odzyskać całości. Pytanie o liczbę znaków nie wymaga zawsze znajomości ich rodzaju; pytanie o dokładną sekwencję wymaga więcej niż samą liczbę. Ważne, by nazwać cel, a nie ogłaszać pewności poza zakresem zachowanej informacji.

Odwracalność nie oznacza oszczędności miejsca. Zmiana A na XYZ mogłaby pozwolić odzyskać znak A i jednocześnie zwiększyć długość zapisu. Nieodwracalność nie oznacza natomiast, że nowy zapis jest całkowicie bezużyteczny. Mogą zostać zachowane niektóre właściwości, na przykład długość albo liczba wybranych symboli. Odtworzenie całości i odpowiedź na wybrane pytanie to dwa odrębne zadania.

Wszystkie przedstawienia z tej pracowni są oceniane względem wskazanej legendy. W realnej dokumentacji sama znajomość tych pojęć nie pozwala ustalić dopuszczalnych formatów, metod udostępniania ani bezpieczeństwa danych. Nie dokonujemy takich rozstrzygnięć.

![Odwracalna mapa, skrót i legenda](../assets/12_7_praktyka_mapa_skrot_odwracalnosc.svg)

*Autorski diagram. Przykład dwóch różnych liter prowadzących do tego samego skrótu oraz odwracalnego zapisu z legendą. Alternatywa: O prowadzi przez M i L do R, lecz gdy dwa O dają identyczne M, R nie wskazuje jednego oryginału.*

~~~mermaid
flowchart LR
   O["📄 Oryginał"] --> M["🧩 Mapa"]
   M --> L["📝 Legenda"]
   L --> R{"Jedyny możliwy oryginał?"}
   R -->|Tak| E["✅ Rekonstrukcja"]
   R -->|Nie| F["⚠️ Rodzina możliwości"]
~~~

## Rozwiązany przykład

Kartka O1 ma postać A A B B. Legenda L1 mówi, że A oznaczamy symbolem koła, a B kwadratu. M1 po prostu zastępuje każdy znak odpowiednim odmiennym znakiem. Wynik to koło, koło, kwadrat, kwadrat. Widziana postać ma tyle samo elementów co oryginał. Odtworzenie A A B B jest możliwe, o ile znana jest legenda L1.

Mapa M2 zachowuje jedynie długość sekwencji. Otrzymujemy 4. Kartka O2, A B A B, także ma długość 4. Liczba 4 nie pozwala ustalić, czy O1 lub O2 było oryginałem. Nadal jednak odpowiada na pytanie o liczbę elementów. Wspólny wynik M2 to nie dowód, że kartki są identyczne. Odpowiedź na pytanie o długość jest poprawna, odpowiedź wskazująca wyłącznie jedną kolejność byłaby nieuzasadniona.

Rozważ jeszcze M3, która zapisuje kolejno pary liczba i znak dla sąsiadujących powtórzeń, nie zmieniając kolejności grup. Dla O1 powstaje 2A 2B, dla O2 powstaje 1A 1B 1A 1B. Pierwszy zapis ma dwie pary, drugi cztery pary. Z obu można odzyskać oryginał, lecz liczba par jest różna. Przeliczenie par na pojedyncze wydrukowane znaki wymaga osobnego uzgodnienia, ponieważ para nie jest jednym znakiem alfabetu źródłowego.

## 📝 Pracownie samodzielne

### 1. Dwie legendy dla jednej kartki (20 min)

Otrzymujesz kartkę z nowym zapisem: X Y Y X. Dwie legendy są przedstawione obok niej, ale żadna nie ma oznaczenia, która została użyta.

| Legenda | X | Y |
|---|---|---|
| L1 | A | B |
| L2 | B | A |

a) Napisz rekonstrukcję przy L1 oraz przy L2. Nie wybieraj jeszcze jednej z nich. b) Określ, czy każda legenda z osobna umożliwia odtworzenie i czy wystarczy sam ciąg X Y Y X. c) Zapisz dwa zdania do katalogu: pierwsze o dokładnie widocznej treści, drugie o brakującej informacji. d) Zmień przykład: dodaj kartę, która potwierdza użycie L2. Zaktualizuj rekonstrukcję i wyjaśnij, dlaczego nie zmieniłeś członów widocznego ciągu.

Następnie sprawdź kartkę X X Y. Czy długość rekonstrukcji zależy od wybranej legendy? Czy pierwszy znak zależy od legendy? Odpowiedz oddzielnie. Nie zakładaj, że dwie legendy, które zachowują długość, muszą zachowywać również nazwy symboli. Przy tej pracowni liczy się uzasadnienie, nie szybkość odgadnięcia.

### 2. Grupowanie powtórzeń bez zgubienia kolejności (25 min)

Na papierze widnieje pięć ciągów. Reguła G zapisuje każdą kolejną grupę jednakowych sąsiadujących znaków jako parę liczba i znak. Każda para jest odrębnym polem. Liczby oznaczają liczbę powtórzeń bez żadnych ukrytych jednostek.

| Kartka | Oryginał |
|---|---|
| P | A A A B B C |
| Q | A B A B A B |
| R | C C C C C C |
| S | A A C A A C |
| T | B C C B C C |

a) Zapisz G dla wszystkich kartek. b) Policz liczbę par w każdym wyniku. Nie nazywaj jej liczbą znaków źródłowych. c) Wybierz dwie kartki mające tę samą liczbę znaków źródłowych i różną liczbę par. Wyjaśnij, czy różne długości przedstawienia zmieniają odwracalność. d) Odtwórz kartkę z zapisu 2B 1C 3A. e) Ktoś proponuje usunięcie liter z zapisu G, pozostawiając tylko liczby. Dla którego pytania taki skrót jeszcze wystarcza, a do którego już nie? Przygotuj kontrprzykład z dwóch różnych kartek.

Wariant rozszerzony: jeżeli ktoś złączy wszystkie grupy z literą A niezależnie od położenia, nie jest to reguła G. Zapis łącznego wystąpienia A może być użyteczny jako liczebność. Ustal, czy zastąpienie nim G zachowuje układ. Użyj kart P i Q albo wymyśl własny mały ciąg sześciu znaków. Zachowaj jasne oznaczenia nowej reguły.

### 3. Skrót o wybranym celu (25 min)

W modelowym katalogu M3 przechowuje tylko liczbę znaków A i całkowitą długość. Odczytujemy kolejno dwa pola: (A, długość). Jako dziedzinę przyjmujemy wszystkie sekwencje z alfabetu A, B, C, o długości dokładnie czterech elementów.

| Kartka | Sekwencja |
|---|---|
| D1 | A A B C |
| D2 | A B A C |
| D3 | C A A C |
| D4 | B B C C |
| D5 | A A A A |

a) Zapisz M3 dla pięciu wierszy. b) Wskaż dwie różne kartki o tym samym skrócie i nazwij właściwość, która została utracona. c) Dla wyniku (2,4) odpowiedz kolejno: ile A? ile wszystkich nie-A? czy występuje B? czy A stoją obok siebie? czy pierwszy znak to A? Przy każdym pytaniu zaznacz, czy skrót wystarcza. d) Dla (4,4) podaj wszystkie możliwe sekwencje. Wyjaśnij, czemu jeden konkretny wynik może jednoznacznie wyznaczać oryginał, mimo że mapa M3 nie jest globalnie odwracalna.

e) Dodaj do pary trzecie pole: liczbę B. Czy teraz rozpoznasz dokładną sekwencję D1 i D2? Przygotuj dowód albo kontrprzykład, używając wyłącznie podanych kartek. Nie zakładaj, że zwiększenie ilości informacji automatycznie przywraca pełną kolejność. Zapisz osobno informację o składzie i informację o ułożeniu. W dyskusji porównaj dwa cele katalogu: wyszukanie kartek o dwóch znakach A oraz odtworzenie kolejności. Do pierwszego skrót jest wystarczający, do drugiego nie jest to regułą.

### 4. Utrata rozróżnienia w złożeniu map (25 min)

Katalog ma dwie mapy. Pierwsza przyporządkowuje A do X, B do Y i C do Z. Druga przyporządkowuje X i Y do koła, a Z do trójkąta. Wykonaj oba kroki dla następujących kartek: A C B, B C A, A A C, B B C, C A C. Użyj trzech kolumn: oryginał, wynik pierwszej mapy, wynik drugiej mapy.

a) Wskaż pary kartek, które stają się nierozróżnialne dopiero po drugiej mapie. b) Zapisz, czy pierwsza mapa z osobna może być odwrócona w podanej dziedzinie. c) Spróbuj podać dwa możliwe oryginały dla ciągu koło, trójkąt, koło. d) Dodaj trzecią mapę, która zmienia koło na napis P, a trójkąt na napis T. Czy nowa czytelna forma przywróciła informację o A i B? Uzasadnij na dwóch konkretnych oryginałach.

e) Rozważ osobny model, w którym zachowano oryginalną kartkę O obok skrótu M. Czy odzyskanie O z tej pary oznacza, że sam skrót stał się odwracalny? Rozróżnij dostępność dodatkowego oryginału od właściwości mapy. Podaj zdanie do katalogu, które nie przypisuje skrótowi większej zdolności niż ma.

### 5. Katalog punktów widzenia i końcowy sprawdzian (20 min)

Zaprojektuj na kartce dwie odpowiedzi do hipotetycznego pytania „Co zachowuje ten zapis?”. Pierwsza ma dotyczyć odwracalnego G, druga uproszczonego M3. Każda powinna mieć cztery pola: zakres oryginału, reguła, zachowana właściwość, brakujące rozróżnienie (lub jawne stwierdzenie, że przy znanej legendzie można odzyskać wszystkie znaki). Nie podawaj ogólnych deklaracji o bezpieczeństwie, ochronie danych ani przydatności klinicznej.

Następnie otrzymujesz odpowiedź kolegi: „M3 ma mniej pól, zatem zachowuje pełną treść”, oraz drugą: „G zawiera liczby, więc musi gubić kolejność”. Oceń każde zdanie przez podanie konkretnego przykładu. Ułóż własne trzecie błędne zdanie i popraw je. Wymień się tylko fikcyjnymi zapisami, nie informacjami osobowymi. Na koniec w jednym akapicie wyjaśnij, dlaczego odwracalność jest własnością zdefiniowanej mapy i jej dziedziny, a nie samego wyglądu krótkiej formy.

## 🖼️ H5P

[Pakiet interaktywny](../h5p/12_7_praktyka_mapa_skrot_odwracalnosc.h5p) — cztery hotspoty, cztery ręcznie przełączane plansze, opcjonalny jednokrotny GIF czterech faz, trzy pytania z natychmiastową informacją zwrotną. Alternatywa tekstowa: O opisuje pierwotne znaki; M odwzorowuje je w podanym zbiorze; L wyznacza znaczenie zapisu; R jest jednoznaczna tylko wtedy, gdy żadna inna dopuszczalna kartka nie daje tego samego wyniku. Nie trzeba oglądać animacji. W pliku nie znajdują się rzeczywiste dane ani obrazy. Walidacja archiwum, zależności i grafik jest statyczna; nie potwierdza działania w Moodle.

## Źródła i metadane

- [Computer Science Field Guide, Lossy vs Lossless compression](https://www.csfieldguide.org.nz/en/chapters/coding-compression/lossy-vs-lossless/), Nowa Zelandia, EN; ogólne pojęcia odwracalności i zachowania informacji.
- [Library of Congress, MARC discussion paper DP110](https://wwws.loc.gov/marc/marbi/dp/dp110.html), USA, 1998, EN; rozróżnienia celów zachowania i dostępu.
- [Data Compression, UPV](https://www.youtube.com/watch?v=HUVkLFBNFdY), Universidad Politécnica de Valencia, Hiszpania, ok. 2011 według metadanych; tytuł/opis EN, język mówiony niepotwierdzony.
- [Compression: Crash Course Computer Science #21](https://www.youtube.com/watch?v=OtDxDvCpPL4), Crash Course, USA, ok. 2017, EN opis; zawiera sponsorowany wstęp, odsyłacz nie jest rekomendacją produktu.
- [Kompresja - co to jest? Czym się różni stratna od bezstratnej?](https://www.youtube.com/watch?v=TP9aW4kC4DY), mgsmpl, Polska, 2023-07-04, PL opis.
- [Kompresja stratna vs bezstratna - matura z informatyki](https://www.youtube.com/watch?v=WqgdgVHcyfw), Mateusz Oracz – Kurs Matura Informatyka, Polska, 2024-01-28, PL opis, materiał promocyjny; wyłącznie porównanie terminologii, nie źródło oceny medycznej.

Weryfikacja metadanych i odsyłaczy 27.12.2026. Nie odtwarzano materiałów i nie potwierdzano licencji do wykorzystania nagrań. Podano jedynie linki. Nie pobierano grafiki, audio, filmów ani muzyki. Diagram, animacja oraz papierowe przykłady są autorskie.

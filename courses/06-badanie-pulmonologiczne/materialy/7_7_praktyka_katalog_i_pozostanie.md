# 7.7 🗂️ Katalog początkowy i karty pozostające w ramie

## Ćwiczenie formacyjne, zakres i bezpieczeństwo

Materiał samodzielny do tematu 7.7 kursu Badanie pulmonologiczne, w zakresie krytycznego rozumowania o doborze zbioru opisywanych informacji. W literaturze metodologicznej dotyczącej badań zawodowych spotyka się pojęcie selekcji związanej z pozostawaniem w obserwowanej grupie. W niniejszym ćwiczeniu nie modelujemy biologii, ryzyka, narażenia, warunków pracy, chorób ani ludzi. Wszystkie dane to autorskie, całkowicie fikcyjne karty papierowych ozdób. Nie ma związku liczbowego między nimi a rzeczywistymi danymi medycznymi. Nie wykonujemy pomiarów, badań, procedur, diagnoz ani działań na rzeczywistych materiałach.

Celem jest odróżnienie zmiany cechy tych samych kart od zmiany składu zbioru kart, które pozostają widoczne na kolejnej półce katalogu. Śledzimy identyfikatory i umowne nadruki. Nie klasyfikujemy mechanizmów braków danych, nie wykonujemy korekt statystycznych ani nie modelujemy czasu do zdarzenia. W tym ćwiczeniu nie wyciągamy wniosków o skuteczności, historii zdrowotnej, populacjach czy przyczynach w realnym otoczeniu. 

Czas nauki: 60 minut. Wystarczy kartka, ołówek i tabele. Praca jest dobrowolna, bez punktów oceny kursowej. Po wykonaniu stacji odczytaj [osobny klucz](7_7_praktyka_katalog_i_pozostanie_klucz.md), porównaj własne uzasadnienia i użyj [odrębnego zestawu samosprawdzenia](7_7_praktyka_katalog_i_pozostanie_samosprawdzenie.gift) z informacją zwrotną. Nie importuj go do formalnego banku.

## 🎯 Cztery odrębne pytania

Mamy pełny katalog początkowy S, w którym każda karta ma własny identyfikator oraz nadruk K albo L. Nadruki nie opisują niczego biologicznego. W kolejnych rundach niektóre karty przestają być obecne na półce dostępnej do oglądania. Mogą nadal istnieć w zamkniętym katalogu historycznym; w zadaniu są to wyłącznie określone zbiory papierowych przedmiotów. Karty, które pozostają, tworzą zbiór R. Naszym zadaniem jest odczytać znaczenie dwóch różnych zbiorów, a nie ustalać przyczyny rzeczywistych zdarzeń.

Pierwsze pytanie: **kogo lub czego dotyczy pierwotny opis?** W naszym przypadku wszystkich kart S z początku opisanego zadania. Nie jest to dowolny zestaw kart, które da się znaleźć podczas ostatniej rundy. Identyfikatory podane w S pozostają odniesieniem nawet wówczas, gdy część kart przesunięto później do innej części fikcyjnego archiwum.

Drugie pytanie: **jakie karty pozostały?** R jest w tym ćwiczeniu podzbiorem S, jeśli nie dołożono nowych identyfikatorów. W kolejnych rundach możemy mieć R1 i R2, przy czym drugi zbiór bywa zawarty w pierwszym. Nie utożsamiamy od razu kolejnej półki z całą historią katalogu.

Trzecie pytanie: **czy zmieniła się cecha karty, czy jedynie przynależność do widocznego zbioru?** Jeżeli nadruk każdego identyfikatora pozostał taki sam, wzrost udziału K na półce może wynikać z tego, które karty z niej usunięto. Nie wystarczy wtedy powiedzieć, że w całym katalogu przybyło K. W obrębie półki liczba K może nawet zmaleć, choć udział K wzrasta.

Czwarte pytanie: **co można powiedzieć o całym S, jeśli widzimy tylko R?** Jeżeli zachowano historyczne karty i odpowiednie wpisy, możemy obliczyć opis w obu zakresach. Jeśli dostępne są wyłącznie obecne karty, pełnego wcześniejszego rozkładu nie odtworzymy w sposób jednoznaczny bez dodatkowych informacji. Nie wolno dopisywać utraconych kart według bieżących proporcji.

W literaturze NIOSH wyodrębnia się selekcję na etapie wejścia do grupy i selekcję podczas dalszej przynależności do niej. To pojęciowy kontekst naszego warsztatu o pozostających kartach, nie matematyczna symulacja zdrowotności czy zatrudnienia. W rzeczywistej epidemiologii występują bardziej złożone zależności, a kierunek błędu nie musi być taki sam w każdych warunkach. Nie stosujemy tutaj rzeczywistych metod wnioskowania przyczynowego ani korekt.

| Pole | Co oznacza w papierowym modelu | Czego nie oznacza |
|---|---|---|
| S | Ustalony zbiór początkowych identyfikatorów | Zawsze aktualnie widoczne karty |
| R1 | Karty obecne po pierwszej rundzie | Pełny S |
| R2 | Karty obecne po drugiej rundzie | Wszystkie wcześniej istniejące |
| K / L | Umowny, niezmienny nadruk | Wynik medyczny albo ocena wartości osoby |

![Pełny katalog a kolejne podzbiory pozostających kart](7_7_praktyka_katalog_i_pozostanie.svg)

```mermaid
flowchart TD
 S["📚 Pełny katalog S: 4 K, 4 L"] --> R1["📂 Półka R1: 4 K, 2 L"]
 R1 --> R2["📂 Półka R2: 3 K, 1 L"]
 S --> H["🗂️ Zapis historyczny S: nadal 4 K, 4 L"]
```

Alternatywa tekstowa: na początku cztery K i cztery L. Po pierwszej rundzie pozostają cztery K i dwa L, po drugiej trzy K i jedno L. Pełny zapis początkowy nie ulega zmianie. [Interaktywny H5P](../h5p/7_7_praktyka_katalog_i_pozostanie.h5p) zawiera oryginalną infografikę, cztery fazy odkrywania, animację bez dźwięku i trzy pytania z feedbackiem. Nie importowano go ani nie testowano jego renderu. Wersją alternatywną jest diagram i tekst stacji.

## 🧪 Przykład rozwiązany: katalog Latarnia

| Karta | Nadruk | R1 | R2 |
|---|---|---|---|
| A | K | tak | tak |
| B | K | tak | tak |
| C | K | tak | tak |
| D | K | tak | nie |
| E | L | tak | tak |
| F | L | tak | nie |
| G | L | nie | nie |
| H | L | nie | nie |

Katalog S ma 8 kart, po cztery K i L. R1 ma 6 kart, cztery K i dwa L. R2 ma 4 karty, trzy K i jedno L. Udział K w S wynosi połowę, w R1 dwie trzecie, w R2 trzy czwarte. Widać, że liczba K pomiędzy R1 a R2 zmalała z 4 do 3, choć udział K wzrósł. Wynika to z jednoczesnego zmniejszenia całego składu półki i usunięcia karty L. Nadruk żadnej karty nie zmienił się w modelu. Pełny historyczny S nadal zawiera te same osiem kart i cztery K.

Gotowy opis: „W kolejnych podzbiorach R1 i R2 zwiększał się udział oznaczenia K, choć jego liczba w ostatniej rundzie zmniejszyła się. To zmiana składu obserwowanego zestawu, nie zmiana nadruków ani proporcji w ustalonym S”. Nie wnioskujemy, że każdy przyszły katalog zachowa taki sam kierunek, ani nie porównujemy fikcyjnej proporcji do żadnego parametru medycznego.

## 📝 Stacje samodzielne

### A. Stały nadruk, zmienny skład

Katalog Alfa: A,B,C,D mają K; E,F,G,H mają L. W R1 pozostają A,B,C,E,F,G, a w R2 A,B,E. Nadruki wszystkich kart zachowano. Wypisz tabelę składów pełnego S, R1 i R2. Porównaj liczbę i udział K. Czy łączna liczba K w podzbiorze może maleć przy zwiększającym się udziale? Wskaż dokładny moment i wyjaśnij różnicę między zdaniami „pozostały dwie karty K” oraz „w katalogu są tylko dwie karty K”. Napisz, które zdanie ma zakres S, a które R2.

### B. Odmienny kierunek

Katalog Beta: J,K,L,M mają nadruk K, N,O,P,Q mają nadruk L. W R1 pozostają J,K,N,O,P,Q, a w R2 J,N,O,P. Jedyną zmianą jest skład widocznego zestawu. Oblicz udziały K w każdej rundzie. Porównaj z katalogiem Alfa. Oba pierwotnie mają taki sam skład; czy sam fakt prowadzenia kolejnych rund wymusza ten sam kierunek zmiany? Podaj jedno zdanie, które będzie prawdziwe dla obu pełnych katalogów oraz odrębne zdania dla aktualnych półek. Nie dopisuj hipotetycznej przyczyny usunięcia kart.

### C. Dwie różne historie, ta sama ostatnia półka

W katalogu Gamma na początku zapisano A,B,C,D=K oraz E,F,G,H=L. W katalogu Delta zapisano A,B=K oraz E,F,G,H,I,J=L (również osiem różnych kart w jego własnym zbiorze). W obu R2 pozostały A,B,E,F. Zachowano nadruki. Oblicz skład S w każdym katalogu i skład R2. Ustal, czy z identycznego końcowego zestawu można odtworzyć skład początkowy. Jeżeli otrzymałeś tylko osobny raport „ostatnia półka: dwie K i dwie L”, jakie informacje byłyby konieczne, aby rozstrzygnąć, którą historię opisuje?

### D. Równa liczebność to nie ten sam skład

Katalog Epsilon ma sześć kart K i sześć L. Półka P ma cztery K i dwie L, półka Q dwie K i cztery L; obie mają po sześć kart. Półki są odrębnymi widokami tego samego pierwotnego katalogu, nie kolejnymi etapami tej samej selekcji. Porównaj ich liczebności i udziały, a następnie zapisz, dlaczego identyczny rozmiar podzbioru nie dowodzi identycznego składu. Czy można złożyć P i Q w pełne S bez wiedzy o identyfikatorach? Wskaż dwa konkretne scenariusze nakładania się kart, które pozostawiłyby podane liczby bez zmian.

### E. Opis startowy a dziennik rund

Katalog Fala ma dziesięć kart, sześć z K i cztery z L. Do pierwszej półki trafiają cztery K i dwie L. Z pierwszej półki następnie usunięto jedną K oraz jedną L. W końcowym wydruku widzimy trzy K i jedno L. Uzupełnij tabelę S, pierwsza półka, druga półka oraz liczby kart nieobecnych w ostatniej półce względem S. Oddziel selekcję przy pierwszym wejściu od selekcji w czasie dalszych rund. Co można rozstrzygnąć o pierwotnym katalogu na podstawie samego dziennika zmian pierwszej półki, gdyby nie zachował się pełny spis?

### F. Która treść naprawdę się zmieniła?

W katalogu Grot wszystkie karty mają trwałe identyfikatory. Początkowo A,B,C=K, D,E,F=L. W pierwszej wersji historii R1 obejmuje A,B,D,E. Nadruki pozostają niezmienione. W drugiej wersji historii obydwie półki zawierają wszystkie sześć kart, a na karcie F po pierwszej rundzie napis L zmieniono na K. Oblicz dla obu historii liczby i udziały K w katalogu początkowym oraz w widocznym końcowym zakresie. Wskaż dokładnie, czy zmieniła się przynależność, czy treść tego samego identyfikatora. Zaproponuj dwie różne krótkie notatki dla archiwum, unikając słowa „wzrost” bez określenia czego dotyczy i w jakim zbiorze.

## 📚 Źródła i multimedia

- [NIOSH, Current Intelligence Bulletin 69, 2020, B.5.1–2](https://www.cdc.gov/niosh/docs/2020-106/pdfs/2020-106.pdf#page=181), USA EN: wyłącznie rozróżnienie selekcji do grupy oraz selekcji związanej z pozostawaniem w niej. Nie stosujemy opisanych metod ani danych.
- [University of Toronto, EPICOH & CODP Webinar: Concepts and Methods for Healthy Worker Survivor Bias](https://www.dlsph.utoronto.ca/event/epicoh-codp-webinar-concepts-and-methods-for-healthy-worker-survivor-bias/), strona instytucjonalnego spotkania, Alex Keil, Kanada/EN, 18.04.2025; kontekst metodologiczny, nie instrukcja.
- [NPTEL-NOC IITM, 15.1 Describe selection bias](https://www.youtube.com/watch?v=IGT2j_2dfi0), Indie, metadane EN, publikacja w 2025 według metadanych względnych; ogólne pojęcie selekcji.
- [JoVE Core, Sesgo en los estudios epidemiológicos](https://www.jove.com/es/science-education/v/17609/bias-in-epidemiological-studies), ES, region i data materiału niepotwierdzone; publiczny opis wideo dotyczący selekcji, odtwarzanie może wymagać dostępu. Wyłącznie odsyłacz do pojęcia.

Publiczne metadane i opisy zweryfikowano 27.12.2026. Pełnego odtwarzania i praw licencyjnych nie potwierdzono; nie pobierano i nie kopiowano filmów, muzyki ani grafik. Diagram i wszystkie karty są autorskie. Nie przenosimy liczb modelu na medycynę.

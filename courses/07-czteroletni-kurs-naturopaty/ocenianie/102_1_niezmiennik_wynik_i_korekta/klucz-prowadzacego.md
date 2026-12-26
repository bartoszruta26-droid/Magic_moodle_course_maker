# 102.1 • Klucz prowadzącego i rubryka

Materiał wyłącznie do recenzji dydaktycznej; papierowa gra o kształtach i odpowiedziach przypisanych przez autora. Nie wykorzystuje rzeczywistej AI, oprogramowania, danych ludzi czy postępowania medycznego. [Zadanie](zadanie-uczestnika.md), [lekcja](../../102_1_technologie_cyfrowe_i_sztuczna_inteligencja_w_naturopatii.md), [bank pytań](../../question-bank/102_1.gift).

## Przygotowanie i organizacja

Wydrukuj kartki A i B oddzielnie. W pierwszej uczestnicy budują klucz odpowiedzi samodzielnie, w drugiej klucz jest dostarczony, aby skoncentrować uwagę na porównaniu. Karty C i D mogą pozostać niedostępne do zakończenia poprzednich zadań, o ile nie powoduje to utrudnień dostępności. Nie wymaga się odtwarzania animacji, umiejętności używania myszy ani logowania do jakiejkolwiek usługi. Jeśli uczestnik nie może skorzystać z druku tabelarycznego, przeczytaj każdą kartę w kolejności identyfikator, liczba kwadratów, liczba kół. Nie zmieniaj kolejności bez komunikatu, skoro jedno z pytań jawnie od niej zależy.

W rozumowaniu rozdzielamy cztery role: autor pytania definiuje, co ma zostać policzone, autor katalogu podaje dane, fikcyjna odpowiedź podaje liczbę, a recenzent sprawdza jej zgodność. Rola recenzenta nie może dowolnie zmieniać treści źródła, aby za wszelką cenę uzyskać prawdziwy wynik. Jeżeli zauważono sprzeczność, zostaje wpisana do notatki. Jeśli pytanie zmienia się, potrzebujemy nowego klucza. Rozróżnienie jest ważniejsze niż samo zapamiętanie wyniku liczbowego.

Przypomnij zasadę, że powtarzalność odpowiedzi nie jest jej prawdziwością. W przykładzie 7 może pojawić się dwa razy, ale oba razy jest błędne. Jeżeli uczestnik używa sformułowania „model jest stabilny”, poproś o precyzję: w tej grze mamy jedynie dwa teksty, a nie rzeczywiście powtarzane doświadczenie z modelem. Wartość wypowiedzi zależy od tego, co zmierzono i opisano, a nie od etykiety, którą jej nadano.

## A — rozwiązanie katalogu

| Pytanie | Pierwotne | T1 | T2 | T3 |
|---|---:|---:|---:|---:|
| P1 suma kwadratów | 6 | 6 | 6 | 6 |
| P2 suma kół | 7 | 7 | 7 | 9 |
| P3 kwadraty na pierwszej kartce | 3 | 1 | 3 | 3 |
| P4 wszystkie symbole na M | 5 | 5 | 5 | 7 |

Wyprowadzenie: 3+1+2=6 kwadratów, 2+4+1=7 kół, L na pierwszym miejscu ma 3 kwadraty, M ma 1+4=5 symboli. T1 zmienia pierwszą kartkę na M. Sumy wszystkich kształtów i suma symboli na określonej kartce pozostają takie same. T2 zmienia tylko etykiety, zachowuje definicje i kolejność, zatem wszystkie odpowiedzi pozostają identyczne. T3 zwiększa liczbę kół na M o dwa, a więc P2 rośnie o 2, P4 rośnie o 2, P1 oraz P3 nie zmieniają się. Nie należy dodawać dwóch do wszystkich czterech odpowiedzi.

Oczekujemy wyjaśnienia, że T1 zachowuje niezmienniki P1,P2,P4, ale nie P3. T2 zachowuje wszystkie, T3 zachowuje wyłącznie P1,P3. Nie jest konieczne użycie słowa „permutacja”. Wystarczy, że uczeń potrafi wskazać mechanizm: w P4 liczy się konkretna kartka M, a nie jej położenie w kolejności. W P3 liczy się położenie, nie nazwa kartki. To ważne odróżnienie dwóch rodzajów identyfikacji.

Jeżeli ktoś przepisze liczbę kół zamiast liczby kwadratów po zmianie nazwy T2, poproś, aby odtworzył słownik użytych etykiet. Prowadzący nie musi tworzyć dodatkowych podchwytliwych sformułowań. Warto ocenić, czy uczeń rzeczywiście zna sens pytania. Nie przyznajemy pełnych punktów za przypadkowe trafienie jednego wyniku, gdy obliczenie dotyczyło innej właściwości.

## B — rozwiązanie porównania

| Pytanie | V1 pierwotne | V1 T1 | V2 pierwotne | V2 T1 |
|---|---|---|---|---|
| P1 | błąd | błąd | poprawne | poprawne |
| P2 | poprawne | poprawne | poprawne | błąd |
| P3 | poprawne | błąd | poprawne | poprawne |
| P4 | poprawne | poprawne | poprawne | poprawne |

V1 pierwotne 3/4, T1 2/4, ogółem 5/8 = 62,5%. V2 pierwotne 4/4, T1 3/4, ogółem 7/8 = 87,5%. Są to odsetki odpowiedzi z fikcyjnego testu i nie dotyczą niezawodności prawdziwego narzędzia. Poprawa netto to 2/8, czyli 25 punktów procentowych, ponieważ trzy pola naprawiono, a jedno pogorszono.

Tabela zachowania oczekiwanej relacji:

| Pytanie | Relacja | V1 | V2 |
|---|---|---|---|
| P1 | równość wartości | tak | tak |
| P2 | równość wartości | tak | nie |
| P3 | 3→1 | nie | tak |
| P4 | równość wartości | tak | tak |

Obie wersje osiągają 3/4 poprawnych relacji w tym modelu, mimo że V2 ma więcej poprawnych odpowiedzi liczbowych. V1 podaje P1=5 w obu reprezentacjach: spełnia warunek równości, ale dwa razy błędnie odpowiada na pytanie o sumę. V1 podaje P3=3 w obu reprezentacjach, więc zachowuje równość w miejscu, w którym równość nie jest oczekiwana. V2 w P2 narusza równość, a liczba 8 jest błędna tylko dla T1. Nie trzeba obliczać osobnego wskaźnika dla dowolnej zmiany liczby, ponieważ w P3 wiemy dokładnie, jaka zmiana jest poprawna.

Pytania z obiema odpowiedziami prawidłowymi: V1 P2,P4 (2/4), V2 P1,P3,P4 (3/4). Zmiana V1→V2 naprawia P1 pierwotne i T1 oraz P3 T1, ale pogarsza P2 T1. Pokazujemy trzy naprawy i jedną regresję zamiast jedynie wyniku netto. Nie wolno zastępować tej informacji stwierdzeniem, że V2 poprawia każde pytanie. Jeśli kursant wskaże tylko dwa naprawione pola, poproś o powrót do tabeli ośmiu odpowiedzi. Wynik netto nie odpowiada liczbie rzeczywistych napraw.

Redaktorowi można odpisać: „V1 powtarza wszystkie cztery liczby po przestawieniu. To nie jest miarą poprawności. P1=5 jest dwa razy błędne; P3 wymaga zmiany z 3 na 1, więc niezmienność jest w tym miejscu błędem. V2 ma 7/8 poprawnych pól i 3/4 poprawne pary odpowiedzi, ale pogorszyła P2 w T1”. Zachowujemy wniosek w granicach kart, bez przypisywania wyniku technologii, która nie była użyta.

## C — rozwiązanie niepełności i sprzeczności

Z1: znana suma R+S = 2+3=5. T może mieć dowolną liczbę całkowitą od 0 do 4, reguła gry. Możliwe sumy to 5,6,7,8,9. Zakres logiczny [5,9] nie jest przedziałem ufności, a środek zakresu 7 nie jest uzasadnionym przypuszczeniem probabilistycznym. Brak odczytu T nie daje informacji, że T nie ma kwadratów. Odpowiedź A staje się poprawnym zdaniem po dopisaniu „znana część sumy R i S wynosi 5”. Odpowiedź B prawidłowo opisuje cały możliwy zakres. Odpowiedź C wymagałaby dodatkowej informacji o mechanizmie rozkładu liczby kwadratów na T; nie ma takiej informacji w kartach.

Z2: odczytano T=1, więc 2+3+1=6. W notatce zachowujemy pozycję z1 [5,9] i dopisujemy „z2 po odczycie T=1, suma 6”. Nie mówi to, że liczba kwadratów w katalogu zmalała z 7, wzrosła z 5 lub uległa jakiejkolwiek zmianie fizycznej. W z1 nie znaliśmy całej sumy, w z2 ją ustaliliśmy na podstawie dodatkowej karty.

Z3: wartość 5 na T wykracza poza regułę maksymalnie 4. Nie można automatycznie przyjąć sumy 10 jako nowego ważnego wyniku, bo 10 byłoby poprawnym rachunkiem dla niepotwierdzonego zestawu sprzecznego z założeniem. Nie wolno też automatycznie zastępować 5 liczbą 4. Zapis konfliktu: „Z3 zawiera T=5, sprzeczne z regułą tej edycji. Nie potwierdzono poprawki reguły ani błędu przepisywania. Z2 pozostaje ostatnim spójnym zapisem w ramach dotychczasowej reguły”. Pytanie do fikcyjnego prowadzącego: „Czy z3 dotyczy tej samej edycji, czy zmieniono zakres do pięciu na kartkę? Jeśli obowiązuje reguła czterech, proszę o wyjaśnienie zapisu T=5”. Pytanie jest elementem symulacji, nie należy go wysyłać do rzeczywistego usługodawcy.

## D — model redakcji

| Zdanie błędne | Poprawiony zapis |
|---|---|
| V1 nie zmienia liczby, więc jest poprawna | V1 5/8 poprawnych pól, 3/4 relacji; P1 dwa razy błędne i P3 w T1 błędne. |
| V2 więcej poprawnych bez nowego błędu | V2 7/8, trzy naprawy, regresja P2 T1. |
| Z1 suma 5 | Znana część 5, cała suma [5,9]. |
| Z3 automatycznie zmienia regułę | Z3 T=5 jest sprzeczna z regułą do 4; nie ustalono, co wymaga korekty. |

Notatka modelowa: „W zadaniu A przestawienie kartek T1 zachowuje P1,P2,P4, ale zmienia P3 z 3 na 1. Stąd wymóg identycznych odpowiedzi we wszystkich pytaniach jest nieuzasadniony. Pytanie i zakres stanowią warunki oceny”.

„W B V1 ma 5/8 poprawnych pól, V2 ma 7/8. Obie mają 3/4 prawidłowych relacji, lecz nie dla tych samych pytań. V2 poprawia P1 w obu reprezentacjach oraz P3 T1; pogarsza P2 T1. Podajemy wynik netto i zmiany w konkretnych polach”.

„W katalogu Z nie odczytano T w z1, więc pełna suma była ograniczona do [5,9]. Z2 potwierdza 6. Z3 zawiera liczbę sprzeczną z regułą gry, co wymaga wyjaśnienia. Żaden wynik nie pochodzi z rzeczywistego systemu”. Dopuszczalny jest inny język, jeżeli zachowuje identyfikatory i rozdzielenie niezmiennika, poprawności i niepewności.

Dwa sposoby niezależnej kontroli: odtworzenie klucza A z definicji pytań oraz zaznaczenie wszystkich ośmiu odpowiedzi B w tabeli; można też ręcznie sprawdzić każdy dopuszczalny stan T w katalogu Z. To proste zadania arytmetyczne na kartkach. Nie wymagamy żadnych eksperymentów komputerowych.

## Rubryka 12 pkt

- **3 pkt:** A: poprawny klucz pierwotny (1), T1/T2/T3 z wynikami (1), właściwe wyjaśnienie niezmienników względnych do pytań (1).
- **3 pkt:** B: poprawne liczby pól i par (1), rozróżnienie poprawnych relacji od poprawności (1), trzy naprawy i jedna regresja z identyfikatorami (1).
- **3 pkt:** C: zakres i znana suma z1 (1), poprawne z2 i odróżnienie ujawnienia wiedzy (1), konflikt z3 i zachowanie śladu (1).
- **3 pkt:** D: poprawki czterech twierdzeń (1), notatka z zakresami i identyfikatorami (1), konkretne sposoby ręcznej kontroli (1).

Przy drobnym błędzie w zapisie procentu uznaj poprawne liczniki i mianowniki. Nie można uznać odpowiedzi za całkowicie poprawną, jeśli zataiła regresję pod większą liczbą poprawnych pól. Oddzielnie punktuj poprawnie rozpoznaną relację i poprawność liczby. GIFT to samokontrola, nie automatyczne dodatkowe punkty. Po informacji zwrotnej można przynieść poprawioną kartę z odnotowaniem daty wersji gry.

## H5P i dostępność

[Schemat SVG](../../assets/102_1_niezmiennik_wynik_i_korekta.svg), [pakiet H5P](../../h5p/102_1_cztery_etapy_sprawdzania.h5p): pytanie, źródło, porównanie, korekta. Kliknięcie czterech hotspotów odsłania opisy; suwak przedstawia cztery kolejne fazy; GIF jednokrotnie pokazuje ich kolejność. Trzy pytania z feedback można zastąpić pisemnymi odpowiedziami na stanowiskach. Przed ewentualnym wdrożeniem sprawdzić dostępność klawiaturą i czytnikiem, możliwość pominięcia animacji i działanie zależnych bibliotek. Nie przeprowadzono importu ani testu Moodle.

Lektura [NIST AI 600-1](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) i [AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) dotyczy pojęć oceny ryzyka; odnośniki multimedialne stanowią wyłącznie uzupełnienie, bez kopiowania czy odtwarzania. Modele kart, tabele, ilustracja i klucz są autorskie.

# 1.5 ✅ Klucz: zgodność par i zgodność całego łańcucha

Odpowiedzi odnoszą się wyłącznie do [fikcyjnego ćwiczenia papierowego](1_5_praktyka_pary_i_lancuch.md). Żadna liczba ani reguła w tym materiale nie jest pomiarem rzeczywistym, normą, progiem klinicznym lub parametrem urządzenia. Nie wykonujemy żadnych badań. Samokontrola jest dobrowolna, bez zmiany ocen. Aby nie mylić działania relacji z wynikiem wpisu, zwracaj uwagę na to, czy oceniamy pary bezpośrednio, istnienie łańcucha, czy dokładną zgodność danej cechy.

## A. Dokładna liczba a karta

Klasy E zależą tylko od liczby. Mamy {P,Q} dla 4, {R} dla 6 oraz {T} dla 8. P i Q to osobne identyfikatory, choć mają dokładnie taką samą liczbę. Poniżej tabela S, gdzie T oznacza prawdę relacji, a N jej fałsz w tym papierowym zestawie.

| | P | Q | R | T |
|---|---|---|---|---|
| P | T | T | T | N |
| Q | T | T | T | N |
| R | T | T | T | T |
| T | N | N | T | T |

Na przykład P–R–T jest poprawnym łańcuchem, ale para P–T nie jest bezpośrednio bliska, bo wartości 4 i 8 różnią się o cztery. Analogicznie Q–R–T. W całym zbiorze mamy jedną grupę połączoną; maximalne podzbiory pełnej zgodności to {P,Q,R} oraz {R,T}. R należy do obu. Równość etykiet nie wynika z liczby: P ma napis koło, Q napis kwadrat. Warto zauważyć również, że P i R mają ten sam napis, lecz różne liczby. Jedna cecha może zatem wyznaczać inne klasy niż druga.

Przykład zdania: „P i Q są równoważne w zakresie liczby, nie w zakresie napisu, i pozostają odrębnymi kartami”. Jeśli zdefiniujemy relację zgodności obydwu cech, P i Q nie spełnią warunku, ponieważ różnią się napisami. Nie obala to jednak pierwotnego E; wzbogaciliśmy jego definicję o nowy wymóg. Błąd polegałby na zastosowaniu nowego warunku do starego zapisu bez zaznaczenia zmiany definicji. Prawidłowa odpowiedź powinna identyfikować, co dokładnie porównano.

## B. Grupowanie i wspólna karta

Lista wszystkich bezpośrednio bliskich różnych par w P2: AB, AC, BC, BD, CD. AD nie zachodzi, ponieważ różnica wynosi 3. Wszystkie pary z E są niebliskie; najmniejsza różnica między E a pozostałymi kartami wynosi 5. Zatem mamy grupy połączone {A,B,C,D} i {E}. Pierwsza nie jest grupą o pełnej zgodności ze względu na AD.

Maximalne zbiory o pełnej zgodności:

- {A,B,C}: odległości AB=1, AC=2, BC=1. D nie można dodać, ponieważ AD nie spełnia S.
- {B,C,D}: odległości BC=1, BD=2, CD=1. A nie można dodać z powodu AD.
- {E}: nie można dodać żadnej innej karty.

B i C należą do obydwu pierwszych zbiorów, które nie są identyczne. Właśnie dlatego nie są to rozłączne klasy relacji równoważności. Rozłączny podział P2 na zbiory o pełnej zgodności można jednak umownie utworzyć. Dwa przykłady to {A,B,C}, {D}, {E} lub {A}, {B,C,D}, {E}. W pierwszym podziale pozostawiono poza wewnętrznymi parami powiązania BD i CD, w drugim AB i AC. Oba zachowują pełną zgodność wewnątrz swoich grup, lecz nie wyrażają wszystkich istniejących bezpośrednich powiązań.

Ważna różnica: maximalne zbiory o pełnej zgodności oznaczają te, których nie możemy poszerzyć o kolejne dostępne elementy, nie zaś arbitralny wybrany podział. Przykładowy podział może zawierać singleton {D}, mimo że D jest bliskie innym kartom. Gdy uczestnik podaje tylko jeden poprawny podział jako jedyny możliwy, powinien zauważyć drugi. Z kolei stwierdzenie „grupa połączona zawsze zawiera tylko pary S” przeczy własnej tabeli AD.

## C. Identyczny łańcuch, różna zgodność

| Para | P3: różnica | P3 S? | P4: różnica | P4 S? |
|---|---:|---|---:|---|
| AB | 2 | Tak | 0 | Tak |
| AC | 4 | Nie | 1 | Tak |
| AD | 6 | Nie | 2 | Tak |
| BC | 2 | Tak | 1 | Tak |
| BD | 4 | Nie | 2 | Tak |
| CD | 2 | Tak | 1 | Tak |

W P3 zachodzą trzy z sześciu różnych par, w P4 wszystkie sześć. Oba zestawy mają jedną grupę połączoną. W P3 można przejść od A do D za pośrednictwem B i C, ale skrajne A i D mają różnicę 6. W P4 każda para ma różnicę nie większą niż dwa, więc jedna grupa obejmuje także pełną zgodność bezpośrednią. Maximalne podzbiory pełnej zgodności w P3 to AB, BC i CD. W P4 całe ABCD jest maximalnym zbiorem pełnej zgodności.

Poprawny raport: „Oba papierowe katalogi mają jedną grupę połączoną. W P3 tylko trzy pary spełniają bezpośrednie S, natomiast w P4 wszystkie sześć”. Samo podanie liczby grup nie pozwoli odtworzyć sześciu wyników par, ponieważ istnieją co najmniej dwa różne zestawy tabel z tym samym grupowaniem. To jest dokładny kontrprzykład, a nie twierdzenie o niepewności rzeczywistego pomiaru. Gdy ktoś przytacza identyczność grupowania jako dowód identyczności wartości, zauważ także różne liczby w źródłach. Nawet przy pełnej zgodności S wartości nie muszą być dokładnie równe, jak w P4.

## D. Brakująca karta

Bez B możemy rozstrzygnąć AC (różnica 4, nie), AD (6, nie) i CD (2, tak). Nieustalone pozostają AB, BC i BD. To nie jest tabela samych fałszywych par: znak zapytania oznacza brak podstaw do sprawdzenia.

W wersji B=3 otrzymujemy AB=2, BC=2 i BD=4. Zachodzą AB, BC i CD. Cały ABCD tworzy jedną grupę połączoną, lecz maximalne podzbiory pełnej zgodności to {A,B}, {B,C}, {C,D}. Każde poszerzenie jednego z tych zbiorów o kolejną kartę wprowadzi co najmniej jedną parę niebliską. Przykładowo dodanie A do BC tworzyłoby niebliską AC.

W wersji B=12 otrzymujemy AB=11, BC=7, BD=5. Wszystkie trzy są niebliskie; jedyną parą S między różnymi kartami jest CD. Grupy łańcuchowe to {A}, {B}, {C,D}, a zarazem są to maximalne podzbiory pełnej zgodności. W obu wersjach prawdziwe są na przykład wypowiedzi „C i D są bezpośrednio bliskie” oraz „A i C nie są bezpośrednio bliskie”. Zdanie „A i D znajdują się w tej samej grupie połączonej” zależy od wersji B.

Nie wolno uznać B=3 tylko dlatego, że wtedy powstaje interesująca grupa. Fikcyjne możliwości pokazują zależność wniosku od danych. W razie braku dodatkowej karty raport powinien zachować tę warunkowość. Z drugiej strony brak B nie zmienia odległości między A i C. Nie ma więc podstaw, by wszystkie wyniki w tabeli oznaczyć jako nieustalone.

## E. Nowy warunek i osobne cechy

Przy S zachodzą LM (2), MN (2) i NO (2). LN (4), LO (6) i MO (4) nie zachodzą. Wszystkie cztery karty są połączone łańcuchem L–M–N–O. Maximalne zbiory pełnej zgodności to {L,M}, {M,N} i {N,O}. Nowa relacja R rozpatruje zarówno bliskość liczby, jak i identyczność tekstu koloru. LM spełnia R, podobnie NO; MN nie spełnia jej, choć nadal spełnia S. Pozostałe trzy pary również nie spełniają R, ponieważ już sam warunek S jest niespełniony. R daje dwie grupy {L,M} i {N,O}; w tym szczególnym zbiorze jest przechodnia, zwrotna i symetryczna. Każda para powiązana w obrębie grupy jest bezpośrednio powiązana, a między grupami nie ma żadnego połączenia.

Kontrprzykład uniwersalnej przechodniości R: U=1, V=3, W=5, wszystkie trzy karty mają napis czerwony. UV i VW spełniają oba warunki, lecz UW nie spełnia S, zatem nie spełnia R. Identyczność napisu nie ratuje przechodniości bliskości. To, że dostępny zbiór P6 miał przechodnią relację R, nie uzasadnia twierdzenia o każdym innym zestawie. Ważne jest oddzielenie własności wykazanej dla konkretnych elementów od twierdzenia o dowolnych elementach dziedziny. Nie sugerujemy żadnego rzeczywistego doboru cech.

## F. Zmiana opisu, nie danych

Alfa: grupy połączone to {F,G,H,I} oraz {J}. Bezpośrednie S zachodzi dla FG, GH, HI; wszystkie pozostałe pary różnych kart nie spełniają warunku. Beta: maximalne podzbiory pełnej zgodności to {F,G}, {G,H}, {H,I} oraz {J}. Gamma: żadna liczba się nie powtarza, dlatego klasy dokładnej równości to pięć singletonów. Raporty mogą równocześnie być poprawne, ponieważ odpowiadają na różne pytania. Nie jest to dowód sprzeczności danych.

Stwierdzenie „jedna grupa F,G,H,I” jest poprawne jako opis łańcuchowej grupy w alfa, ale błędne w beta, jeśli oznacza jeden zbiór pełnej zgodności. W beta para FI ma różnicę 6 i nie spełnia S. Pełna zgodność wymaga potwierdzenia każdej z sześciu różnych par w tej czwórce. W modelu liczbowym można to równoważnie sprawdzić, porównując największą i najmniejszą liczbę: największa możliwa różnica to różnica tych dwóch. Tutaj jest to 6. Zatem żadne przekopiowanie nazwy grupy nie może dostarczyć brakującej właściwości.

Raport wspólny: „F,G,H,I są połączone łańcuchem trzech bezpośrednio bliskich par, ale nie mają pełnej bezpośredniej zgodności. J nie jest połączone z innymi kartami. Dokładne liczby wszystkich pięciu kart są różne”. To opis wyłącznie podanego zestawu, nie twierdzenie o realnej porównywalności czegokolwiek.

## 🧭 Rubryka samodzielna bez punktów

| Umiejętność | Dowód rozumienia | Co poprawić, jeśli nie udało się |
|---|---|---|
| Różne relacje | Rozdzielono E, S oraz połączenie łańcuchowe | Nazwij własność sprawdzaną w każdej tabeli |
| Kontrprzykład | Podano dwie prawdziwe pary i jedną fałszywą skrajną | Oblicz właśnie trzecią różnicę |
| Zbiory pełnej zgodności | Wymieniono maximalne zbiory oraz odrębne podziały | Sprawdź, czy każda para zachodzi i czy można dodać kartę |
| Brak danych | Rozdzielono negatywny wynik od nieustalonego | Podaj warunkowe wyniki dwóch pełnych wersji |
| Raport | Zachowano dziedzinę i definicję relacji | Zamień ogólne „zgodne” na nazwę konkretnej właściwości |

Każdy wiersz możesz oznaczyć „umiem”, „powtórzę przykład” lub „potrzebuję wyjaśnienia”. Wróć do stacji C i spróbuj samodzielnie wytworzyć jeszcze dwa zestawy z jedną grupą połączoną, lecz odmienną liczbą par spełniających S. Nie oceniaj osób przez liczbę poprawnie wykonanych tabel. Fikcyjne wartości nie mogą służyć do decyzji klinicznych, diagnozy ani interpretacji rzeczywistych badań. Po zakończeniu możesz rozwiązać [odrębny zestaw samosprawdzenia](1_5_praktyka_pary_i_lancuch_samosprawdzenie.gift); nie stanowi formalnego banku.

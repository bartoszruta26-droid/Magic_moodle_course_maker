# ➕➖ 7.7. Praktyka formująca: liczba elementów i suma wag ze znakiem

**Moduł 7, temat 7.7: ostre zaburzenia wapniowe i potasowe.** Odrębny materiał przygotowawczy wyłącznie do nauki rozróżniania pojęć ilościowych z podstaw chemii i arytmetyki. Nie przedstawiamy parametrów klinicznych, objawów stanów nagłych, rozpoznań, badań, leczenia, substancji do podania, stężeń ani progów. Nie wykonuj doświadczeń chemicznych lub elektrycznych. Wszystkie dane odnoszą się do wymyślonych kart z żetonami, których wartości przypisano arbitralnie; nie opisują one żadnego konkretnego jonu, organizmu ani płynu. Materiał nieoceniany, do samodzielnej pracy na papierze.

## 🎯 Co będziesz umieć?

Wytłumaczysz, dlaczego jeden symbol o wadze +2 nie oznacza dwóch symboli o wadze +1, mimo że dają równą sumę ważoną. Oddzielisz cztery informacje: liczbę elementów, sumę dodatnią, wielkość sumy ujemnej i saldo. W modelu wykryjesz, kiedy saldo zerowe ukrywa obecność dodatnich i ujemnych wag oraz kiedy zgodność sumy nie wystarcza do ustalenia składu. Zachowasz rozróżnienie między liczbą symboli w poszczególnych kopertach a wynikiem po ich agregacji, oraz między brakiem danych a znaną wartością 0. Nauczysz się jasno opisywać, jaki rodzaj wielkości przedstawia zapis, bez przenoszenia fikcyjnej analogii do opieki medycznej.

## 📖 Podstawy pojęciowe

Według terminologii IUPAC jon jest cząstką posiadającą wypadkowy ładunek, a liczba ładunkowa wyraża relację ładunku cząstki do ładunku elementarnego. Podręczniki chemii pokazują, że równa liczba elementów różnych kategorii nie musi oznaczać równej wartości ich ładunków. To pojęciowe tło lekcji. Nie będziemy odwzorowywać rzeczywistych jonów ani przeliczać składu chemicznego. Zamiast tego użyjemy papierowych żetonów, których znaki +1,+2,−1,−2 oznaczają tylko umownie ustaloną wagę rachunkową. Nie jest to masa, ładunek elektryczny w jednostkach fizycznych, stężenie ani dawka.

W całej lekcji stosujemy tę samą legendę:

| Żeton | Umowna waga jednego elementu |
|---|---:|
| A | +1 |
| B | +2 |
| C | −1 |
| D | −2 |

Jeden B liczy się jako jeden element, ale ma wagę dodatnią dwa. Dwa A są dwoma elementami z wagą jeden każdy. Obydwa zapisy dają tę samą sumę dodatnią, różnią się jednak liczbą elementów i ich typem. Żeby zachować te informacje, nigdy nie zapisujemy wyłącznie samego salda bez deklaracji, co policzono. Jeśli karta AAB zawiera po dwa A i jedno B, jej liczba elementów wynosi trzy, a suma dodatnich wag cztery. Jeżeli dopiszemy C, liczba elementów wzrasta do czterech, dodatnia suma pozostaje cztery, a saldo zmniejsza się do trzech.

Ustalmy oznaczenia: N to liczba wszystkich żetonów; P to suma dodatnich wag (liczba nieujemna); M to wielkość sumy wag ujemnych, również zapisywana jako liczba nieujemna; W=P−M to saldo, które może mieć znak dodatni, ujemny lub zero. Wreszcie T=P+M to suma bezwzględnych wag. Nie mylimy M z wartością ujemną: jeśli żetony C,D ważą odpowiednio −1,−2, ich suma ze znakiem wynosi −3, natomiast M=3. Ważne, by stosować tę konwencję konsekwentnie. P i M nie są liczbą żetonów, a T nie jest sumą netto.

Saldo 0 w tym modelu oznacza tylko P=M. Nie oznacza braku symboli, równej liczby żetonów o przeciwnych znakach, identyczności dwóch kolekcji ani ich prawidłowości w odniesieniu do zdrowia. Karta pusta ma N=0, P=M=0. Karta BC C (jeden B i dwa C) ma N=3, P=2, M=2. Oba salda wynoszą zero. Przy porównywaniu kartek trzeba więc wymienić, które własności zostały zachowane, a które utracone przy sumowaniu. Nasz model nie przedstawia równowagi fizjologicznej ani zasad wyrównywania jakiegokolwiek zaburzenia.

![Cztery kroki: liczba, waga, saldo oraz skład](7_7_praktyka_liczba_symboli_i_waga.svg)

```mermaid
flowchart TD
 A["🟦 Żetony A, B, C, D"] --> B["N: liczba elementów"]
 A --> C["Wagi zgodnie z legendą"]
 C --> D["P: dodatnia; M: wielkość ujemnej"]
 D --> E["W=P−M; T=P+M"]
 B --> F["Porównanie różnych cech"]
 E --> F
```

Alternatywa tekstowa: liczbę żetonów liczymy oddzielnie od wag. Wagi rozdzielamy na dodatnie i ujemne, następnie obliczamy saldo i sumę bezwzględną. Wniosek o jednej cesze nie zastępuje informacji o składzie kart.

## 🧪 Rozwiązany przykład

Koperta X zawiera A,B,C,D. Mamy N=4. Dodatnie wagi: A=1 i B=2, więc P=3. Ujemnie oznaczone wagi: C=−1 i D=−2, więc M=3. Saldo W=3−3=0, suma bezwzględna T=6. Każdy z czterech typów występuje jeden raz. Dwa dodatnie i dwa ujemne żetony dają w tej konkretnej kopercie równe liczby elementów i równe sumy, ale nie jest to regułą wszystkich kopert.

Koperta Y zawiera B,C,C: N=3, P=2, M=2, W=0, T=4. Jej saldo jest identyczne jak X pomimo innych wartości N i T. Liczba dodatnich symboli to jeden, ujemnych dwa. Wniosek „saldo obu kopert jest zerowe” jest prawdziwy. Wniosek „obie koperty mają taki sam skład” jest nieprawdziwy. Zwróć uwagę, że nie dobieramy żadnego żetonu do rzeczywistej substancji. Jest to arytmetyka z umownymi wagami.

Pomyłka często powstaje przy liczeniu N: nie wolno liczyć B jako dwóch żetonów tylko dlatego, że ma zapis +2. Gdyby ktoś zapisał „liczba dodatnia 3” dla X, czytelnik nie wiedziałby, czy chodzi o trzy żetony, czy o sumę wag. Poprawny komunikat brzmi: „X ma dwa żetony dodatnio oznaczone, o sumie P=3, oraz dwa żetony ujemnie oznaczone, o wielkości M=3”. W praktyce dydaktycznej takie opisanie wielkości jest ważniejsze niż samo otrzymanie liczby zero.

## ✍️ Pięć stacji papierowych

Narysuj cztery rodzaje kart; wszystkie są symbolami arytmetycznymi. Korzystaj z tabeli legendy, zapisuj liczebności, nie wykonuj doświadczeń ani nie stosuj obliczeń do płynów, leków, pomiarów lub danych człowieka. Odpowiedzi a–d zapisz przed sprawdzeniem klucza. Możesz przedstawiać żetony tekstowo zamiast kolorami. Każdy znak dodatni lub ujemny ma znaczenie jedynie w przyjętym rachunku.

### Stacja 1. Taka sama suma, inne składy

| Koperta | Zawartość |
|---|---|
| J | A,A,C,C |
| K | B,C,C |
| L | B,D |
| M | A,B,D |

a. Policz N, osobno liczbę dodatnio i ujemnie oznaczonych elementów. Na razie nie sumuj wag. Porównaj liczbę oraz rodzaje żetonów J, K i L.

b. Dla każdej koperty oblicz P, M (wielkość sumy ujemnej), W i T. Użyj legendy, nie przypisuj wszystkim typom wartości bezwzględnej jeden. Sprawdź równanie W=P−M.

c. Wskaż koperty o takim samym saldzie. Porównaj ich liczebności oraz T. Wyjaśnij, czy zgodność pomiędzy saldem, P, M i T wystarcza do uznania dwóch kolekcji za identyczne.

d. Ktoś sugeruje, że koperta K ma dwie dodatnie karty, ponieważ P=2. Zapisz poprawną odpowiedź, odróżniając typ B od dwóch A oraz wskazując rzeczywistą liczbę dodatnich kart. Nie interpretuj modelu klinicznie.

### Stacja 2. Znak i wielkość sumy

| Koperta | Zawartość |
|---|---|
| R | A,A,D |
| S | B,B,C |
| U | D,D,A |
| V | brak żetonów |

a. Oblicz N, P, M, W i T dla czterech kopert. Podaj znak W oraz słownie, czy dodatnia suma wag jest większa, równa czy mniejsza od ujemnej wielkości M.

b. W których przypadkach W=0? Czy z tego wynika jednakowa liczba symboli? Podaj konkretny kontrprzykład, używając R i V.

c. Porównaj S i U: wielkości W mogą mieć tę samą wartość bezwzględną, ale inne znaki. Wyjaśnij, jaką informację stracisz, gdy zapiszesz wyłącznie |W|. Następnie zapisz, czy T obu jest takie samo.

d. Kolega obliczył dla U „P−(−M)” i dostał dodatni wynik. Popraw rachunek zgodnie z naszą definicją M. Wyjaśnij różnicę między podpisaną sumą wag ujemnych (−M) a wielkością sumy M, bez odnoszenia się do jakichkolwiek realnych jednostek.

### Stacja 3. Agregacja bez zmiany zawartości

Rozważ dwa osobne zestawy kart w archiwum papierowej biblioteki: Półka I i Półka II. Nie są one przestrzeniami ciała ani przedziałami fizjologicznymi. Półka I zawiera dwie karty B i jedną C, Półka II dwie karty D i jedną A.

a. Dla każdej półki oblicz N, P, M, W i T. Zapisz, czy saldo jest dodatnie czy ujemne. Nie przeliczaj wag na żadne realne wielkości.

b. Stwórz zapis łączny dla obu półek, bez ruszania kart. Oblicz N, P, M, W i T. Czy zerowe saldo łącznego zestawienia dowodzi zerowego salda każdej półki?

c. W drugim archiwum Półka I zawiera B,D, a Półka II A,C. Zbuduj łączne zestawienie, porównaj je z pierwszym N i T. Które cechy są wspólne, a które pozwalają odróżnić archiwa?

d. Zaproponuj dwuzdaniowy opis dla raportu zliczeń: jedno zdanie o pełnym zbiorze, drugie o dwóch składowych. Nie przypisuj żadnych mechanizmów: łączne sprawozdanie nie oznacza przemieszczenia kart ani wyrównania ich wag.

### Stacja 4. Nieznana waga a zerowe saldo

Zawartość koperty Z odnotowano jako A,B,C,?; wiadomo, że znak ? oznacza dokładnie jeden żeton, którego typ nie został zapisany. Dopuszczalne typy to A, B, C lub D. Nie oznacza pustego pola.

a. Oblicz N wszystkich żetonów, a także P, M i W dla trzech odczytanych typów. Oznacz saldo pełnej koperty jako nieustalone, dopóki brak nie jest wyjaśniony.

b. Rozważ kolejno cztery hipotetyczne wersje: Z-A, Z-B, Z-C, Z-D. Zapisz P, M, W, T dla każdej wersji. Potraktuj je jako alternatywne warianty jednej koperty, nie cztery oddzielne obserwacje.

c. Wybierz wersję, w której W=0, i wyjaśnij, dlaczego nie wolno uznać jej za rzeczywisty skład tylko dlatego, że saldo wyszło zero. Jakie dodatkowe założenie o pełnej kopercie byłoby potrzebne do takiego wniosku arytmetycznego?

d. Zbuduj komunikat „liczba znana, skład częściowo nieznany”. Podaj możliwy zakres W, zaznacz, że nie jest przedziałem ufności, i odróżnij go od nieznanej wartości klinicznej. Nie proponuj uzupełniania, zastępowania ani podawania rzeczywistych substancji.

### Stacja 5. Od sum do składu: odwrócone rozumowanie

W papierowym katalogu część opisów to jedynie N, P, M; symbole pozostają nieudokumentowane. Nie wolno zakładać jednego składu, jeśli istnieje kilka zgodnych możliwości.

| Etykieta | N | P | M |
|---|---:|---:|---:|
| X1 | 3 | 2 | 2 |
| X2 | 2 | 2 | 2 |
| X3 | 4 | 2 | 2 |
| X4 | 3 | 3 | 1 |

a. Dla każdej etykiety oblicz W i T. Które etykiety mają jednakowe saldo i sumę bezwzględną, ale różnią się liczbą elementów? 

b. Podaj dwie możliwe kolekcje dla X1, przestrzegając każdego warunku. Wypisz ich typy i sprawdź rachunek. Wyjaśnij, co oznacza istnienie dwóch możliwości dla odtworzenia składu z samej tabeli.

c. Podaj jedną kolekcję dla każdej X2 i X3. Sprawdź, czy mogą zawierać tyle samo żetonów typu B. Pokaż, jak liczba elementów ogranicza możliwe kombinacje przy ustalonej sumie.

d. Dla X4 podaj możliwą kolekcję oraz argument, dlaczego jej saldo nie jest zerowe. Zakończ zdaniem: jakie informacje należy zachować obok oznaczenia salda, aby inny uczeń mógł odtworzyć Twój papierowy rachunek. Ani W, ani T nie mają w tej lekcji jakiegokolwiek progu fizjologicznego.

## 🌍 Otwarte źródła pojęciowe i media

- [IUPAC Gold Book, ion](https://goldbook.iupac.org/terms/view/I03158), EN, definicja terminologiczna, dostęp publiczny; tło pojęcia ładunku, bez przenoszenia go do ćwiczeń klinicznych.
- [IUPAC Gold Book, charge number](https://goldbook.iupac.org/terms/view/C00993), EN, definicja liczby ładunkowej; odróżnienie liczby cząstek i wielkości podpisanej.
- [OpenStax Chemistry 2e, Ionic and Molecular Compounds](https://openstax.org/books/chemistry-2e/pages/2-6-ionic-and-molecular-compounds), EN, podstawy pojęć ilościowych w chemii. Nie wykorzystujemy reakcji ani sposobów przygotowania substancji.
- [Zintegrowana Platforma Edukacyjna, Wiązanie jonowe](https://zpe.gov.pl/a/wiazanie-jonowe/D9yKLOHDH), PL, publiczny materiał szkolny; schematyczne rozróżnienie znaków.
- [Khan Academy, Introduction to ions](https://www.youtube.com/watch?v=zTUnjPALX_U), 2017 według publicznych metadanych, EN, wprowadzenie do pojęcia i znaku ładunku.
- [Khan Academy, Naming ions and ionic compounds](https://www.youtube.com/watch?v=ptAw20kem90), 2017 według metadanych, EN, odsyłacz do podstaw terminologii; nie odtwarzamy przykładów reakcji.
- [FuseSchool, Properties of Ionic Substances](https://www.youtube.com/watch?v=AGD5pIXXt4o), 07.12.2015, EN, fundacja edukacyjna; opis udostępniony publicznie deklaruje CC BY-NC, nie potwierdzono warunków dalszego wykorzystania. Nie pobieramy ani nie modyfikujemy nagrania.

Linki i publiczne opisy sprawdzono, materiałów wideo nie oglądano. Dostęp publiczny nie oznacza zgody na kopiowanie; nie kopiujemy żadnych nagrań, ilustracji ani doświadczeń. Brak trafnych potwierdzonych filmów CZ/RU/ZH w tym przebiegu. Własne grafiki odnoszą się do żetonów. Wymagana recenzja dydaktyczna przed zastosowaniem w kursie. Nie ma związku między liczbami w tym ćwiczeniu a wartościami medycznymi.

## 🔄 Dalej

Porównaj rozwiązania z [kluczem](7_7_praktyka_liczba_symboli_i_waga_klucz.md), skorzystaj z [12 pytań](7_7_praktyka_liczba_symboli_i_waga_samosprawdzenie.md). Opcjonalna pomoc wizualna [H5P](../h5p/7_7_praktyka_liczba_symboli_i_waga.h5p) bazuje na autorskich czterech fazach; nie jest zaimportowana do Moodle. Praca nie wpływa na oceny.

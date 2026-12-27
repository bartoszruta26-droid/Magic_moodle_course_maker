# 1.5 🧩 Zgodność par i zgodność całego łańcucha

## Samodzielna praktyka formacyjna

Materiał uzupełniający do tematu 1.5: wprowadzenie do metod diagnostycznych, wyłącznie w zakresie ogólnego rozumowania o porównywalności informacji. Nie odtwarza żadnej metody medycznej. Wszystkie liczby w poniższych tabelach są wymyślonymi, bezwymiarowymi indeksami papierowego katalogu ozdób. Nie są wynikami badań, normami, tolerancjami klinicznymi, wartościami granicznymi żadnych urządzeń, stężeniami ani danymi osób. Nie wykonujemy pomiarów, zabiegów, oceny stanu zdrowia lub porównań rzeczywistych materiałów. Ćwiczenie nie jest oceniane i nie zmienia lekcji, banku ani formalnych zasad zaliczenia.

Przewidywany czas: około 55 minut. Ołówek, kilka kartek oraz możliwość narysowania prostych tabel wystarczą. Odpowiedzi można zachować dla siebie. Po pracy porównaj je z [osobnym kluczem](1_5_praktyka_pary_i_lancuch_klucz.md) i wykonaj [samokontrolę GIFT](1_5_praktyka_pary_i_lancuch_samosprawdzenie.gift) wyłącznie jako odrębny zestaw z komentarzami. Nie wgrywaj go do banku oceniania.

## 🎯 Kompetencja

Gdy dwa źródła opisano jako podobne, a następnie drugie i trzecie także uznano za podobne, trzeba rozważyć, czy wolno przenieść pierwszą relację na ostatnią parę. W tym celu odróżnimy:

- dokładną zgodność cechy od bliskości według ustalonego w fikcyjnym zadaniu warunku;
- symetrię od przechodniości;
- grupę elementów połączonych ciągiem poprawnych par od grupy, w której każda para spełnia tę samą bezpośrednią regułę;
- zmianę definicji relacji od odkrycia nowej informacji o zapisanej cesze.

Nie jest to metoda tworzenia norm, wybierania progów ani kwalifikowania rzeczywistych urządzeń lub ludzi. Zajmujemy się wyłącznie skończonymi przykładami matematycznymi. Praktyczne znaczenie polega na umiejętności czytania opisów porównawalności: zdanie o jednej parze nie wystarcza do dowolnego wniosku o większej rodzinie rekordów.

## 📖 Model relacji

Przyjmijmy, że obiekty papierowe oznaczone są literami, a każdy otrzymuje umowną liczbę x oraz etykietę koloru zapisaną tekstem. Wszystkie wartości są z góry wymyślone. Relacja E zachodzi między dwiema kartami wtedy, gdy ich liczby są dokładnie identyczne. Dwie różne karty o tej samej liczbie są równoważne w zakresie liczby, lecz nie stają się przez to jednym obiektem materialnym. Dokładna równość liczb jest zwrotna (każda liczba jest równa sobie), symetryczna i przechodnia. W szczególności, jeśli A ma tę samą liczbę co B, a B tę samą co C, to A i C mają tę samą liczbę.

Relacja S w naszym modelu jest inna. Definiujemy ją przez papierową regułę: wartości x i y są bliskie S, jeśli ich bezwzględna różnica nie przekracza dwóch abstrakcyjnych kroków liczbowych. Wybór liczby dwa jest arbitralnym elementem tego wymyślonego zadania, nie propozycją jakiegokolwiek standardu. Relacja nadal jest zwrotna oraz symetryczna. Lecz dla liczb 1, 3 i 5 pierwsza i druga są bliskie oraz druga i trzecia są bliskie, natomiast pierwsza i trzecia różnią się o cztery. To kontrprzykład do przechodniości.

Istnieją co najmniej dwa różne sposoby opisywania zestawu. W opisie łańcuchowym elementy są powiązane przez pewien ciąg par S. W opisie pełnej zgodności wszystkie pary w rozważanej grupie muszą bezpośrednio spełniać S. Drugie wymaganie jest mocniejsze: grupa pełnej zgodności jest również połączona, ale grupa połączona nie musi mieć pełnej zgodności. Czasem dwa małe zbiory o pełnej zgodności się przecinają. Wówczas nie zawsze można utożsamić je z rozłącznymi klasami równoważności. Jeśli utworzymy osobną relację „istnieje łańcuch”, to opisuje ona inną cechę niż pierwotna bliskość bezpośrednia.

Ważne jest jawne podanie dziedziny: pracujemy na kartach z dostępnymi liczbami. Brak zapisu liczbowego nie oznacza zera. Nie orzekamy wtedy prawdziwości S, lecz wskazujemy, że nie możemy sprawdzić tej pary na podstawie dostępnych danych. Nie rozszerzamy też dowolnie relacji na inne cechy, na przykład na kolor czy nazwę zestawu.

| Właściwość | Dokładna równość E | Bliskość S w tym ćwiczeniu |
|---|---|---|
| Karta z samą sobą | Tak | Tak, jeśli liczba jest znana |
| Zamiana kolejności | Zachowuje wynik | Zachowuje wynik |
| Dwa kolejne powiązania | Rozstrzygają powiązanie skrajne | Nie muszą go rozstrzygać |
| Grupy rozłączne wynikające z relacji | Tak | Nie wynika bez dodatkowej definicji |

![Bezpośrednie pary i połączenie przez łańcuch](1_5_praktyka_pary_i_lancuch.svg)

```mermaid
flowchart LR
 A["A: 1"] ---|"S: tak"| B["B: 3"]
 B ---|"S: tak"| C["C: 5"]
 A -.- C
```

Alternatywa tekstowa: A jest bliskie B, B jest bliskie C, lecz A nie jest bliskie C. Wszystkie trzy są w jednej grupie połączonej, ale nie mają pełnej bezpośredniej zgodności. [Autorski pakiet H5P](../h5p/1_5_praktyka_pary_i_lancuch.h5p) przedstawia to poprzez cztery punkty odkrywania, cztery fazy, oryginalną animację oraz trzy pytania z wyjaśnieniami. Alternatywą jest tabela i klucz, bez odtwarzania animacji. Sprawdzono statycznie archiwum i zależności, lecz nie potwierdzono uruchomienia w Moodle.

## 🧪 Rozwiązany przykład

Katalog Mewa ma cztery karty: A z liczbą 1, B z 3, C z 5 oraz D z 10. Używamy tylko umownej relacji S opisanej powyżej. W tabeli sześciu różnych nieuporządkowanych par otrzymujemy AB: 2, AC: 4, AD: 9, BC: 2, BD: 7, CD: 5. Zatem bezpośrednio zachodzą tylko AB i BC. Skoro połączone są A–B–C, tworzą jedną grupę łańcuchową; D pozostaje osobne w zakresie tego zestawu. Jednak AC nie zachodzi. Maximalne podzbiory pełnej zgodności mają tutaj postać {A,B}, {B,C} oraz {D}. Słowo maximalny oznacza, że nie można dodać do danego zbioru kolejnej karty, zachowując zgodność wszystkich par. B należy do dwóch takich podzbiorów, lecz nie potwierdza to, że A jest bliskie C. Nie są to rozłączne klasy wynikające z E. W relacji E, przy różnych liczbach, każda karta jest osobną klasą.

Gotowe zdanie raportujące: „A, B i C są połączone łańcuchem par S. Nie tworzą grupy pełnej bezpośredniej zgodności, ponieważ AC ma różnicę czterech kroków. D pozostaje odrębne przy dostępnych kartach”. To precyzyjniejszy opis niż samo „wszystkie trzy są zgodne”.

## 📝 Sześć stacji

### A. Dokładna liczba a karta

Fikcyjna wystawa P1 ma karty P i Q po 4, R z 6, T z 8. P ma etykietę koło, Q kwadrat, R koło, T trójkąt. Sporządź osobno wykaz klas równości liczby E i tabelę czterech kart dla S. Wskaż łańcuch, w którym każde sąsiednie powiązanie jest poprawne, lecz para końcowa nie jest. Nie przypisuj wszystkim kartom w tej grupie tego samego kształtu. Zapisz przykład wypowiedzi opisującej wyłącznie równość liczby P i Q, bez stwierdzenia ich tożsamości. Potem uzasadnij, dlaczego różne etykiety nie podważają tej równości, choć mogą podważyć inną relację obejmującą obie cechy.

### B. Grupowanie i wspólna karta

Zestaw P2: A=0, B=1, C=2, D=3, E=8. Wyznacz wszystkie pary bezpośrednio bliskie, a następnie grupy połączone. Wymień maximalne zbiory pełnej zgodności. Wskaż, które karty należą do więcej niż jednego takiego zbioru. Uzasadnij, dlaczego nie można z nich wyprowadzić rozłącznego podziału bez przyjęcia dodatkowego warunku grupowania. Wymyśl dwa różne rozłączne podziały, w których każda wewnętrzna para spełnia S, lecz niekoniecznie zachowano wszystkie pary S.

### C. Identyczny łańcuch, różna zgodność

Katalog P3 ma A=0, B=2, C=4 i D=6. Katalog P4 ma A=1, B=1, C=2 i D=3. Każdy zawiera cztery wskazane karty. Sprawdź, czy obydwa dają jedną grupę łańcuchową. Ile spośród sześciu różnych par spełnia S w każdym katalogu? Czy wynik grupowania pozwala odtworzyć pełną tabelę par? Napisz dwa zdania, które przekazują najpierw wspólne, a potem odmienne właściwości obydwu zestawów, bez używania ogólnego słowa „zgodne” bez dopowiedzenia.

### D. Brakująca karta

P5 zawiera A=1, B=?, C=5 oraz D=7. Pole B jest nieznane, lecz w ćwiczeniu rozważamy dwie możliwe pełne wersje: B=3 albo B=12. Najpierw wypisz pary, które można sprawdzić bez B. Zapisz, które pary pozostają nieustalone. Dla każdej pełnej wersji pokaż odpowiednio grupy połączone i maximalne podzbiory pełnej zgodności. Nie wybieraj B na podstawie oczekiwanego wyniku grupowania. Podaj jedno zdanie, które jest prawdziwe w obu wersjach, i jedno, które od nich zależy.

### E. Nowy warunek i osobne cechy

P6 zawiera L=2, M=4, N=6, O=8. L i M mają napis czerwony; N i O mają napis niebieski. Najpierw rozważ S. Następnie nowa reguła R wymaga jednocześnie S i identycznego napisu koloru. Porównaj wszystkie bezpośrednie pary i grupy. Czy R w tym konkretnym zbiorze jest przechodnia? Wymyśl oddzielny trzykartowy kontrprzykład, w którym wszystkie trzy napisy są identyczne, lecz R nie jest przechodnia. Co pokazuje ta para przypadków? Wyjaśnij różnicę między właściwością relacji w tym zbiorze a twierdzeniem obowiązującym we wszystkich możliwych zbiorach.

### F. Zmiana opisu, nie danych

P7: F=0, G=2, H=4, I=6, J=20. Wszystkie liczby są dostępne. Wariant raportu alfa informuje o grupach połączonych, beta o maximalnych podzbiorach pełnej zgodności, gamma o klasach dokładnej równości. Sporządź trzy raporty, nie zmieniając żadnych danych źródłowych. Następnie redaktor chce skopiować „jedna grupa” z alfa do beta bez żadnego dopowiedzenia. Wyjaśnij, dlaczego jest to zmiana znaczenia. Zaproponuj krótką wersję poprawnego wspólnego raportu i dołącz warunek, po którym zamiast samej informacji o połączeniu moglibyśmy powiedzieć, że wszystkie pary bezpośrednio spełniają S.

## 📚 Źródła i multimedia

- [MIT OpenCourseWare, Basic Analysis, 18.100A](https://ocw.mit.edu/courses/18-100a-real-analysis-fall-2020/mit18_100af20_basic_analysis.pdf), wykład matematyczny EN, 2020: formalne własności relacji równoważności. Zastosowanie do arbitralnego katalogu jest odrębnym autorskim przykładem.
- [Dr Trefor Bazett, Equivalence Relations – Reflexive, Symmetric, and Transitive](https://www.youtube.com/watch?v=T6RUxvJR8i4), 08.07.2017, EN, region niepotwierdzony w metadanych; porównanie trzech własności relacji.
- [Tecnológico de Costa Rica, Relación de equivalencia: ejemplo 1, parte a (transitiva)](https://repositoriotec.tec.ac.cr/items/42f6c879-a951-47f7-9769-9bf72cac9bcb), Kostaryka, ES, metadane wskazują ok. 2019, dokładna data niepotwierdzona; demonstra­cja przechodniości, nie procedura badawcza.
- [IIT Madras / NPTEL, Discrete Mathematical Structures](https://nptel.ac.in/courses/106106094?tab=lessons), Indie, metadane EN, data konkretnych wykładów niepotwierdzona; wykład Equivalence Relations and Partitions dla porównania podziałów i relacji.

Zweryfikowano publiczne opisy 27.12.2026; nie potwierdzono odtwarzania, napisów ani licencji wszystkich filmów. Linkujemy wyłącznie do źródła, nie kopiujemy obrazów, nagrań, muzyki ani fragmentów wykładów. Wszystkie dane, schemat i animacja w pakiecie są autorskie. Nie jest to materiał pozwalający wyciągać wnioski o rzeczywistych wynikach, osobach lub systemach medycznych.

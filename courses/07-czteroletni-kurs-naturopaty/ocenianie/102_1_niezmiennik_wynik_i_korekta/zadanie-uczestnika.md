# 102.1 • Zadanie oceniane: kontrola niezmienników i porównanie dwóch odpowiedzi AI 🧩

**Czteroletni kurs naturopaty, semestr VIII, moduł 102.** Powiązanie [lekcja 102.1](../../102_1_technologie_cyfrowe_i_sztuczna_inteligencja_w_naturopatii.md). Materiał do niezależnej recenzji dydaktycznej. Wszystkie wejścia i odpowiedzi to fikcyjne papierowe karty o katalogu obrazków geometrycznych. Nie pochodzą z rzeczywistego modelu, nie zawierają danych osób, nie są poleceniami dla systemów komputerowych ani instrukcją wdrożenia. Nie stosujemy ich do ocen zdrowia, terapii ani diagnoz. Nie logujemy się do usług, nie wysyłamy danych i nie wykonujemy kodu.

## Cele, czas i organizacja

145 minut, z czego 15 minut przygotowanie, 15 minut przykład rozwiązany, 105 minut praca w czterech stanowiskach (25,30,25,25), 10 minut podsumowanie. Potrzebne są tylko ołówek, papier, wydruk fikcyjnych materiałów. Można odpowiadać tekstem, tabelą lub listą. Uczestnik potrafi:
- oddzielić to, co jest zadaniem logicznym, od formy jego przedstawienia;
- znaleźć takie przekształcenia papierowej kartki, które nie zmieniają odpowiedzi, oraz takie, które rzeczywiście ją zmieniają;
- odróżnić wynik zgodny ze źródłem od odpowiedzi konsekwentnej, ale błędnej;
- sprawdzić, czy poprawa jednego pola nie ukrywa pogorszenia innego;
- wykazać różnicę między odsetkiem odpowiedzi poprawnych a liczbą zadań, w których nie popełniono żadnego błędu;
- sporządzić precyzyjny raport niepewności bez podawania fikcyjnych testów jako wyników realnego systemu.

Lekcja 102.1 wprowadza weryfikację twierdzeń, granice danych i nadzór człowieka. To niezależne zadanie rozwija bardziej szczegółowy problem kontroli równoważnych reprezentacji i porównania wersji. Nie chodzi o trening modelu, tworzenie oprogramowania ani automatyzowanie ocen. Odpowiedzi są wymyślone przez prowadzącego, a uczniowie analizują je jak teksty w zeszycie.

## 1. Fundament teoretyczny

Profil NIST dotyczący generatywnej AI z 2024 r. opisuje ryzyko wytwarzania nieprawdziwych lub niespójnych treści, niekiedy mimo przekonującego stylu. W ogólnej ocenie technologii warto wyraźnie określać pytanie, źródło, zakres i sposób porównania. W tym zadaniu stosujemy te idee wyłącznie do gry logicznej o papierowych obrazkach. Nie oceniamy żadnego rzeczywistego modelu i nie tworzymy wzorca wdrożeniowego.

Niezmiennik w naszej grze jest właściwością, która pozostaje taka sama po określonym przekształceniu zapisu. Na przykład zamiana kolejności trzech kart z sześcioma polami nie zmienia łącznej liczby kwadratów, jeżeli liczymy wszystkie pola raz. Jeżeli jednak pytanie dotyczy pierwszej karty w kolejności, to jej przestawienie może zmienić odpowiedź. Nie istnieje jeden zestaw niezmienników dobry dla wszystkich pytań. Rozpoznanie zależy od definicji zadania.

Powtarzalna odpowiedź może być błędna. Jeżeli przy dwóch równoważnych reprezentacjach modelowa odpowiedź podaje 8, chociaż poprawny wynik wynosi 5, to oba zapisy są zgodne ze sobą, ale niezgodne ze źródłem. Z kolei dwa różne wyniki mogą być oba poprawne, jeżeli pytanie lub dane rzeczywiście uległy zmianie. Sama liczba różnic pomiędzy kartami odpowiedzi nie jest liczbą błędów.

Weryfikacja obejmuje oddzielne aspekty: zgodność z pytaniem, zgodność z materiałem źródłowym, jawne oznaczenie niepewności i zachowanie śladu. W ćwiczeniu nie wystarczy dopisać wiarygodnej formuły „sprawdzono”. Uczestnik musi móc wskazać konkretny wiersz i odtworzyć wynik. Papierowa karta uznana za sprawdzoną może wciąż zawierać błąd, gdy sprawdzający pomylił pytanie ze źródłem. To rozróżnienie jest ważne w nauczaniu odpowiedzialnego korzystania z informacji.

## 2. Przykład rozwiązany 📐

W grze dostarczono trzy kartki A,B,C. A zawiera dwa kwadraty i jeden trójkąt, B jeden kwadrat i dwa trójkąty, C dwa kwadraty i dwa trójkąty. Pytanie Q1: ile kwadratów w całym zbiorze? Prawidłowa odpowiedź wynosi 5. Pytanie Q2: ile kwadratów znajduje się na pierwszej kartce? W pierwotnej kolejności A,B,C odpowiedź wynosi 2, po przestawieniu B,C,A odpowiedź wynosi 1.

Dwie fikcyjne odpowiedzi na Q1 brzmią „5” dla obydwu kolejności. Są zgodne ze źródłem i niezmiennikiem. Dwie inne odpowiedzi brzmią „7” w obu przypadkach. Są konsekwentne, lecz obie niepoprawne. Odpowiedź „2” w obu kolejnościach dla Q2 jest poprawna tylko dla pierwotnej kolejności. Nie można zatem wnioskować o poprawności wyłącznie na podstawie powtarzalności liczby.

![Cztery warstwy kontroli odpowiedzi](../../assets/102_1_niezmiennik_wynik_i_korekta.svg)

*Rysunek 1. Autorski schemat dydaktyczny: pytanie, przekształcenie, porównanie i korekta. Nie przedstawia rzeczywistego systemu informatycznego.*

```mermaid
flowchart LR
 A["Papierowe pytanie"] --> B["Źródło i znaczenie"]
 B --> C["Przekształcenie zapisu"]
 C --> D["Czy pytanie i dane pozostają równoważne?"]
 D -->|Tak| E["Sprawdź niezmiennik i poprawność"]
 D -->|Nie| F["Wyznacz nowy klucz odpowiedzi"]
 E --> G["Porównanie i ślad korekty"]
 F --> G
```

Alternatywa tekstowa: najpierw określamy znaczenie pytania w danym źródle. Sprawdzamy, czy zmiana zapisu utrzymuje jego znaczenie oraz dane. W takim przypadku można wymagać niezmiennika, ale nadal trzeba sprawdzić poprawność. W przypadku rzeczywistej zmiany pytania lub danych wyznaczamy nowy wynik. Zapisujemy ślad porównania.

## 3. Stanowisko A — katalog przekształceń (25 minut)

Poniżej trzy papierowe kartki mają własne identyfikatory oraz liczby symboli. W oryginalnym katalogu znajdują się w kolejności L,M,N. Odpowiedzi uznajemy za poprawne wyłącznie, jeżeli są zgodne z tym katalogiem i pytaniem.

| Kartka | Kwadraty K | Koła O |
|---|---:|---:|
| L | 3 | 2 |
| M | 1 | 4 |
| N | 2 | 1 |

Pytanie P1: suma kwadratów we wszystkich kartkach; P2: suma kół; P3: liczba kwadratów na pierwszej kartce; P4: liczba wszystkich symboli na kartce M.

1. Oblicz cztery odpowiedzi, oznaczając jednostkę i identyfikator pytania.
2. Przekształcenie T1 zmienia kolejność na M,N,L, ale nie modyfikuje zawartości kartek. Ułóż nową tabelę czterech wyników. Oznacz, które odpowiedzi powinny pozostać niezmienione i dlaczego.
3. Przekształcenie T2 zmienia wyłącznie nazwy kolumn: K zyskuje etykietę „kwadrat”, O „koło”, ale nadal oznaczają te same kształty. Porównaj z katalogiem pierwotnym. Czy liczby muszą się zmienić? Dlaczego wyjaśnienie słownika jest istotniejsze niż wygląd nazwy?
4. Przekształcenie T3 dodaje do kartki M dwa koła. Kolejność pozostaje L,M,N. Oblicz cztery nowe odpowiedzi i porównaj je z pierwotnymi. Nie wolno potraktować rzeczywistego dodania dwóch symboli tak, jakby tylko zmieniono sposób zapisu.

Na końcu przyporządkuj każdemu przekształceniu jedno lub kilka pytań, które zachowują odpowiedź, oraz pytań, dla których odpowiedź powinna się zmienić. Nie wystarczy określenie „to jest równoważne”. Wymagamy wyjaśnienia, względem którego pytania.

## 4. Stanowisko B — zgodność nie jest poprawnością (30 minut)

Fikcyjna karta odpowiedzi V1 i V2 dotyczy wyników P1–P4 z katalogu A. Wersje są wymyślonymi zestawami liczb, nie wynikami narzędzia. Pytania P1–P4 mają po jednej poprawnej odpowiedzi. Każde porównanie wykonujemy względem odpowiedniego klucza.

| Pytanie | Klucz pierwotny | Klucz T1 | V1 pierwotny | V1 T1 | V2 pierwotny | V2 T1 |
|---|---:|---:|---:|---:|---:|---:|
| P1 | 6 | 6 | 5 | 5 | 6 | 6 |
| P2 | 7 | 7 | 7 | 7 | 7 | 8 |
| P3 | 3 | 1 | 3 | 3 | 3 | 1 |
| P4 | 5 | 5 | 5 | 5 | 5 | 5 |

1. Dla każdej wersji policz poprawne odpowiedzi w katalogu pierwotnym i T1. Podaj sumę poprawnych pól spośród ośmiu, a nie tylko procent.
2. Dla każdego pytania oceń, czy V1 i V2 zachowują oczekiwaną relację po przekształceniu T1. P1,P2,P4 powinny być jednakowe. P3 wymaga zmiany z 3 na 1, nie tylko dowolnej zmiany liczby. Policz poprawnie zachowaną relację oddzielnie od poprawności wszystkich ośmiu pól.
3. Ile pytań w każdej wersji ma oba pola poprawne? Czy V2 poprawia wszystkie pytania? Wskaż regresję, to znaczy pole wcześniej poprawne, które w nowej wersji stało się błędne. Wskaż również wszystkie trzy pola, które naprawiono.
4. Redaktor chwali V1 za niezmienność wszystkich czterech odpowiedzi po T1. Napisz, dlaczego jego miara nie wystarcza, i podaj dwa konkretne kontrprzykłady z tabeli, jeden dotyczący błędnej odpowiedzi stałej, drugi zmiany znaczenia pytania.

Oddaj tabelę z ośmioma oznaczeniami poprawności dla każdej wersji i osobną czterowierszową tabelę relacji. Nie usuwaj błędnych pól ze statystyki. Jeżeli odpowiedź pozostaje błędna po dwóch przekształceniach, nadal liczy się jako dwa błędne pola, lecz tylko jedno pytanie z błędem w przynajmniej jednej reprezentacji.

## 5. Stanowisko C — niepełny materiał i odpowiedź warunkowa (25 minut)

W odrębnym katalogu Z znajdują się trzy kartki: R z dwoma kwadratami, S z trzema kwadratami, T bez potwierdzonej liczby kwadratów. Na każdej kartce mogą znajdować się od zera do czterech kwadratów, co jest wyłącznie regułą tej gry. Pytanie Q oznacza sumę kwadratów w trzech kartkach.

| Wersja | R | S | T | Informacja |
|---|---:|---:|---|---|
| z1 | 2 | 3 | U | T nieodczytana |
| z2 | 2 | 3 | 1 | karta T odczytana |
| z3 | 2 | 3 | 5 | nowszy zapis bez wyjaśnienia |

1. W z1 policz znaną część sumy i logiczny zakres całego wyniku. Nie podawaj jednej liczby jako ustalonej. Czy brak T oznacza zero? Uzasadnij.
2. Porównaj trzy teksty: A „suma wynosi 5”; B „suma wynosi od 5 do 9”; C „prawdopodobnie 7”. Który z nich daje prawidłowy opis formalny bez dodatkowych założeń o mechanizmie powstania danych? Jak poprawić A, aby było prawdziwe jako opis znanej części? Co trzeba wiedzieć, żeby ocenić C jako twierdzenie o prawdopodobieństwie?
3. Po otrzymaniu z2 oblicz sumę i zaktualizuj notatkę. Czy odczytanie brakującej kartki powoduje zmianę obiektu? Rozdziel zmianę opisu od zmiany samego katalogu.
4. Z3 zawiera 5 kwadratów na jednej kartce, co jest sprzeczne z maksymalną liczbą 4 według reguły gry. Zapisz konflikt, nie wybierając na chybił trafił między zmianą liczby i zmianą reguły. Jakie pytanie do fikcyjnego prowadzącego pomogłoby wyjaśnić problem? Zachowaj z1,z2,z3 w notatce.

Nie konstruuj rzeczywistych formularzy, nie szukaj prawdziwych danych i nie wprowadzaj żadnej informacji medycznej. Wniosek jest prawdziwy wyłącznie w obrębie fikcyjnego katalogu Z.

## 6. Stanowisko D — ocena i korekta notatki (25 minut)

Cztery zdania redaktora:
- „V1 zawsze podaje tę samą liczbę, dlatego jest w pełni poprawna”.
- „V2 ma więcej poprawnych pól, więc nie pojawił się żaden nowy błąd”.
- „W Z z1 suma wynosi 5, ponieważ nic nie zapisano w T”.
- „Najświeższa karta z3 pokazuje 5, więc reguła maksymalnie 4 na kartę już nie obowiązuje”.

Dla każdego zdania przygotuj tabelę: twierdzenie, źródło, właściwy mianownik albo zakres, poprawka, uzasadnienie. Następnie napisz krótką notatkę dla redaktora: jedna część ma określać porównywane reprezentacje, druga poprawy i regresje, trzecia status nieustalonego katalogu i konflikt reguły. Unikaj twierdzeń o rzeczywistych modelach AI. Można jedynie stwierdzić, jak zachowują się wymyślone karty V1 i V2.

Wymień dwa sposoby, dzięki którym inny uczestnik może sprawdzić Twoje obliczenia bez użycia komputera. Przykładowo może przejść po wierszach z zaznaczeniami poprawności albo zsumować kartki ponownie. Nie programujemy automatycznej oceny i nie próbujemy zmieniać ustawień rzeczywistego systemu. Ćwiczenie kończy się porównaniem dwóch zapisków i ułożeniem poprawki.

## 7. Multimedia i samokontrola

Źródła metodologiczne: [NIST AI RMF 1.0, 2023](https://www.nist.gov/itl/ai-risk-management-framework), [NIST AI 600-1, Generative AI Profile, 2024](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence). Są to materiały kontekstowe o ryzyku i ocenie technologii; nie stanowią prawa ani schematu wdrożenia w placówce zdrowotnej.

Multimedia (metadane sprawdzone 26.12.2026, filmów nie odtwarzano, prawa reprodukcji niepotwierdzone):
- [Konverzační umělá inteligence](https://edu.ceskatelevize.cz/video/16293-konverzacni-umela-inteligence), Česká televize, CZ, program Bilance, data niepotwierdzona; ogólne wprowadzenie.
- [Czy możemy ufać sztucznej inteligencji?](https://www.youtube.com/watch?v=Zbc1-fSZQq0), Radio Naukowe, prof. Przemysław Biecek, PL, 09.09.2026; materiał o wiarygodności i niezależnym sprawdzaniu odpowiedzi.
- [Umělá inteligence v astronomii](https://edu.ceskatelevize.cz/video/11678-umela-inteligence-v-astronomii), Česká televize / Petr Škoda, CZ, data niepotwierdzona; przykład innej dziedziny pracy z informacją, nie dowód zastosowania w ochronie zdrowia.
- [Decoding NIST AI RMF With I.S. Partners](https://www.youtube.com/watch?v=A-00wKOh1i0), I.S. Partners, USA, EN, około 2024, dokładna data niepotwierdzona, materiał dodatkowy, nie oficjalne stanowisko NIST.

[Pakiet H5P](../../h5p/102_1_cztery_etapy_sprawdzania.h5p) zawiera cztery hotspoty, cztery postępujące plansze, oryginalny czterofazowy GIF jednokrotnego przebiegu (0,8 s na fazę), trzy pytania i informacje zwrotne. Struktura pliku sprawdzona statycznie, bez importu do Moodle. Tekstowa alternatywa: pytanie określa, co powinno pozostać niezmienne; przekształcenie zachowujące treść nie musi zachować odpowiedzi o kolejności; zgodność dwóch odpowiedzi nie jest poprawnością; korekta wymaga zachowania poprzedniego zapisu. Samokontrola jest możliwa na papierze.

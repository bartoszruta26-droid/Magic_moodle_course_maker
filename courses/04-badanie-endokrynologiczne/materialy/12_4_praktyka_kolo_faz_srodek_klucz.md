# 12.4 | 🔑 Klucz i rubryka samooceny: koło faz

Klucz dotyczy [zadań papierowych](12_4_praktyka_kolo_faz_srodek.md) z fikcyjną tarczą ośmiu położeń. Nie zawiera danych, reguł działania, progów, pomiarów, diagnoz ani interpretacji rzeczywistych rytmów osób. Wyniki służą wyłącznie samodzielnej nauce.

## Pracownia 1

| Para | d | 8−d | Najkrótsza odległość |
|---|---:|---:|---:|
| A | 3 | 5 | 3 |
| B | 5 | 3 | 3 |
| C | 4 | 4 | 4 |
| D | 0 | 8 | 0 |
| E | 7 | 1 | 1 |

A: P7→P2 przez P0 i P1, trzy kroki naprzód. Druga możliwa historia to jedenaście kroków naprzód. E: siedem lub piętnaście kroków naprzód; jeden krok wstecz wskazuje jednak najkrótszą drogę. C ma porównywalną długość obu łuków. D może odpowiadać bezruchowi, ośmiu krokom naprzód, szesnastu albo ruchom powrotnym; nie ma podstaw, aby wybrać na podstawie końca jedną historię. Redaktor A obliczył liniową różnicę etykiet, czyli 5. Na kole krótszy łuk wynosi 3.

Przypomnienie: nasze d jest resztą w kierunku umownie ustalonym jako naprzód, a nie rzeczywiście przebytą liczbą kroków. Do opisu historii potrzebowalibyśmy dodatkowego zapisu ruchów. Nie zmieniaj konwencji kierunku w trakcie porównania.

## Pracownia 2

| Zbiór | Średnia etykiet | Suma (x,y) | Wektor średni | Kierunek |
|---|---:|---|---|---|
| K | 4 | (2s,0) | (s,0) | P0 |
| L | 8/3 | (1,0) | (1/3,0) | P0 |
| M | 2 | (0,0) | (0,0) | nieokreślony |
| N | 0 | (3,0) | (1,0) | P0 |
| O | 10/3 | (0,1) | (0,1/3) | P2 |

K, L, N mają kierunek P0; ich długości to odpowiednio s, 1/3 i 1. Zbiory różnią się rozkładem, liczebnością, a w tym modelu także skupieniem. L i O mają tę samą długość, lecz odmienne kierunki, co jest drugim dowodem, że statystyki opisują różne cechy położeń. W M nie istnieje kierunek wektora zerowego: P0 jest odrębną pozycją geometryczną, nie symbolem braku kierunku. Inny rozkład o zerowej sumie to P0,P2,P4,P6 lub P1,P3,P5,P7. Zero nie mówi, czy było po równo na dwóch lub czterech przeciwległych kierunkach, ani ile zapisów istnieje. Zachowujemy listę źródłową.

Poprawny komunikat o M: „Dwie pozycje są przeciwległe, ich wektory jednostkowe sumują się do zera, dlatego średni kierunek w tej konwencji pozostaje nieokreślony”. Takie zdanie nie zawiera oceny rozkładu ani interpretacji poza modelem.

## Pracownia 3

Q=(P−6) modulo 8, równoważnie Q=(P+2) modulo 8. Słownik: P0→Q2, P1→Q3, P2→Q4, P3→Q5, P4→Q6, P5→Q7, P6→Q0, P7→Q1. W K pozycje Q1 i Q3 są oddalone o dwa kroki tak samo jak wcześniejsze P7 i P1. Kierunek P0 otrzymał nową etykietę Q2. W M Q2 i Q6 pozostają przeciwległe, więc suma nadal jest zerowa i kierunek nieokreślony.

Zbiorczy katalog P7,P1,Q0,Q2 należy przełożyć na P7,P1,P6,P0. Wektory sumują się do (2s+1,−1), a średni wektor ma składowe ((2s+1)/4,−1/4). Kierunek znajduje się między P7 a P0, ponieważ składowa pozioma jest dodatnia i większa co do wartości niż ujemna składowa pionowa. Dokładna pozycja nie jest wymagana. Jeśli potraktujemy Q0,Q2 jako P0,P2, uzyskamy błędnie (2s+1,+1). Zmienia się znak składowej pionowej, więc kierunek znalazłby się po drugiej stronie P0. Obie liczby dotyczą tego samego geometrycznego koła, a błąd wynika wyłącznie z pominięcia słownika.

Nagłówki katalogu powinny zawierać zapis oryginalny, identyfikator słownika P lub Q, regułę przeliczenia oraz wspólną etykietę po konwersji. Nie usuwaj informacji o tym, że Q0 pochodzi z innej wersji. To pozwala innemu uczniowi odtworzyć, dlaczego później widzi P6.

## Pracownia 4

X zawiera osiem pozycji, każda ma przeciwległą, więc suma wynosi (0,0). Y zawiera tylko dwie pozycje P0 i P4, również daje (0,0). Z zawiera P0,P1,P2,P6; P2 i P6 się znoszą, pozostaje (1+s,s), więc suma jest niezerowa, skierowana między P0 i P1. W X zachowano osiem odczytów, w Y dwa, w Z cztery. Jednakowa zerowa suma nie czyni pełnej listy i jej podzbioru równoważnymi.

Alternatywa zgodna z Y: t0 P0, t1 P0, t2 P0, t3 P0, t4 P4, t5 P0, t6 P0, t7 P0. Siedem razy P0 i raz P4 daje sumę (6,0). Nie twierdzimy, że to zaobserwowano. Wersja V2 z t2=P2 eliminuje tę alternatywę, ale dopuszcza np. P0,P0,P2,P0,P4,P0,P0,P0; sześć P0, raz P2, raz P4 daje (5,1). Zbiór możliwości zawęził się, jednak pełna sekwencja nie została jeszcze wyznaczona.

Jeżeli dodatkowo wiemy z niezależnego źródła, że każde przejście od t do t+1 odpowiada dokładnie jednemu krokowi naprzód, wtedy P0 na t0 determinuje kolejne pozycje. Taka reguła jest jednak dodatkową przesłanką. Sama lista Y nie dowodzi, że współgra ona z historią. W zadaniu świadomie oddzielamy potwierdzenie pojedynczego odczytu od reguły generowania dalszych wartości. Każdy wynik uzyskany z reguły oznaczamy jako wyliczony, nie bezpośrednio odczytany.

## Pracownia 5

Pierwszy błąd: P7 i P1 dzieli krótszy łuk o dwóch krokach, a nie sześciu. Drugie zdanie myli średnią numerów z kierunkiem wektorowym P0. Trzecie przypisuje punkt kierunkowi nieokreślonemu, mimo że zerowy wektor nie wskazuje żadnego położenia. Czwarte pomija długości 1/3 i 1 oraz odmienne rozkłady L i N. Piąte utożsamia dwa odczyty z pełną historią, mimo możliwości alternatywnych konstrukcji. Poprawny komunikat może zachować wszystkie dane bez nadawania im większej mocy: „Zaobserwowano dwie pozycje po obu stronach P0, ich najkrótszy łuk ma dwa kroki. Średni kierunek według wektorów jednostkowych to P0. Inne rozkłady o tym samym kierunku mogą mieć inne długości średniego wektora. Dwa wybrane odczyty nie przesądzają o pełnej sekwencji”.

Nowa para P6,P1 daje liniową różnicę pięć, najkrótszy łuk trzy. Para P1,P5 ma przeciwne składowe. Po zmianie początku na P6 jej nowe etykiety to Q3,Q7, nadal przeciwległe. W każdej dopuszczalnej zmianie początku zachowujemy przeciwległość i relację odległości, a nie arbitralną średnią etykiet.

## 🎨 Interaktywny materiał

[Rzeczywista treść H5P](../h5p/12_4_praktyka_cztery_warstwy_fazy.h5p) oparta na zweryfikowanym lokalnym formacie kursu zawiera cztery punkty odkrywania, cztery fazy nawigacji, opcjonalną jednorazową animację i trzy pytania z feedbackiem. Dostępny odpowiednik tekstowy:

1. Pozycja to reszta modulo osiem, nie pełna liczba kroków.
2. Dwa łuki mają długości sumujące się do ośmiu; krótszy nie dowodzi przebytej drogi.
3. Średni kierunek wynika ze składowych wektora, nie średniej numerów.
4. Suma zerowa oznacza brak kierunku, a zmiana początku wymaga jawnego słownika.

Każde pytanie może być rozwiązane bez ilustracji i bez odtwarzania animacji. Autorski [SVG](../assets/12_4_praktyka_kolo_faz_srodek.svg) ma tekstową alternatywę. Pakiet sprawdzono statycznie, nie importowano do Moodle ani nie sprawdzano renderu.

## Rubryka samooceny (12 punktów informacyjnych, bez zaliczenia)

- **2 pkt:** poprawne odległości, remisy łuków, możliwe liczby kroków.
- **2 pkt:** obliczenie kierunków i długości średnich wektorów oraz zero.
- **2 pkt:** jawny słownik P/Q, przeliczenie wspólnego katalogu.
- **2 pkt:** rozróżnienie podzbioru od reguły pełnej sekwencji oraz alternatywa zgodna z Y.
- **2 pkt:** pięć korekt i własne kontrprzykłady.
- **2 pkt:** zachowanie warunków, oznaczenie danych wyliczonych i ograniczenie wniosków do papierowego modelu.

Dwa punkty oznaczają poprawne rozwiązanie z uzasadnieniem, jeden rozwiązanie częściowe, zero wskazuje potrzebę ponownej praktyki. Nie wyznaczamy progu zaliczenia. Przed zakończeniem podaj jedno zdanie, które w Twoim własnym raporcie było zbyt mocne, i zastąp je zdaniem zależnym od jasnych założeń. Wykorzystaj podstawy matematyczne z [OpenStax](https://openstax.org/books/contemporary-mathematics/pages/3-7-clock-arithmetic) i [SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.circmean.html); metadane czterech nagrań w zadaniu. Żadna odpowiedź nie stanowi oceny funkcjonowania osoby.

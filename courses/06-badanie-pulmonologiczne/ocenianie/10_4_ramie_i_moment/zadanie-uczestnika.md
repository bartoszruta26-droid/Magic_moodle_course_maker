# 🧩 10.4 — Zadanie oceniane: siła, ramię i bilans podpisanych momentów na papierze

**Materiał dla uczestnika.** Cel zadania wraz z osobnym kluczem: około 3500 słów. Umiejętność: w fikcyjnej dwuwymiarowej karcie strzałek odróżniać cztery wielkości: wartość strzałki, prostopadłą odległość jej linii od punktu O, podpisany iloczyn oraz sumę podpisanych iloczynów. Rozdzielać równowagę obrotową modelu od warunku równowagi przesunięć i rozumieć, dlaczego samo porównanie liczb przy strzałkach nie opisuje ich skutku.

Związek z tematem 10.4 Trening siłowy i funkcjonalny ogranicza się do rozumienia różnicy między wartością siły i momentem. Nie jest to ćwiczenie fizyczne, instrukcja rehabilitacji, dobór obciążeń, budowa urządzeń ani pomiar ruchu człowieka. Wszystkie strzałki, odległości i liczby są umownymi, bezwymiarowymi symbolami na wydrukowanym diagramie. Nie dotyczą masy ciała, pozycji osoby, części ciała, stawów, rzeczywistych narzędzi ani sprzętu. Nie wykonujemy żadnych manewrów, nie podnosimy przedmiotów i nie stosujemy wyników do rzeczywistych sytuacji. Celem jest rachunek podpisanych iloczynów i interpretacja kompletności fikcyjnej karty.

## 🎯 Cztery odrębne informacje

W płaszczyźnie diagramu ustalamy punkt O=(0,0), dodatnią oś x w prawo, dodatnią y w górę. Strzałkę opisują położenie punktu P=(x,y) i jej składowe F=(Fx,Fy). Liczby mają znaczenie wyłącznie w grze na papierze. Dodatni zwrot umownego momentu oznaczamy jako przeciwny do ruchu wskazówek zegara, ujemny zgodny. W modelu 2D podpisany moment względem O jest definiowany jako M=x·Fy−y·Fx. To komponent osi prostopadłej do płaszczyzny; nie próbujemy przenosić tej reguły na rzeczywiste wielkości lub obiekty.

W szczególnym przypadku P=(x,0) i strzałce pionowej F=(0,Fy) wynik M=x·Fy. Gdy P znajduje się po prawej stronie O, a strzałka jest skierowana w górę, oba znaki są dodatnie i M dodatnie. Jeżeli po lewej stronie O strzałka jest również skierowana w górę, x jest ujemne, więc M ujemne. Taka sama wartość strzałki może mieć inny podpis momentu przez zmianę położenia. Strzałka o wartości większej może mieć M mniejsze, jeśli jej linia leży bliżej O.

W fizycznej definicji momentu ważna jest odległość prostopadła od osi lub punktu odniesienia do **linii działania** strzałki, nie dowolna odległość do końca rysunku. W naszym ortogonalnym papierowym modelu pionowa strzałka przechodząca przez P ma ramię r=|x| bez względu na y; pozioma strzałka ma ramię r=|y|. Jeśli linia pionowa przechodzi przez O, x=0, M=0 mimo niezerowej wartości Fy. Analogicznie pozioma przy y=0. W ćwiczeniu nie dobieramy ramienia w świecie fizycznym ani nie obliczamy rzeczywistych obciążeń.

Dla kilku strzałek sumujemy osobno składowe Fx i Fy oraz podpisane momenty. ΣM=0 to warunek braku netto momentu w modelu. Nie gwarantuje ΣFx=ΣFy=0. Dwie różne sumy odpowiadają dwóm różnym pytaniom. Dwie strzałki o przeciwnych zwrotach i tej samej wartości mogą mieć sumę wektorową zero mimo dodatniego momentu wypadkowego, gdy ich linie działania są różne. W ramach abstrakcyjnego modelu zastanawiamy się, czy wszystkie warunki algebraiczne zostały spełnione, bez wyciągania wniosków o rzeczywistym utrzymaniu pozycji lub konstrukcji. Nie opisujemy stabilności rzeczywistych obiektów.

| Wielkość | Definicja w zadaniu | Czego nie rozstrzyga |
|---|---|---|
| P | współrzędne punktu strzałki | zwrotu i wartości strzałki |
| F | podpisane składowe strzałki | ramienia względem O |
| r | odległość prostopadła do linii działania | znaku momentu |
| M | xFy−yFx | sumy innych strzałek |
| ΣM | suma podpisanych momentów | sumy wektorowej F |
| ΣF | suma składowych strzałek | momentu wypadkowego |

![Cztery karty: strzałka, ramię, moment, suma](../../materialy/10_4_ramie_i_moment.svg)

~~~mermaid
flowchart TD
 A["Punkt O, osie, punkty P"] --> B["Składowe F i linie działania"]
 B --> C["Oblicz każdy M = xFy − yFx"]
 B --> D["Sumuj składowe Fx, Fy"]
 C --> E["Sumuj podpisane M"]
 D --> F["Porównaj dwa osobne warunki"]
 E --> F
~~~

Alternatywa: najpierw ustal punkt odniesienia i osie; odczytaj punkty i strzałki. Dla każdej oblicz podpisany moment względem O, następnie zsumuj momenty. Odrębnie zsumuj Fx i Fy. Oba wyniki nazywaj osobno i nie odtwarzaj nieznanych danych.

## 📝 Przykład rozwiązany (niepunktowany)

Karta W: strzałka A przy P=(2,0), F=(0,3) i strzałka B przy P=(−3,0), F=(0,2). Wartości M_A=2·3=+6 i M_B=−3·2=−6. Suma momentów 0, ale suma Fy=3+2=5, zatem nie są spełnione oba warunki algebraiczne. To pokazuje, że brak momentu netto nie oznacza braku wszystkich wpisanych strzałek ani braku sumy wektorowej.

Dopisujemy hipotetyczną strzałkę C przy P=(0,0), F=(0,−5). M_C=0·(−5)=0, suma Fy wyniesie 0. Wszystkie trzy wpisane strzałki są nadal niezerowe. Wersja W′ zawiera nowy wpis, nie zrekonstruowane źródło dla W. Na podstawie takiego zapisu nie można wnioskować o rzeczywistym bezpiecznym podpieraniu obiektu ani o wykonaniu fizycznego zadania. To jedynie papierowa ilustracja dwóch niezależnych warunków.

Dla dodatkowej karty W2: A przy P=(2,4), F=(0,3) również daje M=+6, bo x=2, Fx=0, a wysokość P nie zmienia odległości prostopadłej od O do pionowej linii. Nie wystarczy mnożyć wartości strzałki przez dowolną odległość P od O. Pełen opis potrzebuje orientacji linii.

## 🧩 Zadania oceniane — 40 punktów

Pięć stacji, każda po cztery polecenia. Każde polecenie ma 2 punkty: 1 za poprawny rachunek albo odczyt, 1 za uzasadnienie i podpis zakresu. Nie ocenia się czasu pracy, sprawności ani umiejętności klinicznych. Rysunki są opcjonalne: pełna odpowiedź tekstowa i rachunek umożliwiają uzyskanie wszystkich punktów. Nie wykonuj zadań na rzeczywistych przedmiotach. H5P stanowi osobną pomoc formującą, nie podlega punktacji zadania.

### Stacja A — jak zmiana położenia zmienia podpis

W tabeli strzałki są pojedynczymi niezależnymi przypadkami papierowej gry, nie częściami jednego zestawu.

| Przypadek | P | F |
|---|---|---|
| A1 | (1,0) | (0,4) |
| A2 | (3,0) | (0,2) |
| A3 | (−3,0) | (0,2) |
| A4 | (0,2) | (0,7) |

1. Oblicz M w każdym przypadku oraz r jako odległość prostopadłą do pionowej linii F. Wskaż zwrot dodatni/ujemny albo zero i wyjaśnij, dlaczego nie zależy od samego znaku Fy.
2. Porównaj A1 i A2. Która strzałka ma większą wartość F, która większą wartość bezwzględną M? Przytocz rachunek i wyjaśnij, dlaczego wybór jednej wielkości do rankingu nie gwarantuje takiego samego wyniku w drugiej.
3. Porównaj A2 i A3. Od czego zależy zmiana znaku w tych dwóch przypadkach? Obie strzałki mają taką samą wartość i odległość prostopadłą; nie mów, że jedna jest siłą ujemną tylko dlatego, że moment jest ujemny.
4. Redaktor pokazuje A4 z podpisem „wartość 7, więc efekt obrotowy musi być największy”. Przygotuj skorygowany tekst zawierający P, F, r i M. Wyjaśnij, co oznacza zerowy M przy niezerowej strzałce; nie wyciągaj wniosków o rzeczywistym obiekcie.

### Stacja B — linia działania a odległość punktu

Cztery odrębne strzałki:

| Przypadek | P | F |
|---|---|---|
| B1 | (2,1) | (0,3) |
| B2 | (2,4) | (0,3) |
| B3 | (4,2) | (3,0) |
| B4 | (4,0) | (3,0) |

1. Policz M i r dla wszystkich, zaznaczając, czy strzałka jest pionowa czy pozioma. Przy pionowej strzałce zapisz r=|x|, poziomej r=|y|. Nie musisz liczyć odległości euklidesowej punktu od O.
2. Czy B1 i B2 mają to samo r mimo różnych położeń P? Zestaw ich równania i opisz, że należą do tej samej pionowej linii x=2. Czy różnica położeń wzdłuż tej linii zmienia w modelu podpisany moment?
3. Porównaj B3 z B4. Czy większa wartość współrzędnej x gwarantuje większe r dla poziomej strzałki? Podaj konkretną zależność oraz znak M. Zapisz różnicę między odległością linii względem O a wzdłużną współrzędną.
4. Własny kontrprzykład: wybierz dwa punkty o różnych współrzędnych na jednej poziomej linii y=3 i identyczną poziomą strzałkę F=(2,0). Oblicz oba momenty. Etykietuj jako skonstruowaną kartę, nie odczyt B3 lub B4.

### Stacja C — niezależne warunki sumy

Zestaw C1 ma A: P=(2,0), F=(0,3) oraz B: P=(−2,0), F=(0,3). Zestaw C2 ma A tak jak C1, natomiast B przy P=(−2,0), F=(0,−3). Zestaw C3 ma A i B jak C1 oraz dodatkową C przy O z F=(0,−6). Wszystkie strzałki należą do danego zestawu.

1. Dla C1 oblicz momenty A i B, ΣM i ΣF. Oceń wyłącznie, które warunki algebraiczne są spełnione; nie wnioskuj o faktycznym spoczynku.
2. Powtórz rachunek dla C2. Porównaj wyniki z C1: czy można uzyskać ΣF=0 i jednocześnie ΣM≠0? Podaj konkretne podpisane iloczyny.
3. Policz dla C3 moment C i pełne sumy. Wskaż, czy dodanie strzałki przy O zmienia moment netto, sumę wektorową lub obie wielkości. Napisz, dlaczego nawet dwie zerowe sumy nie oznaczają braku wpisanych strzałek.
4. Przygotuj tabelę trzech zestawów, oznaczając warunki ΣM=0 oraz ΣF=(0,0) jako osobne kolumny. Nie łącz ich w jeden nieopisany wskaźnik „równowagi”. Jakie twierdzenia o stabilności lub rzeczywistym ruchu pozostałyby niedostępne?

### Stacja D — brak danych i wartość odtworzona

Karta D zawiera A: P=(3,0), F=(0,2), B: P=(−2,0), F=(0,z), gdzie z nieznane. Nie ma innych strzałek. Znak z może być dodatni, zero lub ujemny w tym modelu.

1. Policz M_A oraz zapisz M_B i ΣM jako wyrażenia zależne od z. Osobno zapisz ΣFy. Czy można obliczyć dokładne sumy, jeśli nie wiadomo z?
2. Dopisano hipotetyczny warunek „ΣM=0”. Wyznacz z i wstaw do ΣFy. Czy spełnienie warunku momentu rozstrzyga także drugi warunek?
3. Zamiast pierwszego warunku redaktor podaje inne hipotetyczne założenie „ΣFy=0”. Wyznacz z i M. Czy oba warunki mogą być spełnione przez tę samą wartość z w karcie składającej się wyłącznie z A i B?
4. Otrzymano potwierdzony dodatkowy odpis „ΣM=0” z dokładnymi liczbami tej samej wersji D. Zapisz z jako wartość odtworzoną algebraicznie, a nie odczytaną. Podaj, które trzy warunki muszą pozostać jawne dla poprawności rekonstrukcji: zgodność punktu odniesienia, kompletny zestaw strzałek i dokładność sumy.

### Stacja E — punkt odniesienia i opis porównania

Zestaw E ma A: P=(2,0), F=(0,3); B: P=(−1,0), F=(0,−2). Najpierw liczymy względem O=(0,0), potem względem O′=(1,0) ze starymi kierunkami osi. Punkty P są nieruchome na papierze; zmienia się wyłącznie opis.

1. Zapisz oba punkty względem O′. Oblicz oba momenty i ich sumę najpierw względem O, następnie względem O′. Pamiętaj, że F nie zmienia się, ponieważ kierunki osi pozostały takie same.
2. Oblicz sumę podpisanych składowych Fy w obu układach odniesienia. Wykaż arytmetycznie, czy zmiana O wpłynęła na ΣF, ΣM, obie albo żadną.
3. Redaktor otrzymuje bez legendy wyniki ΣM=8 i ΣM=7. Wyjaśnij, że może to wynikać z różnych punktów odniesienia, niekoniecznie zmiany strzałek. Podaj kompletny podpis obu wersji E i pełną kontrolę rachunku.
4. Zbuduj własną papierową kartę dwóch pionowych strzałek o jednakowych modułach i przeciwnych zwrotach, ale różnych liniach działania. Policz ΣF i ΣM względem dwóch różnych punktów na osi x. Zapisz ograniczenie: to gra matematyczna, nie model rzeczywistej konstrukcji lub ćwiczenia.

## 📚 Źródła i materiały uzupełniające

- [OpenStax University Physics, 10.6 Torque](https://openstax.org/books/university-physics-volume-1/pages/10-6-torque), EN, podręcznik otwarty; składowe momentu i odległość prostopadła.
- [OpenStax College Physics, Chapter 9 Summary](https://openstax.org/books/college-physics/pages/9-section-summary), EN; dwa warunki równowagi jako pojęcia matematyczno-fizyczne.
- [ZPE, Co to jest moment siły?](https://zpe.gov.pl/watek/LPDDHS5QLK/6/a/przemysl/DDG5XFS8C), PL, otwarty zasób edukacyjny, tylko definicja.
- [Khan Academy, Torque](https://www.youtube.com/watch?v=TQQXpFhACSU), EN, ok. 2021, wideo o pojęciu momentu.
- [Kogakuin University, 工業力学及び演習](https://fluid.mech.kogakuin.ac.jp/~minnie/for_students/engmech.html), JA, zbiór materiałów wykładowych; pozycja モーメント（トルク）（2次元） z 04.06.2013.
- [ただよび, 物理 力学 総まとめ Part1](https://www.youtube.com/watch?v=IQoPQdcuHMI), JA, ok. 2023; pomocniczy wykład o słownictwie mechaniki, w tym moment.

Strony i metadane zweryfikowane 27.12.2026, odtwarzanie i licencje ponownego użycia niepotwierdzone. Nie kopiowano materiałów. Każde działanie w tym zadaniu jest rachunkiem na papierze, nie zastosowaniem rzeczywistych demonstracji z materiałów dodatkowych. SVG i animacja własne. Brak importu do Moodle i recenzji klinicznej; nie deklarujemy działania H5P w docelowej instalacji.

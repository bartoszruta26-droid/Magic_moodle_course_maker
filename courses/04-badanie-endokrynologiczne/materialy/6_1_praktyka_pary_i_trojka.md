# 6.1 · Niezależność parami a niezależność łączna trójki
**Odrębna, samodzielna praktyka formująca — bez formalnej oceny.** Powiązanie z metadanymi kursu: M6.1, krytyczne rozumienie łącznej informacji i założeń rozumowania. To ćwiczenie rachunku prawdopodobieństwa na z góry zadanych, fikcyjnych papierowych znacznikach. Nie dotyczy osób, chorób, diagnoz, terapii, rzeczywistych danych, aparatury, testów klinicznych lub progów. Nie modelujemy rozpoznawania jakiegokolwiek stanu zdrowia. Nie prowadzimy rzeczywistego losowania lub badania. Wszystkie tabele opisują umowny skończony świat gry papierowej.

## 🎯 Cel
Po wykonaniu sześciu stacji będziesz potrafił sprawdzić, czy trzy zdarzenia są niezależne parami, rozpoznać, czy podano wystarczające warunki do wniosku o niezależności łącznej, i przedstawić kontrprzykład, w którym wszystkie rozkłady par są identyczne, lecz wspólne prawdopodobieństwo trzech zdarzeń jest inne. Zrozumiesz, że niezależność dwóch zdarzeń po ustaleniu trzeciego warunku jest odrębnym pytaniem. Będziesz umiał podać krótkie wyjaśnienie ograniczeń bez dopowiadania rzeczywistych przyczyn zależności. Przygotuj papier i ołówek. Zostaw sobie około godziny; nie potrzebujesz żadnych narzędzi, programu, danych zewnętrznych ani rzeczywistych losowań.

### 📚 Trzy symbole na jednej kartce
Każdy wiersz fikcyjnej tablicy opisuje trzy symbole: A, B i C, przyjmujące umowne wartości 0 albo 1. Dla wygody zdarzenie A oznacza, że na kartce pierwszym symbolem jest jedynka, podobnie B i C odnoszą się do odpowiedniej pozycji. Jeśli wszystkie wiersze mają tę samą wagę, udział określonej kombinacji jest liczbą odpowiednich wierszy podzieloną przez ich całkowitą liczbę. Na kartach z jawnie podaną wagą wykorzystujemy sumy wag zamiast liczenia wierszy. Używamy określenia „prawdopodobieństwo” dla tej konkretnej, w pełni zadeklarowanej tablicy; nie szacujemy częstości dla jakiejkolwiek nieznanej populacji.

Dwa zdarzenia A i B są niezależne, jeżeli P(A i B) = P(A) P(B). Samo istnienie A i B na oddzielnych pozycjach nie znaczy, że niezależność zachodzi. W przypadku trzech zdarzeń niezależność parami wymaga sprawdzenia trzech równości: dla A i B, A i C oraz B i C. Niezależność łączna wymaga dodatkowo równości P(A i B i C)=P(A)P(B)P(C). Przy trzech zdarzeniach i sprawdzonych parach jest to brakujący warunek. Przy większej liczbie zdarzeń trzeba analogicznie uwzględnić wszystkie odpowiednie podzbiory, a nie tylko pojedyncze pary i cały zestaw. My pozostajemy przy trzech. Nie porównujemy tylko sum brzegowych pojedynczych dwóch cech. W naszych najważniejszych przykładach wszystkie trzy kompletne tablice par są takie same, a mimo to struktura trzech zdarzeń łącznie pozostaje odmienna.

Dla ilustracji można wyznaczyć zdarzenia dopełniające (A=0 oznaczamy jako nie-A). Niezależność zdarzeń A i B implikuje niezależność również dla ich odpowiednich dopełnień. Gdy para A,B ma w tablicy jednakowe liczebności wszystkich czterech kombinacji, każda z dwóch wartości A i B ma udział 1/2, a łączny udział wybranej kombinacji wynosi 1/4. Jeżeli to samo zachodzi dla każdej z trzech par w jednej tabeli, nadal nie musi być prawdziwe twierdzenie o trzech pozycjach łącznie. Pytanie „czy istnieje wiersz 111?” dotyczy wszystkich trzech kolumn jednocześnie, więc odpowiedź nie wynika automatycznie z obecności 11 w każdej spośród par. Nie tworzymy na tej podstawie strategii rozpoznawania lub wnioskowania o osobach; sprawdzamy tylko konkretnie zadeklarowane modele abstrakcyjne.

Rozkład warunkowy oznacza natomiast, że najpierw ograniczamy uwagę do wierszy spełniających określony warunek, o łącznej wadze dodatniej, i stosujemy nowy mianownik. Dwa zdarzenia mogą być niezależne w pełnej tablicy, a po ograniczeniu do trzeciej kolumny stać się zależne. Poniższe ćwiczenia pokazują ten efekt matematycznie, nie wskazują żadnego mechanizmu przyczynowego. Odpowiedź o zależności w danym modelu nie jest dowodem, że taki model opisuje rzeczywiste zjawisko.

![Autorski diagram: wszystkie osiem kombinacji i cztery kartki z parzystą liczbą jedynek, identyczne tablice par, różne wspólne udziały.](6_1_praktyka_pary_i_trojka.svg)

```mermaid
flowchart TD
 A["📄 Pełna tablica A, B, C"] --> B["Pojedyncze udziały"]
 B --> C["AB, AC, BC: trzy osobne równości"]
 C --> D["ABC: osobny warunek trójki"]
 D --> E{"Czy również warunek trójki zachodzi?"}
 E -->|Tak| F["W tym modelu: niezależność łączna"]
 E -->|Nie| G["Możliwa niezależność parami bez łącznej"]
```

Alternatywa tekstowa: najpierw określamy pełny model i jego udziały. Porównujemy trzy pary z iloczynami odpowiednich udziałów, potem porównujemy osobno wspólny udział wszystkich trzech. Wszystkie pary mogą być niezależne, choć trójka nie jest niezależna łącznie. [Nowe H5P](../h5p/6_1_praktyka_pary_i_trojka.h5p) przedstawia tę samą koncepcję w czterech fazach z opisami, wskazówkami i pytaniami. Można je pominąć i wykonać zadania całkowicie tekstowo. Walidacja jest statyczna, nie testowano renderowania w Moodle.

## Rozwiązany przykład
W celowo przygotowanym papierowym świecie P mamy cztery równie ważne kartki:
| Kartka | A | B | C |
|---|---:|---:|---:|
| p1 | 0 | 0 | 0 |
| p2 | 0 | 1 | 1 |
| p3 | 1 | 0 | 1 |
| p4 | 1 | 1 | 0 |

Każdy symbol jest jedynką w dwóch wierszach, stąd P(A)=P(B)=P(C)=1/2. Każda para spośród AB,AC,BC ma jedną kartę z obiema jedynkami. P(A i B)=P(A i C)=P(B i C)=1/4, co zgadza się z odpowiednimi iloczynami 1/2 razy 1/2. W każdym rozkładzie par występują również po jednym razie pozostałe trzy kombinacje. Natomiast nie ma kartki 111. P(A i B i C)=0, nie 1/8 wynikające z iloczynu trzech udziałów. Wspólny rozkład trzech kolumn ma szczególne ograniczenie: na każdej kartce liczba jedynek jest parzysta. To tylko umownie dobrany zestaw, nie technika kodowania ani sprawdzania błędów. Po podaniu A i B wartość C jest jednoznaczna w ramach tej konkretnej tablicy.

Zanim przejdziesz do stacji, napisz na kartce jedno zdanie: „Każda para jest niezależna, lecz trzy zdarzenia nie są niezależne łącznie, ponieważ przecięcie wszystkich trzech ma inny udział niż ich iloczyn”. To rozpoznanie zakresu jest głównym celem, a nie liczenie dwóch marginesów.

## 📝 Stacje papierowe
W każdym zadaniu zacznij od pełnej tablicy modelu. Następnie zapisz osobno udziały pojedyncze, trzy odpowiednie udziały par, wspólny udział trójki i warunki. Ułamki są dokładne. Jeżeli tabelę trzeba ograniczyć do określonej grupy, zapisz nowy mianownik jawnie. Nie interpretuj liczb jako wyników pomiaru.

### 1. Od czterech do ośmiu kartek
Porównaj przykład P z pełnym katalogiem R ośmiu równie ważnych kartek: 000,001,010,011,100,101,110,111. W obu katalogach każda pozycja może przyjąć 0 lub 1. Wypisz trzy rozkłady par w R oraz udziały pojedyncze. Porównaj je z P po normalizacji liczebności. Jaki udział w R ma 111? Który katalog spełnia wszystkie cztery warunki niezależności? Wyjaśnij dlaczego różna liczebność katalogów nie jest sama w sobie dowodem zależności: porównaj udziały, nie tylko liczbę wierszy. Jeśli ktoś przekazałby jedynie komplet trzech tablic par obu modeli, czego nie mógłby na tej podstawie rozstrzygnąć?

### 2. Ta sama niezależność parami, odwrotne ograniczenie
W katalogu S są równie ważne kartki 001,010,100,111. Każda ma nieparzystą liczbę jedynek. Policz dla A,B,C udziały jedynek, a dla każdej pary udział dwóch jedynek. Porównaj z katalogami P i R. Jaki jest udział 111 w S? Czy spełnia warunek łącznej niezależności? Zapisz, jaki wniosek o trójce błędnie uzyskałby ktoś, kto pomnożyłby trzy udziały pojedyncze na podstawie niezależności parami. Wskaż, czy brak pełnej niezależności zawsze oznacza udział 111 niższy od iloczynu. Użyj dwóch rzeczywistych wartości w tych fikcyjnych modelach, nie dodatkowych założeń.

### 3. Zależność po wskazaniu trzeciej kolumny
W katalogu P ogranicz uwagę do kartek z C=0, a następnie do kartek z C=1. Dla każdego podzbioru policz P(A=1), P(B=1) oraz P(A=1 i B=1) warunkowo względem wartości C, używając nowego mianownika. W obu podzbiorach sprawdź niezależność A i B. Następnie powtórz rachunek dla C=0 oraz C=1 w katalogu R. Porównaj wynik. Wyjaśnij, dlaczego stwierdzenie „A i B są niezależne w pełnym P” nie stoi w sprzeczności z wynikiem po ograniczeniu do C. Nie przypisuj C roli przyczyny. Wyłącznie wskazujesz zmianę rozkładu w grupie już zdefiniowanej.

### 4. Ważone połączenie dwóch rozkładów
W umownym katalogu M łączna waga 1 jest rozdzielona między P i S. Waga części P wynosi 3/4, części S 1/4; w każdej części cztery kartki mają równe wagi wewnętrzne. Nie wykonujemy żadnego rzeczywistego wyboru. Wypisz wagę każdej z ośmiu kombinacji. Ustal wszystkie trzy udziały pojedyncze i udziały par jedynek. Oblicz udział 111. Porównaj z katalogiem R. Następnie rozważ M' o wadze połowy dla P i połowy dla S. Czy trzy udziały par zmieniają się? Czy zmienia się łączna niezależność? Uzasadnij dlaczego wybór wagi całej części wpływa na udział trójki, mimo że obie części mają identyczne rozkłady każdej pary.

### 5. Równe wiersze nie są zawsze równą wagą
W fikcyjnym modelu W występują kombinacje P, ale wagi 000,011,101,110 wynoszą odpowiednio 2/5,1/5,1/5,1/5. Policz wszystkie udziały pojedyncze, trzy udziały par jedynek oraz udział 111. Czy niezależność parami nadal zachodzi? Czy identyczny zestaw możliwych kombinacji sam wystarcza do wyznaczenia niezależności? Porównaj z P i podaj konkretną równość, która po zmianie wag przestaje zachodzić. Napisz wniosek bez twierdzenia, że zależność jest skutkiem jakichkolwiek realnych mechanizmów. Tu ustalono tylko rozkład wag. Jeżeli ktoś zgubił pole wag, jakie twierdzenie o trójce pozostaje rozstrzygalne, a czego nie może na podstawie samej listy ustalić?

### 6. Brak danych trzeciego rzędu
Archiwum K zawiera jedynie komplet trzech znormalizowanych tablic par: dla każdej AB, AC i BC wszystkie cztery kombinacje mają po 1/4 udziału. Nie wiadomo, jak przyporządkowano trzy symbole do jednej kartki. Ustal, czy z tych danych da się wywnioskować udział 111. Pokaż trzy dopuszczalne wartości uzyskane we wcześniejszych P,R,S. Ustal dolne i górne ograniczenie wyniku, używając faktu, że zdarzenie 111 jest zawarte w każdym zdarzeniu odpowiadającym parze 11, a udziały są nieujemne. Czy można z samych tablic par wykluczyć łączną niezależność? Czy można ją potwierdzić? Napisz dwuzdaniowy raport przedstawiający precyzyjnie to, co ustalone, i to, co pozostaje nieznane. Nie wybieraj domyślnego uzupełnienia.

## Źródła i materiały
[MIT, Mathematics for Computer Science, 6.1200J/18.062J, wykład 20](https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/mit6_1200j_s24_lec20.pdf), definicja niezależności parami i łącznej. [MIT, 18.200 Principles of Discrete Applied Mathematics, Probability Theory](https://ocw.mit.edu/courses/18-200-principles-of-discrete-applied-mathematics-spring-2024/mit18_200_s24_lec02-04.pdf), definicja niezależności podzbiorów zdarzeń. Korzystamy z matematycznie zdefiniowanych modeli papierowych, nie ich zastosowań medycznych.

Publiczne multimedia (metadane sprawdzono 27.12.2026, odtwarzanie i indywidualne licencje niepotwierdzone):
- [L03.8 Independence Versus Pairwise Independence](https://www.youtube.com/watch?v=aJXfyfQs2Mc), MIT OCW, USA, EN, kurs wiosna 2018; bezpośrednio o dwóch pojęciach.
- [Pairwise independence](https://www.youtube.com/watch?v=xXYs65eF4WQ), NPTEL-NOC IITM, Indie, tytuł EN, język audio niezweryfikowany, około 2022; dodatkowe omówienie.
- [Independencia de eventos](https://rua2024.unam.mx/portal/recursos/ficha/15955/independencia-de-eventos), UNAM, Meksyk, ES, data nagrania nieustalona; podstawy niezależności dwóch zdarzeń, nie pełne omówienie trójki.
Odsyłacze służą wyłącznie lekturze uzupełniającej. Tabele, ilustracje i animację przygotowano samodzielnie, nie kopiując materiałów.

# 13.1 — Ogniwo ścieżki a warunek zmiany zależności

**Zadanie uczestnika | czteroletni kurs naturopaty, semestr II | moduł 13.1: patologia ogólna i patofizjologia.** Kompetencja metodologiczna: rozróżnienie mediacji i moderacji jako elementów rozumowania o mechanizmach. To zadanie ocenia wyłącznie rozumienie abstrakcyjnych modeli i języka dowodu. Wszystkie liczby, symbole i reguły dotyczą wymyślonej wystawy papierowych kart. Nie dotyczą ludzi, chorób, rzeczywistych badań, parametrów medycznych, procedur ani leczenia. Zadanie nie jest kwalifikacją do działań klinicznych.

## 🎯 Co należy umieć?

W ramach edukacji o mechanizmach ważne jest rozdzielenie trzech pytań. Po pierwsze, czy pomiędzy pewnym wejściem i rezultatem postulujemy pośredni element ścieżki? Po drugie, czy wielkość zależności między wejściem i rezultatem zmienia się w zależności od innej cechy? Po trzecie, czy mamy podstawy, by uznać taki mechanizm za przyczynowy, czy jedynie dostrzegamy zgodność w opisanych obserwacjach?

W języku metodologii mediator (M) jest elementem postulowanej ścieżki pośredniej od X do Y. Moderator (Z) rozróżnia warunki, w których zależność między X i Y jest inna. Zmiana samego poziomu Y pomiędzy kategoriami Z nie przesądza jeszcze o moderacji: należy porównać różnicę Y między wartościami X w obrębie poszczególnych Z. Inna kwestia to zmienna wspólna dla X i Y, która może wpływać na obserwowaną zależność. Nie utożsamiamy więc każdego trzeciego symbolu z mediatorem. Żaden sam diagram obserwacyjny nie jest dowodem kierunku przyczynowego.

W zadaniu posługujemy się wyłącznie jawnymi, wymyślonymi zasadami katalogowania kartek. Wyniki obliczeń są własnościami reguł gry, a nie oszacowaniem zależności świata rzeczywistego. Nie stosujemy testów statystycznych ani modeli medycznych; wykonujemy proste porównania i arytmetykę całkowitych punktów umownych.

| Symbol | Fikcyjna interpretacja |
|---|---|
| X | przestawienie papierowej zakładki z 0 na 1 |
| M | liczba dodatkowych naklejek wynikających z zadanej reguły |
| Y | liczba punktów umownych w katalogu wystawy |
| Z | identyfikator wariantu regulaminu, A lub B |
| C | oddzielny warunek opisany jako wspólne źródło dwóch zapisów |
| ? | dokument lub wartość nieznana |

Jeżeli reguła brzmi: M = X oraz Y = 4M, przejście X od 0 do 1 powoduje w modelu cztery dodatkowe punkty przez M. Jeżeli przy Z=A obowiązuje Y = 4X, a przy Z=B obowiązuje Y = 2X, różnica zależy od Z mimo braku pośredniej naklejki M. Jeżeli w obu wariantach Y przy X=0 wynosi odpowiednio 2 i 6, a przy X=1 odpowiednio 5 i 9, oba przyrosty wynoszą 3. Z różnicuje poziom Y przy tej samej wartości X, ale nie zmienia przyrostu na podanej skali punktów. Nie wolno na tej podstawie wyciągać wniosków o innej skali lub o zewnętrznych procesach.

```mermaid
flowchart TD
X["X: zakładka"] --> M["M: naklejki"]
M --> Y["Y: punkty"]
X --> Y
Z["Z: wariant"] --> D["Porównanie przyrostów Y"]
X --> D
Y --> D
D --> K["Wniosek tylko przy znanej regule"]
```

Alternatywa tekstowa: ścieżka X do M do Y opisuje pośrednictwo, osobna strzałka X do Y może przedstawiać część bezpośrednią. Z oznacza wariant porównania przyrostów Y między wartościami X, nie kolejne ogniwo ścieżki. Wniosek jest ograniczony do podanego regulaminu.

## Rozwiązany przykład 📘

Regulamin P głosi, że M = 2X, a Y = 1 + 3M + 2X. Dla X=0 otrzymujemy M=0, Y=1. Dla X=1 otrzymujemy M=2, Y=9. Przy zadanej zmianie X wzrost całkowity wynosi 8 punktów. W tej prostej addytywnej grze część pośrednia wynosi 6 punktów (zmiana M o 2, po 3 punkty na naklejkę), a bezpośrednia 2 punkty. Rozłożenie działa dlatego, że jawny regulamin określa obie drogi i dodaje je do wyniku. Nie oznacza, że każdy rzeczywisty efekt można rozłożyć w ten sposób.

Regulamin Q nie zawiera M. W wariancie A zmiana X powoduje przyrost 8 punktów; w wariancie B przyrost 3 punkty. Pytanie o moderatora dotyczy różnicy przyrostów, która wynosi 5 punktów. Jeżeli oba warianty miałyby przyrost 8, lecz inny poziom początkowy, sam wyższy wynik nie świadczyłby o moderacji na skali punktów.

Jeśli zamiast regulaminu otrzymamy wyłącznie tabelę z liczbami X, M i Y, nie znamy automatycznie zależności przyczynowych. Tabela może pasować do P, ale wniosek, że M pośredniczy w procesie, wymaga dodatkowego uzasadnienia. W tym zadaniu nie projektujemy rzeczywistych badań: naszym celem jest wykazanie, że ta sama tabela może być zgodna z więcej niż jedną konstrukcją logiczną.

## 📝 Sześć stacji zadaniowych

Rozwiąż stacje na papierze. Każda zawiera osobną regułę, dokument albo fikcyjną tabelę. Nie przenoś znaczeń między stacjami, jeśli nie wskazano tego wprost. Zapisuj pełne równania lub opis prostymi słowami, podaj wartości, następnie wniosek i jego granicę. Oceniane są obliczenia oraz uzasadnienie, nie wyłącznie nazwa pojęcia.

### Stacja 1. Dwie ścieżki, jeden wynik

Regulamin A: M = 3X, Y = 2 + 2M. Regulamin B: M = 3X, Y = 2 + 2M + X. W każdym występują dwie wartości X, 0 i 1.

1. Sporządź dla obu regulaminów tabelę X, M, Y, po jednej pozycji dla każdej wartości X. Oblicz przyrost Y.
2. W każdym przypadku rozdziel przyrost na część pośrednią i bezpośrednią pod jawną regułą. Wyjaśnij różnicę między stałą wartością 2 i składnikiem, który naprawdę zmienia się z X.
3. Oceń twierdzenie "W obu regulaminach całkowity przyrost Y jest taki sam, bo M przyjmuje te same wartości." Wskaż dokładny składnik, który rozstrzyga różnicę.
4. Zapisz, czego nie możemy powiedzieć o rzeczywistych mechanizmach na podstawie tych przykładowych zasad.

### Stacja 2. Zmiana poziomu czy zmiana przyrostu?

Katalog przedstawia dwa zestawy umownych reguł. R1: dla A, Y wynosi 3 przy X=0 oraz 8 przy X=1; dla B odpowiednio 10 i 15. R2: dla A wartości 3 i 8; dla B wartości 10 i 12.

1. Ułóż dwa zestawienia różnic Y między X=0 i X=1 w obrębie A i B.
2. Wskaż, w którym zestawie wynika z reguł moderacja na skali punktów. Uzasadnij, porównując przyrosty, nie największe wartości.
3. Wyjaśnij, dlaczego samo porównanie wyniku przy X=1 w wariantach A i B nie wystarcza do odpowiedzi.
4. Zapisz poprawioną wersję zdania redaktora "B jest moderatorem, bo ma wyższe punkty". Wprowadź określenie jednostki i skali, a także informację o regule.

### Stacja 3. Zapis pośredni, a nie tylko trzecia kolumna

Dokument O pokazuje następujące wiersze:

| Runda | X | M | Y |
|---|---:|---:|---:|
| 1 | 0 | 0 | 2 |
| 2 | 1 | 2 | 8 |
| 3 | 0 | 0 | 2 |
| 4 | 1 | 2 | 8 |

Regulamin C: M = 2X i Y = 2 + 3M. Regulamin D: M = 2X i Y = 2 + 6X, a wartość M nie jest składnikiem reguły Y.

1. Sprawdź każdy wiersz z oboma regulaminami i zapisz, czy pasuje do obu.
2. Narysuj diagram składników wyznaczających Y w C i D. Rozróżnij obecność M w tabeli od jego roli w regule obliczania Y.
3. Odpowiedz, co stałoby się w obu fikcyjnych regułach, gdyby zapis M był umownie ustalony na 0 przy X=1. Jest to pytanie o logiczne podstawienie w podanym równaniu, nie o rzeczywisty eksperyment.
4. Napisz, dlaczego sam dokument O nie identyfikuje pośrednictwa. Wymień przynajmniej jedno brakujące uzasadnienie.

### Stacja 4. Pośrednictwo i warunek równocześnie

Wystawa E ma jeden wspólny wzór Y = 2 + M + X. W wariancie A przydziela M = 2X; w wariancie B M = 4X. Wszystkie elementy reguły są jawne.

1. Oblicz M i Y dla kombinacji A/B oraz X=0/1. Ustal przyrosty Y i ich różnicę.
2. Oblicz dla każdego wariantu część pośrednią i część bezpośrednią zgodnie z równaniem. Wskaż, która część zmienia się pomiędzy A i B.
3. Ułóż zdanie rozróżniające funkcję M i Z. Czy Z musi być kolejnym ogniwem za X, aby przyrost pośredni zależał od Z?
4. Wskaż założenia, bez których nie należałoby dodawać składników tak jak w tym modelu.

### Stacja 5. Wspólne źródło dwóch zapisów

Regulamin F wprowadza kartę C. Jeżeli C=0, wpisuje X=0 i Y=2. Jeżeli C=1, wpisuje X=1 i Y=7. Y nie zależy od X w regule F; oba wpisy obliczane są oddzielnie z C. W dokumentacji otrzymujesz tylko dwa wiersze X i Y, bez informacji o C.

1. Oblicz opisową różnicę Y między wierszami X=0 i X=1. Następnie narysuj deklarowane strzałki od C do X i od C do Y.
2. Wymień różnicę między takim wspólnym źródłem a mediatorem M leżącym na ścieżce X do Y. Nie nazywaj C mediatorem tylko dlatego, że jest trzecim symbolem.
3. Porównaj F z alternatywną regułą G: Y = 2 + 5X. Czy obie pasują do dwóch wierszy? Czy mają identyczne deklaracje mechanizmu?
4. Zaproponuj krótkie zdanie zastępujące nieuzasadnioną interpretację "X wywołał wzrost Y". Wyjaśnij, jaka informacja w fikcyjnym dokumencie pozwala odróżnić postulowane zależności.

### Stacja 6. Niepełny dokument i korekta raportu

W wariancie A tabela podaje Y=2 przy X=0 i Y=6 przy X=1. W wariancie B podaje tylko Y=9 przy X=1, a wartość dla X=0 oznaczono ?. Dodatkowy opis mówi, że M zmienia się zgodnie z X w obu wariantach, ale nie określa, jak oblicza się Y. Raport redaktora głosi: "B zwiększa skutek X bardziej niż A, a za całą zmianę odpowiada M".

1. Oblicz różnicę dla A. Zapisz, dlaczego nie wolno obliczyć przyrostu B bez dodatkowej wartości.
2. Zaproponuj dwa uzupełnienia brakującego pola, zgodne z dokumentem, z których jedno daje równy przyrost, drugie większy przyrost dla B. Nie twierdź, że którekolwiek uzupełnienie jest prawdziwe.
3. Wyjaśnij, dlaczego zdanie o M jest nieuzasadnione. Wskaż w języku opisowym typ brakującego dokumentu, a nie instrukcję przeprowadzenia badań.
4. Sporządź neutralną notatkę z trzema częściami: Co wiadomo, Czego nie rozstrzygnięto, Do czego ogranicza się wniosek.

## 📚 Źródła i materiały uzupełniające

- D.P. MacKinnon, [Integrating Mediators and Moderators in Research Design](https://pmc.ncbi.nlm.nih.gov/articles/PMC3366634/), 2011, [DOI](https://doi.org/10.1177/1049731511414148), EN. Źródło definicji, nie korzystamy z opisanych zastosowań klinicznych. 
- D.P. MacKinnon i współautorzy, [Mediation Analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC2819368/), 2007, EN. Przegląd terminologii i ograniczeń wnioskowania.
- [Walden University Academic Skills Center, Moderation and Mediation Analysis – Introduction](https://www.youtube.com/watch?v=ImxtvJpyuDk), 11.07.2019, USA/EN; wprowadzenie do pojęć.
- [Christian Geiser/QuantFish, Mediation vs. Moderation](https://www.youtube.com/watch?v=tA5vOcOkGdw), 13.09.2023, EN; różnica metodologiczna.
- [Marco Sander, Mediator and Moderator Variables Explained](https://www.youtube.com/watch?v=haTexWhqD_E), 15.12.2019, EN według tytułu/opisu; sprawdzenie ścieżki dźwiękowej nie było wykonywane.

Sprawdzono publiczne metadane 27.12.2026. Media są uzupełniające, nie stanowią warunku rozwiązania. Nie potwierdzono licencji pozwalających kopiować filmy ani obrazy. Wszystkie ilustracje przygotowano samodzielnie.

## Materiały wizualne i samoćwiczenie

[Autorska infografika SVG](mapa_posrednictwa_i_warunku.svg) i [pakiet treści H5P](../../h5p/13_1_mapa_posrednictwa_i_warunku.h5p) zawierają cztery punkty mapy, cztery etapy i autorską animację jednokrotną oraz dwa pytania formujące. Alternatywa tekstowa i stacje są w tym pliku. Zgodność potwierdzono statycznie, nie wykonano importu ani testu środowiska Moodle. [Zestaw 12 pytań GIFT](../../question-bank/13_1.gift) stanowi odrębny projekt banku wymagający recenzji przed użyciem; nie importowano go i nie zmieniono ocen. Klucz oraz rubryka znajdują się w osobnym pliku.

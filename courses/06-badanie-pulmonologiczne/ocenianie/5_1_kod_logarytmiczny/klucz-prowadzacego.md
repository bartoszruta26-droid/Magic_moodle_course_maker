# 5.1. Klucz prowadzącego: kod logarytmiczny

## Zakres klucza

Poniższy klucz służy wyłącznie ocenie poprawności elementarnego rachunku i jego wyjaśnienia. Przedstawione liczby są arbitralnymi indeksami fikcyjnego papierowego katalogu. Nie są używane jako dane medyczne, nie opisują żadnej wielkości fizjologicznej, nie stanowią instrukcji pomiarowej lub diagnostycznej. Nie należy interpretować wyników rubryki jako wystarczających do samodzielnych czynności zawodowych ani formalnej kwalifikacji. 

Wszystkie operacje rozwiązujemy na potęgach 2, 3 i 4. Oceniamy zgodność w ramach podanej umowy matematycznej, a nie posługiwanie się kalkulatorem czy zapamiętanie wartości parametrów medycznych. Podczas sprawdzania należy odróżnić błąd arytmetyczny od błędu interpretacji reprezentacji. Wypowiedź może zawierać poprawną liczbę, lecz błędne określenie jej rodzaju. Na przykład 27 otrzymane jako odwrotność sumy kodów może być prawidłowe, ale nie jest sumą wejściowych indeksów 3 i 9.

### Stacja 1. Od etykiety do źródła i z powrotem

| Karta | X | L₃ | Odzysk z etykiety |
|---|---:|---:|---|
| A | 1/27 | −3 | 3⁻³=1/27 |
| B | 1/3 | −1 | 3⁻¹=1/3 |
| C | 1 | 0 | 3⁰=1 |
| D | 9 | 2 | 3²=9 |
| E | 27 | 3 | 3³=27 |
| F | 243 | 5 | 3⁵=243 |

Dwie etykiety mają wartość ujemną, lecz wszystkie sześć liczb źródłowych jest dodatnich. Żadna z tych kart nie stanowi przykładu ujemnej wartości X. Liczba 1 jest poprawnie reprezentowana kodem 0; nie brakuje żadnej informacji, ponieważ podano kartę, kod i podstawę. W rozszerzeniu odwracamy L₃=−4: 3⁻⁴=1/81. To dodatnia liczba. Uczeń powinien umieć wyjaśnić znak ujemny wykładnika przez odwrotność dodatniej potęgi, nie przez zmianę znaku X.

Jeżeli uczestnik napisał, że A ma „minus 27”, właściwa informacja zwrotna zwraca uwagę na różnicę między wykładnikiem i wynikiem potęgowania. Potęga 3 do ujemnego wykładnika oznacza odwrotność wartości 3 podniesionej do przeciwnego dodatniego wykładnika. Bez podstawy 3 nie udałoby się wyznaczyć konkretnej wartości X na podstawie samego −3. Umiejętność odtwarzania wymaga właściwego przypisania informacji, nie tylko rozpoznania znaku.

### Stacja 2. Ta sama zmiana etykiety, różne zmiany źródła

| Para | L₃(X) | L₃(Y) | Różnica L | Y−X | Y/X |
|---|---:|---:|---:|---:|---:|
| P | 0 | 2 | 2 | 8 | 9 |
| Q | 1 | 3 | 2 | 24 | 9 |
| R | 2 | 4 | 2 | 72 | 9 |

Różnica etykiet jest wszędzie 2, a iloraz wartości źródłowych 9, ponieważ 3²=9. Różnice bezwzględne są inne: 8, 24, 72. Wynika to nie z trzech różnych sposobów kodowania, lecz właśnie z jednego wspólnego kodu. Każdy koniec jest dziewięciokrotnością swojego początku, ale początki są różne. Przyrost kodu o 2 nie oznacza przyrostu liczby źródłowej o 2.

Przykład dodatkowy: X=1/9, Y=1, daje L₃(X)=−2, L₃(Y)=0. Różnica etykiet 2, iloraz 9, różnica źródłowa 1−1/9=8/9. Ten przykład spełnia warunki, choć skrajna etykieta równa jest zero. Uczestnik może zamiast niego podać X=1/3, Y=3; wtedy różnica etykiet także 2, a różnica źródłowa 8/3. Nie jest wymagany ten sam wynik różnicy bezwzględnej co u innych osób.

Feedback: jeśli ktoś w każdej parze wpisał w kolumnie Y−X wartość 2, powinien najpierw sprawdzić, jakie liczby odejmuje. Nazwanie etykiety liczbą źródłową nie zmienia matematycznej relacji. W zadaniu mamy niezmienny iloraz, ponieważ etykiety są wykładnikami wspólnej podstawy. Celem nie jest uczenie doboru skali dla rzeczywistych wielkości, lecz zrozumienie podanego już kodu.

### Stacja 3. Podstawa stanowi część informacji

C1 oznacza 3⁴=81. C2 oznacza 2⁴=16. C3 oznacza 3²=9. Porządek X to C3, C2, C1. Porządek według etykiet to C3 przed C1 i C2, z remisem C1 oraz C2. Ten remis nie odpowiada remisowi wśród liczb źródłowych, ponieważ podstawy kodowania są różne. Jeżeli wszystkie karty miałyby wspólną podstawę większą od 1, rosnący porządek etykiet odpowiadałby rosnącemu porządkowi źródeł. Tutaj warunek wspólnej podstawy nie jest spełniony.

W C4 można rozważyć podstawę 2, co dałoby 16, lub podstawę 3, co dałoby 81. Obie są zgodne z samym zapisem liczby 4 przy odmiennych założeniach. Nie wolno jednak wybrać jednej z tej pary możliwości jako wiedzy o karcie. Brak podstawy należy jawnie opisać.

Dla X=16 mamy L₂=4 i L₄=2. Oba kody są poprawne w swoich umowach. Różne etykiety mogą reprezentować tę samą liczbę, podobnie jak równe etykiety przy różnych podstawach mogą reprezentować różne liczby. Pełne porównanie wymaga rozpoznania rodzaju kodowania. 

Feedback: jeśli uczestnik porównał C1 i C2 wyłącznie dlatego, że oba zapisy mają cyfrę 4, należy wrócić do działania odwrotnego. Podstawa nie jest drobnym dopiskiem na marginesie; stanowi konieczny składnik definicji. Przy nieznanej podstawie nie uzupełniamy jej umownie bez zaznaczenia, że jest to hipoteza.

### Stacja 4. Dziedzina i brak nie są tym samym

| Wpis X | Etykieta L₃ | Wyjaśnienie |
|---|---|---|
| 0 | nieokreślona rzeczywista | żadna skończona potęga trójki nie daje zera |
| 1/9 | −2 | 3⁻²=1/9 |
| −3 | nieokreślona rzeczywista | potęga dodatniej podstawy nie daje ujemnego argumentu |
| 1 | 0 | 3⁰=1 |
| 9 | 2 | 3²=9 |
| ? | nieustalona | brak X, brak możliwości stwierdzenia dziedziny |

Gdyby dla zera, liczby ujemnej i znaku zapytania przypisano arbitralnie kod 0, odwrócenie każdej etykiety dałoby 1. Powstałyby trzy dodatnie wartości pozornie znane, choć nie wynikały z danych. Nie jest to konieczne ani dopuszczalne w podanej umowie.

Proponowane tekstowe znaczniki to „poza dziedziną: zero”, „poza dziedziną: liczba ujemna”, „brak wartości źródłowej; kod nieustalony”. Takie oznaczenia zachowują status informacji bez wprowadzania nowej liczby. Nie stosujemy tutaj symbolu nieskończoności jako etykiety zera: definicja dotyczy skończonych rzeczywistych wartości L. Można w innych zadaniach rozważać proces graniczny, lecz nie wolno utożsamiać granicy przy X zmierzającym do zera z wartością kodu w punkcie zero. 

Jeżeli uczestnik przypisał znakowi zapytania status argumentu ujemnego, powinien rozróżnić stan wiedzy od własności konkretnej liczby. Nieznany wpis może mieć dowolny status, dopóki rzeczywiście nie znamy treści. Zachowanie tej różnicy jest elementem poprawnego opisu matematycznego.

### Stacja 5. Operacje przemieszczone pomiędzy reprezentacjami

Dla E1 etykieta 1 oznacza X1=3. Dla E2 etykieta 3 oznacza X2=27. Suma etykiet 4 daje po odwróceniu 3⁴=81. Jest to iloczyn 3·27, nie suma źródeł 3+27=30. Z kolei średnia etykiet wynosi (1+3)/2=2, po odwróceniu 9. Średnia arytmetyczna liczb źródłowych to (3+27)/2=15. Wyniki się różnią, ponieważ operacja średniej przed przejściem odwrotnym odpowiada średniej geometrycznej dodatnich liczb.

Kiedy dwie wartości źródłowe są równe, ich etykiety również są równe. Przykład X1=X2=9, etykiety 2 oraz 2. Średnia etykiet 2, odwrotność 9 i średnia źródłowa 9. Jest to przypadek równości średniej arytmetycznej i geometrycznej dla dwóch dodatnich liczb. W pozostałych przypadkach arytmetyczna średnia nie jest równa odwrotności średniej kodów. Proste uzasadnienie: dla dodatnich a i b, (√a−√b)² ≥ 0, stąd a+b ≥ 2√(ab), równość wymaga a=b. 

Odpowiedź nie powinna koncentrować się na wyborze „lepszej” średniej. Obie są określonymi operacjami, a zadanie dotyczy rozumienia ich znaczenia. Jeśli ktoś pyta o sumę źródłowych indeksów, musi użyć 30. Jeśli pyta o iloczyn, może otrzymać 81, korzystając z sumy etykiet. Należy poprawnie nazwać odpowiedź. Nie wyprowadzamy żadnych zaleceń dotyczących agregowania rzeczywistych danych medycznych.

### Stacja 6. Zapis relacji bez wartości

Dla U→V iloraz V/U wynosi 3, a dla W→Z iloraz Z/W wynosi 2. Przykładowe możliwości U,V to (1,3) i (3,9). Dla W,Z: (1,2) i (4,8). Różnice źródłowe w pierwszych przykładach wynoszą 2 i 6; w drugich 1 oraz 4. Nie znamy rzeczywistej wartości początkowej żadnej pary w fikcyjnym katalogu, zatem nie możemy wskazać konkretnej różnicy bezwzględnej. Różnica etykiet jest za to podana; iloraz wynika z odpowiedniej podstawy.

Gdy odnaleziono kod U=−1 przy podstawie 3, odzyskujemy U=1/3. Kod V=0, więc V=1. Różnica V−U=2/3. Nie dostarcza to żadnego nowego warunku dla W i Z. Możemy zachować relację Z=2W bez określania W. Raport: „Dla pary U,V ustalono 1/3 i 1 w skali źródłowej, na podstawie kodu przy podstawie 3. Dla pary W,Z wiadomo, że Z jest dwukrotnością W; brak wartości początkowej uniemożliwia odtworzenie konkretnych indeksów”. 

Klucz oceny odróżnia przykład zgodny z relacją od jedynego rozwiązania. Warto, aby uczestnik zapisał warunek, którego brakuje: „wartość startowa lub startowa etykieta z ustaloną podstawą”. Nie potrzebuje do tego informacji spoza kartki ani rzeczywistych danych.

## Rubryka – 12 punktów

Dla każdej stacji przyznaj 1 punkt za rachunek i 1 za powiązane wyjaśnienie. Nie przyznawaj punktu za sam wynik uzyskany z błędnego rozumowania. Dopuszczalne są inne matematycznie równoważne uzasadnienia. Rubryka dotyczy wyłącznie tego zadania, bez progu kwalifikacyjnego.

| Stacja | 1 pkt – rachunek | 1 pkt – wyjaśnienie |
|---|---|---|
| 1 | poprawne kody i odwrócenia | znak wykładnika i źródła odróżniony |
| 2 | poprawne trzy porównania | różnica kodu odpowiada ilorazowi przy wspólnej podstawie |
| 3 | odtworzenie i uporządkowanie | podstawa i niepewność C4 |
| 4 | poprawna tabela dziedziny | brak/zero/ujemność rozdzielone |
| 5 | obie sumy i średnie | znaczenie odwrócenia i warunek równości |
| 6 | relacje i odzysk pary U,V | ograniczenie pary W,Z |

Informacja końcowa dla ucznia: jeżeli wynik jest poprawny, ale nie potrafisz wskazać reprezentacji, powtórz stację 1 albo 3. Przy błędach nieliniowego przekształcenia wróć do stacji 5. W razie nierozpoznania brakujących informacji powtórz stacje 4 i 6. Nie przenoś fikcyjnych liczb na praktykę kliniczną. 

[Zadanie i źródła](zadanie-uczestnika.md). Podstawy matematyczne: [OpenStax](https://openstax.org/books/algebra-and-trigonometry-2e/pages/6-3-logarithmic-functions); media: [Khan Academy](https://www.youtube.com/watch?v=PupNgv49_WY), [KhanAcademyCzech](https://www.youtube.com/watch?v=_-RosPdF2-0), [Universidad de Puerto Rico](https://www.youtube.com/watch?v=JlK5HO9wIW8); metadane publiczne sprawdzone, licencje i odtwarzanie niepotwierdzone.
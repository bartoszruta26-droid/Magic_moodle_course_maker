# 12.7 · Klucz formujący: pełny obraz i zmiana

Wyłącznie papierowy model wystawy. Oceniasz poprawność rozumowania na skończonych kartach, nie ludzi, ich zdrowie, dane medyczne ani rzeczywiste urządzenia. Rubryka służy wyłącznie samoocenie, nie ocenie egzaminacyjnej.

### A · Stan początkowy i łańcuch

| Runda | A | B | C | Rodzaj podstawy |
|---|---|---|---|---|
| 0 | X | Y | Z | P0 |
| 1 | Y | Y | Z | Z1 po P0 |
| 2 | Y | Y | Z | N2 po Z1 |
| 3 | Y | Z | Z | Z3 po N2 |

Jedynie pierwszy wiersz jest pełnym obrazem bez konieczności odtwarzania poprzednich zmian. Pozostałe wartości są uzasadnione przez odwołanie do wcześniejszych wiadomości. W Z3 wskazano B Y → Z, więc osoba mająca tylko tę kartkę może odczytać B2 = Y i B3 = Z. A3 i C3 są dla niej nieustalone, choć definicja pełnej zmiany mówi, że ich wartości nie zmieniły się między rundami 2 i 3. Z3 jest kompletną listą zmian w jednej rundzie, nie pełnym obrazem stanu. Odręczne „nic nowego” nie jest potrzebne, ponieważ istnieje wiadomość N2 o jednoznacznym zakresie. Nie przypisujemy temu zdaniu dodatkowej mocy dowodowej.

### B · Identyczne krańce, różne historie

Przykładowe przebiegi dla A to X, X, X, X oraz X, Y, Y, X. B i C mogą pozostawać takie same. Trzeci przebieg może obejmować B: Y, X, X, Y przy A i C bez zmian. Wszystkie są zgodne z pełnymi obrazami P0 i P3. Nie jest wspólne twierdzenie o niezmienności przez cały okres ani o jednej konkretnej historii. Wspólne są wartości na jego dwóch znanych krańcach.

Dodanie N2 „wszystkie pola jak w rundzie 1” wyklucza przebiegi, w których którekolwiek pole zmienia się między 1 a 2. Nie wyklucza żadnego z trzech powyższych przykładów, ponieważ każdy ma taki sam stan w rundzie 1 i 2. Nawet przy N2 wartości w tych dwóch rundach pozostają nieustalone, choć ich wzajemną równość znamy. To rozróżnienie jest ważne: wiedza o relacji jest pełnoprawną wiedzą, ale nie jest tym samym co wiedza o wartościach. Zapis „w obu znanych pełnych obrazach figury są identyczne; w rundach 1 i 2 brak wartości, lecz znamy ich równość” jest lepszy niż „nic się nie zmieniło”.

### C · Informacje o stanie wstecz

| Runda | A | B | C |
|---|---|---|---|
| 0 | X | Y | Z |
| 1 | X | Z | Z |
| 2 | Y | ? | ? |
| 3 | Z | ? | ? |
| 4 | Z | ? | ? |

A2 = Y wynika z jawnej wartości początkowej w Z3. Nie można odzyskać B2 i C2: brak informacji dla rundy 2 pozwala na różne historie. Z3 jako pełna lista zmian oznacza, że B3 = B2 i C3 = C2; N4 utrzymuje te relacje w rundzie 4. To są stwierdzenia relacyjne, nie znane wartości. Jeżeli Z3 mówi wyłącznie „A zmieniono na Z”, nadal wiadomo, że A3 = Z, ale A2 pozostaje niewiadomą, ponieważ kartka nie zawiera poprzedniej wartości. Nie wolno wtedy umieszczać Y w wierszu 2. W pierwszym wariancie zmiana A z X w rundzie 1 na Y w rundzie 2 jest wymagana przez obie znane wartości, jednak model nie opisuje liczby zdarzeń wewnątrz rundy, nie rozstrzyga też, czy pośrednictwo obejmowało inne figury. W drugim nawet ta różnica jest nieustalona.

### D · Zakres częściowy

P0 określa wszystkie trzy pola. N2 oznacza relację A2 = A1 bez wskazanej wartości. Brak wiadomości o A1 uniemożliwia stwierdzenie A2 = X. Z3 daje B2 = Y, B3 = X. Nie można stwierdzić, że A i C pozostały między 2 a 3 niezmienne, gdyż w tej stacji Z3 jawnie jest wiadomością częściową. P4 daje A4 = Z, B4 = X, C4 = Y. N2 nie obejmuje ani B, ani C. P4 nie stanowi dowodu, że C3 = Y lub A3 = Z.

Przykładowe pięć zdań: „A2 = A1; B2 = Y; B3 = X; P4 opisuje wszystkie pola; nie znamy wartości C1, C2, C3”. Możliwy jest także opis nieznanej wartości A3. Warunkiem poprawności jest wyraźne wskazanie, że definicja pełnej listy zmian nie stosuje się do częściowej Z3. W praktyce ćwiczenia można zmienić samą etykietę zakresu i przeanalizować, jakie dodatkowe relacje wówczas byłyby uzasadnione, bez wyobrażania sobie nowych faktów.

### E · Odbiór i moment opisu

Po Z3 znamy A2 = Y i A3 = Z, a B2 i C2 (oraz B3 i C3) pozostają nieustalone. Nie można jeszcze połączyć P0 bezpośrednio z Z3, ponieważ brakuje rund 1 i 2. Po otrzymaniu Z1 mamy pełny stan rundy 1: A Y, B Y, C Z. Wiemy też dzięki Z3, że A2 = Y. Nadal nie ma dowodu, że B2 = Y i C2 = Z, bo runda 2 nie została opisana. Po otrzymaniu N2 znamy cały stan rundy 2 (Y,Y,Z), a Z3 odtwarza rundę 3 (Z,Y,Z). Wszystkie dane odpowiadają modelowi. Zmiana kolejności otrzymania kart nie zmienia oznaczonej na nich kolejności rund.

Niepewność po pierwszym odbiorze nie była błędem odbiorcy. Wyrażała dokładnie jego ówczesny zakres wiedzy. W uzupełnionej notatce można zapisać „początkowo nieustalone; następnie ustalone po otrzymaniu N2”. Nie należy zastępować tej dwuczęściowej informacji twierdzeniem „od pierwszej kartki stan znany”. To, że pełen opis można odtworzyć po otrzymaniu wszystkich wiadomości, nie dowodzi, że można było to zrobić wcześniej.

### F · Konflikt i warunkowe odtworzenie

P1α deklaruje A1 = Y, P1β A1 = Z. Oba deklarują B1 = Y i C1 = Z. W modelu nie przyznano pierwszeństwa żadnej kartce. Wspólne deklaracje nie są automatycznie niezależnym potwierdzeniem rzeczywistego stanu. Z2 opisuje A1 = Y i A2 = X. Jeśli przyjmiemy poprawność Z2 i zakres pełnej listy zmian, P1α jest zgodna z poprzednią wartością podaną w Z2, P1β nie pasuje. Nie oznacza to udowodnienia przyczyny konfliktu ani możliwości ustalenia, który uczestnik odpowiada za rozbieżność. Jeśli wiarygodność Z2 nie jest ustalona, wniosek pozostaje warunkowy. P3 deklaruje niezależny pełny obraz X,Y,Y w rundzie 3, ale jego dostępność nie rozstrzyga, która wartość A1 była poprawna. Zapis końcowy: „Dwa pełne opisy rundy 1 różnią się w A, oba podają B Y i C Z. Wartość początkowa w Z2 jest zgodna warunkowo z P1α. P3 deklaruje X,Y,Y; konflikt wcześniejszej rundy pozostaje nierozstrzygnięty”. Nie usuwaj jednej wersji na podstawie samej zgodności warunkowej.

### ⭐ Samoocena

A–F po 2 punkty za rozróżnienie typów kartek, prawidłowe wartości lub niewiadome oraz jawne uzasadnienie; 1 za wynik częściowy, 0 za wpisanie wartości bez podstawy. Maksimum 12 punktów pomocniczych, bez oceny kursanta lub importu do Moodle. Jeżeli mylisz brak wiadomości z N, wróć do B. Jeśli zbyt dużo odtwarzasz z Z, powtórz C i D. Jeśli kolejność odbioru zlewa się z numerami rund, wykonaj E. Jeśli konflikt traktujesz jako dowód winy, popraw F. Następnie zaprojektuj samodzielnie jedną dodatkową kartkę, która ograniczy niewiadome, i opisz dokładnie, które wartości ulegną ustaleniu. Nie zmieniaj innych danych.

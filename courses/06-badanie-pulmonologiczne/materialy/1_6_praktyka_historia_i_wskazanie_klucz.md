# 1.6 • Klucz formujący — historia i wskazanie

Odpowiedzi dotyczą tylko papierowych tabel. Nie są instrukcją kalibracji, weryfikacji, nastawiania lub użycia aparatury. Nie obliczamy progów, wartości klinicznych ani decyzji o przydatności urządzenia. Jeśli zastosowałeś inną nazwę symbolu, zachowując znaki, zakres danych i warunki, zapis może być równoważny.

## A. Znak i rozstęp różnic

| X | R | M | M−R | Wartość bezwzględna różnicy |
|---:|---:|---:|---:|---:|
| 1 | 3 | 4 | +1 | 1 |
| 2 | 6 | 5 | −1 | 1 |
| 3 | 9 | 11 | +2 | 2 |
| 4 | 12 | 12 | 0 | 0 |

Największa bezwzględna różnica obserwowana wynosi 2, przy X=3 i znaku dodatnim. Średnia różnica ze znakami to (1−1+2+0)/4=0,5. Dodatnia i ujemna różnica częściowo się znoszą w średniej, choć pozostają informacjami o poszczególnych parach. Nie oznacza to, że każda para różni się o 0,5 ani że maksymalna różnica wynosi 0,5. Zgodna para to X=4; dodatnie różnice przy X=1 i X=3, ujemna przy X=2. Raport powinien mówić „maksymalna bezwzględna różnica w czterech dostarczonych parach wyniosła 2”, nie „największa różnica całego modelu wynosi 2” bez określenia zakresu. Jeżeli wykreślimy jedynie wiersz M przy X=3, w trzech pozostałych parach obserwowane różnice to +1,−1,0, a największa bezwzględna wynosi 1. Nie zmieniliśmy wcześniejszego znaczenia X=3; po prostu brak nam tam pary. Z nowej tabeli nie da się ustalić, czy brakująca różnica jest większa, mniejsza lub równa 1. Jeśli zapisałeś 1 jako górną granicę nieznanej różnicy, ogranicz twierdzenie do trzech obserwacji. Dobrym zwyczajem w raporcie jest jawne podanie liczby porównanych par. Sama wartość największej zaobserwowanej różnicy nie mówi, czy w zbiorze znajdowały się dane dla wszystkich zamierzonych X. W modelu, w którym listy były szersze, taka liczba mogłaby mieć inną wartość.

## B. Dobieraj rzeczywiste X, nie indeks wiersza

| X | R | M | Różnica |
|---:|---:|---:|---|
| 1 | 2 | 3 | +1 |
| 2 | 4 | brak | nieustalona |
| 3 | brak | 6 | nieustalona |
| 4 | 8 | 9 | +1 |
| 5 | 10 | 10 | 0 |

Każdy wykaz ma cztery wpisy, ale wspólne są tylko trzy punkty: 1,4,5. W R brak odpowiednika X=2 w M; M nie ma odpowiednika X=3 w R. Nie można łączyć 4 z 6, ponieważ należą do X=2 i X=3, choć oba są na drugiej pozycji w swoich tabelach. Taka różnica 2 opisuje dwa różne argumenty, a nie rozbieżność dwóch historii przy jednym X. Największa różnica bezwzględna w trzech parach wynosi 1. Pokrycie wspólne: trzy spośród pięciu unikalnych X na obu listach, przy czym po trzy z czterech wpisów każdego wykazu mają odpowiednik. To dwa różne sposoby określenia pokrycia, oba wymagają podania mianownika. Możliwe uzupełnienia punktu M przy X=2 to np. 4 albo 10. Żaden z dostarczonych wpisów M ich nie wyklucza, ponieważ nie ma dodatkowego modelu przebiegu między punktami. Jeżeli ktoś chciałby zastosować interpolację, musiałby określić jej jawne założenia i zaznaczyć, że wynik jest przewidywaniem, a nie obserwacją. Nie ma potrzeby przyjmować żadnej interpolacji w tym warsztacie. Raport powinien zawierać zarówno wartości istniejących różnic, jak i brakujące odpowiedniki. W ten sposób kolejne zestawienie nie rozpocznie się od fałszywego założenia, że drugi punkt był uprzednio sprawdzony i zgodny.

## C. Dwie różne miary rozproszenia i rozbieżności

| Historia | Powtórzenia | Średnia | Rozstęp |
|---|---|---:|---:|
| R | 6,6,7,5 | 6 | 7−5=2 |
| M | 7,8,7,6 | 7 | 8−6=2 |

Różnica średnich M−R wynosi 1. Rozstęp obu grup wynosi 2, co nie mówi, że ich średnie są identyczne. W uproszczonych zbiorach wartości nakładają się (6 i 7 występują w obu), choć średnie się różnią. Nie dowodzi to ani identyczności całych rozkładów, ani konkretnego mechanizmu powstania różnicy. Przykład dwóch grup o jednej średniej i różnych rozstępach: P=[6,6,6,6], Q=[4,5,7,8]; średnie obu 6, rozstępy odpowiednio 0 i 4. Sama średnia nie informuje, czy wszystkie powtórzenia były jednakowe, jakie przyjęły wartości skrajne, jaka była ich kolejność ani czy były niezależne. W zadaniu nie stosujemy testów statystycznych ani metod szacowania niepewności. Mamy po cztery sztuczne wpisy dla X=2 pod dwiema etykietami historii. Można je opisać tak: „R: n=4, średnia 6, rozstęp 2; M: n=4, średnia 7, rozstęp 2. Różnica średnich 1 w podanym zbiorze. Brak danych o przyczynie”. W rzeczywistym zastosowaniu liczyłyby się także warunki powtórzeń i charakter źródła, ale tutaj ich nie odtwarzamy. Jeśli w odpowiedzi różnica średnich 1 wyjaśniana jest „błędem jednego wiersza”, wskaż, że tabela pozwala odnotować różnicę, nie jej przyczynę. Jeżeli uczestnik obliczył rozstęp jako różnicę średnich, poproś o wskazanie minimum i maksimum osobno w każdej grupie. To zmienia pytanie z porównania grup na zmienność wewnątrz grupy.

## D. Czas zapisów może zmieniać interpretację

Średnia R wynosi (4+5)/2=4,5; M wynosi (6+7)/2=6,5. Różnica średnich 2. Dwie przykładowe historie papierowe:

- Model H: w pierwszym cyklu umowna baza wynosi 4, w drugim 5, a dopisanie etykiety M w modelu zwiększa Y o 2. Otrzymujemy kolejno 4,6,5,7.
- Model T: brak reguły zależnej od etykiety R/M, natomiast cztery oznaczone chwile mają dowolnie przypisane wartości kolejno 4,6,5,7, niezależnie od historii. Również odtwarza tabelę.

Oba są konstrukcjami logicznymi, żaden nie jest ustaloną przyczyną. Model T nie dowodzi liniowego dryfu; ma różne wartości w różnych chwilach i celowo pokazuje, że same cztery dane nie rozstrzygają mechanizmu. W kopii bez czasów tracimy kolejność zdarzeń R/M oraz możliwość przypisania różnic do cyklu pierwszego i drugiego. Nie wiemy również, czy określone R pochodzi z chwili bezpośrednio poprzedzającej konkretne M. Średnie grup nadal można policzyć, jeśli zachowano właściwe przypisanie do grup, lecz interpretacja ich pochodzenia staje się słabsza. Notatka: „W dwóch grupach po dwa wpisy, przy tym samym X=2, średnie wynoszą 4,5 i 6,5. Grupy zaobserwowano w różnych chwilach (R t1,t3, M t2,t4); różnica 2. Brak podstaw do oddzielenia wpływu historii od innych zmiennych i przyczyn”. Nie jest to stwierdzenie o urządzeniu, pomiarze osoby lub potrzebie korekty. Jeśli chcesz uzupełnić model trzecią hipotezą, możesz wprowadzić dwa źródła kart z odmienną konwencją zapisu, ale nie powinieneś twierdzić, że to właśnie wystąpiło. Oryginalny zapis czasu powinien pozostać częścią dokumentacji ćwiczenia, nawet jeśli raport podawałby jedynie średnie.

## E. Trzy wzorce porównania

| Karta | M−R dla X=0,1,2,3 | Maksymalna różnica bezwzględna | Końce |
|---|---|---:|---|
| P | 0,0,0,0 | 0 | zgodne |
| Q | 0,2,1,0 | 2 | zgodne |
| S | 1,1,1,1 | 1 | rozbieżne |

W P wszystkie cztery udostępnione pary są zgodne. Nie dowodzi to zgodności dla niepodanych X ani w innych warunkach. Q pokazuje, że zgodność skrajnych punktów może współistnieć z różnicą wewnątrz: największa wartość 2 występuje przy X=1. Jeżeli ktoś porówna jedynie końce, nie zauważy dwóch rozdźwięków pośrednich. W S każdy punkt ma różnicę 1. Proponowana historia konwencji zapisu: pierwotna karta R używa wartości Y, a kopia opisana jako M dodaje do każdej liczby jeden na mocy reguły księgowej (wyłącznie w modelu papierowym). Taka historia dałaby identyczny wzorzec jak S, ale nie jest przez niego dowiedziona. Inne mechanizmy mogłyby dać tę samą listę różnic. Wniosek o kształcie wzorca (np. „stałe przesunięcie w podanych czterech punktach”) jest czymś innym niż wniosek o przyczynie („wynik pochodzi z określonego mechanizmu”). Można porównać, że Q ma największą obserwowaną różnicę spośród tych trzech kart, lecz nie wolno rozszerzyć tego porównania na przyszłe lub nieznane wartości argumentu. W tabeli rozdzielamy listę różnic, maksymalną obserwowaną wartość bezwzględną i status końców, aby żadna z miar nie zastępowała pozostałych.

## F. Zachowanie wersji i statusu braku

| X | R/A | M/A | Różnica M/A−R/A |
|---:|---:|---:|---|
| 1 | 2 | 3 | 1 |
| 2 | 4 | brak | nieustalona |
| 3 | 6 | 7 | 1 |
| 4 | 8 | 8 | 0 |

W A istnieją tylko trzy pary, z których jedna jest zgodna, dwie mają dodatnią różnicę. Niepoprawny raport miesza wersje A i B i opisuje cztery pary, jak gdyby wszystkie należały do wspólnego materiału. Wartość M/B=5 przy X=2 jest źródłową informacją z innej wersji. Możemy zachować osobny wpis „M, B, X=2, Y=5; nieustalona relacja do wersji A”. Gdyby dodatkowo potwierdzono tożsamość wersji lub określoną zależność między nimi, można byłoby rozważyć odrębne warunkowe porównanie. W zadaniu nie mamy takiego potwierdzenia, dlatego nie wpisujemy 1 w brakujące pole. Zapis „cztery pary zgodne” jest błędny podwójnie: nie wszystkie cztery są parami A, a dwie istniejące różnice nie są zerowe. Raport: „Źródło: R/M wersja A; wspólny zakres X=1,3,4 (trzy punkty z czterech przewidzianych). Różnice 1,1,0; największa obserwowana bezwzględna różnica 1. Przy X=2 brak M/A. M/B istnieje osobno. Przyczyn nie ustalono”. Nie wolno rozszerzać największej różnicy na punkt X=2 ani uznać tabeli za pełną. Notatka utrzymuje widoczność B bez tworzenia fałszywej zgodności wersji. Nie proponujemy żadnych działań na rzeczywistym sprzęcie.

## Rubryka samokontroli bez stopni

| Potrafię samodzielnie | Dowód w papierowym zadaniu | Warto powtórzyć |
|---|---|---|
| Rozróżniam znak i moduł | Tabela A | Jeśli średnia znosi różnice |
| Dobieram wspólny argument | Tabela B | Jeśli łączę wiersze po kolejności |
| Rozdzielam rozstęp i średnie | Obliczenia C | Jeśli uznałem średnią za cały rozkład |
| Nie przypisuję przyczyny bez podstaw | Dwa modele D | Jeśli podałem jeden mechanizm jako pewny |
| Ograniczam wniosek do zakresu | Tabela E | Jeśli końce zastąpiły wszystkie punkty |
| Zachowuję wersję i brak | Raport F | Jeśli uzupełniłem brak wartością z B |

Wybierz jeden problem do ponownego przećwiczenia na własnej fikcyjnej karcie. Nie jest to kwalifikacja zawodowa ani sprawdzenie urządzenia.
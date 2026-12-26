# 1.3 🔑 Klucz i rubryka samooceny: znaki dróg

Klucz do [zadania formującego](1_3_praktyka_znaki_drog.md), nie jest ocenianiem Moodle. Wszystkie relacje odnoszą się do fikcyjnego grafu papierowego. Nie przeliczaj ich na wyniki biologiczne ani indywidualne zalecenia. Sprawdzaj przesłanki i zapis dróg, nie intuicję o znaczeniu liter.

## A. Ujemna krawędź a dodatnia droga

X–Y–Z: dwa minusy, znak plus. X–Y–Z–W: dwa minusy i jeden plus, znak plus. X–W: jeden minus, znak minus. Poprawne uzasadnienie wyraźnie wymienia połączenia, których znaki połączono. Nie mylimy liczby minusów z długością drogi: w pierwszym zapisie długość wynosi dwa, w drugim trzy, a parzystość minusów jest taka sama. Trzeci zapis ma znak przeciwny.

Po usunięciu X→W znak X–Y–Z–W pozostaje dodatni. W pierwszej wersji istnieją dwa konkurencyjne znaki, więc nie da się ustalić łącznego kierunku wyłącznie z ich opisu. W drugiej usunięto opis bezpośredniej drogi; jeśli mapa jest kompletną definicją tego modelu, pozostaje jedna opisana droga dodatnia. Nie dowodzi to niczego o układach, których model nie obejmuje, ani nie określa skali. Przykładowy podpis: „Wskazana droga pośrednia ma znak dodatni w obu wersjach; w pierwszej wersji druga droga ma znak przeciwny”.

Najczęstszy błąd to uznanie, że symbol minus przy Y oznacza, iż wszystkie następne pola będą ujemne. Poprawa polega na osobnym odczytaniu każdego połączenia. Jeśli zmiana jednego symbolu wpływa na znak drogi, oznacz ją innym kształtem na rysunku, nie tylko kolorem.

## B. Obieg i droga otwarta

K–L–M–K: plus, minus, minus, razem plus. N–M–K–P: minus, minus, plus, też plus. W drugim zapisie pierwszy i ostatni element są różne. Nie zapisano żadnego powrotu do N, a do P prowadzi jedyna wymieniona strzałka z K. N i P nie należą do obiegu K–L–M–K, choć pośrednio są związane z jego węzłami. Obieg nie staje się dodatni dlatego, że zaczynamy zapis w K. Można rozpocząć w L lub M i przemnożyć te same znaki.

Przykładowy podpis: „Zamknięty obieg K–L–M–K ma znak dodatni. Otwarta droga N–M–K–P również ma znak dodatni, lecz kończy się w innym miejscu niż zaczyna”. Nie ustaliliśmy zachowania w czasie, wielkości efektu ani możliwości jakiegokolwiek rzeczywistego mechanizmu regulacji. Dla tej umowy znak jest własnością złożonej listy, nie normą dotyczącą organizmu.

## C. Oznaczenie braku informacji

| Znak S→T | R–S–T–U | R–U | Relacja |
|---|---|---|---|
| + | − | + | przeciwne |
| − | + | + | zgodne |
| ? | ? | + | nierozstrzygnięte |

Nieznany znak jednej krawędzi pozostawia znak całej drogi nieustalony. Nie wolno zamienić znaku zapytania na zero, ponieważ zero jako umowna liczba oznaczałoby konkretnie określoną wartość. W zadaniu nie ustaliliśmy wartości. Istnienie bezpośredniego plusa również nie jest dowodem, że droga pośrednia musi działać tak samo. Brakującą informacją jest legenda krawędzi S→T. Jeżeli otrzymasz jedynie gotowy znak drogi, bez pozostałych znaków, nadal nie zawsze odtworzysz wszystkie krawędzie. Znajomość innych dwóch pozwala tu odtworzyć pojedynczy brak jedynie dla dwóch wierszy rozstrzygniętych.

## D. Większość ścieżek nie decyduje o sumie

Trzy drogi z A do E: A–B–D–E (plus, minus, plus, znak minus), A–C–D–E (minus, minus, plus, znak plus), A–B–G–E (trzy plusy, znak plus). Mamy dwie dodatnie i jedną ujemną. W fikcyjnym modelu, w którym **dodatkowo** przyjmujemy niezależne, addytywne wagi, możemy przypisać dodatnim drogom po 1, a ujemnej 5; wtedy przykładowy rachunek 1+1−5 daje −3. Nie jest to oszacowanie efektu z diagramu; dodaliśmy arbitralne założenie o wagach i sumowaniu. Kontrprzykład wykazuje, że liczba znaków nie wystarcza do rozstrzygnięcia.

Po dodaniu E→−F otrzymujemy odpowiednio plus, minus, minus. Wszystkie poprzednie znaki zostały odwrócone dla tych nowych dróg, ponieważ dołączono jeden minus. Nie oznacza to zmiany relacji istniejących wcześniej na odcinku A–E. Gdy projekt służy wyjaśnianiu, warto parafrazować wynik bez języka wartościującego: „dwie ścieżki mają znak zgodny, jedna przeciwny; w modelu nie przypisano im rzeczywistych wielkości”.

## E. Rewizja

| Wersja | J–K–L–M | J–M | J–K–L–M–J | J–M–J |
|---|---|---|---|---|
| P | + | + | − | − |
| Q | − | + | + | − |

P: minus razy plus razy minus daje plus. Po dołączeniu powrotnego minusa znak zamkniętego obiegu jest ujemny. Q: trzy minusy dają minus, po dołączeniu czwartego znak staje się dodatni. Droga bezpośrednia pozostaje dodatnia; krótki obieg pozostaje ujemny w obu wersjach. Konflikt otwartych dróg występuje w wersji Q; w tej wersji dłuższy obieg ma znak dodatni. Nie zmieniono krawędzi M→J, zatem wpływa ona na oba obiegi tak samo w danej wersji. Zapis protokołu może brzmieć: „D2 różni się od D1 znakiem K→L; dokumenty zachowano osobno. Wyliczone znaki długiej drogi i długiego obiegu zmieniły się zgodnie z tą nową legendą”. To opis dokumentów, nie zdarzenia medycznego.

## F. Przykład spełniający warunki

Wybierz A→+D, A→+B i B→−D, A→−C i C→−D. Otwarta droga bezpośrednia plus, przez B minus, przez C plus. Przy D→−A powstają obiegi: A–D–A minus, A–B–D–A plus, A–C–D–A minus. Po zmianie powrotu na plus, znaki obiegów odwrócą się, odpowiednio plus, minus, plus, natomiast wszystkie trzy drogi otwarte zachowają wcześniejsze znaki. Jest to test rozłączności własności grafu. Możesz również wybrać inne znaki na odcinku A–C–D, np. oba plusy. Istotne jest spełnienie warunków, nie identyczny układ kart.

Warunkiem sprawdzenia jest jawne wskazanie kierunków, węzłów i znaków każdej krawędzi, a nie tylko koloru lub końcowej etykiety. Przy ocenie partnerskiej sprawdź, czy obaj rozmówcy mają tę samą listę połączeń; nie oceniaj zgodności na podstawie różnego rozłożenia kartek.

## Rubryka (12 punktów, wyłącznie samosprawdzenie)

| Zadanie | 1 punkt za | 1 punkt za |
|---|---|---|
| A | trzy znaki i liczby minusów | ograniczenie wniosku przy dwóch drogach |
| B | oba poprawne rachunki | rozróżnienie obiegu i drogi |
| C | poprawna tabela znaków | zachowanie nieustalonego znaku |
| D | trzy drogi i dalsze znaki do F | kontrprzykład oznaczony jako umowny |
| E | tabela obu wersji | protokół bez mylenia dokumentu z rzeczywistością |
| F | konstrukcja trzech dróg | obiegi i niezależność otwartych dróg od powrotu |

Nie interpretuj liczby zdobytych punktów jako kwalifikacji zawodowej ani gotowości do pracy klinicznej. Wskaż jedną umiejętność do powtórzenia i rozwiąż inną wersję mapy z takim samym celem. Ucz się poprawiać konkretny krok, nie dopasowywać wyniku do zapamiętanej odpowiedzi.

Źródła pojęciowe i media z metadanymi oraz ograniczeniami licencji: [OpenStax 17.2](https://openstax.org/books/anatomy-and-physiology-2e/pages/17-2-hormones), [ZPE film](https://zpe.gov.pl/a/regulacja-wydzielania-hormonow/D1GJKXNZE) PL, [Khan Academy Medicine 2013](https://www.youtube.com/watch?v=RycF0ub2Al0) EN, [Khan Academy Brasil 2021](https://www.youtube.com/watch?v=TPqc_iWY5T4) język nagrania niepotwierdzony, [pełna bibliografia](1_3_praktyka_znaki_drog.md#źródła-i-materiały-multimedialne). Nie kopiowano treści.

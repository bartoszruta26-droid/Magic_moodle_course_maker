# 12.4. Praktyka samodzielna: przesunięcie, szerokość i skala zapisu

**Uzupełnienie nieoceniane do tematu 12.4 „Elektromiografia i elektroneurografia”**. Wyłącznie abstrakcyjny model papierowego zapisu znaków, bez badania, aparatury, osób, wartości medycznych, interpretacji klinicznej ani zastosowania do rzeczywistych sygnałów biologicznych. Nie uczymy odtwarzania badania. Tematem jest rozróżnienie transformacji osi w opisie informacji, a nie kwalifikowanie jakichkolwiek wyników.

## Cel i teoria

Zapis może zmienić swoje położenie względem umownego początku, zachowując szerokość. Może również ulec rozciągnięciu, zachowując położenie początku, ale zmieniając odległości wewnętrzne. Trzecia możliwość polega na zmianie sposobu oznaczenia osi, bez zmiany modelowanych zdarzeń. Te trzy przypadki w prowadzonej na papierze pracowni mają inne znaczenie, chociaż każdy może zmienić liczbę wydrukowaną pod wyróżnionym znakiem. Poznajemy je na podstawie fikcyjnych pasków z wystawy graficznej. Żadna liczba ani reguła w tym materiale nie odnosi się do człowieka, nerwu, mięśnia, elektrody lub rzeczywistej aparatury.

Matematyczny opis przekształcenia argumentu funkcji odróżnia przesunięcie od skalowania. Przy przesunięciu każdego punktu o stałą wartość różnica między dwoma punktami pozostaje taka sama. Przy zmianie skali jednostajnie zmieniają się odległości. W opisie współrzędnych trzeba dodatkowo określić punkt odniesienia i znaczenie jednostki. Źródła z fizyki i matematyki podane na końcu wprowadzają pojęcie transformacji zmiennej niezależnej. Nie przenosimy przykładów z tych wykładów do medycyny; wykorzystujemy wyłącznie ich ogólną strukturę pojęciową.

### Symbole pracowni

Każdy pasek zawiera dokładnie trzy oznaczone znaki: A — początek wyróżnionego fragmentu; M — środkowy wyróżnik, który nie musi być matematycznym środkiem fragmentu; K — koniec wyróżnionego fragmentu. Współrzędne są wymyślonymi numerami pól. Umowną szerokość nazywamy W = K minus A. Odstępy wewnętrzne to P = M minus A oraz Q = K minus M. Jeżeli A, M i K są uporządkowane w tej kolejności, W jest sumą P i Q. Nie liczymy liczby zaznaczonych kratek włącznie z końcami, tylko różnicę położeń. Dwa sąsiednie pola mają różnicę jeden. Ta umowa jest ważna, gdy porównujemy odpowiedzi różnych osób.

| Pasek | A | M | K | W | P | Q |
|---|---:|---:|---:|---:|---:|---:|
| Bazowy B | 2 | 4 | 7 | 5 | 2 | 3 |
| Przesunięty T | 5 | 7 | 10 | 5 | 2 | 3 |
| Rozciągnięty S | 2 | 6 | 12 | 10 | 4 | 6 |

T ma początek później na osi umownej, lecz W pozostaje pięć. S zaczyna się tak samo, ale jego dwa odstępy są dwa razy większe. Nie wystarczy powiedzieć, że w S znalazł się większy numer końca: odmienną rolę mają początek i rozmiar fragmentu. Nie da się także utożsamić numeru końca z szerokością, chyba że początek wypada w zerze według tej samej umowy. Zawsze należy opisać, co jest relacją między punktami, a co liczbą przypisaną jednemu punktowi.

```mermaid
flowchart TD
 A["📄 Pasek A M K"] --> B["Sprawdź początek i legendę osi"]
 B --> C["Oblicz odległości P i Q"]
 C --> D["Porównaj z paskiem bazowym"]
 D --> E["Przesunięcie / skala / inna zmiana"]
 E --> F["Wniosek ograniczony do papierowego modelu"]
```

Alternatywa: najpierw sprawdź oznaczenia i wspólną legendę. Następnie osobno porównaj początek i oba odstępy. Na końcu rozstrzygnij, co można powiedzieć o transformacji widocznych punktów, nie o rzeczywistym pochodzeniu zapisu.

[Autorska infografika statyczna SVG](12_4_praktyka_przesuniecie_i_szerokosc.svg) · [Interaktywna mapa H5P](../h5p/12_4_praktyka_przesuniecie_i_szerokosc.h5p) · [Klucz do pracy](12_4_praktyka_przesuniecie_i_szerokosc_klucz.md) · [Dobrowolne samosprawdzenie](12_4_praktyka_przesuniecie_i_szerokosc_samosprawdzenie.gift).

## 🧩 Przykład rozwiązany: ten sam koniec, inna historia

Kurator wystawy ma dwa paski R i U. R ma punkty 3, 5, 8, natomiast U ma 1, 4, 8. Wspólny numer końca osiem może skłaniać do stwierdzenia, że oba fragmenty są identyczne. Obliczmy jednak W: dla R to pięć, dla U siedem. Wewnętrzne odstępy R mają wartości dwa i trzy, U trzy i cztery. Początek U leży wcześniej na papierowej osi, a szerokość jest większa. Żadna z tych informacji nie jest równoważna stwierdzeniu o przyczynie zmiany. Wspólna współrzędna K nie wystarcza do ustalenia nawet równości obu szerokości.

Czy U jest jednolicie rozciągniętą wersją R? Stosunek pierwszych odstępów to trzy do dwóch, drugich cztery do trzech. Nie są równe, więc dla tych wyróżników nie wystarcza jedno wspólne skalowanie i przesunięcie. Można to sprawdzić bez ułamków: trzy razy trzy daje dziewięć, a cztery razy dwa daje osiem. Te iloczyny nie są równe. Wnioskujemy wyłącznie o trzech oznaczonych punktach. Nie znamy wszystkich właściwości fragmentu pomiędzy nimi. Nie próbujemy wyjaśniać, dlaczego wystąpił taki układ, ani nie opisujemy żadnego systemu rzeczywistego.

## Sześć stacji papierowych

### 1. Rozróżnij początek od szerokości

Fikcyjna karta B ma A=3, M=5, K=8. Karty X, Y, Z zawierają odpowiednio (6,8,11), (3,7,13), (6,10,16). Narysuj cztery krótkie osie na kartce, bez urządzeń i bez mierzenia jakiegokolwiek obiektu. Najpierw zaznacz wszystkie początki. Następnie podpisz P, Q i W przy każdym pasku. Oblicz różnice w położeniu początków w stosunku do B. Zapisz, który pasek różni się tylko przesunięciem widocznych wyróżników, który tylko rozciągnięciem względem własnego początku, a który łączy oba zjawiska.

Zadanie dodatkowe: porównaj X i Y. Choć początek X znajduje się dalej niż początek Y, sprawdź, który pasek jest szerszy. Napisz zdanie dla osoby, która utożsamiła wcześniejszy początek z mniejszą szerokością. W zdaniu podaj obie wielkości wprost i wskaż, że są różnymi cechami. Nie stosuj określeń wartościujących „lepszy” albo „gorszy”. W papierowej pracowni te cechy mają charakter opisowy.

### 2. Rozpoznaj różny punkt odniesienia

Pierwszy kurator opisuje pasek za pomocą legendy L1, w której kolejne pola mają numery 2, 4, 7. Drugi kurator zachowuje położenie znaków na papierze, ale zmienia wszystkie etykiety, dodając dziesięć. W legendzie L2 czytelnik widzi 12, 14, 17. Oba opisy odnoszą się do dokładnie tego samego fizycznie narysowanego, fikcyjnego paska.

Porównaj współrzędne, P, Q i W. Wskaż wartość różnicy między K w L2 i K w L1. Czy ta różnica dowodzi, że pasek faktycznie przesunięto na planszy? Ustal odpowiedź osobno dla dwóch wariantów: najpierw gdy wiadomo, że zmieniono legendę, następnie gdy informacja o legendzie została usunięta. W drugim wariancie zapisz przynajmniej dwa zgodne z widocznymi liczbami wyjaśnienia. Nie wybieraj jednego dowolnie. Na końcu przygotuj krótki napis dla kuratora, który chce porównać obie karty na wspólnym układzie.

### 3. Zmiana skali etykiet a zmiana przedstawionej odległości

Karta C pokazuje oznaczenia (1,3,6) w abstrakcyjnych polach. Druga legenda oznacza każdą wartość dwa razy większą liczbą, więc na identycznie narysowanym pasku widnieje (2,6,12). Trzecia karta D ma te same liczby co druga legenda, ale podpis mówi, że używa pierwotnej legendy i że odstępy zostały rzeczywiście zmienione w modelu. 

Uzupełnij tabelę w czterech kolumnach: współrzędne, różnica etykiet, przelicznik legendy, porównanie odległości w modelu. W przypadku drugiej legendy podziel każdą różnicę etykiet przez dwa, aby opisać tę samą odległość w pierwotnych polach. Dla D nie wykonuj takiego przeliczenia, ponieważ zadanie wskazuje pierwotną legendę. Uzasadnij, dlaczego identyczna trójka liczb nie zapewnia identycznego znaczenia bez informacji o jednostce. Podaj przykład brakującej informacji, która uniemożliwiłaby poprawne rozstrzygnięcie. Twoje wyjaśnienie ma dotyczyć wyłącznie planszy, nigdy rzeczywistego urządzenia.

### 4. Jednolita skala czy zmiana wewnętrznych proporcji

Trzy paski z kartonu przedstawiają B=(1,3,6), E=(4,8,14), F=(4,9,14). Porównaj E i F z B. Dla każdej pary utwórz dwa stosunki odstępów wewnętrznych albo sprawdź ich zgodność iloczynami krzyżowymi. Następnie porównaj same szerokości. Co mają wspólnego E i F? Czy z równości ich szerokości oraz początków można wywnioskować, że wyróżnik M występuje w tym samym miejscu?

Przygotuj trzyzdaniową notatkę. Pierwsze zdanie dotyczy E i powtarzalnej skali. Drugie opisuje F i odmienną pozycję M. Trzecie wskazuje granicę rozumowania: sprawdziliśmy wyłącznie trzy znaki, więc nie dowiedliśmy identyczności całego kształtu paska. Wariant rozszerzony: zaproponuj hipotetyczny pasek G o początku i końcu takich samych jak E, ale z innym wyróżnikiem. Nie kopiuj żadnego rzeczywistego przebiegu; dowolne pośrednie pole z papierowej osi wystarcza.

### 5. Kolejność przekształceń zmienia wynik

Pasek B=(2,4,7) poddaj dwóm umownym operacjom na etykietach: T dodaje każdej współrzędnej trzy; S mnoży każdą współrzędną przez dwa względem zera osi. Oblicz najpierw T, potem S; w drugim wariancie najpierw S, potem T. Zapisz obie trójki i W. Zaznacz, że S nie oznacza rozciągania od własnego początku, tylko zmianę współrzędnych względem zera. Właśnie dlatego w stacji pierwszej mieliśmy inną umowę, którą należało wyraźnie wskazać.

Zastanów się, jaką część różnicy obu wyników można usunąć dzięki dalszemu przesunięciu wszystkich punktów, a jaką nie. Przygotuj krótką notatkę dla osoby, która zna tylko końcową szerokość, lecz nie historię operacji. Czy z szerokości może odtworzyć kolejność? Uzasadnij kontrprzykładem z własnych obliczeń. Nie uczymy modyfikowania zapisów medycznych, tylko wykonywania przekształceń na wymyślonych liczbach w kartach.

### 6. Brak wyróżnika i warunkowy wniosek

W archiwum papierowej wystawy znajduje się karta H. A=4 i K=10 są czytelne, lecz M nie został zapisany. Karta I zawiera trzy liczby (2,4,5), a jej legenda jest zgodna z H. Kurator twierdzi, że H jest rozciągniętą wersją I, ponieważ szerokość H jest dwa razy większa. 

Oblicz W obu kart. Zapisz, która część twierdzenia jest sprawdzalna, a która pozostaje hipotezą. Jeżeli założymy jednolite rozciągnięcie względem początku i przesunięcie, wyprowadź warunkową pozycję M na H. Następnie wybierz inną możliwą pozycję M pomiędzy A i K i sprawdź, że zachowuje tę samą szerokość, lecz niekoniecznie skalowanie wszystkich odstępów. Przygotuj końcowy zapis bez uzupełniania brakującej wartości w archiwalnym wierszu. Hipotezę umieść w oddzielnej kolumnie „gdyby”, a dane źródłowe pozostaw bez zmian. 

## Dostępność i źródła

Mapa interaktywna prowadzi przez cztery pola: początek, szerokość, legenda, proporcja. Odkrywaj je kolejno, porównując karty w tabeli. Kliknięcie odsłania wyjaśnienie; cztery nieruchome slajdy umożliwiają samodzielne tempo, GIF jednorazowo pokazuje cztery fazy bez dźwięku. Wersja tekstowa: najpierw sprawdź początek, potem oblicz szerokość; następnie przelicz opis na wspólną legendę, a na końcu porównaj oba odstępy. Odpowiedz na trzy pytania z feedbackiem. Użytkownik może pominąć ruch; cała treść pozostaje w statycznym opisie i kluczu. Pakiet sprawdzony strukturalnie, bez importu lub testu renderowania Moodle.

- [MIT OpenCourseWare, Lecture 2: Signals and Systems, Part I](https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/resources/lecture-2-signals-and-systems-part-i/), 2011, Alan V. Oppenheim, EN, opis przekształceń zmiennej.
- [OpenStax, Matematyczny opis fal](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-1/pages/16-2-matematyczny-opis-fal), PL, opcjonalne tło o przesunięciu wzoru, publiczny podręcznik, nie podstawa kliniczna.
- [MIT OCW, Signals and Systems: Part I](https://www.youtube.com/watch?v=6xaaeop7gJ8), 07.09.2011, EN, USA, opis metadanych deklaruje CC BY-NC-SA 3.0; wyłącznie link.
- [UPV, Basic Signal Operations: Time Scaling](https://www.youtube.com/watch?v=hIWHRqrh1-4), P.A. Bernabeu Soler, 06.11.2014, EN według opisu, Hiszpania.
- [UPV, Basic Signal Operations: Time Reversal–Time Shifting](https://www.youtube.com/watch?v=Qt4Bu1xTlR4), ten sam autor i data, EN według opisu, Hiszpania.
- [UPV, Combined Independent Variable Transformation Operations](https://www.youtube.com/watch?v=beo2zJ1Vet4), ten sam autor i data, EN według opisu, Hiszpania.

Metadane i opisy publiczne sprawdzono 27.12.2026; materiałów nie odtwarzano, nie kopiowano, nie potwierdzono ponownego użycia nagrań UPV. Brak wiarygodnych trafnych linków RU/ZH/JA w tym przebiegu. Wszystkie wizualizacje w pakiecie są autorskie; tekstowa wersja jest równoważna. Nie wykorzystano materiału medycznego.

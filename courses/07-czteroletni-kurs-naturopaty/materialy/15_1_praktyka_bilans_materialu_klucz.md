# 15.1 🔑 Klucz formujący: bilans przepływu

Wszystkie liczby odnoszą się do fikcyjnych jednostek papierowego magazynu. Nie interpretujemy ich jako rzeczywistej gospodarki odpadami, stężeń środowiskowych, ilości zanieczyszczeń lub ekspozycji. Punkty samooceny odnoszą się wyłącznie do poprawności rozumowania w modelu. Najpierw porównaj swoje rachunki w każdym wierszu, potem sprawdź nazwę wyniku. Nawet rachunkowo prawidłowy iloraz może mieć błędną etykietę.

## Stacja 1 — bilans lokalny i globalny

| Półka | stan początkowy | zewnętrzny dopływ | wewnętrzny dopływ | wewnętrzny odpływ | zewnętrzny odpływ | stan końcowy |
|---|---:|---:|---:|---:|---:|---:|
| X | 6 | 30 | 4 | 18 | 8 | 14 |
| Y | 9 | 0 | 18 | 7 | 12 | 8 |
| Z | 5 | 10 | 7 | 4 | 6 | 12 |
| Razem | 20 | 40 | 29 | 29 | 26 | 34 |

Kontrola lokalna: X=6+30+4−18−8=14; Y=9+18−7−12=8; Z=5+10+7−4−6=12. Suma końcowa 34. Kontrola globalna: 20+40=34+26. Wewnętrzne dopływy i odpływy znoszą się w bilansie całego magazynu, choć każde zdarzenie nadal istnieje jako odrębny zapis. Suma 29 jednostek ruchów między półkami (18+7+4) nie jest liczbą nowych jednostek, a 26 to odpływ zewnętrzny. W zależności od zadania można rozpatrywać sumę ruchów między półkami i poza magazynem jako 55 jednostek zdarzeń wychodzących z półek, pod warunkiem że jasno nazwiemy tę wartość i nie utożsamimy jej z unikalną ilością obiektów. Zewnętrzny dopływ wyniósł 40.

Przykładowe wskaźniki: „nowy materiał, który przekroczył granicę magazynu w analizowanym okresie: 40 jednostek” i „suma wewnętrznych przesunięć w tym okresie: 29 jednostek ruchu”. Nie można na tej podstawie ustalić, ile konkretnych jednostek zostało przeniesionych więcej niż raz. Można narysować strzałki z wartościami, ale rysunek nie identyfikuje pochodzenia jednostek. Do liczby unikalnych symboli potrzebna byłaby informacja o tożsamości partii i jej fragmentów w każdym zdarzeniu, której model nie dostarcza.

Jeśli w Twoim wyniku liczba wewnętrznych dopływów różni się od wewnętrznych odpływów, sprawdź wszystkie trzy strzałki; najczęstszy błąd to zignorowanie Z→X=4. Jeśli sumujesz stany X,Y,Z i nie otrzymujesz 34, zamiast przeliczać wszystko od nowa wyznacz różnicę w każdym wierszu i odszukaj brakujący składnik. Nie dopisuj dodatkowego ruchu dla samego uzgodnienia sumy.

## Stacja 2 — status końcowy

A: 21+6+3=30; B: 12+4+4=20; C: 5+1+4=10. Suma P=60, W=38, R=11, otwarte=11. Kontrola: 38+11+11=60. Te liczby opisują te same partie na różnych poziomach zakończenia. P jest zarejestrowanym wejściem na etap, nie wynikiem dodatkowym. Dodanie P i W dałoby 98 i obejmowałoby 38 jednostek dwukrotnie, jako wejście oraz wynik W. Nie jest to podwojenie materialnego zasobu, a jedynie następujących zapisów. W obrębie naszego modelu każda jednostka ma dokładnie jeden wynik końcowy albo pozostaje otwarta.

Udział potwierdzonego W w całości P wynosi 38/60, około 63,3%. Udział W w rozstrzygniętych końcowych wynikach wynosi 38/(38+11)=38/49, około 77,6%. Pierwszy odpowiada pytaniu, jaka część materiału wejściowego osiągnęła potwierdzony wynik W. Drugi odpowiada pytaniu, jaka część zakończonych wyników jest W. Drugi wskaźnik pomija 11 otwartych pozycji i nie może zastępować pierwszego w informacji o całym wejściu.

Jeśli 11 otwartych jednostek ostatecznie rozdzieli się pomiędzy W i R, końcowe W może przyjąć wartości całkowite od 38 do 49 włącznie. Zakres procentowy względem P=60: od około 63,3% do około 81,7%. Nie wiemy, które wartości są bardziej prawdopodobne. To granice dopuszczonych scenariuszy, nie przedział wiarygodności statystycznej ani prognoza. Etykieta: „Z 60 jednostek wejściowych potwierdzono 38 W i 11 R; pozostałych 11 nadal oczekuje. W dotychczas rozstrzygniętych 49 wynikach udział W to 38/49. Udział potwierdzonego W w całym wejściu wynosi 38/60”. Procenty można podać pomocniczo, dopiero po nazwaniu mianowników.

## Stacja 3 — wielkość względna i bezwzględna

J: W=70/100=70%, R=30/100=30%. K: W=150/200=75%, R=50/200=25%. Udział W wzrósł o pięć punktów procentowych, udział R spadł o pięć punktów procentowych. W w bezwzględnej ilości wzrósł o 80, czyli o 80/70 około 114,3% względem początkowej ilości W. R w bezwzględnej ilości wzrósł o 20, czyli o 20/30 około 66,7% względem początkowej ilości R. Wzrost całego rozliczanego zasobu sprawił, że nawet spadek procentowego udziału R towarzyszy wzrostowi R jako liczby bezwzględnej.

Poprawna informacja brzmi: „W rundzie K udział R w rozliczanym materiale wyniósł 25%, wobec 30% w J. Bezwzględna ilość R wzrosła jednak z 30 do 50 jednostek”. Taki komunikat nie wybiera wygodniejszej z dwóch liczb i nie zamienia wskaźnika w całościową ocenę środowiskową. Nie ma informacji o innych kosztach lub skutkach modelu. Nie przedstawiamy go jako symulacji środowiska lub dowodu skuteczności konkretnej strategii.

Przykładowa L: cały materiał 50, W=35, R=15. W/50=70%, więc udział W jak w J, lecz 15R jest mniejsze niż 30R. Przykładowa M: 100 rozliczonych jednostek, W=60, R=40. Udział W 60% jest niższy niż w K (75%), a R=40 jest mniejsze od 50 w K. Inne liczby mogą spełniać warunki. Sprawdź każdy z nich oddzielnie. Jeżeli wybierzesz L o 70 jednostkach W i 15 R, udział W nie będzie równy 70%, ponieważ zmieniono mianownik. Sama równość jednego licznika nie rozstrzyga o procencie. Jeżeli wybierzesz M o 40R, ale nie obliczysz udziału W, stwierdzisz tylko jeden z dwóch warunków.

## Stacja 4 — okna czasowe

T1: 0+80=20+60, gdzie 60=50+10. T2: 20+40=10+50, gdzie 50=45+5. Łącznie oba okresy: 0+120=10+110. Nie doliczamy 20 przechodzących jednostek do nowego dopływu, gdy opisujemy wspólną granicę obu okresów. Są one stanem pośrednim rozliczonym w obu kartach, lecz nie są dodatkowym zewnętrznym wejściem.

Iloraz 45/40=112,5% zestawia wszystkie wyniki W z T2 z dopływem tylko nowych jednostek w T2. Nie jest udziałem tej nowej kohorty. W zasobie dostępnym w T2 było 20+40=60, więc 45/60=75% to W osiągnięte w tym okresie względem całego dostępnego zasobu. Odrębnie w kohorcie wejścia T1 potwierdzono 50 W do końca T1 plus 15 dalszych w T2, czyli 65/80=81,25% do końca T2. W nowej kohorcie T2 do końca T2 potwierdzono 30 W z 40, czyli 75%. Wartości 75% dla zasobu T2 i kohorty T2 są przypadkowo równe; nie oznacza to identyczności liczników ani mianowników. Jeden iloraz jest 45/60, drugi 30/40.

Z kohorty T1 po 50W i 10R w T1 pozostawało 20 jednostek, z których 15 rozliczono jako kolejne W w T2. Pozostaje 5 jednostek T1 do przypisania pomiędzy R i zapas. Z T2 po 30W pozostaje 10 do przypisania. Wiemy, że łącznie R=5, zapas=10, lecz tej informacji nie wystarcza do wyznaczenia przydziału dla kohort. Możliwe jest między innymi R(T1)=0, R(T2)=5, zapas odpowiednio 5 i 5, albo R(T1)=5, R(T2)=0 i zapasy 0 i 10. Żaden przypadek nie jest potwierdzony. Potrzebny jest wykaz pochodzenia końcowych R oraz otwartych pozycji z końca T2.

Poprawione podpisy: „45 potwierdzonych W w T2 na 60 jednostek dostępnych w okresie, 75%” oraz „30 potwierdzonych do końca T2 W z 40 jednostek nowego dopływu T2, 75%”. To przykład, w którym identyczne procenty mogą ukrywać różnicę znaczeń; zostaw w opisie całe ułamki.

## Stacja 5 — bilans niespójny

V1: S0+I=12+48=60, S1+O=16+40=56, różnica 4. To rozbieżność rejestru, nie dowód typu końcowego wyniku. Trzy hipotetyczne korekty: S1=20 (wymaga potwierdzenia stanu); O=44 (wymaga potwierdzenia całego odpływu); I=44 (wymaga sprawdzenia wejścia). Istnieje również wariant S0=8, ale polecenie wymagało trzech. Każdy wariant matematycznie zamyka bilans, lecz nie ma podstawy do wyboru któregoś z nich na podstawie samego równania. Rozróżnienie jest ważne: możliwe rozwiązanie rachunkowego problemu nie jest potwierdzeniem zdarzenia.

V2: stan końcowy potwierdzono jako 20, więc 12+48=20+40=60. Konkretna karta stanu pozwala usunąć rozbieżność. Nie dowodzi jednak, że 40 jednostek odpływu miało określoną klasyfikację końcową. Należy zachować osobne pytanie o wyniki W/R. Wersja V1: „zgłoszona różnica bilansowa 4 jednostki; po stronie stanu końcowego i odpływu łącznie 56 wobec 60 dostępnych; przyczyna nieustalona”. Wersja V2: „po potwierdzeniu S1=20 obie strony równania wynoszą 60; klasyfikacja odpływu 40 nieobjęta korektą”. Takie zapisy umożliwiają odtworzenie historii bez ukrywania wcześniejszego stanu wiedzy.

## 📋 Rubryka samooceny (informacyjna, nie oceniana)

- **2 pkt:** poprawny bilans wszystkich trzech półek oraz globalny ze stacji 1.
- **2 pkt:** właściwe oddzielenie sumy wewnętrznych ruchów od nowego dopływu, z wyjaśnieniem, dlaczego nie liczymy unikalnych obiektów.
- **2 pkt:** poprawne rozróżnienie dwóch udziałów ze stacji 2, wraz z zakresem scenariuszy końcowego W.
- **2 pkt:** obie zmiany względne i bezwzględne ze stacji 3, z własnymi rundami L i M spełniającymi warunki.
- **2 pkt:** bilans dwóch okresów, odpowiednie mianowniki i jawne nierozstrzygnięcie kohort końcowych R w stacji 4.
- **2 pkt:** rozbieżność 4, trzy hipotetyczne korekty oraz prawidłowy nowy zapis V2.

Przyznaj sobie jeden punkt za poprawną część elementu, zero za element pominięty. Suma maksymalna 12 służy wyłącznie planowaniu powtórki, nie ocenie, zaliczeniu lub ustalaniu uprawnień. Dla każdej liczby sprawdź jeszcze, czy potrafisz wypowiedzieć jej jednostkę, zakres i okres. Nie dodawaj rzeczywistych danych do materiału kursowego. Możesz skonstruować następny fikcyjny magazyn i porównać, czy ta sama zależność arytmetyczna działa po zmianie nazw półek oraz wielkości dopływu. Sprawdź, co zmienia się przy przesunięciu granicy na pojedynczą półkę, nie modyfikując faktycznych strzałek. To utrwala sens pojęć stanu i przepływu.

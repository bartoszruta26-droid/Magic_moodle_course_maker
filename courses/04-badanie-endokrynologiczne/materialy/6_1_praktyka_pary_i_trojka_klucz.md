# 6.1 · Pary i trójka — klucz i samoocena

Rozwiązania dotyczą wyłącznie statycznych, wymyślonych kart. Są to zadeklarowane modele prawdopodobieństwa, nie próbki obserwacji ani dane medyczne. W szczególności nie uczymy kodowania, identyfikowania rzeczywistych obiektów lub osób, weryfikacji rzeczywistych źródeł, rozpoznawania jakiegokolwiek stanu zdrowia lub projektowania procesu decyzyjnego. Nie ma progów i nie dokonujemy oceny uczestnika.

## 1. Pełny katalog R
W R wszystkie osiem trójek jest jednakowo ważne. Każda pozycja przyjmuje wartość 1 dokładnie cztery razy, więc wszystkie udziały pojedyncze wynoszą 1/2. Każda kombinacja dwóch pozycji występuje dokładnie dwa razy. W konsekwencji rozkłady AB, AC i BC w R, po normalizacji, są identycznymi tabelami:
| wartość pierwszej pozycji pary / drugiej | 0 | 1 |
|---|---:|---:|
| 0 | 1/4 | 1/4 |
| 1 | 1/4 | 1/4 |

W P każda z tych kombinacji występuje raz, ale mianownik wynosi 4, nie 8. Normalizowany udział jest zatem identyczny. W R jedna z ośmiu trójek to 111, odczytany udział wynosi 1/8. Iloczyn trzech udziałów pojedynczych również wynosi 1/8. We wszystkich parach iloczyn dwóch udziałów daje 1/4 i taki jest odczytany udział dwóch jedynek. R spełnia wszystkie cztery warunki w zadanej definicji, natomiast P nie spełnia warunku trójki. W P kartki z 111 nie ma, mimo że para jedynek występuje w każdej z trzech tablic par.

Dwie wielkości trzeba opisać osobno: udział każdej pary i wspólny udział wszystkich trzech symboli. To nie jest po prostu pytanie o marginesy pojedynczych cech. W P i R udostępnione są kompletne rozkłady każdej pary, z wszystkimi czterema kombinacjami; każda z tych tabel jest identyczna po normalizacji. Mimo to modele łączne różnią się. Z samych tablic par nie można ustalić, który z tych dwóch modeli opisuje katalog ani czy zachodzi niezależność łączna.

Częsta pomyłka: „W R jest dwa razy więcej wierszy niż w P, więc powstał inny mianownik, a zatem różnica wynika tylko z liczebności”. Tak nie jest. Możemy powielić wiersze P po dwa razy, nadając wszystkim ośmiu kartkom równą wagę. Znormalizowane udziały, także udział 111 równy zeru, pozostaną niezmienione. Różnica dotyczy rozkładu wspólnego, nie wielkości katalogu.

## 2. S: przeciwna strona iloczynu
| model | P(A),P(B),P(C) | P(AB),P(AC),P(BC) | P(ABC) |
|---|---|---|---:|
| P | wszystkie 1/2 | wszystkie 1/4 | 0 |
| R | wszystkie 1/2 | wszystkie 1/4 | 1/8 |
| S | wszystkie 1/2 | wszystkie 1/4 | 1/4 |

W S jedynki A znajdują się w 100 i 111, B w 010 i 111, C w 001 i 111. W każdej parze tylko kartka 111 ma obie jedynki. Pozostałe trzy kartki zapewniają pozostałe kombinacje danej pary. Zatem wszystkie trzy rozkłady par są takie same jak w P i R. Jednocześnie 111 jest jedną z czterech równoważnych trójek, czyli jego udział wynosi 1/4. Iloczyn pojedynczych udziałów wynosi 1/8. Niezależność parami zachodzi, łączna nie. W S udział trójki jest większy od iloczynu, w P mniejszy. Brak łącznej niezależności nie oznacza zatem określonego kierunku różnicy. To szczególnie ważne: oba przykłady są zgodne z identycznym opisem wszystkich trzech par, ale prawdopodobieństwo trójki różni się między nimi o 1/4, choć wszystkie pojedyncze udziały pozostały takie same.

Nie można więc przyjąć uproszczenia „jeżeli iloczyn nie jest uprawniony, to najwyżej zawyża wynik”. Nie ma podstaw do takiego ogólnego wniosku. Wyjaśnienie musi wskazać, którego modelu dotyczy i na jakiej tablicy jest oparte. W papierowej grze to my definiujemy wiersze, nie stwierdzamy występowania jakiegoś prawidła w rzeczywistych danych. Porównanie trzech modeli pokazuje zarazem, dlaczego samo zaobserwowanie jednego z niepełnych rozkładów nie uprawnia do uzupełnienia brakującego pola iloczynem.

## 3. Warunkowa grupa
| model | warunek | liczba równoważnych wierszy w grupie | P(A=1 w grupie) | P(B=1 w grupie) | P(A=B=1 w grupie) |
|---|---|---:|---:|---:|---:|
| P | C=0 | 2 | 1/2 | 1/2 | 1/2 |
| P | C=1 | 2 | 1/2 | 1/2 | 0 |
| R | C=0 | 4 | 1/2 | 1/2 | 1/4 |
| R | C=1 | 4 | 1/2 | 1/2 | 1/4 |

P przy C=0 obejmuje 000 i 110. A i B są tam zawsze takie same. Iloczyn ich warunkowych udziałów wynosi 1/4, ale wspólny warunkowy udział jedynek wynosi 1/2. Przy C=1 występują 011 i 101, więc obie jedynki w A i B nie występują wspólnie. Warunkowy iloczyn jest nadal 1/4, a warunkowe przecięcie wynosi 0. Zatem w pełnym P para A,B jest niezależna, lecz w żadnej z dwóch warunkowych grup nie jest niezależna. Nie ma w tym sprzeczności: warunek zmienia zbiór, do którego stosujemy mianownik i rozkład. W pełnym P mamy 1/4, ponieważ dokładnie jeden z czterech wierszy ma jedynki A i B. Po ograniczeniu do C=0 ten sam jeden wiersz pozostaje, ale liczebność grupy wynosi dwa; przy C=1 ten wiersz został wyłączony.

W R po każdym z ograniczeń pozostają cztery kombinacje pary A,B, każda równie ważna. Stąd warunkowo niezależność zachodzi w obu grupach. Jeżeli otrzymałeś 1/8 dla warunkowego udziału 11 w R, wykorzystałeś całkowity mianownik osiem zamiast czterech wierszy w grupie. Poprawiając opis, jawnie podaj, czego dotyczy udział. Nie mów „C powoduje zależność między A i B”: zadanie nie zawiera informacji o procesach przyczynowych. C jest tu warunkiem wyboru części statycznej tabeli. Zależność warunkowa jest własnością tak zdefiniowanego rozkładu.

## 4. Wagi mieszanki
| kombinacja | waga M | waga M' |
|---|---:|---:|
| 000 | 3/16 | 1/8 |
| 001 | 1/16 | 1/8 |
| 010 | 1/16 | 1/8 |
| 011 | 3/16 | 1/8 |
| 100 | 1/16 | 1/8 |
| 101 | 3/16 | 1/8 |
| 110 | 3/16 | 1/8 |
| 111 | 1/16 | 1/8 |

W części P każda karta ma w M wagę (3/4)(1/4)=3/16. W S ma (1/4)(1/4)=1/16. Każda znormalizowana tablica par ma cztery kombinacje o wadze 1/4: na przykład A=B=1 obejmuje wiersze 110 i 111, czyli 3/16 plus 1/16 równe 1/4. To samo zachodzi dla każdej z pozostałych par i każdej jej kombinacji. Wynika to także z faktu, że P oraz S mają jednakowe pełne rozkłady par i łącznie mieszamy je z wagami sumującymi się do 1. Wszystkie pojedyncze udziały wynoszą 1/2. Iloczyn łączny wynosi 1/8, natomiast wspólny udział 111 w M wynosi 1/16, więc niezależność parami nie pociąga łącznej. Gdy w M' wagi części wynoszą po 1/2, każda z ośmiu kartek ma wagę 1/8. To identyczny rozkład łączny jak R; wszystkie cztery warunki zachodzą.

Ogólny zapis dla wagi t części P i 1−t części S daje P(111)=(1−t)/4, podczas gdy każdy udział pary pozostaje 1/4. Ta formuła jest wyłącznie opisem tej papierowej konstrukcji. Nie stanowi próby dopasowywania rzeczywistej zależności. Zmiana t zmienia wspólne udziały trzech symboli bez zmiany rozkładów par. Przy t=1/2 otrzymujemy niezależność łączną, a nie tylko zgodność średniej lub jednego wybranego warunku; wszystkie osiem kart ma wówczas równą wagę.

## 5. Wagi są częścią modelu
W W każda z trzech pozycji ma jedynkę na dwóch kartkach o wadze 1/5. Udziały pojedyncze wynoszą wszystkie 2/5. Każda para 11 występuje na jednej kartce o wadze 1/5, więc wszystkie udziały par wynoszą 1/5. Odpowiedni iloczyn dwóch pojedynczych udziałów wynosi 4/25, a 1/5=5/25, czyli nie są równe. W W nie zachodzi niezależność parami. Udział 111 jest w dalszym ciągu zerowy, a iloczyn udziałów pojedynczych wynosi 8/125. Nie zachodzi także niezależność łączna. P oraz W mają identyczny zestaw możliwych trójek, lecz ich udziały nie są identyczne.

Jeżeli znamy to, że 111 nie istnieje w katalogu, możemy stwierdzić jego zerowy udział w tym modelu bez ustalania pozostałych wag. Nie możemy jednak wywnioskować niezależności parami z samej listy czterech trójek. P i W są kontrprzykładem; obie tablice mają te same kombinacje, ale tylko P spełnia wszystkie trzy warunki niezależności parami. Nie dowodzi to realnego działania ukrytego czynnika; zmieniliśmy z góry zadane wagi w modelu. Gdy warunki zadania nie określają wag, nie należy bez podstaw zakładać ich równości.

## 6. Ograniczony raport
W K kompletny rozkład każdej pary wskazuje udział 11 równy 1/4. Ponieważ zdarzenie 111 jest podzbiorem każdej z tych par 11, jego udział nie może przekraczać 1/4; musi też być nieujemny. Granice 0 i 1/4 są osiągalne: P realizuje dolną i S górną. R daje udział 1/8 i niezależność łączną. Zatem bez wspólnej tablicy trzech pozycji (lub dodatkowej uzasadnionej przesłanki) nie można wykluczyć ani potwierdzić łącznej niezależności na podstawie tych tablic par. Możemy tylko stwierdzić niezależność parami. Powyższa mieszanka P i S pokazuje dodatkowo, że wszystkie wartości z tego przedziału są możliwe przy odpowiednich wagach tej skończonej konstrukcji.

Raport: „Wszystkie trzy pary spełniają warunek niezależności, a udział 111 może wynosić od 0 do 1/4 w zgodnych modelach. Brak wspólnej tablicy trójki nie pozwala rozstrzygnąć, czy ten udział wynosi 1/8 i czy zachodzi niezależność łączna”. To jest wniosek o nieidentyfikowalności w obrębie podanej tablicy, nie o rzeczywistych procesach. Sam zapis 1/8 bez uzasadnienia byłby dodatkowo przyjętym założeniem niezależności łącznej, a nie wynikającą informacją.

## Samoocena bez punktów
Nazwij sześć kompetencji: trzy kompletne pary; wspólne przecięcie trzech zdarzeń; zależność warunkowa; mieszanka wag; identyczna lista a odmienny rozkład; przedział dopuszczalnych wartości. Przy każdej zapisz „potrafię uzasadnić”, „potrzebuję jeszcze rozpiski”, „nie rozróżniam jeszcze”. Nie ma progu ani stopnia. W przypadku niepewności wskaż wiersz lub ułamek, którego nie potrafisz odtworzyć, i porównaj z powyższą odpowiedzią. [Odrębne samosprawdzenie GIFT](6_1_praktyka_pary_i_trojka_samosprawdzenie.gift) zawiera dwanaście pytań i uzasadnienia. Nie jest bankiem formalnego oceniania ani instrukcją działania poza fikcyjnym modelem.

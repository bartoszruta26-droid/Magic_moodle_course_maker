# 4.4. Maksimum sumy i suma maksimów — klucz

Klucz dotyczy fikcyjnych żetonów w odrębnych koszykach, nie danych medycznych. Obowiązuje jedna ścisła konwencja: wartości można dodawać tylko w odpowiadających sobie kolumnach i przy znanym rozłącznym zakresie koszyków. Jeśli nie wiemy, czy kolumny oznaczają tę samą chwilę albo czy poszczególne zbiory się nie nakładają, nie wolno traktować ich sumy jako obserwacji łącznej. W tych ćwiczeniach założenie o rozłączności jest podane, ale dopasowanie i brak danych należy sprawdzić. Nie ma tu zalecenia dotyczącego badania, oceny stanu zdrowia lub działania klinicznego.

## A — wszystkie miejsca maksimum

Wspólne sumy to 6,8,11,2. M=11 w k3, maksimum A=5 w k1 i k3, maksimum B=6 w k2 i k3. N=11. Zbiory miejsc maksymalnych A={k1,k3}, B={k2,k3}; ich przecięcie zawiera k3. Równość M=N jest więc prawidłowa, chociaż pierwszy maksymalny wpis w A i pierwszy maksymalny wpis B są w różnych kolumnach. Gdy ktoś patrzy wyłącznie na pierwsze miejsca, traci informację o remisach. 

Można zapisać rzędy A: 5*,2,5*,0; B: 1,6*,6*,2; suma: 6,8,11*,2. Gwiazdka oznacza najwyższą wartość w danym rzędzie. Neutralne wyjaśnienie: „W pełnej wspólnej tabeli istnieje co najmniej jedna kolumna, w której oba koszyki mają swoje maksimum, zatem najwyższa suma jest równa sumie ich maksimów”. Samo podanie 5 i 6 bez miejsc wystąpienia nie dowodzi równości; można ułożyć te wartości w różnych kolumnach.

## B — przyporządkowanie

B1 daje sumy 7,6,5,5, więc M=7 i N=6+5=11. B2 daje sumy 11,2,5,5, więc M=11 i N=11. Suma liczb w A pozostaje 12, suma liczb B nadal wynosi 11. Zbiór wartości każdego wiersza pozostał ten sam, a zmieniło się współwystępowanie w oznaczonych kolumnach. Jeśli ktoś sortuje każdy wiersz oddzielnie, może usunąć rzeczywiste powiązania, a następnie sztucznie zsumować wpisy, które nie występowały razem. W modelu B1 sortowanie obu wierszy malejąco dałoby A=(6,3,2,1) i B=(5,3,2,1). Otrzymane sumy 11,6,4,2 wyglądają arytmetycznie poprawnie, ale nie są sumami z rzeczywistych fikcyjnych par B1.

Przesunięcie pełnej kolumny razem z etykietą jest czymś innym. Jeśli zamienimy kolejność k1,k2 w B1, otrzymujemy A=(1,6,3,2), B=(5,1,2,3) z etykietami k2,k1,k3,k4. Sumy w tej nowej kolejności 6,7,5,5, M pozostaje 7. Przeniesienie tylko B, jak w B2, zmienia przyporządkowanie, a nie sam wygląd tabeli. Dlatego w raporcie należy zachować kolumny jako pary. Nie wystarczy wiedzieć, że każdy zbiór wartości jest taki sam.

## C — szczyt poza indywidualnymi

Suma osobnych maksimów N=8+7+4=19. Wspólne sumy C: 8,12,9, zatem M=12 w k2. A ma maksimum w k1, B w k3, D w k2. W kolumnie M występuje maksimum D, lecz nie A/B. Zatem nie jest to jeszcze przykład, w którym wszystkie trzy maksima są gdzie indziej. Poprawny przykład rozszerzony: A=(8,4,0,0), B=(0,4,7,0), D=(0,4,0,8). Wtedy wspólne sumy 8,12,7,8, M=12 w k2, indywidualne maksima są w k1, k3 i k4; N=8+7+8=23. Żaden koszyk w k2 nie ma własnego maksimum, a jednak tam występuje największa wspólna liczba.

Nie wystarczy więc przejrzeć po jednej kolumnie na każdy koszyk, gdzie wystąpiła najwyższa wartość. Potrzebne są wszystkie wspólne sumy lub odpowiednia informacja pozwalająca wykluczyć pozostałe kolumny. Jest to własność matematycznego modelu, a nie metoda wybierania wyników badań. 

## D — dopasowanie

Po dopasowaniu etykiet: k1 ma A=2, B=8, suma 10; k2 ma A=6, B=1, suma 7; k3 ma A=5, B=4, suma 9. M=10, N=6+8=14. Gdy ktoś dodał według kolejności wpisów bez potwierdzenia etykiet, otrzyma kolejno 5+1=6, 2+4=6, 6+8=14. Taki rachunek może być algebraicznie poprawny, lecz nie jest poprawnym opisem wspólnej tabeli. W szczególności 14 wydaje się równe N, ale jest skutkiem zestawienia liczb z różnych kolumn. Samo wystąpienie równości nie dowodzi poprawności danych wejściowych. Najpierw należy potwierdzić znaczenie przyporządkowania.

W D2 pozostają dopasowane k1 oraz k2. Dla pary k3/z3 brak informacji o równoczesności, dlatego nie ustalimy sumy w k3 ani pełnego M wyłącznie z dostępnych dopasowań. Odpowiedni zapis: „maksimum zaobserwowanych, dopasowanych sum wynosi 10 na podstawie k1/k2; k3 ma nieustalonego partnera”. Nie oznacza to, że B w k3 jest zerowe. Nie należy ręcznie zmieniać etykiety, jeżeli nie ma dowodu, że oznacza tę samą chwilę.

## E — brak i granice

Znane sumy k1=5, k3=5. W k2 całkowita liczba to 6+x, gdzie x jest nieznaną liczbą z przedziału 0–8. Dolne możliwe M jest max(5,6,5)=6, górne max(5,14,5)=14. Przy x=0: N=max A (6)+max B (3)=9, M=6. Przy x=8: N=6+8=14, M=14. Obie wartości N to rezultaty scenariuszy, nie potwierdzona obserwacja. Jeśli x przyjmuje dowolną całkowitą wartość z podanego zakresu, M może przyjmować wszystkie całkowite wartości od 6 do 14. Nie można przyjąć M=5 w pełnej tabeli, skoro znany składnik A w k2 wynosi 6 i B jest nieujemne. 

Jeśli usunięto zakres, ale pozostaje podane założenie o nieujemnych liczbach żetonów, wciąż M≥6, natomiast z danych nie wynika skończona górna granica. Jeżeli nie znamy nawet nieujemności, możemy potwierdzić tylko maksimum dostępnych wspólnych sum 5 oraz niepełność rezultatu, bez wyprowadzania granicy 6. W zadaniu kontekst nieujemnych żetonów jest jawny, zatem pierwsza interpretacja jest właściwa. Brak danych nie jest błędem ucznia ani potwierdzonym zerem.

## F — własny projekt

Przykład: A=(4,9,2,1), B1=(2,7,3,1) i B2=(7,2,3,1). W pierwszej tabeli sumy 6,16,5,2; M=N=16 w k2. W drugiej 11,11,5,2; M=11, N=16. Oba zbiory liczb B zachowano, zmieniła się ich kolejność względem A. W trzecim wariancie usuń B w k2 z drugiej tabeli; jeśli znamy pełny multizbiór wartości B i nie było dodatkowych braków, możemy odtworzyć brakującą wartość 2 na podstawie pozostałych liczb. Jeśli tego niezależnego multizbioru nie znamy, brak nie pozwala obliczyć pełnej sumy w k2. Wyjaśnienie dla odbiorcy: „Dodać maksima można jako górną granicę dla tego modelu. Żeby określić rzeczywiste maksimum sumy, trzeba zestawić wartości w tej samej kolumnie”. Odpowiedź zachowuje rozróżnienie między możliwością i udokumentowanym wystąpieniem.

## Rubryka samosprawdzenia

Na każdej stacji 0 oznacza brak rozwiązania lub pomieszanie sumy maksimów z maksimum sumy; 1 oznacza częściowo poprawny rachunek, lecz pominięcie warunku wspólnych etykiet lub niepełne uzasadnienie; 2 oznacza pełne obliczenie i warunkowy opis. A: wszystkie miejsca maksymalne; B: zachowanie i zmiana par; C: maksimum poza indywidualnymi; D: dopasowanie etykiet; E: brak oraz granice; F: kontrprzykłady. Maksimum 12 jest jedynie narzędziem do samodzielnego planowania powtórki, nie progiem, oceną kliniczną ani formalnym zaliczeniem. Jeśli ćwiczenie było niejasne, wróć do dwóch tabel X/Y i własnych etykiet, bez żadnego dodatkowego testu.

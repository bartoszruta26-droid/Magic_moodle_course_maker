# 8.10. Dwie kopie, jedna wspólna przeszkoda – klucz formujący

Klucz dotyczy wyłącznie zawartości [kart ćwiczenia](8_10_praktyka_kopie_i_wspolna_przeszkoda.md). Nie ocenia ludzi, sprzętu ani realnego ryzyka. Przyjęte zdarzenia mają znaczenie symboliczne, a udziały w tabelach są umownymi wielkościami matematycznymi. Nie wolno przenosić ich na jakiekolwiek urządzenia czy procedury. Różne odpowiedzi słowne są dopuszczalne, jeśli zachowują granice modelu.

## 1. Dwie tablice
Dla A i B1 otrzymujemy kolejno DD, DN, ND, NN. Każda kartka ma dwa przypadki N, wspólne N pojawia się raz. Udział A=N wynosi 1/2, B1=N 1/2, a wspólne N 1/4 w tych czterech równoważnych możliwościach. Co najmniej jedno D pojawia się w trzech przypadkach z czterech. Iloczyn marginalny wynosi 1/4 i jest równy udziałowi wspólnych N. W tym dokładnie zdefiniowanym modelu zdarzenia są niezależne.

Dla A i B2 otrzymujemy DD, DD, NN, NN. Marginalne liczby przypadków N pozostają takie same, lecz wspólne N występuje dwa razy. Udział wspólnych N wynosi 1/2, a przypadków przynajmniej jednego D również 1/2. Tym razem iloczyn 1/4 nie zgadza się z wynikiem z pełnej tablicy, więc te zdarzenia nie są niezależne. Marginesy są zgodne w obu tablicach, nie pozwalają rozróżnić ich powiązań.

Dwie możliwe legendy hipotetyczne dla B2: istnieje wspólny umowny warunek W, który ustala oba statusy w ten sam sposób; albo fikcyjna reguła przypisuje stan B2 jako kopię stanu A. W pierwszej legendzie oba stany zależą od trzeciej przesłanki, w drugiej B2 zależy od A. Sama tabela nie wskazuje, która hipoteza była przyjęta. Mógł też istnieć inny mechanizm nieopisany w tych dwóch propozycjach. Wniosek oparty wyłącznie na danych brzmi: „B2 jest niedostępna dokładnie w tych samych równoważnych przypadkach co A, w tej czterowierszowej tablicy”. Sformułowanie „wspólny warunek W” wymaga dodatkowej legendy, nie wynika z operacji mnożenia.

## 2. Strona legendy
| Przypadek | A: zawartość | B: zawartość | A: status | B: status |
|---|---|---|---|---|
| I | kompletna | kompletna | D | D |
| II | pusta | kompletna | N | D |
| III | kompletna | kompletna | N | N |
| IV | kompletna | pusta | D | N |
| V | pusta | kompletna | N | N |

W III wspólny warunek wyjaśnia oba N, mimo że dwie karty zawierają pełny tekst. W V brak L również wystarcza do wyjaśnienia obu N według reguły, ale A ma dodatkowo brak treści. Nie powinno się twierdzić, że każdy z tych przypadków ma tylko jedną przyczynę: przypadek V pokazuje, że warunek wspólny może współistnieć z osobnym warunkiem dotyczącym jednej karty. II i IV wskazują sytuacje, gdy brak treści jednej karty przy obecnej legendzie nie pozbawia statusu D drugiej. Istnienie dwóch różnych kartek i ich pełność nie przesądzają o spełnieniu całego warunku D.

Nie można wyznaczyć prawdopodobieństwa NN jako dwóch piątych na tej podstawie, gdyż nie podano równej wagi ani kompletnej przestrzeni losowych przypadków. Można stwierdzić, że w dwóch opisanych scenariuszach znany wspólny warunek występuje w powiązaniu z oboma N. Różnica pomiędzy liczbą scenariuszy narracyjnych i udziałem zdarzenia w danym modelu prawdopodobieństwa jest bardzo ważna. Tutaj mamy wyłącznie pierwszą z tych informacji. Jeśli ktoś błędnie zapisze 40 procent ryzyka, warto poprosić go o wskazanie założenia równej wagi. Nie ma go w treści; odpowiedź nie dotyczy żadnego rzeczywistego ryzyka.

## 3. Trzecia kopia
W T dla pierwszego przypadku A i B mają D. W T2 wszystkie trzy kartki mają D. W drugim przypadku A ma N, B ma D, zaś w T2 C także ma D. W obu wariantach co najmniej jedna kartka spełnia warunek dostępności. W trzecim, gdy nie ma wspólnej strony L, obie karty T oraz trzy karty T2 mają N, choć wszystkie są kompletne. To pokazuje, że dodanie trzeciej kartki nie zmienia jawnej przesłanki dotyczącej L. Nie wolno jednak stwierdzić, że trzecia kartka nigdy nie zmienia dostępności względem innych warunków: podane trzy przypadki nie obejmują wszystkich możliwych scenariuszy.

Przykład dodatkowy przy stale obecnej L: w umownym przypadku K dostępne są tylko A i C; w J tylko B; w H tylko C. Tutaj T ma dostępny tekst w K i J, lecz nie w H. T2 według opisu ma dostępny tekst także w H. Zmieniła się dostępność w sytuacji zależnej od kompletności osobnych egzemplarzy; sama reguła wspólnego warunku pozostaje niezmieniona. Te przypadki dają dodatkową ilustrację różnicy, nie zalecenie odnośnie liczby dokumentów lub rezerw.

Uczestnik może wykazać zasadę przez tabelę, bez wprowadzania przykładu żadnego urządzenia. Liczba napisów lub kart istniejących w katalogu jest zmienną odmienną od warunku D. Kiedy trzy egzemplarze zależą od L, przypisywanie im trzech niezależnych podstaw dostępności nie wynika z podanej reguły. Nie da się także ocenić zależności względem niewymienionych warunków. To ważne ograniczenie: znajomość jednego warunku wspólnego nie dowodzi kompletnego opisu modelu.

## 4. Trzy układy o tych samych marginesach
W pierwszym układzie udział A=N wynosi 2/8, B=N 4/8, wspólne N 2/8. Iloczyn to 2/8 × 4/8 = 1/8. Nie są równe. Liczności: DD cztery, DN dwa, ND zero, NN dwa. W drugim układzie A jest N w wierszach 1 i 2, B w wierszach od 3 do 6, więc wspólne N nie występuje. Marginesy pozostają 2/8 i 4/8, iloczyn pozostaje 1/8. Liczności: DD dwa, DN cztery, ND dwa, NN zero. Nie są niezależne w tym modelu, nawet jeżeli wspólna niedostępność nigdy nie występuje. Brak wspólnego wystąpienia nie jest matematycznym odpowiednikiem niezależności, gdy oba zdarzenia mogą wystąpić osobno.

Trzeci wariant: B jest N w 1, 3, 4 i 5. Wspólne N występuje raz, w pierwszym wierszu. Liczności DD trzy, DN trzy, ND jeden i NN jeden. Marginesy nadal 2/8 i 4/8, wspólne N 1/8, równe iloczynowi. W tej konkretnej tablicy z równoważnymi możliwościami zdarzenia są niezależne. W trzech przykładach B miało cztery przypadki N, ale wspólne N było odpowiednio dwa, zero i jeden. Wniosek o większej wspólnej niedostępności z faktu, że B ma więcej przypadków N niż A, nie rozstrzyga zakresu przecięcia. To nie jest także informacja o tym, jaka jest rzeczywista przyczyna któregokolwiek wiersza. Jeżeli uczeń umie skonstruować inny trzeci wariant, na przykład B=N w 2, 4, 5 i 6, jest równie poprawny, ponieważ spełnia kryterium jednego wspólnego wiersza.

## 5. Dane niepełne
Zachowane trzy wiersze pokazują obecność dwóch zapisów NN i jednego DD. Nie mówią o wadze tych wierszy i nie potwierdzają, że innych możliwości nie było. Pierwszy komentarz bezpodstawnie wnioskuje o przyczynie z samej zgodności dwóch statusów. Drugi bezpodstawnie wnioskuje o niezależności z etykiet. Wspólna etykieta nie jest tym samym, co wspólny warunek, a odrębna etykieta nie jest tym samym, co odrębne przyczyny.

Hipoteza pierwsza: we wszystkich trzech opisanych przypadkach oba statusy określa wyłącznie wspólny warunek L; dwa razy go nie ma, raz jest. Hipoteza druga: każdą kartę opisuje własna umowna reguła W1 lub W2; w zachowanych dwóch przypadkach oba warunki nie są spełnione, w trzecim są. W drugim opisie możliwe są dalsze, niezachowane przypadki, w których tylko jeden warunek jest spełniony. Można nawet jawnie określić, że istnieją takie wiersze, ale nie wiadomo, czy zostały zachowane. Ani jedna z tych hipotez nie jest udowodniona przez sam skrót. 

Potrzebna jest wiarygodna legenda reguł ustalających D/N w tym zadaniu oraz pełna lista przypadków z informacją o ich wagach, jeżeli chce się rozważać niezależność matematyczną. Ustalanie przyczyny i liczenie udziałów wymaga odrębnych informacji. Ograniczony raport: „W części zachowanej tablicy znajdują się dwa wspólne N i jedno wspólne D. Nie ustalono reguł powodujących współwystąpienie ani kompletności listy. Nie obliczono prawdopodobieństwa, nie ustalono niezależności zdarzeń”. W ten sposób odnotowuje się fakt bez arbitralnej interpretacji.

## 6. Definicje dostępności
Dla W1 obie karty zawierają oba zdania w każdym scenariuszu, więc wszędzie mamy DD. Dla W2 dwa scenariusze dają DD, jeden NN. Liczba istniejących egzemplarzy jest identyczna w obu wariantach. Zmienia się warunek, który status ma spełniać, i dlatego zmienia się zapis wspólnej niedostępności. Żadna z tych tablic nie mówi, czy zdania są zgodne z innymi dokumentami, czy odpowiadają prawdzie, lub czy da się je wykorzystać do innego celu. W1 sprawdza istnienie i kompletność zdań, W2 dodatkowo możliwość zinterpretowania umownych skrótów z legendy.

Notatka: „Według W1 każdy z trzech opisanych scenariuszy ma DD. Według W2 w jednym z tych scenariuszy jest NN, ponieważ wymagana wspólna legenda jest nieobecna. Nie podano prawdopodobieństw scenariuszy ani innych warunków. Nie zamieniamy wyniku jednej definicji na drugi bez rozróżnienia kryterium”. Jeżeli cytowany jest jedynie fragment notatki „obie karty zawsze dostępne”, należy dopisać, że dotyczy jedynie W1 i jedynie opisanych trzech scenariuszy. Bez tego zastrzeżenia odbiorca mógłby pomylić kompletność zapisanych zdań z dostępnością według szerszej definicji. To granica językowa wniosku, a nie aktualizacja jakiegokolwiek systemu.

## Rubryka samooceny 🌱
Nie ma punktów, progu ani zaliczenia. Oznacz każdy obszar jako samodzielny, z pomocą klucza lub do ponownego ćwiczenia.
- Rozróżniam liczbę egzemplarzy i kryterium dostępności każdego.
- Potrafię odczytać wspólne N bez sumowania marginalnych N.
- Rozpoznaję, że niezależność wymaga podania modelu oraz właściwej równości, nie osobnych etykiet.
- Potrafię wyjaśnić jawny wspólny warunek i osobne przyczyny dotyczące jednej karty.
- Nie przypisuję przyczyny na podstawie współwystąpienia.
- Potrafię podać granicę wniosku, gdy lista nie jest kompletna, nie ma wag albo zmienia się definicja.

Zadanie transferowe: ułóż nową czwórkę równoważnych papierowych przypadków, w której obie karty mają po jednym N i wspólne N występuje albo w jednym, albo w żadnym wierszu. Porównaj z iloczynem i wyjaśnij, dlaczego w tak małej tabeli nie da się uzyskać wspólnego udziału dokładnie 1/16. To przykład ograniczenia rozdzielczości skończonego modelu, a nie rzeczywistego szacowania niezawodności. Zachowaj wszystkie wnioski w obrębie fikcyjnego archiwum.
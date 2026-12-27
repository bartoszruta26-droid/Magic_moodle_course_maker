# 11.12 Klucz prowadzącego i rubryka: alternatywa i wspólny warunek

Klucz dotyczy [zadania uczestnika](zadanie-uczestnika.md), wyłącznie fikcyjnego papierowego katalogu. Nie analizujemy rzeczywistego sprzętu, dostępności usług, danych medycznych ani poprawności wyników. Oceniana jest umiejętność rozróżnienia modelu, warunku i zakresu wniosku.

## Przyznawanie punktów

Każde polecenie ma wartość maksymalnie 1 pkt; przy kompletnym prawidłowym rachunku, uzasadnieniu i zachowaniu zakresu modelu przyznajemy pełny punkt. Przy poprawnym rachunku i niekompletnym, ale niesprzecznym uzasadnieniu, można przyznać 0,5 pkt, a pozostałe 0,5 pkt po wskazaniu odpowiedniego założenia. W zadaniach opisowych analogicznie oceniamy informację o warunku i wniosek. Rozwiązanie wykorzystujące inną poprawną metodę rachunkową jest równoważne. Maksimum 24 pkt. Nie ustalamy progu zaliczenia programu, certyfikacji ani bezpieczeństwa technologii. Uczestnika zachęcamy do poprawy każdego wniosku, który wykracza poza przedstawioną grę papierową.

## A. Ten sam rozkład, inne wymagania (6 pkt)

1. Rozkład łączny A1 przy niezależności:

| Stan A | Stan B | Obliczenie | P |
|---|---|---|---:|
| 1 | 1 | 0,9·0,7 | 0,63 |
| 1 | 0 | 0,9·0,3 | 0,27 |
| 0 | 1 | 0,1·0,7 | 0,07 |
| 0 | 0 | 0,1·0,3 | 0,03 |

Suma wynosi 1. Sprawdź również marginesy: pierwsze dwa wiersze dają P(A)=0,90, pierwszy i trzeci P(B)=0,70. Dane wejściowe są więc zachowane. Iloczyny wolno zastosować dzięki wyraźnie zapisanemu założeniu niezależności. Gdyby tego warunku nie było, taka tabela byłaby tylko jednym z możliwych rozkładów przy tych samych marginesach.

2. P obu=0,63. P co najmniej jednej=1−0,03=0,97, równoważnie 0,63+0,27+0,07. Różnica wynika z wymogu: dla pierwszego zadania liczy się tylko para (1,1), dla alternatywy wszystkie pary oprócz (0,0). Nie wolno przyjąć większej liczby jako lepszej odpowiedzi do każdej sytuacji. Jeżeli fikcyjna instrukcja wymaga obu kart, alternatywa nie spełnia tego samego warunku.

3. P dokładnie jednej=0,27+0,07=0,34. W alternatywie uwzględniamy także przypadek obu dostępnych kart, czyli 0,63. To odrębne zdarzenia. W potocznym języku słowo „lub” bywa nieprecyzyjne, dlatego w zadaniu nazwano warunek „co najmniej jedna” albo „dokładnie jedna”. Odejmując 0,63 od 0,97, uzyskujemy ten sam wynik 0,34. Akceptujemy obie metody.

4. A2: P obu=0,8·0,8=0,64. P co najmniej jednej=1−0,2·0,2=0,96. P dokładnie jednej=2·0,8·0,2=0,32. Średnia marginesów w A1 to (0,9+0,7)/2=0,8, tak samo jak w A2. Jednak iloczyny i dopełnienia dają różne wyniki. Średnia wartości brzegowych nie zachowuje pełnej informacji o dwuelementowym rozkładzie. Uczeń powinien wskazać co najmniej jedną różnicę liczbową oraz jej podstawę, nie tylko porównać, która z nich jest większa.

5. P(A|B)=P(A∩B)/P(B)=0,63/0,7=0,9=P(A). Informacja, że B jest dostępna, nie zmienia P(A) w tym jawnie niezależnym modelu. Warunek P(B)>0 jest potrzebny, aby iloraz był zdefiniowany. Nie twierdzimy, że poznanie dostępności jednej rzeczy zawsze jest obojętne dla drugiej w realnym kontekście. Tu zostało to postawione jako część reguły.

6. Model notatki: „A1 i A2 są modelami dwóch niezależnych papierowych dostępności; w A1 prawdopodobieństwa wymogu obu/alternatywy wynoszą 0,63/0,97, w A2 0,64/0,96. Różnica wynika z innych marginesów poszczególnych zdarzeń mimo identycznej średniej. Obliczenia dotyczą wyłącznie warunku dostępu, nie poprawności tekstu ani rzeczywistego działania technologii”. Przyznajemy punkt za jednoznaczne warunki, liczby i ograniczenie zakresu.

## B. Równe marginesy, różne wspólne wartości (6 pkt)

1. Każdy wiersz sumuje się do 1. Margines A to P(1,1)+P(1,0), a B to P(1,1)+P(0,1). W każdym katalogu p_A=p_B=0,8. Ta informacja stanowi streszczenie tabeli; można ją odczytać z rozkładu łącznego, lecz same marginesy nie określają pełnej tabeli.

2. Wyniki:

| Katalog | Obie | Co najmniej jedna | Żadna |
|---|---:|---:|---:|
| B1 | 0,64 | 0,96 | 0,04 |
| B2 | 0,80 | 0,80 | 0,20 |
| B3 | 0,60 | 1,00 | 0 |
| B4 | 0,70 | 0,90 | 0,10 |

W B2 występują tylko pary (1,1) i (0,0); alternatywa daje to samo co wymaganie obu. W B3 para (0,0) jest niemożliwa w tym sztucznym modelu. Nie jest to obietnica braku awarii w jakimkolwiek rzeczywistym zastosowaniu. Odpowiedź opisuje dokładnie tabelę z zadania.

3. Iloczyn p_A p_B=0,64 we wszystkich czterech katalogach. Tylko B1 ma P(1,1)=0,64. Dla pary zdarzeń binarnych z ustalonymi marginesami ta zgodność jest wystarczająca do potwierdzenia ich matematycznej niezależności w tym modelu: pozostałe wartości są wtedy określone przez marginesy. B2, B3 i B4 nie spełniają warunku. Nie porównujemy wyłącznie wartości p_A i p_B; one są we wszystkich katalogach identyczne.

4. B2: P(A|B)=0,80/0,80=1. B3: P(A|B)=0,60/0,80=0,75. W obu przypadkach P(A)=0,80. Zatem warunek B zmienia prawdopodobieństwo A w dwóch różnych kierunkach. Nie ustalamy jednak przyczyny zmiany, tylko zależność wynikającą z tabeli. Mogą istnieć inne mechanizmy generowania tych samych prawdopodobieństw. Dane z tabeli same nie identyfikują mechanizmu.

5. Twierdzenie jest prawidłowe wyłącznie dla dodatkowego założenia niezależności. B2 ma P(0,0)=0,20, B3=0, B4=0,10, mimo identycznych marginesów. Wystarczy jeden poprawny kontrprzykład, ale oczekujemy wyjaśnienia, że wzór (1−p_A)(1−p_B) wymaga niezależności, której nie otrzymujemy z samej równości marginesów.

6. Podaj pełne wartości P(1,1), P(1,0), P(0,1), P(0,0) albo co najmniej marginesy z jednym dodatkowym wspólnym prawdopodobieństwem. Przy rzeczywistym opisie danych potrzebny byłby także zakres tur i sposób ich powiązania, ale tu operujemy jedynie na fikcyjnej tablicy prawdopodobieństw. B1 i B4 różnią się P(1,1) oraz P(0,0). Nie podajemy przypuszczalnej przyczyny zależności jako potwierdzonego zdarzenia.

## C. Wspólna koperta (6 pkt)

1. P skutecznego A =0,75·0,8=0,60. P skutecznego B=0,75·0,6=0,45. To wyniki bezwarunkowe dotyczące całego katalogu C1. Nie mylimy ich z wartościami 0,8 i 0,6, które obowiązują tylko przy spełnionym W. Uczestnik powinien zachować w zapisie warunek, którym opatrzono wartości wejściowe.

2. P obu=0,75·0,8·0,6=0,36. P co najmniej jednej=0,75[1−(0,2)(0,4)]=0,75·0,92=0,69. P żadnej=1−0,69=0,31. Można to obliczyć także jako 0,25 (zamknięta koperta) plus 0,75·0,08 (otwarta, obie karty niedostępne). Dwa przypadki są rozłączne, więc wolno dodać ich prawdopodobieństwa. Właśnie taki zapis zapobiega dwukrotnemu liczeniu wspólnego warunku.

3. Tabela:

| Para | W otwarta | W zamknięta | Razem |
|---|---:|---:|---:|
| 1,1 | 0,36 | 0 | 0,36 |
| 1,0 | 0,24 | 0 | 0,24 |
| 0,1 | 0,09 | 0 | 0,09 |
| 0,0 | 0,06 | 0,25 | 0,31 |

Kolumna związana z W otwartą sumuje się do 0,75, z W zamkniętą do 0,25, łączna do 1. Marginesy z wierszy: 0,36+0,24=0,60 oraz 0,36+0,09=0,45, zgodne z odpowiedzią 1. Tabela pokazuje konkretnie, gdzie pojawia się wspólna niedostępność w modelu. Warto zaznaczyć, że wartości w kolumnach są prawdopodobieństwami wspólnego wystąpienia pary i stanu W, a nie prawdopodobieństwami warunkowymi.

4. C2: P obu=0,6·0,45=0,27, P tylko A=0,6·0,55=0,33, P tylko B=0,4·0,45=0,18, P żadnej=0,4·0,55=0,22. P alternatywy=0,78. Marginesy są identyczne z C1, odpowiednio 0,60 i 0,45, jednak wymóg obu i alternatywa mają inne wyniki. Ta różnica nie jest poradą, jak skonstruować jakikolwiek system; dwa katalogi są odrębnymi matematycznymi założeniami.

5. Iloczyn 0,6·0,45=0,27 odpowiada C2. W C1 bezwarunkowe skuteczne zdarzenia A i B nie są niezależne. Są warunkowo niezależne przy W, co pozwala pomnożyć 0,8 i 0,6 wewnątrz tego warunku, a następnie pomnożyć przez 0,75 tylko raz. Rachunek 0,27 ukrycie traktuje wspólne W jako dwa odrębne zdarzenia. Aby zastosować taki iloczyn, wymagamy bezwarunkowej niezależności skutecznych dostępności, której model C1 nie spełnia.

6. Model notatki: „Po przyjęciu warunku W indywidualne stany kart są niezależne i stosujemy rozkład warunkowy. Gdy nie znamy stanu W, para skutecznych dostępności obejmuje również wspólne zamknięcie koperty. Marginesy 0,60 i 0,45 nie wystarczają do rachunku iloczynowego, bo część wspólna wynosi 0,36, nie 0,27”. Uznajemy każde poprawne sformułowanie rozróżniające obie populacje zdarzeń. Nie wymagamy dodatkowego domysłu o rzeczywistym sprzęcie.

## D. Nieznana zależność (6 pkt)

1. P(A∩B) jest co najmniej 0,75+0,65−1=0,40 i co najwyżej min(0,75;0,65)=0,65. Dolne ograniczenie wynika z tego, że prawdopodobieństwo alternatywy nie może przekraczać 1. Górne z zawierania się części wspólnej w każdym z dwóch zdarzeń. Nie ma informacji pozwalających wybrać jeden punkt wewnątrz tego przedziału. W tym przykładzie oba końce są osiągalne, co potwierdzą tabele w odpowiedzi 3.

2. P alternatywy=1,40−P(A∩B), zatem zawiera się w zakresie 0,75 do 1. P żadnej=1−P alternatywy, zakres od 0 do 0,25. Nie są to przedziały ufności ze statystyki próby ani wartości graniczne dotyczące bezpieczeństwa. To dokładne ograniczenia matematyczne zgodne z ustalonymi marginesami. Każdą liczbę należy opisać wraz ze zdarzeniem, którego dotyczy.

3. Dwa skrajne rozkłady:

| Wariant | 1,1 | 1,0 | 0,1 | 0,0 |
|---|---:|---:|---:|---:|
| Minimum wspólnej części | 0,40 | 0,35 | 0,25 | 0 |
| Maksimum wspólnej części | 0,65 | 0,10 | 0 | 0,25 |

Oba wiersze sumują się do 1. Pierwsze dwa elementy każdego wiersza sumują się do 0,75, pierwszy i trzeci do 0,65. Zatem oba rozkłady są zgodne z informacją początkową, ale dają różne wyniki alternatywy. To konstruktywny dowód, że alternatywa nie jest wyznaczona z samych marginesów. W tabeli nie ma ujemnych prawdopodobieństw.

4. Przy dodatkowym założeniu niezależności P obu=0,75·0,65=0,4875; P alternatywy=1,40−0,4875=0,9125; P żadnej=0,0875. Wszystkie wartości należą do odpowiadających im zakresów. Nie wolno jednak wybrać tego wariantu z przedziału wyłącznie dlatego, że rachunek iloczynowy jest wygodny. Jest to szczególny model wymagający dodatkowej przesłanki. Przy ocenie należy wyraźnie odróżnić wariant od wyniku, który byłby możliwy do określenia bez założeń.

5. P alternatywy=1,40−0,50=0,90. P żadnej=0,10. P(A∩B)=0,50 nie jest równe 0,4875, więc z definicji nie ma niezależności w tej zadanej tabeli. Liczby są umownymi prawdopodobieństwami dokładnymi, nie szacunkami z ograniczonej próby. Nie stosujemy testów statystycznych ani ocen rzeczywistych danych. Dodatkowa wartość wspólna wyznacza całe pozostałe pole tabeli przy ustalonych marginesach.

6. Model notatki: „Początkowo znaliśmy jedynie P(A)=0,75 i P(B)=0,65. Bez założenia niezależności mogliśmy ograniczyć P alternatywy do przedziału 0,75–1. Po podaniu P obu=0,50 otrzymaliśmy dla alternatywy dokładnie 0,90, ale nie ustaliliśmy przyczyny zależności”. Poprawna jest też notatka zawierająca przedział P obu i brak obu, jeśli zachowuje wskazane rozróżnienie.

## Rubryka i informacja zwrotna

| Stacja | Maksimum | Oceniane umiejętności |
|---|---:|---|
| A | 6 | warunki oba, co najmniej jedna, dokładnie jedna |
| B | 6 | rozkład łączny, marginesy, niezależność |
| C | 6 | wspólny warunek, niezależność warunkowa |
| D | 6 | zakres identyfikowalności i dodatkowy warunek |
| Razem | 24 | rozumowanie na kartach |

Zaznacz poprawnie zrealizowany rachunek oraz jedno miejsce, w którym uczeń powinien dopisać założenie. Daj możliwość ponownego wyjaśnienia bez pytania o osobiste doświadczenie z technologią. Nie traktuj liczby punktów jako uprawnienia do obsługi systemów medycznych. Osobny bank [11.12 GIFT](../../question-bank/11_12.gift) zawiera dwanaście pytań z feedbackiem, sprawdzonych statycznie. Nie wykonano importu do Moodle ani renderu H5P.

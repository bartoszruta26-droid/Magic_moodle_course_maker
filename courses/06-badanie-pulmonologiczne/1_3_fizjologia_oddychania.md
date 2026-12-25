# 1.3. Fizjologia oddychania

> Materiał dydaktyczny dla osób uczących się badania pulmonologicznego. Wartości liczbowe dotyczą przykładowego dorosłego w spoczynku, na poziomie morza, o ile nie zaznaczono inaczej. Nie stanowią samodzielnych kryteriów kwalifikacji do leczenia.

## 1. Cele i efekty uczenia się

Po zakończeniu rozdziału uczestnik oblicza wentylację minutową i pęcherzykową, wyjaśnia zależność między produkcją CO₂ a wentylacją, rozróżnia hipoksemię i hipoksję, interpretuje mechanizmy nierównowagi V/Q, opisuje transport gazów, regulację oddychania, mechanikę płuc oraz podstawowe zaburzenia kwasowo-zasadowe. Potrafi wskazać ograniczenia pulsoksymetrii i sytuacje wymagające pilnej oceny lekarskiej.

## 2. Wentylacja: od ruchu klatki piersiowej do wymiany gazowej

Oddychanie obejmuje współdziałanie pompy oddechowej, powierzchni wymiany gazowej, krążenia i metabolizmu tkankowego. Ruch powietrza nie jest równoznaczny ze skuteczną wymianą gazową. Wdech spoczynkowy jest czynny: skurcz przepony i mięśni międzyżebrowych zwiększa objętość klatki piersiowej, obniża ciśnienie pęcherzykowe względem atmosfery i wywołuje przepływ. Wydech spoczynkowy wynika głównie ze sprężystego powrotu układu oddechowego. Podczas wysiłku lub obturacji angażowane są dodatkowe mięśnie.

| Symbol | Znaczenie | Jednostka |
|---|---|---|
| VT | objętość oddechowa | mL |
| f | częstość oddychania | 1/min |
| VD | przestrzeń martwa na oddech | mL |
| VE | wentylacja minutowa | L/min |
| VA | wentylacja pęcherzykowa | L/min |
| VCO₂ | produkcja CO₂ | mL/min |

VE = VT × f; VA = (VT − VD) × f. Przy stosowaniu mililitrów wynik należy podzielić przez 1000, aby uzyskać litry na minutę.

Przestrzeń martwa anatomiczna obejmuje drogi przewodzące; pęcherzykowa oznacza wentylowane jednostki o niedostatecznej perfuzji. Fizjologiczna przestrzeń martwa jest ich sumą. Objętość około 150 mL u dorosłego jest wyłącznie ilustracją, nie uniwersalną normą.

| Wzorzec | VT | f | VE | VA przy VD = 150 mL |
|---|---:|---:|---:|---:|
| spokojny | 500 mL | 12 | 6 L/min | 4,2 L/min |
| szybki płytki | 250 mL | 24 | 6 L/min | 2,4 L/min |
| głębszy | 750 mL | 8 | 6 L/min | 4,8 L/min |

Wniosek: identyczna wentylacja minutowa nie gwarantuje identycznej eliminacji CO₂. Wzrost częstości może maskować malejącą skuteczność oddechu. Nie należy jednak zalecać arbitralnego pogłębiania oddechu pacjentowi w stanie ostrym: przyczyna zaburzenia decyduje o postępowaniu.

W stanie ustalonym PaCO₂ ≈ 0,863 × VCO₂ / VA, przy VCO₂ w mL/min i VA w L/min. Przy produkcji 200 mL/min oraz VA 4,2 L/min wynik wynosi około 41 mmHg. Gdy VA spada do 2,4 L/min przy niezmienionej produkcji, model przewiduje około 72 mmHg. To model fizjologiczny, nie prognoza indywidualnej gazometrii w dynamicznej chorobie.

Hipowentylacja oznacza niedostateczną wentylację względem produkcji CO₂; hiperwentylacja oznacza nadmierną wentylację względem tej produkcji. Tachypnoë opisuje częstość, nie rozstrzyga o PaCO₂.

## 3. Perfuzja i stosunek V/Q

Przepływ krwi przez płuca zależy od rzutu prawej komory, oporu naczyniowego i lokalnych warunków mechanicznych. W pozycji stojącej zarówno wentylacja, jak i perfuzja zwykle rosną ku podstawom płuc, przy czym gradient perfuzji jest większy. Stosunek V/Q jest zatem regionalnie zróżnicowany. Globalna wartość około 0,8 jest ilustracją dla VA 4 L/min i przepływu 5 L/min.

| Mechanizm | Zmiana | Przykład | Znaczenie |
|---|---|---|---|
| Niskie V/Q | wentylacja niedostateczna względem przepływu | obturacja, częściowe wypełnienie pęcherzyków | hipoksemia |
| Wysokie V/Q | przepływ niedostateczny względem wentylacji | zatorowość | nieefektywna wentylacja |
| Przeciek | perfuzja bez wentylacji | całkowita niedodma | ograniczona odpowiedź na tlen |
| Przestrzeń martwa | wentylacja bez perfuzji | jednostka z całkowitym zamknięciem dopływu krwi | wzrost kosztu eliminacji CO₂ |

Hipoksyczny skurcz naczyń płucnych może ograniczać przepływ przez słabo wentylowane jednostki; rozległa hipoksja może jednak zwiększać opór płucny. Wysokie V/Q nie kompensuje w pełni niskiego V/Q, ponieważ hemoglobina w dobrze wentylowanych jednostkach jest już bliska pełnego wysycenia.

~~~mermaid
flowchart TD
 A[Hipoksemia] --> B[Hipowentylacja]
 A --> C[Nierownowaga V/Q]
 A --> D[Przeciek]
 A --> E[Ograniczenie dyfuzji]
 A --> F[Niskie cisnienie tlenu wdechowego]
 B --> G[Ocena PaCO2 i kontekstu]
 C --> H[Ocena obrazu klinicznego i badan]
 D --> H
 E --> H
 F --> H
~~~

### 3.1. 📊 Dlaczego globalny V/Q nie przedstawia rozkładu regionalnego? Warsztat z trzema komorami papierowymi

**Cel:** rozróżnić iloraz sum od zwykłej średniej ilorazów, wyjaśnić znaczenie wag perfuzji oraz osobno opisać jednostki, w których jedna albo obie wielkości są równe zero. Uczestnik potrafi wskazać, kiedy wspólny globalny iloraz nie pozwala ustalić regionalnej zgodności wentylacji i perfuzji. Ćwiczenie rozwija krótką wzmiankę o globalnym i regionalnym V/Q w rozdziale 3, nie powtarza rachunków częstości oddychania ani wentylacji minutowej z rozdziału 2. Wszystkie liczby są fikcyjnymi żetonami umownych strumieni w tej samej jednostce J/T, a komory K1, K2 i K3 to abstrakcyjne pudełka na papierze. Nie opisują prawdziwej anatomii ani parametrów pacjenta. Nie wykonujemy badań, nie zmieniamy sposobu oddychania, nie podajemy gazów, nie używamy urządzeń, nie wyznaczamy saturacji, nie stawiamy diagnoz i nie podejmujemy indywidualnych decyzji. Przy rzeczywistych dolegliwościach potrzebna jest odpowiednia pomoc profesjonalna, nie eksperyment dydaktyczny.

#### 🧠 Dwie wielkości w jednym miejscu

Wentylacja pęcherzykowa i perfuzja są różnymi strumieniami. Pierwsza opisuje dopływ gazu do jednostek uczestniczących w wymianie, druga dopływ krwi. Wymiana gazowa zależy m.in. od ich regionalnej współpracy i właściwości bariery. Nie każda jednostka ma taki sam stosunek V/Q. Badania fizjologiczne dotyczące rozkładów wentylacji do perfuzji, w tym klasyczne prace Wagnera i Westa, pokazały, że opis heterogeniczności wymaga więcej niż podania jednej liczby opisującej całość. W niniejszym kursie nie odtwarzamy metod badawczych, nie stosujemy rzeczywistych gazów i nie wykorzystujemy historycznych wartości populacyjnych jako norm. Z ich koncepcji korzystamy tylko dla wyjaśnienia różnicy między ilością podzieloną przez ilość a rozkładem różnych ilorazów.

W modelu każdej komorze przypisujemy V_i, czyli umowny strumień wentylacyjny, oraz Q_i, czyli umowny strumień perfuzyjny. Oba są wyrażone w tej samej jednostce strumienia, choć opisują różny rodzaj transportu. R_i = V_i/Q_i jest wartością bezwymiarową, jeśli Q_i jest dodatnie. Do globalnego ilorazu używamy wszystkich objętych modelem komór, sumując V osobno i Q osobno. Nie dodajemy V i Q do wspólnej wielkości fizjologicznej, ponieważ reprezentują różne strumienie. W rzeczywistej fizjologii trzeba ponadto zachować spójność definicji wentylacji w liczniku: czy chodzi o wentylację docierającą do jednostek pęcherzykowych, inne oszacowanie, czy o wartość minutową uzyskaną odrębną metodą. Nie przenosimy konwencji naszego modelu na rzeczywiste raporty.

W modelu z dodatnim Q_i można zapisać V_i = Q_i × R_i. Kiedy wszystkie Q_i są dodatnie, suma V jest sumą takich iloczynów, a globalny R = suma V / suma Q staje się średnią ilorazów z wagami odpowiadającymi udziałom perfuzji Q_i/suma Q. Jeśli każda komora ma taką samą dodatnią perfuzję, wagi są równe; wtedy globalny iloraz jest zwykłą średnią arytmetyczną regionalnych R_i. Gdy perfuzje różnią się, nie jest to regułą. Duży iloraz w komorze o małej perfuzji nie musi dominować nad mniejszym ilorazem w mocniej perfundowanej części. Odwrotnie, samo podanie średniej regionalnych ilorazów bez wag nie umożliwia obliczenia globalnego ilorazu. Dwa różne modele mogą mieć te same sumy, ale odmienną współpracę strumieni w poszczególnych komorach.

#### ⚖️ Zera i nieobserwowane pola

Skrajne sytuacje w idealnym modelu mają odrębne opisy. Jeżeli V_i wynosi zero, a Q_i jest dodatnie, R_i = 0. Matematycznie ilustruje to komorę z perfuzją bez wentylacji, analogię do przecieku omawianą wcześniej w rozdziale. Jeżeli Q_i wynosi zero, a V_i jest dodatnie, nie istnieje skończona wartość ilorazu. W opisie koncepcyjnym fizjologii mówi się o granicy dążącej do nieskończoności, gdy perfuzja zbliża się do zera od strony dodatniej, ale w karcie z dokładnym zerem nie wpisujemy arbitralnej liczby. Jest to analogia do wentylacji nieperfundowanej jednostki. Jeżeli V_i i Q_i są jednocześnie równe zero, iloraz 0/0 jest nieokreślony. Nie odpowiada to żadnej ustalonej proporcji, również nie świadczy automatycznie o rzeczywistym typie zaburzenia u osoby.

Komora z dodatnim V i zerowym Q pozostaje częścią sumy V. Nie można jej pominąć w sumie tylko dlatego, że nie potrafimy przypisać jej skończonego R_i. W modelu z taką komorą i dodatnią sumą Q, globalny iloraz nadal istnieje. Nie można jednak odzyskać go wyłącznie jako średniej ważonej skończonych regionalnych ilorazów, ponieważ część wentylacji należy do komór o zerowej perfuzji. Różnicę stanowi suma takiej wentylacji podzielona przez całą sumę Q. To ważne matematyczne rozróżnienie: mnożenie nieokreślonej wartości przez zerową wagę nie daje automatycznie poprawnej liczby zero. Można natomiast obliczyć oddzielnie iloraz w podzbiorze komór o dodatnim Q, jawnie oznaczając zakres.

Gdy w tabeli widnieje znak „?”, nie wiadomo, czy V albo Q są zerowe, dodatnie lub w ogóle ustalone. Brak zapisu nie nadaje wartości zero. Nie wolno obliczać globalnego ilorazu z niepełnej sumy i oznaczać go jako pełny wynik. Jeżeli istnieją kompletne pary w podzbiorze, można pokazać odrębny rachunek jedynie dla tego podzbioru. Nie jest to wniosek o całym narządzie. W pracy rzeczywistej nawet pozornie kompletna tabela wymaga weryfikacji metody, czasu, zakresu i niepewności. Nie znamy ich w fikcyjnym ćwiczeniu i nie udajemy, że odtworzyliśmy fizjologię pacjenta.

```mermaid
flowchart TD
A[Fikcyjne komory i wartości V oraz Q] --> B{Czy wszystkie pola kompletne}
B -->|Nie| C[Zachowaj brak nie podstawiaj zera]
B -->|Tak| D[Sumuj V i Q osobno]
D --> E{Czy suma Q dodatnia}
E -->|Nie| F[Iloraz globalny nieokreślony]
E -->|Tak| G[Iloraz sum]
G --> H[Opisz rozkład regionalny i wagi Q]
H --> I[Osobno komory Q równe zero]
C --> J[Opis modelu bez diagnozy]
F --> J
I --> J
```

**Tekstowy odpowiednik:** rozpoznaj wszystkie komory, sprawdź kompletność. Sumuj osobno V i Q, a przy dodatniej sumie Q oblicz iloraz sum. Regionalne ilorazy i wagi oblicz osobno, jeśli mają odpowiednie mianowniki. Zaznacz komory bez perfuzji i nie pomijaj ich wkładu do sumy wentylacji. Przy brakach lub nieokreśloności nie dopisuj wyniku. Końcowy opis dotyczy modelu, nie diagnozy.

#### 🧩 Rozwiązany przykład

| Model | Komora | V (J/T) | Q (J/T) | R_i |
|---|---|---:|---:|---:|
| A | K1 | 2 | 2 | 1 |
| A | K2 | 4 | 4 | 1 |
| A | K3 | 6 | 6 | 1 |
| B | K1 | 8 | 2 | 4 |
| B | K2 | 3 | 4 | 0,75 |
| B | K3 | 1 | 6 | 1/6 |
| C | K1 | 6 | 0 | nieokreślony |
| C | K2 | 0 | 6 | 0 |
| C | K3 | 6 | 6 | 1 |

A: suma V=12, suma Q=12, R_global=1. Każdy regionalny iloraz również wynosi 1. B: sumy nadal 12 i 12, globalny iloraz 1. Regionalnie jednak liczby wynoszą 4, 0,75 oraz 1/6. Zwykła średnia to około 1,639. Średnia ważona perfuzją: (2×4 + 4×0,75 + 6×1/6)/12 = 12/12 = 1. Udziały perfuzji w B to 2/12, 4/12 i 6/12. K1 ma najwyższy iloraz, ale najniższą wagę. W K3 jest najwięcej perfuzji w tym modelu, lecz najmniej wentylacji. Identyczność globalnych ilorazów nie dowodzi identyczności regionalnego dopasowania.

C: globalny iloraz nadal 1 (12/12), ale w K1 Q wynosi zero, w K2 V wynosi zero. W podzbiorze z dodatnim Q, czyli K2 i K3, suma V wynosi 6 i suma Q 12, iloraz 0,5. Brakująca do całego ilorazu część wynosi 6/12, co reprezentuje wkład V w K1 z nieokreślonym regionalnym ilorazem. Nie wpisujemy R_i=0 w K1, gdyż oznaczałoby to inną sytuację. K2 ma R_i=0 i rzeczywiście występującą w modelu perfuzję, a K1 nie ma perfuzji, mimo wentylacji. To dwa różne krańcowe przypadki. Globalne 1 w A, B i C nie może przesądzać o wymianie gazowej. Nie obliczamy z tych danych rzeczywistej wartości utlenowania, ponieważ nie ma informacji o właściwościach krwi, ciśnieniach, dyfuzji ani innych elementach fizjologii.

#### ✍️ Praca własna

1. Dwie komory D: (V,Q) = (3,1) i (3,5). Oblicz oba regionalne R, ich zwykłą średnią i iloraz sum. Uzasadnij różnicę.
2. Karty E zawierają trzy pary: (6,3), (3,3), (0,3). Oblicz regionalne ilorazy i globalny. Kiedy zwykła średnia z ilorazów jest równa globalnemu?
3. Karta F: (5,0), (0,5), (5,5). Rozpoznaj przypadek z nieokreślonym R, przypadek z R=0, oblicz globalny iloraz i oddzielny iloraz podzbioru z dodatnim Q.
4. Karta G: (0,0), (4,4). Opisz pierwszą komorę i globalny iloraz. Czy w tej komorze można przyjąć R=1 dlatego, że cały model ma R=1?
5. Karta H: (4,4), (?,2). Czy globalny iloraz jest ustalony? Co wolno powiedzieć o podzbiorze z pełnymi parami, bez zastępowania brakującej wartości zerem?
6. Przygotuj krótkie neutralne podsumowanie A i C. Podaj sumy, wskaż odmienność regionalną i jedną granicę wnioskowania dotyczącą wymiany gazowej. Nie rozpoznawaj chorób i nie proponuj działań medycznych.

#### ✅ Klucz i rubryka

1. R_i wynoszą 3 oraz 0,6. Zwykła średnia 1,8; iloraz sum 6/6 = 1. Wagi Q wynoszą odpowiednio 1/6 i 5/6. Nie są równe.
2. R_i to 2, 1 i 0. Globalny R = 9/9 = 1; zwykła średnia też 1. Wszystkie Q są równe i dodatnie, co gwarantuje równe wagi. Równość średnich może w szczególnych przypadkach wystąpić również przypadkowo przy innych wagach.
3. Pierwszy R nieokreślony (dodatnie V, zerowe Q), drugi R=0 (zerowe V, dodatnie Q), trzeci 1. R_global=10/10=1, R dla dodatnich Q=5/10=0,5. Wkład pierwszego V należy do sumy globalnej, choć jego własny iloraz nie istnieje.
4. Pierwszy iloraz 0/0 nieokreślony, druga komora ma R=1; globalny R=4/4=1. Nie wstawiamy 1 w pierwsze pole, ponieważ jest to iloraz sum, a nie regionalna dana.
5. Druga wartość V jest nieznana. Iloraz globalny nie może zostać obliczony dokładnie. Podzbiór K1 ma R=1, ale ten rachunek nie opisuje całego modelu.
6. „A i C mają te same sumy V i Q, obie 12, oraz globalny R=1. A ma jednakowy stosunek w każdej komorze, C zawiera odrębne komory bez Q i bez V. Nie ustalono rzeczywistej wymiany gazowej ani stanu zdrowia.” Wersje o tej samej treści są poprawne.

Rubryka: 12 punktów, po dwa na zadanie (rachunek i uzasadnienie ograniczenia). Warunek bezpieczeństwa: żadnych rzeczywistych wyników, ćwiczeń oddechowych, urządzeń lub indywidualnych rekomendacji. W razie ich proponowania prowadzący przerywa zajęcia i przywraca papierowe karty. Nie ocenia tempa liczenia, dopuszcza kalkulator i opis tekstowy zamiast diagramu.

#### 🌍 Źródła i materiały uzupełniające

- P. D. Wagner, R. B. Laravuso, R. R. Uhl, J. B. West, [Continuous distributions of ventilation-perfusion ratios in normal subjects](https://pubmed.ncbi.nlm.nih.gov/4601004/), 1974, USA, angielski, pierwotne badanie rozkładów V/Q. Wykorzystano wyłącznie pojęcie rozkładu, nie metody badawcze, wartości lub warunki doświadczenia.
- J. W. Evans i P. D. Wagner, [Limits on VA/Q distributions from analysis of experimental inert gas elimination](https://pubmed.ncbi.nlm.nih.gov/195926/), 1977, angielski, opracowanie metodologii ograniczeń odzyskiwania rozkładu. Uzasadnia ostrożność w odtwarzaniu rozkładu z ograniczonych informacji.
- OpenStax, [Gas Exchange](https://openstax.org/books/anatomy-and-physiology-2e/pages/22-4-gas-exchange), angielski, akademicki materiał dydaktyczny z podstaw współdziałania wentylacji i perfuzji.
- American Thoracic Society, John West (University of California, San Diego), [Respiratory Physiology: Airway Structure](https://www.youtube.com/watch?v=jYZNWncgBDc), 11.05.2016, angielski, edukacyjny materiał wprowadzający dotyczący struktury dróg oddechowych, pomocne tło poprzedniego rozdziału. Zweryfikowano autora, datę i publiczny opis, nie odtwarzano materiału i nie ustalono licencji. Nie kopiujemy nagrania; nie jest to źródło progów klinicznych. Innych mediów bez potwierdzonego dopasowania nie dodano.

**Zapamiętaj:** iloraz sum nie jest automatycznie średnią regionalnych ilorazów. Zmiany rozkładu i komory ze skrajnymi wartościami mogą pozostać ukryte przy identycznym wyniku globalnym. Model papierowy nie przewiduje stanu pacjenta.


## 4. Dyfuzja i ciśnienia parcjalne

Prawo Daltona opisuje sumowanie ciśnień parcjalnych, a prawo Henry'ego zależność ilości rozpuszczonego gazu od jego ciśnienia i rozpuszczalności. W uproszczonym prawie Ficka szybkość dyfuzji rośnie wraz z powierzchnią i gradientem ciśnień, a maleje ze wzrostem grubości bariery. Włóknienie zwiększa drogę dyfuzji; rozedma zmniejsza powierzchnię wymiany. Podczas wysiłku skraca się czas kontaktu krwi z powierzchnią wymiany, co może ujawniać ograniczenia niewidoczne w spoczynku.

Uproszczone równanie gazu pęcherzykowego: PAO₂ ≈ FiO₂ × (PB − PH₂O) − PaCO₂/R. Dla powietrza atmosferycznego na poziomie morza, PB 760 mmHg, PH₂O 47 mmHg, R 0,8 i PaCO₂ 40 mmHg otrzymujemy około 100 mmHg. Gradient pęcherzykowo-tętniczy A–a = PAO₂ − PaO₂. Zależy od wieku, FiO₂ i warunków pomiaru. W czystej hipowentylacji może pozostawać prawidłowy; w zaburzeniach V/Q, przecieku i dyfuzji zwykle wzrasta. Nie stosować uproszczenia bez uwzględnienia warunków podaży tlenu.

DLCO mierzy zdolność transferu tlenku węgla w warunkach standaryzowanego badania. Zależy m.in. od powierzchni wymiany, objętości krwi w kapilarach, hemoglobiny i jakości wykonania. Niski wynik nie rozpoznaje samodzielnie włóknienia.

## 5. Transport tlenu i CO₂

PaO₂ opisuje ciśnienie tlenu rozpuszczonego, SaO₂ wysycenie hemoglobiny, SpO₂ jego nieinwazyjne oszacowanie, a CaO₂ całkowitą zawartość tlenu we krwi tętniczej.

CaO₂ ≈ 1,34 × Hb × SaO₂ + 0,003 × PaO₂, gdzie Hb jest w g/dL, SaO₂ jako ułamek, a wynik w mL O₂/dL. Przy Hb 15, SaO₂ 0,98 i PaO₂ 95 wynik wynosi około 20 mL/dL; przy Hb 7, tych samych SaO₂ i PaO₂ około 9,5 mL/dL. Prawidłowa saturacja nie wyklucza niedostatecznego transportu tlenu.

DO₂ = rzut serca [L/min] × CaO₂ [mL/dL] × 10. Dostarczanie tlenu zależy zatem od układu oddechowego, hemoglobiny i krążenia. Hipoksja tkankowa może wystąpić bez hipoksemii, np. przy niedokrwistości lub wstrząsie.

Krzywa dysocjacji oksyhemoglobiny ma przebieg sigmoidalny. Wzrost temperatury, CO₂ i stężenia jonów wodorowych przesuwa ją w prawo, ułatwiając oddawanie tlenu tkankom (efekt Bohra). Przesunięcie w lewo zwiększa powinowactwo, lecz może utrudniać oddawanie tlenu. Tlenek węgla zmniejsza dostępną pojemność tlenową i zmienia powinowactwo pozostałych miejsc wiązania; zwykły pulsoksymetr nie wyklucza zatrucia.

CO₂ transportowany jest głównie jako wodorowęglany, częściowo w połączeniach karbaminowych i w postaci rozpuszczonej. Anhydraza węglanowa przyspiesza reakcję CO₂ z wodą. W tkankach powstają wodorowęglany, a w płucach reakcja przebiega w przeciwnym kierunku. Efekt Haldane'a opisuje większą zdolność odtlenowanej hemoglobiny do przenoszenia CO₂ i buforowania protonów.

## 6. Regulacja oddychania

Sieci neuronalne rdzenia przedłużonego i mostu generują oraz modulują rytm. Ośrodkowa chemorecepcja reaguje przede wszystkim na zmiany pH środowiska ośrodkowego związane z CO₂. Kłębki szyjne i aortalne reagują na zmiany utlenowania, CO₂ i pH, przy czym kłębki szyjne odgrywają szczególną rolę w odpowiedzi na hipoksemię. Wysiłek, sen, ból, gorączka, emocje i leki wpływają na wzorzec oddychania.

Opioidy i inne substancje depresyjne mogą osłabiać napęd oddechowy. W przewlekłej hiperkapnii dochodzi do adaptacji regulacyjnej; nie oznacza to, że pacjent oddycha wyłącznie dzięki hipoksji. Hiperkapnia po niekontrolowanej podaży tlenu w POChP może wynikać m.in. ze zmiany V/Q i efektu Haldane'a. Tlenoterapia wymaga odpowiedniego celu i monitorowania, nie należy odmawiać tlenu w ciężkiej hipoksemii.

## 7. Podatność, opór i praca oddychania

Podatność C = ΔV/ΔP. Dla płuca ciśnienie rozprężające jest różnicą między ciśnieniem pęcherzykowym i opłucnowym. Elastancja jest odwrotnością podatności. Podatność płuc i ściany klatki piersiowej wspólnie określają mechanikę układu.

Opór R = ΔP/przepływ. W idealnym przepływie laminarnym przez sztywną rurę opór jest odwrotnie proporcjonalny do czwartej potęgi promienia. Drogi oddechowe nie są jednak sztywnymi rurami, a przepływ może być turbulentny. Model pomaga zrozumieć wpływ skurczu oskrzeli, obrzęku i wydzieliny, ale nie pozwala obliczyć rzeczywistego oporu pacjenta na podstawie samego promienia.

| Stan | Mechanika | Typowy skutek |
|---|---|---|
| włóknienie | niska podatność | wzrost pracy sprężystej |
| rozedma | utrata sprężystego powrotu | zapadanie małych dróg w wydechu |
| astma | wzrost oporu | wydłużenie wydechu |
| osłabienie mięśni | niedostateczna siła pompy | hipowentylacja, słaby kaszel |

Stała czasowa jednostki płucnej τ = R × C. Przy zwiększonym oporze opróżnianie płuc trwa dłużej. Skrócenie czasu wydechu może powodować dynamiczne rozdęcie i wewnętrzne PEEP, zwiększając obciążenie mięśni wdechowych. Wysiłek oddechowy ocenia się klinicznie na podstawie wzorca, mowy, pracy mięśni dodatkowych i zmian w czasie, nie jedynie częstości.

## 8. Równowaga kwasowo-zasadowa

Orientacyjne zakresy tętnicze dorosłych: pH 7,35–7,45, PaCO₂ 35–45 mmHg, HCO₃⁻ 22–26 mmol/L; należy uwzględniać zakres laboratorium. Równanie Hendersona–Hasselbacha: pH = 6,1 + log10(HCO₃⁻/(0,03 × PaCO₂)). Płuca regulują CO₂, nerki wpływają na stężenie wodorowęglanów i wydalanie kwasów.

| Zaburzenie pierwotne | Zmiana | Typowa kompensacja |
|---|---|---|
| kwasica oddechowa | wzrost PaCO₂ | wzrost HCO₃⁻ |
| zasadowica oddechowa | spadek PaCO₂ | spadek HCO₃⁻ |
| kwasica metaboliczna | spadek HCO₃⁻ | spadek PaCO₂ |
| zasadowica metaboliczna | wzrost HCO₃⁻ | wzrost PaCO₂ |

W kwasicy oddechowej przyrost HCO₃⁻ wynosi orientacyjnie 1 mmol/L na każde 10 mmHg wzrostu PaCO₂ w stanie ostrym i około 3,5–4 w przewlekłym. W kwasicy metabolicznej wzór Wintera: oczekiwane PaCO₂ = 1,5 × HCO₃⁻ + 8 ± 2 mmHg. Rozbieżność sugeruje zaburzenie mieszane. Są to przybliżenia, a nie samodzielne kryteria rozpoznania. Prawidłowe pH nie wyklucza zaburzenia mieszanego.

Przykład: pH 7,25, PaCO₂ 60 mmHg, HCO₃⁻ 26 mmol/L – obraz zgodny z ostrą kwasicą oddechową. Przykład drugi: HCO₃⁻ 12 mmol/L, PaCO₂ 26 mmHg – odpowiedź zgodna z oczekiwaną kompensacją kwasicy metabolicznej; przyczyna wymaga dalszej diagnostyki.

## 9. Metodyka badania i bezpieczeństwo

1. Oceń stan ogólny, świadomość, mowę, częstość i wysiłek oddechowy.
2. Zmierz SpO₂ z uwzględnieniem jakości sygnału, perfuzji, ruchu i stosowanej tlenoterapii. Wynik nie mierzy PaCO₂.
3. Oceń krążenie i dynamikę objawów. W razie niestabilności przerwij planowe badanie i wezwij pomoc.
4. U stabilnego pacjenta dobierz badanie do hipotezy: spirometria dla obturacji, objętości płuc dla restrykcji, DLCO dla transferu gazów, gazometria dla wentylacji i równowagi kwasowo-zasadowej.
5. Dokumentuj warunki pomiaru, pozycję, czas, tlenoterapię i ograniczenia interpretacji.

Narastająca senność, wyczerpanie, niemożność wypowiedzenia zdania, stridor, ciężka duszność lub niestabilność krążenia wymagają pilnej oceny. Nie prowokuj hiperwentylacji ani bezdechu w celach dydaktycznych u pacjenta. Nie stosuj oddychania do papierowej torby.

## 10. Przypadki kliniczne i ćwiczenia

**A.** Pacjent po leku sedatywnym oddycha płytko, jest senny, SpO₂ podczas tlenoterapii 96%. Prawidłowa saturacja nie wyklucza hipowentylacji; konieczna pilna ocena wentylacji i stanu świadomości.

**B.** Nagła duszność po unieruchomieniu, tachykardia, niewielkie zmiany osłuchowe. Rozważ zatorowość i pilną ocenę ryzyka; nie wykluczaj jej na podstawie osłuchiwania.

**C.** Pacjent z przewlekłą dusznością, trzeszczeniami i desaturacją wysiłkową. Rozważ chorobę śródmiąższową, ale również przyczyny sercowe i naczyniowe. Badania czynnościowe oraz obrazowanie dobiera lekarz do hipotezy.

**D.** Hb 7 g/dL przy prawidłowej SpO₂. Wyjaśnij różnicę między wysyceniem a zawartością tlenu; ocena niedokrwistości jest niezależna od oceny płuc.

## 11. Pytania kontrolne z odpowiedziami

1. Dlaczego szybki płytki oddech może powodować hiperkapnię? — Większa część wentylacji przypada na przestrzeń martwą.
2. Czy prawidłowa SpO₂ wyklucza hiperkapnię? — Nie.
3. Czym różni się przeciek od przestrzeni martwej? — Pierwszy oznacza perfuzję bez wentylacji, druga wentylację bez perfuzji.
4. Co dzieje się z podatnością we włóknieniu? — Zwykle maleje.
5. Dlaczego w rozedmie wydech może być utrudniony mimo dużej podatności? — Zmniejsza się sprężysty powrót i podparcie małych dróg oddechowych.
6. Jakie PaCO₂ przewiduje wzór Wintera dla HCO₃⁻ 16? — 32 ± 2 mmHg.
7. Czy prawidłowe pH wyklucza zaburzenia mieszane? — Nie.
8. Co należy zrobić przy narastającej senności podczas badania? — Przerwać badanie planowe, ocenić zagrożenia i uruchomić pilną pomoc.

## 12. Bibliografia i materiały dydaktyczne

Źródła publiczne sprawdzone 1.12.2026; język angielski. Ilustracje dostępne na stronach wydawców, bez kopiowania do kursu.

1. OpenStax, Anatomy and Physiology 2e, [22.3 The Process of Breathing](https://openstax.org/books/anatomy-and-physiology-2e/pages/22-3-the-process-of-breathing) — mechanika i regulacja.
2. OpenStax, [22.4 Gas Exchange](https://openstax.org/books/anatomy-and-physiology-2e/pages/22-4-gas-exchange) — wymiana gazowa i ilustracje.
3. OpenStax, [22. Chapter Review](https://openstax.org/books/anatomy-and-physiology-2e/pages/22-chapter-review) — powtórzenie fizjologii.
4. Resuscitation Council UK, [ABCDE Approach](https://www.resus.org.uk/library/abcde-approach), aktualizacja 2024 — ocena pogorszenia.
5. Resuscitation Council UK, [First Aid Guidelines 2025](https://www.resus.org.uk/professional-library/2025-resuscitation-guidelines/first-aid-guidelines) — bezpieczeństwo w stanie ostrym; kontekst brytyjski, stosować lokalne procedury.

Nie zweryfikowano w tej iteracji konkretnych filmów społecznościowych ani odrębnego źródła dla wszystkich wzorów gazometrycznych; przed wykorzystaniem rozdziału jako protokołu klinicznego należy uzupełnić przegląd specjalistyczny. Rozdział służy nauce fizjologii, nie zastępuje indywidualnej oceny klinicznej.

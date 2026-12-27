# 74.1 — Klucz i samoocena: fuzja i rozdzielenie fikcyjnych opisów

Klucz dotyczy [nieocenianego zadania papierowego](74_1_praktyka_fuzja_i_rozdzielenie.md). Nie jest interpretacją rzeczywistej percepcji, obserwacji dziecka, diagnozą ani instrukcją interwencji. Dwie wartości X i Y pochodzą z umownych kartek opisujących fikcyjne symbole. Wagi i wariancje są określone z góry wewnątrz modelu.

## A. Waga przy zadanym wspólnym obiekcie

**A1.** p_X=p_Y=1. Obie wagi równe 1/2. F=(8+12)/2=10. W tych założeniach ważone połączenie jest takie samo jak średnia arytmetyczna, bo obie zadane wariancje są równe. Nie wystarczy jednak powiedzieć, że dwie liczby zawsze należy uśrednić: równość wag wynika z konkretnego warunku zadania, wspólnej skali, identyczności obiektu i innych założeń. W innym modelu ta sama para liczb może mieć inny wynik, albo wspólny wynik może nie odpowiadać żadnej z opisywanych cech.

**A2.** p_X=1, p_Y=1/4. Suma 1,25. w_X=0,8, w_Y=0,2. F=0,8·8+0,2·12=6,4+2,4=8,8. Liczby X,Y są takie same jak w A1, ale modelowe wagi różnią się ze względu na zadane wariancje. F jest bliżej X, ponieważ zmniejszenie przyjętej wariancji tego kanału względem drugiego zwiększa jego udział w oszacowaniu. Nie jest to dowód, że X ma mniejszy błąd w tym konkretnym pojedynczym wierszu. Wariancja opisuje własność zakładanego rozkładu, nie gwarancję pojedynczej trafności.

**A3.** p_X=1/4, p_Y=1, zatem w_X=0,2, w_Y=0,8. F=0,2·8+0,8·12=1,6+9,6=11,2. Odwrócenie zadanych wariancji odwraca wagi. Ten sam fikcyjny kanał może w innej karcie otrzymać inną wagę. Właściwa notatka brzmi „w A3 Y ma mniejszą zadaną wariancję i większą wagę w tym modelu”, nie „drugi kanał jest ogólnie lepszy”. Nie przypisujemy własności zmysłom lub ludziom na podstawie liter X i Y.

**A4.** A1: wariancja F=1/(1+1)=0,5. A2: 1/(1+0,25)=0,8. A3: 1/(0,25+1)=0,8. A2 i A3 mają tę samą wariancję modelową, ale F odpowiednio 8,8 i 11,2. Należy odróżnić położenie oszacowania od jego modelowej precyzji. Porównanie samej wariancji nie rozstrzyga, czy dwie estymaty są identyczne. Wartość F zawiera wpływ każdej z obserwowanych wielkości oraz uporządkowanie ich wag.

**A5.** Znamy p_X=1. Nie znamy p_Y, zatem nie znamy pełnej sumy precyzji, obu normalizowanych wag, F ani jego modelowej wariancji. Możemy warunkowo o tym powiedzieć: gdyby v_Y=1, wagi byłyby równe; gdyby v_Y=4, wynikałyby z A2. Jednak żaden z wariantów nie jest ustaloną wartością A4. Nie utożsamiamy niewiedzy z przyjęciem średniej arytmetycznej. Taka średnia mogłaby być jawnie zaproponowanym alternatywnym algorytmem, lecz nie byłaby wyznaczonym wynikiem podanego modelu bez dodatkowego założenia.

**A6.** Przykład: „W A2 i A3 oba niezależne, nieobciążone opisy w tej samej skali dotyczą A. Zmiana zadanych wariancji odwraca wagi: 0,8/0,2 dla A2 i 0,2/0,8 dla A3, więc wyniki F są różne, choć oba mają wariancję 0,8”. Dopuszczalnie dodaj: „Wynik wyraża modelowe oszacowanie symbolu, nie ocenę uczestnika”. Takie porównanie chroni przed nadawaniem etykietom X i Y nieuzasadnionych znaczeń.

## B. Ustalenie tożsamości i wspólnej skali

**B1.** Wagi są 0,8 i 0,2, F=0,8·20+0,2·30=16+6=22. Wariancja wyniosłaby 0,8 przy podanych założeniach. Wynik dotyczy symbolu M, ponieważ oba opisy odnoszą się do niego w tej samej skali. Zapisujemy identyfikator M obok liczby 22, zamiast przedstawiać samą liczbę bez przedmiotu.

**B2.** X=20 opisuje M, Y=30 opisuje N. Arytmetyczne ważenie dałoby 22, ale nie jest automatycznie oszacowaniem M ani N. Zachowujemy osobno „M — wartość X=20, v_X=1” i „N — wartość Y=30, v_Y=4”. Różna precyzja nie jest przesłanką do połączenia dwóch różnych przedmiotów. Rozdzielenie informacji jest poprawnym wynikiem analizy, a nie porażką w obliczeniu.

**B3.** Jeżeli identyfikator Y okaże się M i spełnione są pozostałe założenia, można podać warunkowe F=22 dla M. Jeżeli Y dotyczy innego symbolu, zachowujemy X=20 dla M i Y=30 dla tego innego symbolu. W karcie nieustalonej żadnego wariantu nie wybiera się na podstawie samej liczby. Można obliczyć 22 arytmetycznie; interpretacja tej liczby ma jednak warunek, o którym należy poinformować czytelnika. Tożsamość obiektu jest warunkiem znaczeniowym, nie wyłącznie statystycznym.

**B4.** Potrzebne jest ustalenie, czy obie skale odpowiadają tej samej cesze i jak przeliczyć wartości oraz wariancje do wspólnego odniesienia. Jeżeli X i Y są wyrażone w odmiennych skalach bez przelicznika, arytmetyczna kombinacja nie posiada ustalonego sensu dla tej samej cechy, choć identyfikator M się zgadza. Możemy zachować nieznane pole skali oraz obie oryginalne liczby. Nie modyfikujemy samodzielnie wartości, aby pozornie osiągnąć zgodność.

**B5.** Dokładna kopia X powiela nie tylko jego wartość, lecz także tę samą składową błędu. Założenie dwóch niezależnych opisów jest niespełnione. Uśrednienie identycznej kopii z oryginałem daje tę samą liczbę, lecz nie zmniejsza niepewności tak, jak dwie niezależne realizacje. Przykład: dwukrotne wydrukowanie 20 nie tworzy drugiego pomiaru ani nowego argumentu o mniejszej wariancji. Zachowujemy oba egzemplarze jako pochodzące z jednego zapisu.

**B6.** Wzorcowy raport: „B1: wspólny M, skala zgodna, założenia zadane, F=22. B2: dwa obiekty, brak jednego wspólnego F. B3: identyfikator Y nieustalony; fuzja wyłącznie warunkowa. B4: wspólny identyfikator, nieznana skala; znaczenie połączenia nieustalone”. Jeśli niezależność w B2–B4 nie została potwierdzona, zapisz ją również jako nieznaną. Nie dodawaj domyślnych założeń znaczeniowych. 

## C. Waga hipotezy

**C1.** Przy jednakowych wariancjach F=(10+20)/2=15. M_X=10+q·5.

| q | M_X | M_Y |
|---:|---:|---:|
| 0 | 10 | 20 |
| 1/4 | 11,25 | 18,75 |
| 1/2 | 12,5 | 17,5 |
| 1 | 15 | 15 |

Skrajności odpowiadają zachowaniu własnego opisu i pełnemu przyjęciu F. W tej konstrukcji q jest jawnym parametrem. Nie jest zmierzonym prawdopodobieństwem dotyczącym uczestnika.

**C2.** M_Y=20−q·5. Wyniki znajdują się w trzeciej kolumnie tabeli. Są równe M_X wyłącznie przy q=1 w tym przykładzie, bo F jest wspólne, a X i Y różne. Przy q=0 pozostają rozdzielone, przy pośrednich q zbliżają się do F. Nie opisujemy z tego zachowania człowieka; jest to definicyjna własność ustalonego wzoru.

**C3.** Od q=1/4 do 1/2 M_X wzrasta o 12,5−11,25=1,25. Od 1/2 do 1 wzrasta o 15−12,5=2,5. Ogólnie dla ustalonego F i X różnica wynosi (q2−q1)(F−X). Wielkość zmiany zależy więc od zmiany wagi hipotezy oraz różnicy między własnym i wspólnym oszacowaniem. Nie należy traktować jednakowych zmian q jako gwarancji jednakowych różnic M_X w modelach o innych X,Y i wagach.

**C4.** Gdy X=Y=10, F=10. M_X przy q=0 i q=1 wynosi 10, a także dla każdej wartości pośredniej. Identyczność otrzymanego wyniku nie pozwala rozpoznać, którą wagę hipotezy zastosowano. Różne mechanizmy obliczania mogą dawać ten sam wynik w szczególnych danych. Aby ustalić parametr modelu, potrzeba jawnej informacji o nim; nie należy przypisywać wysokiej q jedynie na podstawie zgodności wartości w tej karcie.

**C5.** Przy q=0 M_X=10, a przy q=1 M_X=15. Obie możliwości są zgodne z definicją i brakiem q. Przy innych q wyniki leżą pomiędzy nimi. Nie wstawiamy średniej q=0,5 jako domyślnej informacji o hipotezie. Liczba kartek nie definiuje wspólnej przyczyny. Można podać wyniki warunkowe oraz przedział algebraiczny [10,15] dla q w [0,1]. Nie jest to przedział niepewności statystycznej ani zakres zdrowia.

**C6.** Przykładowy wniosek: „F=15 opisuje wspólny wariant przy zadanych założeniach. M_X zależy od q i przemieszcza się pomiędzy X a F. q opisuje w tej karcie przyjętą wagę hipotezy, nie potwierdzenie, że oba opisy rzeczywiście mają wspólną przyczynę”. Warto zachować wszystkie trzy pola w tabeli, żeby czytelnik widział, z czego pochodzi wynik.

## D. Wspólny składnik błędu

**D1.** L−T=(e_X+e_Y)/2. Ponieważ niezależne składniki mają po wariancji 1, wariancja średniej wynosi (1+1)/4=0,5. Korzystamy z jawnej niezależności oraz liniowego związku. Samo stwierdzenie, że są to dwa opisy tego samego symbolu, nie wystarczyłoby do takiego rachunku bez dodatkowych założeń.

**D2.** L−T=B+(e_X+e_Y)/2. B występuje w przeciętnym wyniku raz, bo (B+B)/2=B. Przy zadanej niezależności B od e składniki wariancji sumują się: 3+0,5=3,5. Wspólny składnik nie znika przez uśrednianie, podczas gdy niezależne części mają zmniejszony wkład. To pojęciowo ważne: dwa opisy mogą obydwa dziedziczyć zmienność z tego samego źródła.

**D3.** W D2 obie wariancje pojedynczych błędów wynoszą 3+1=4. Gdyby niepoprawnie uznać je za niezależne, rachunek dałby (4+4)/4=2. Właściwy wynik 3,5 jest większy, ponieważ wspólna składowa powoduje zależność. Nie można stosować wzoru z A bez uwzględnienia jego założeń. Nie jest to błąd wynikający z samej procedury uśredniania, lecz z błędnego modelu niepewności.

**D4.** X−Y=e_X−e_Y, ponieważ T i B odejmują się. Mała różnica opisów nie wyklucza, że oba są podobnie przesunięte przez B. Duża lub mała wartość X−Y nie ujawnia wspólnego składnika. Różnica i średnia odpowiadają na odmienne pytania: różnica pozwala badać rozbieżność opisów, lecz nie ujawnia ich wspólnego błędu.

**D5.** Zgodność 10 i 10 nie ustala wariancji. Przy założeniu D1 modelowa wariancja średniej wynosi 0,5; przy założeniu D2 3,5. Brak wiadomości o B pozostawia obie możliwości. Nie można wnioskować, że B na pewno ma wariancję 0 tylko dlatego, że dwa opisy się zgadzają. Nie interpretujemy X=Y jako gwarancji trafności.

**D6.** Poprawny raport: „Brak tożsamości lub informacji o skali powoduje, że znaczenie wspólnego oszacowania nie jest ustalone. Nawet przy wspólnym obiekcie brak informacji o zależności błędów uniemożliwia stosowanie prostego wzoru wariancji zakładającego niezależność”. Są to dwa różne pytania: czy opisy mają jeden przedmiot oraz czy niosą niezależne informacje w sensie przyjętego modelu. Nie jest to ocena wiarygodności osób, zmysłów ani ich zachowania.

## Samoocena bez punktów

| Umiejętność | Umiem wyjaśnić samodzielnie | Wracam do przykładu |
|---|---|---|
| Obliczanie wag z wariancji | Zachowuję założenia | A |
| Tożsamość i skala | Umiem pozostawić opisy osobno | B |
| Waga hipotezy | Oddzielam q od wyników F i M | C |
| Wspólny błąd | Nie zakładam niezależności z samej zgodności | D |
| Zakres naukowego wniosku | Nie przenoszę modelu na terapię | Całość |

Wybierz dwie sytuacje, które były najbardziej niejasne. Zapisz poprawiony wniosek, a potem sprawdź, czy podano warunek i granicę stosowalności. W zadaniu nie ocenia się osób ani rzeczywistego uczestnictwa, lecz tylko rozumowanie na fikcyjnych kartkach.

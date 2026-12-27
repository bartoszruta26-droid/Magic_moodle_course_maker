# 4.7. Gospodarka składnikami — ćwiczenie formujące: liczba elementów i liczba pakietów

**Materiał samodzielny, nieoceniany.** Tytuł tematu 4.7 jest źródłem zakresu dydaktycznego; ćwiczenie przedstawia wyłącznie model papierowego katalogu żetonów, nie gospodarkę rzeczywistych substancji, wyniki laboratoryjne, parametry biologiczne, progi, diagnozę lub leczenie. Nie odtwarza żadnej reakcji chemicznej, procedury badawczej ani pracy z próbką. Wszystkie symbole A/B/X/Y/Z są wymyślonymi znakami kart bez rzeczywistych odpowiedników biochemicznych. Liczby oznaczają sztuczne jednostki liczenia. Opisujemy zasady zachowania składników w zamkniętym modelu, aby rozwijać precyzję rozumowania o danych wieloskładnikowych.

## 🎯 Efekt uczenia się

Odróżnisz liczbę pakietów od liczby wystąpień składnika we wszystkich pakietach. Potrafisz odczytać kartę o stałym zdefiniowanym składzie i wymnożyć liczbę pakietów przez skład pojedynczej karty. Sprawdzisz, czy dwa opisy tego samego zamkniętego zbioru zachowują liczbę poszczególnych żetonów, a nie tylko ich łączną sumę. Wykażesz, że identyczna liczba wszystkich składników nie identyfikuje jednoznacznie sposobu ich pogrupowania. Rozróżnisz brak informacji od znanej liczby zero, zmianę liczby pakietów od zmiany definicji pakietu i zapis zamkniętego zbioru od osobnego transferu między fikcyjnymi miejscami.

## 📖 Teoria: co jest jednostką liczenia?

Na karcie widnieją dwie kategorie symboli: A i B. Definiujemy trzy rodzaje paczek kartonowych: X zawiera po jednym żetonie A i B; Y ma dwa A i jeden B; Z ma jeden A i dwa B. Osobne żetony A i B, które nie należą do pakietu, są oznaczone F_A i F_B. Każdy fizycznie wyobrażony żeton może należeć tylko do jednego pakietu albo do zbioru wolnych żetonów. Właśnie to założenie sprawia, że liczenie składników ma jednoznaczny sens. Jeśli ten sam element został zapisany jako wolny i również należący do pakietu, podwójnie policzony wynik narusza regułę tego modelu. 

| Kategoria | A w jednej jednostce | B w jednej jednostce |
|---|---:|---:|
| F_A | 1 | 0 |
| F_B | 0 | 1 |
| X | 1 | 1 |
| Y | 2 | 1 |
| Z | 1 | 2 |

Jeśli x,y,z oznaczają liczby odpowiednich paczek, zaś a,b liczby wolnych żetonów, całkowity zasób A wynosi A_tot=a+x+2y+z. Zasób B wynosi B_tot=b+x+y+2z. Liczba obiektów E=a+b+x+y+z opisuje coś innego: ile wolnych żetonów i całych paczek widać jako odrębne przedmioty. Jeżeli rodzaje kart są jednoznaczne, iloczyn liczby paczek i liczby żetonów w paczce dostarcza liczby żetonów danego rodzaju. Jeżeli natomiast nie znamy składu paczki, nie wystarczy wiedzieć, ile paczek występuje.

W podręczniku OpenStax Chemistry 2e, sekcja 4.1, odróżnia się współczynniki przed zapisem od indeksów będących częścią definicji obiektu; bilans uwzględnia każdą kategorię elementu odrębnie. To ogólna analogia pojęciowa z dydaktyki chemii. Tutaj paczki X/Y/Z nie są substancjami, nie wykonujemy reakcji, nie wyznaczamy stosunków dawek, stężeń, równowag lub wielkości biomedycznych. Model nie jest eksperymentem fizycznym i nie można przenosić go automatycznie na realne procesy. Zbiór jest zamknięty tylko wtedy, gdy własne założenie w ćwiczeniu nie dopuszcza dopływu, odpływu, zniszczenia żetonów ani powstania nowych. Jeżeli zakres obejmuje tylko część zbioru, zmiana sumy może wynikać z transferu, którego w tej części nie odnotowano.

```mermaid
flowchart TD
 D["Definicje: X 1A1B; Y 2A1B; Z 1A2B"] --> N["Liczby paczek i wolnych żetonów"]
 N --> S["Oblicz A_tot i B_tot osobno"]
 S --> E["Policz liczbę obiektów E osobno"]
 S --> P["Porównaj każdy składnik przed i po"]
 P --> W["Oceń wyłącznie zgodność z granicami modelu"]
```

Alternatywa: najpierw ustal definicję każdego symbolu; potem pomnóż liczebność przez skład. Osobno podsumuj A, B i liczbę obiektów. Porównaj składowe przed i po, zachowując granice zbioru. Nie zakładaj, że sama zgodność sumy udowadnia konkretną historię.

## 🔎 Przykład rozwiązany krok po kroku

Fikcyjna kartoteka P ma a=1, b=2, x=3, y=1, z=0. Rozpisujemy skład każdej pozycji:

| Pozycja | Liczba jednostek | Udział A | Udział B |
|---|---:|---:|---:|
| wolne A | 1 | 1 | 0 |
| wolne B | 2 | 0 | 2 |
| X | 3 | 3 | 3 |
| Y | 1 | 2 | 1 |
| Z | 0 | 0 | 0 |
| Razem | E=7 | 6 | 6 |

W opisie Q a=0,b=0,x=6,y=0,z=0. Łącznie A=6, B=6, E=6. W P i Q zasób składników jest identyczny, choć liczba obiektów się zmieniła. Nie wynika z tego, że w rzeczywistym świecie nastąpiła określona zmiana: dwie karty tylko opisują możliwe różne zorganizowanie tego samego zasobu. Jeśli zakres jest zamknięty, nie wykazaliśmy ubytku ani wzrostu liczby żetonów w żadnej kategorii. Jednocześnie nie znamy unikalnego sposobu przejścia P→Q; mogłoby istnieć wiele historii przepakowania. 

Model R ma a=0,b=0,x=0,y=3,z=1. A=7, B=5, E=4. Łączna liczba żetonów 7+5=12 jest taka jak w P i Q, lecz liczba A i B jest inna. Jeśli P i R mają dotyczyć tego samego zbioru zachowującego każdą kategorię, nie spełniają warunku zgodności, mimo zgodnej sumy. W R jest o jeden więcej A i o jeden mniej B; nie można po prostu powiedzieć, że „bilans się zgadza, bo razem jest dwanaście”. Trzeba zachować osobne kategorie.

Dodatkowo rozważmy dwie karty o liczbie X=3. W pierwszej X zdefiniowano jako (1,1); w drugiej ktoś omyłkowo użył symbolu X dla paczki o składzie (2,1). Pierwsza daje 3 A i 3 B, druga 6 A i 3 B. Identyczny symbol i liczebność nie gwarantują wspólnej definicji. Nie można zmieniać składu pojedynczej paczki po to, aby wyrównać bilans; jeśli definicja rzeczywiście się zmienia, trzeba ją zapisać osobno. 

## 📝 Stacje A–F

### A. Obiekty a żetony

Karta A1: a=2, b=1, x=2, y=2, z=1. Karta A2: a=0, b=0, x=0, y=0, z=4. W obu kartach używaj dokładnie definicji X/Y/Z z tabeli. Oblicz A_tot, B_tot oraz E dla obu kart. Zapisz sumę A_tot+B_tot. Karta A2 ma mniej obiektów; czy na tej podstawie wiemy, że każdy zasób składnika jest mniejszy? Podaj odpowiedź osobno dla A i B. Wymyśl trzecią kartę z samymi wolnymi żetonami, która ma takie same A_tot i B_tot jak A1, ale inną liczbę obiektów. Porównaj wszystkie liczby. Nie stosuj żadnych wartości rzeczywistych ani oznaczeń chemicznych.

### B. Równa suma a zgodny skład

Trzy karty fikcyjnego katalogu: B1=(a=1,b=1,x=2,y=1,z=1); B2=(0,0,6,0,0); B3=(0,0,0,3,1). Wylicz A_tot, B_tot i ich sumę. Oceń, czy B1 oraz B2 mogą opisywać ten sam zamknięty zbiór, jeśli zachowujemy kategorie A/B. Czy B3 ma tę samą liczbę wszystkich żetonów co B1? Czy ma identyczną liczbę każdego składnika? Wyjaśnij różnicę. Zaproponuj własną kartę, która zachowuje łączną sumę 12, lecz ma oba zasoby inne niż 6 i 6. Wskaż konstrukcję tej karty i oddziel zgodność sumy od zgodności składowych.

### C. Nie zmieniaj definicji, aby uzyskać wynik

W fikcyjnej tablicy C1 są trzy paczki X i jedna Y. Inny opis C2 brzmi: „trzy X, jedna Y”, ale w jego legendzie X oznacza dwa A i jedno B, a Y jedno A i dwa B. Oblicz, co opisuje C1 według oryginalnej legendy oraz C2 według drugiej. Czy symbole można porównać tylko przez identyczny napis? W C2 nazwij paczki nowymi identyfikatorami, aby nie pomylić ich z oznaczeniami oryginalnymi. Porównaj otrzymane sumy, wyjaśnij, które definicje różnią się, a na końcu podaj warunek, przy którym dwa rejestry byłyby porównywalne. Nie modyfikuj żadnej definicji w celu wymuszenia zgodności. 

### D. Nieznana liczba paczek

Karta D1 podaje a=1, b=2, x=2, y=?, z=1. W modelu wiadomo, że y może być całkowitą liczbą 0–3. Oblicz wzory A_tot, B_tot jako funkcje y. Wyznacz minimalny i maksymalny całkowity zasób A i B oraz liczbę obiektów. Podaj konkretne wartości dla y=1, ale zaznacz, że jest to wariant, nie potwierdzony zapis. Jeżeli inna karta stwierdza jedynie A_tot=9, czy w zadanym modelu można ustalić y? Sprawdź wszystkie warunki, zwłaszcza że chodzi o ten sam zakres i zgodną legendę. Jeśli informacja o A_tot pochodzi z innej kartoteki lub obejmuje inny zbiór, czy wniosek pozostaje uzasadniony? 

### E. Granica zbioru i transfer

Dwa fikcyjne pokoje E1 i E2 mają początkowo odpowiednio 4 A i 3 B oraz 2 A i 5 B, wyłącznie wolne żetony. Przeniesiono dwa A z E1 do E2. Oblicz stan początkowy i końcowy obu pokoi oraz sumę wszystkich kategorii w pokojach łącznie. Następnie zaproponuj, by w E2 za nową formę zapisano dwie paczki X zamiast czterech odpowiednich wolnych żetonów; przy tym wszystkie żetony pozostały w pokojach. Ustal nowe E, A_tot i B_tot dla pokoju E2. Autor notatki zauważył „ubyło obiektów w E2, zatem zasób A musiał się zmniejszyć”. Skoryguj wniosek. Wariant E3: nie wiadomo, czy drugi pokój jest objęty zakresem tabeli. Czy można wtedy na podstawie samego E1 rozstrzygnąć bilans całego zbioru? 

### F. Projekt dwóch możliwych historii

Zaprojektuj dwa różne pełne opisy zasobu 8 A i 6 B, które zachowują oryginalną legendę, ale mają różną liczbę paczek i różne E. Wskaż trzy liczby: liczbę obiektów, zasób A i zasób B. Zapisz trzeci opis, który nie zachowuje liczby A/B osobno, lecz daje tę samą łączną sumę 14. Zbuduj wersję z brakującym polem y i podaj, czego potrzeba do wyliczenia pełnej sumy. Zaproponuj alternatywę tekstową do własnej tabeli: każda paczka i liczebność, skład pojedynczej jednostki, osobne kategorie całkowite. Napisz zdanie, które wyjaśnia, dlaczego samo zachowanie bilansu kategorii nie rozstrzyga, w jaki sposób rzeczywiście pogrupowano żetony, i dlaczego nie wolno przenosić tej konstrukcji do interpretowania realnych wyników.

## 🎨 Wizualne ćwiczenie

[Autorska infografika SVG](4_7_praktyka_pakiety_i_skladniki.svg) ma cztery pola: definicje, stan P, stan Q, stan R. [Pakiet H5P](../h5p/4_7_praktyka_pakiety_i_skladniki.h5p) pozwala otworzyć cztery punkty, rozwinąć fazy na nieruchomych kartach, opcjonalnie zobaczyć jednokrotne odsłonięcie GIF i sprawdzić dwa pytania z uzasadnieniem. Alternatywa: tabela definicji i przykład P/Q/R oraz stacje B i C. Bez dźwięku, bez czasu reakcji, bez czynności laboratoryjnej. Zgodność struktury sprawdzono statycznie, nie importowano do Moodle. [Klucz](4_7_praktyka_pakiety_i_skladniki_klucz.md) i [Samosprawdzenie](4_7_praktyka_pakiety_i_skladniki_samosprawdzenie.gift) stanowią osobne materiały samodzielne.

## Źródła i materiały uzupełniające

- OpenStax, [Chemistry 2e, 4.1 Writing and Balancing Chemical Equations](https://openstax.org/books/chemistry-2e/pages/4-1-writing-and-balancing-chemical-equations), EN, 2019, ogólna różnica między składem jednostki i liczebnością, nie zastosowanie medyczne.
- University of Colorado Boulder, PhET, [Balancing Chemical Equations](https://phet.colorado.edu/en/simulations/balancing-chemical-equations), opis modelu edukacyjnego EN; [wersja polska](https://phet.colorado.edu/sims/html/balancing-chemical-equations/latest/balancing-chemical-equations_pl.html) i [wykaz tłumaczeń](https://phet.colorado.edu/oc/simulations/balancing-chemical-equations/translations), obejmująca m.in. chiński tradycyjny i inne języki; odsyłacz do analogii, nie wymagane wykonywanie symulacji.
- Khan Academy, [Chemical equations | Middle school chemistry](https://www.youtube.com/watch?v=_c6wm4jl8BU), metadana EN, data niepotwierdzona, ogólna idea zachowania liczby składników.
- Khan Academy, [Balancing chemical equations | Chemistry](https://www.youtube.com/watch?v=TUuABq95BBM), metadana EN, data niepotwierdzona, rozróżnienie współczynników i zapisu składu.
- Chemická Nalejvárna, [Jak vyčíslit chemickou rovnici 1/2](https://www.youtube.com/watch?v=2_W_b2ckI9U), opis CS, data niepotwierdzona, uzupełniająca ilustracja pojęć bilansu.

Metadane odsyłaczy sprawdzono 27.12.2026, nie odtwarzano materiałów ani nie potwierdzono licencji pozwalających kopiować. Nie kopiujemy reakcji, obrazów, nagrań, muzyki ani treści formularzy. Wszystkie wizualizacje są własnymi abstrakcyjnymi kartami. Źródła dotyczą ogólnej nauki, nie diagnozy lub postępowania.

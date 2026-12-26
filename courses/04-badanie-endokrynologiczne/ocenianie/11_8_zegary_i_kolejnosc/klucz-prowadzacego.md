# 11.8. Zegary i kolejność zdarzeń — klucz i rubryka

Materiał wyłącznie do oceny pracy nad fikcyjnymi zapisami papierowymi. Nie jest instrukcją konfiguracji urządzenia ani oceny danych biologicznych. Nie należy rozstrzygać rzeczywistych przypadków na podstawie tych kart. Przy każdej odpowiedzi odróżniamy wartość odczytaną, wartość wynikającą z formalnego modelu i wartość nieznaną.

## Stacja A — rozwiązanie

A1. Według E pozycje znane są A1=10, D1=11, B1=12. C1 ma E nieznane, nie należy dodawać go na początku lub końcu jako czas rzeczywisty. Według R kolejność to B1=13, C1=14, A1=17, D1=19. Według I: A1=18, B1=20, C1=21, D1=22. Ten sam obiekt ma miejsce w odrębnych porządkach; nie istnieje jeden dowiedziony ranking niezależny od pytania.

| Rekord | R−E | I−R | Status |
|---|---:|---:|---|
| A1-v1 | 7 | 1 | obie różnice znane |
| B1-v1 | 1 | 7 | obie różnice znane |
| C1-v1 | nieustalone | 7 | E nieznany |
| D1-v1 | 8 | 3 | obie różnice znane |

A2. R−E może obejmować wiele etapów między zdarzeniem a przyjęciem kopii. Nie ma informacji o momencie wysłania, dlatego nie izoluje opóźnienia samej transmisji. I−R jest różnicą czasu udostępnienia oraz czasu przyjęcia tej kopii. Nie jest automatycznie czasem samej redakcji, bo również może obejmować oczekiwanie lub inne czynności.

A3. A1 ma wcześniejszy E niż B1, B1 wcześniej wpłynął, A1 wcześniej udostępniono. Nie ma sprzeczności: porównano trzy różne własności dokumentacji. W pełnym punkcie uczestnik wskazuje konkretne liczby przynajmniej w dwóch porównaniach oraz odróżnia ich role.

A4. B1-v2 nadal odnosi się do E=12. Zmieniono wersję opisu; przyjęcie v2 nastąpiło w 23, a udostępnienie w 24. Wersja v1 ma własne R=13 i I=20. E w tym przykładzie pokrywa się, lecz nie wolno bez potwierdzenia przenosić tej samej zasady na wszystkie korekty. Etykieta: „B1; v2; E=12; R=23; I=24; poprawiony opis; v1 zachowana w historii”. Nie oznacza to nowego obiektu.

A5. A1-v1 ma dwa doręczenia. Są to osobne wpisy obiegu z oddzielnymi R i I, ale udokumentowana tożsamość obiektu i wersji oznacza jeden obiekt i jedną wersję danych. Odpowiedź powinna zachować oba wpisy obiegu jako odrębne i używać identyfikatora obiektu przy liczeniu zdarzeń.

A6. Dobry podpis: „Udostępnienie kolejnych kopii i wersji; ostatnio udostępniono powtórną kopię A1-v1 w czasie 26”. Chronologia zdarzeń wymaga E i zaznaczenia C1 jako nieustalonego. Nie przypisujemy kolejności samej chwili E na podstawie I.

## Stacja B — rozwiązanie

| Model | a | b | przewidywanie trzeciego | zapis trzeci |
|---|---:|---:|---:|---:|
| L | 10 | 1 | 50 | 50 |
| M | 10 | 1,2 | 58 | 58 |
| N | 10 | 1 | 50 | 54 |

B1. W uproszczonym modelu liniowym b jest ilorazem różnic t oraz s. Dla L to (30−10)/20=1, dla M (34−10)/20=1,2. Ponieważ punkt s=0 ma t=10, a=10 w obu. Model L to stałe przesunięcie, model M zmienia także tempo na osi referencyjnej względem lokalnej. Trzeci punkt obu jest zgodny; nie dowodzi to poprawności poza sprawdzonym zakresem.

B2. Przy L=15 mamy t=25, a M=15 daje t=28. L=25 daje t=35, M=20 t=34: różne wartości lokalne mogą opisywać bardzo zbliżone punkty wspólnej osi. Przykład równości: L=24 daje t=34, M=20 daje t=34. Jeżeli uczestnik podaje tylko wartości wskazane w poleceniu, 35 i 34 poprawnie ilustrują bliskość; dodatkowa równość nie jest obowiązkowa.

B3. X i Y przy s=15 nie są jednoczesne w tym modelu, ich t różnią się o trzy. Nie rozstrzygamy też, że są różnymi lub tymi samymi zdarzeniami tylko na podstawie czasu. Do tożsamości potrzeba identyfikatora, zakresu źródła i relacji kopii lub wersji. Na przykład dwa odrębne obiekty mogłyby mieć to samo t, a jedna kopia mogła mieć błędną etykietę czasową.

B4. N według pierwszej pary ma t=10+s, lecz trzeci punkt podaje 54 zamiast 50. Rozbieżność wynosi cztery. Możliwe klasy wyjaśnień: model liniowy już nie opisuje trzeciego odcinka; albo jeden z zapisów referencyjnych jest niekompletny bądź ma inną podstawę. Nie lokalizujemy błędu bez dalszych informacji.

B5. Przedłużenie wzoru przy s=100 daje t=110. Jest to wartość hipotetyczna poza zakresem sprawdzenia, przy znanej już niezgodności N. Uczestnik powinien zachować liczbową konsekwencję równania, ale nie może oznaczyć jej jako wiarygodnego odczytu. Praktyczne znaczenie tej odpowiedzi dotyczy rozumienia ekstrapolacji, nie konfiguracji zegara.

B6. Przykładowa nota: „Model N, oś lokalna s, referencyjna t; para (0,10),(20,30); kontrola (40,54) niezgodna z oczekiwanym 50; zakres dwóch punktów 0–20; brak potwierdzenia dalszego przebiegu; każda wartość t poza zapisanymi punktami wymaga oznaczenia jako modelowa”. Oceniamy jawne ślady wersji, nie ilość słów.

## Stacja C — rozwiązanie

C1. P–Q pokrywają się 12–14, P–R 13–14, Q–R 13–16. Żadna z tych trzech par nie ma ścisłego porządku z samych zakresów. Dla P–S zachodzi 14<18, dla R–S zachodzi 17<18; obie wcześniejsze pozycje mają więc ścisły porządek względem S. Q również jest wcześniejsze niż S, bo 16<18.

C2. Informacja o kopii P przed R zawęża możliwe relacje tej pary niezależnie od pokrywających się przedziałów. Q może poprzedzać obie (Q=12,P=13,R=14), leżeć pomiędzy (P=11,Q=12,R=15) lub nastąpić po obu (P=11,R=13,Q=16). Wartości pozostają wewnątrz swoich zakresów. Nie wolno przypisać Q relacji kopii tylko dlatego, że leży blisko innego punktu.

C3. Dwa poprawne przykłady to P=10,Q=12,R=15,S=18 oraz Q=12,P=13,R=17,S=20. Pierwszy daje P,Q,R,S, drugi Q,P,R,S. W obu P przed R, lecz Q ma inną pozycję. Akceptujemy każdą inną parę zgodnych porządków i czasów.

C4. S jest późniejsze od P, Q i R w granicach udokumentowanych przedziałów. T nie ma wspólnej osi, więc nie możemy ustalić położenia wobec S. Niepisana wartość T mogłaby w rzeczywistym porządku poprzedzać S lub następować po nim; żaden wariant nie jest dowiedziony.

C5. U i V mogą mieć po 16, ponieważ końce obu przedziałów należą do zbiorów. Każde U jest niepóźniejsze niż każde V, lecz nie zawsze ściśle wcześniejsze. U=15,V=18 to przykład ścisłego porządku, U=16,V=16 przykład równości. Zapis „U przed V” bez doprecyzowania byłby za mocny.

C6. Graf: P→R, R→S, Q→S, P→S (ta ostatnia wynika również przechodnio, można ją pominąć). T bez krawędzi. Wersja tekstowa wymienia relacje oraz podaje brak relacji między Q i P lub R, a także między T i resztą. W ocenie nie wymagamy szczególnego układu przestrzennego grafu; liczy się treść.

## Stacja D — rozwiązanie

D1. Jest siedem przesyłek; obecne są cztery identyfikatory J1,J2,J3,J4. Różnych par obiekt-wersja jest pięć: J1-v1, J2-v1, J2-v2, J3-v1, J4-v1. P03 oraz p07 to dodatkowe doręczenia, nie nowe wersje. Liczba zdarzeń w rozumieniu listy identyfikatorów nie jest liczbą zapisów transportowych i nie oznacza niezależnych jednostek obserwacji w szerszej populacji.

D2. Obecność 4/5, nie dotarł J5. Porównywalny E mają J1 i J2; pierwszy jako punkt, drugi jako przedział. Mówimy o dwóch spośród czterech obecnych, nie o trzech, bo wersje J2 nie tworzą nowych obiektów.

D3. Wśród obecnych 2/4=50%, wśród przewidywanych 2/5=40%. Oba odsetki są poprawne jako odpowiedzi na różne pytania. Gdyby nie dopisano mianownika, wartość 50% mogłaby zostać zinterpretowana jako kompletność całego przewidzianego katalogu.

D4. J3: obecny, odczyt lokalny, nieporównywalny na wspólnej osi bez mapowania. J4: obecny, E nieodczytany. J5: nieobecny w katalogu. Zrównanie statusów niszczy informację o tym, czego dokładnie nie wiadomo.

D5. Po p08 przesyłek będzie osiem, par obiekt-wersja sześć, identyfikatorów zdarzeń nadal cztery. Liczba obiektów z porównywalnym E pozostaje dwa. E J2 w nowej wersji jest pojedynczym punktem, lecz zachowujemy historię wcześniejszego przedziału. Nie przypisujemy starej wersji nowej wartości bez śladu zmiany.

D6. Przykład: „Otrzymano 7 przesyłek dla 4 z 5 przewidywanych obiektów, łącznie 5 odrębnych wersji. Brak J5 w katalogu. Dwa obecne obiekty mają E na wspólnej osi: 2/4 obecnych i 2/5 oczekiwanych. Kopie i korekty wlicza się do obiegu odrębnie, nie podwajając liczby obiektów; wnioski ograniczają się do fikcyjnego spisu”. 

## Rubryka

Każdy z sześciu podpunktów na stacji jest wart jeden punkt, razem 24. Pełny punkt za poprawną odpowiedź z uzasadnieniem w zakresie przewidzianym w poleceniu; pół za częściowo poprawne rozumowanie, brak wymaganego mianownika lub jawnego warunku; zero za brak lub sprzeczność. Przy konsekwentnym błędzie arytmetycznym nie odejmować powtórnie za ten sam błąd, jeśli dalszy tok logiczny jest zgodny z przyjętą wartością.

| Stacja | Co szczególnie oceniamy | Informacja zwrotna |
|---|---|---|
| A | znaczenie E, R i I | „Najpierw nazwij rolę czasu”. |
| B | przesunięcie, tempo, kontrolę | „Sprawdź trzeci punkt, nie tylko dopasuj dwa”. |
| C | relacje pewne i niewiadome | „Przedział nie jest punktem, T nie ma osi”. |
| D | jednostkę liczenia i mianownik | „Wersja, przesyłka i obiekt nie są wymienne”. |

Formę graficzną można zastąpić pełnym opisem tekstowym. Nie ocenia się zdolności obsługi urządzenia ani wykonania rzeczywistej czynności. Istotna jest umiejętność weryfikacji założeń i poprawiania zawyżonego wniosku. GIFT i H5P pozostają materiałami dydaktycznymi; nie potwierdzono ich działania na żywej instalacji Moodle.

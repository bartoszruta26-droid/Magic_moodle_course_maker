# 88.1. Medycyna społeczna, zdrowie publiczne i epidemiologia

> Opracowanie praktyczne czteroletniego kursu naturopatii do recenzji merytorycznej. Wszystkie dane liczbowe, jednostki i programy poniżej są syntetyczne. Nie są statystyką żadnej rzeczywistej miejscowości, nie stanowią rekomendacji leczenia ani podstawy decyzji administracyjnych.

## 1. Cele praktyczne

Zdrowie publiczne koncentruje się na zdrowiu populacji, zapobieganiu chorobom, warunkach życia, dostępie do świadczeń i skuteczności działań ochronnych. Medycyna społeczna zwraca uwagę na relację stanu zdrowia z warunkami pracy, mieszkaniem, edukacją, wsparciem społecznym i nierównościami. WHO w raporcie z 2025 r. wskazuje na znaczenie społecznych uwarunkowań nierówności zdrowotnych i działań wykraczających poza sektor medyczny [1].

Uczestnik nauczy się definiować populację, zdarzenie i okres obserwacji, obliczać podstawowe wskaźniki, rozpoznawać błędy mianownika oraz planować i oceniać dostępne działania edukacyjne. Odróżni potrzeby populacji od diagnozy indywidualnej i korelację od ustalonego mechanizmu przyczynowego.

Przygotuj kalkulator, trzy arkusze fikcyjnych danych, mapę dwóch wymyślonych osiedli i kartę programu. Nie zbieraj danych zdrowotnych od uczestników; nie kontaktuj się z placówkami podczas symulacji.

## 2. Pracownia A: wskaźniki epidemiologiczne

| Wskaźnik | Licznik | Mianownik |
|---|---|---|
| Chorobowość punktowa | Wszystkie osoby z cechą w danym momencie | Populacja w tym samym momencie |
| Zapadalność skumulowana | Nowe przypadki w określonym czasie | Osoby narażone na zachorowanie na początku |
| Współczynnik zapadalności oparty na osoboczasie | Nowe przypadki | Suma osoboczasu narażenia |
| Zasięg programu | Osoby, które skorzystały | Osoby uprawnione według definicji programu |

CDC rozróżnia miary zapadalności i chorobowości oraz podkreśla właściwy dobór populacji odniesienia [2]. Definicja przypadku i okres muszą być podane jawnie.

### 2.1. Obliczenia w fikcyjnej gminie

Na początku roku było 1000 mieszkańców, w tym 100 osób z chorobą X. W ciągu roku wystąpiło 45 nowych przypadków wśród początkowo wolnych od choroby; zakładamy w tym zadaniu, że nikogo nie utracono z obserwacji.

1. Chorobowość punktowa na początku roku = 100/1000 = 10%.
2. Zapadalność skumulowana = 45/900 = 5% przez rok. Osoby już chore na początku nie są w tym modelu narażone na pierwsze zachorowanie.
3. W odrębnej kohorcie było 24 nowe przypadki podczas 480 osobolat obserwacji. Współczynnik = 24/480 = 0,05 na osoborok, tj. 5 na 100 osobolat; nie jest to automatycznie 5% ryzyka w ciągu roku.
4. Program profilaktyki objął 180 spośród 300 uprawnionych osób: zasięg 60%. To nie dowodzi 60% redukcji ryzyka choroby.

Nie wnioskuj o chorobowości końcowej bez wiedzy o zgonach, wyzdrowieniach, migracji i innych zmianach. Wykorzystanie danych z wielu rejestrów wymaga deduplikacji osób i jawnej definicji zdarzenia.



### 2.2. 📊 Pracownia niepewności oszacowania: odsetek, liczebność i przedział

**Cel:** rozszerzyć krótką pracownię A 2.1 o odrębną kompetencję, jaką jest czytanie precyzji odsetków w modelu próby losowej. Nie powtarzamy porównań nierówności i standardyzacji (§3), kontroli rejestrów (§6.1–6.3), różnicy zmian (§6.4) ani ćwiczeń części wspólnej. Uczestnik odróżni obserwowany odsetek od niepewności oszacowania, obliczy przedział Wilsona dla skrajnego i nieskrajnego odsetka, rozpozna warunki zastosowania i ograniczenia interpretacji. Wszystkie liczby odnoszą się wyłącznie do fikcyjnych papierowych kart programów bibliotecznych. Nie są danymi medycznymi, żadnym wskaźnikiem ryzyka choroby, zaleceniem klinicznym lub podstawą decyzji o realnym programie. Nie zbieramy danych od ludzi.

#### 1. Teoria: co jest znane, co oszacowane?

Jeżeli w spisie 20 wymyślonych kart osiem spełnia określony warunek, obserwowany odsetek wynosi 8/20 = 0,4, czyli 40%. Jest to fakt o tej kolekcji, pod warunkiem właściwego zliczenia i niezmienionej definicji warunku. Jeżeli te 20 kart jest losową próbką z większej populacji i interesuje nas udział cechy w całej populacji, 0,4 staje się także estymatą punktową nieznanego parametru p. W wielu hipotetycznych powtórzeniach losowania można by otrzymać inne wartości. Model statystyczny pomaga uczciwie opisać część tej niepewności. Nie usuwa jednak błędów klasyfikacji, selekcji lub niejasności tego, co uznano za spełnienie warunku.

CDC w podręczniku epidemiologii odróżnia miarę punktową od przedziałowej i wskazuje, że szerokość przedziału informuje o precyzji oszacowania przy danej metodzie. W tutorialu NCHS dotyczącym rzetelności oszacowań opisano również znaczenie schematu próby, efektywnej liczebności i ograniczenia prostych przedziałów dla proporcji. W naszej pracowni nie wdrażamy zasad publikowania rzeczywistych danych NCHS. Przyjmujemy uproszczony matematyczny model niezależnych prób Bernoullego z tym samym parametrem p. Taki model ma dwa rozłączne wyniki: karta spełnia warunek albo nie. Nie jest wystarczający dla każdej rzeczywistej ankiety, zwłaszcza gdy mamy grupowanie obserwacji, złożone wagi albo zależność wyników.

W modelu klasycznym parametr p jest stały, choć nieznany. Przedział obliczony na podstawie próby zmienia się przy kolejnych losowaniach. Nominalny 95-procentowy przedział ufności ma na celu długookresowe pokrywanie prawdziwego parametru w około 95% powtórzeń procedury, gdy spełniono przyjęte założenia. Konkretna metoda może mieć rzeczywiste pokrycie inne od wartości nominalnej, szczególnie przy małej próbie. Nie interpretujemy klasycznego przedziału po uzyskaniu danych jako 95-procentowego prawdopodobieństwa, że stały parametr znajduje się w jednym obliczonym zakresie. Takie zdanie miesza inne porządki probabilistyczne. Nie jest to także przedział zawierający wyniki 95% kart.

NIST przedstawia przedziały Wilsona i inne metody estymacji proporcji. Korzystamy z zaokrąglonej wartości z = 1,96 dla nominalnego poziomu 95%. Dla x kart z cechą wśród n kart, p̂ = x/n:

- a = 1 + z²/n;
- c = (p̂ + z²/(2n))/a;
- h = z × √(p̂(1 − p̂)/n + z²/(4n²))/a;
- dolny kraniec L = c − h, górny U = c + h.

Wyniki są ułamkami od zera do jednego; do prezentacji procentowej mnożymy je przez 100. Zaokrąglamy dopiero końcowe wyniki. Środek c nie musi być identyczny z p̂, dlatego nie zakładamy symetrii przedziału wokół obserwowanego odsetka. W tych ćwiczeniach wykorzystujemy metodę Wilsona nie dlatego, że jest uniwersalną receptą dla badań populacyjnych, lecz dlatego, że model papierowych prób jest jawnie określony. Nie podajemy klinicznych progów decyzyjnych. Liczba 95% jest własnością konwencji statystycznej, nie medycznym kryterium.

| Wielkość | Pytanie | Nie wynika z niej |
|---|---|---|
| x/n | Jaki udział odnotowano w kolekcji? | Że populacja ma identyczny udział. |
| n | Ile niezależnych jednostek wykorzystano w modelu? | Że próba jest reprezentatywna. |
| L–U | Jaką precyzję ma oszacowanie przy przyjętej metodzie? | Że usunięto systematyczne błędy. |
| Kontekst | Czego dotyczy definicja i dobór jednostek? | Przyczynowość, jeżeli opis badania jej nie uzasadnia. |

```mermaid
flowchart LR
 A["📊 Licznik i mianownik"] --> B["Estymata punktowa"]
 A --> C["Projekt próby i jednostka"]
 C --> D{"Czy model niepewności jest uzasadniony?"}
 D -- "Tak" --> E["Przedział i metoda"]
 D -- "Nie" --> F["Opis obserwacji i ograniczeń"]
 B --> G["Wniosek z granicami"]
 E --> G
 F --> G
```

**Tekst alternatywny:** sprawdź licznik, mianownik oraz projekt próby. Oblicz odsetek opisowy. Jeżeli model niepewności ma określone uzasadnienie, wyznacz przedział z podaniem metody. Jeśli nie, pozostań przy opisie obserwacji i ograniczeń. W obu przypadkach końcowy wniosek musi zachować zakres danych i nie może przypisywać samej precyzji znaczenia przyczynowego.

#### 2. Praktyka — cztery rozwiązane stanowiska

**Stanowisko I. Identyczny odsetek i różna liczebność.** W dwóch niezależnych, w pełni fikcyjnych próbach kartek A i B badamy, czy karta zawiera uzgodnioną etykietę. W modelu próby A jest 20 kart, z których osiem ma etykietę. W B jest 200 kart, z których 80 ma etykietę. Zakładamy na potrzeby rachunku prosty niezależny dobór z odpowiednich populacji modelowych. Najpierw porównaj odsetki, następnie przedziały Wilsona i ich szerokość. Wskaż, czy równość odsetków oznacza również równość precyzji.

| Próba | x | n | p̂ | Przedział nominalny 95%, Wilson |
|---|---:|---:|---:|---|
| A | 8 | 20 | 40% | 21,88–61,34% |
| B | 80 | 200 | 40% | 33,46–46,92% |

**Rozwiązanie krok po kroku.** Dla A p̂ = 8/20 = 0,4. Podstawiamy z² ≈ 3,8416, a = 1,19208. Środek c wynosi około 0,4161, półszerokość h ≈ 0,1973. Dolny kraniec 0,2188, górny 0,6134. Dla B p̂ również wynosi 0,4, lecz a ≈ 1,019208, c ≈ 0,4019, h ≈ 0,06728. Krańce wynoszą około 0,3346 i 0,4692. Szerokość A to 39,46 punktu procentowego, B około 13,46 punktu procentowego. Nie odejmujemy krańców w procentach względnych; różnica dwóch wartości procentowych jest wyrażana w punktach procentowych.

Wniosek brzmi: obie próby mają identyczny udział obserwowany, ale w założonym modelu większa próba zapewnia węższy przedział. Nie potwierdza to idealnej reprezentatywności B. Gdyby B została zebrana z jednego zamkniętego podzbioru, model mógłby nie opisywać populacji, którą chcemy poznać. W raporcie kameralnego projektu liczbowy wynik można zatem opisać jako odsetek i precyzję w wyznaczonym modelu. Niedopuszczalne byłoby ogłoszenie, że A i B mają na pewno identyczny parametr populacyjny, albo że wynik B jest koniecznie bardziej prawdziwy. Równe estymaty nie są dowodem dokładnej równości nieznanych parametrów.

**Stanowisko II. Zero obserwacji, nie zero możliwości.** Próba C ma 20 kart. Żadna nie spełnia abstrakcyjnego warunku E. Nie dotyczy to choroby, działania niepożądanego ani bezpieczeństwa preparatu. Fikcyjna instrukcja redaktora brzmi: „Skoro nie było kart E, to parametr prawdziwy wynosi dokładnie zero; nie potrzeba żadnego przedziału”. Oceniający ma sprawdzić, czy chodzi o opis tej kolekcji, czy wnioskowanie o większej populacji.

**Rozwiązanie.** Odsetek obserwowany wynosi 0/20 = 0%. To poprawna informacja o zliczonej próbie. Jeżeli jednak opracowujemy estymację modelowego parametru p, przedział Wilsona dla x = 0 i n = 20 wynosi w przybliżeniu od 0 do 16,11%. W rachunku c = z²/(2n)/(1+z²/n) ≈ 0,08057. Półszerokość h przy p̂ = 0 także wynosi około 0,08057. Zatem L = 0, U ≈ 0,16113. Niewielka ujemna wartość na skutek zaokrąglania maszynowego nie jest ujemnym udziałem; w dokładnej algebrze dolny kraniec jest zerem. Nie obcinamy dowolnego niepoprawnego przedziału tak, aby sprawiał wrażenie poprawnego. Wiemy, jaki wzór był stosowany.

Dla ilustracji popularny uproszczony przedział p̂ ± z√(p̂(1−p̂)/n) dawałby w tym skrajnym przypadku dwa zera, ponieważ podstawia się za parametr obserwowaną wartość zero. To pokazuje ograniczenie takiego przybliżenia, a nie dokładne poznanie parametru. Nie mylimy przedziału Wilsona z przedziałem wynikającym z braku odpowiedzi: tutaj wszystkie karty zostały odczytane w modelu próby. Wniosek modelowy powinien mówić „Nie zaobserwowano cechy w 20 kartach; przy zadanym uproszczonym modelu losowania nominalny przedział Wilsona wynosi 0–16,11%”. Nie podajemy tego jako miernika bezpieczeństwa jakiegokolwiek rzeczywistego działania. Brak kart E w tej próbie nie ustanawia braku cechy w większej populacji.

**Stanowisko III. Pełny spis i próba wygodna.** Fikcyjna kolekcja P składa się dokładnie ze 100 kart. Odczytano wszystkie; 40 spełnia określony warunek. Kolekcja Q jest dużo większa, ale redaktor wziął wyłącznie pierwsze 100 wygodnie dostępnych kart; także 40 spełnia warunek. Chcemy osobno opisać udział w odczytanych kartach i ewentualny udział w całej kolekcji. W zadaniu nie zakładamy losowości Q. Nie ma informacji o innych kartach Q.

| Zbiór | Znany mianownik odczytu | Dobór | Co można opisać |
|---|---:|---|---|
| P | 100 | pełny spis całej zdefiniowanej kolekcji | 40% w tej kolekcji |
| Q | 100 | wygodny podzbiór | 40% w odczytanym podzbiorze |

**Rozwiązanie.** Dla P przedmiotem pytania jest zamknięta kolekcja 100 znanych kart. Jeżeli wszystkie sklasyfikowano bez błędu, nie ma niepewności z losowania w odniesieniu do udziału tych konkretnych stu kart. Nadal mogą istnieć inne błędy, np. niejednoznaczność definicji warunku. Dla Q obserwowany udział w próbie wynosi 40%, lecz nie wiadomo, w jakim stopniu wygodny podzbiór reprezentuje całą kolekcję. Sam fakt, że matematycznie możemy włożyć 40 i 100 do wzoru Wilsona, nie czyni wyniku uzasadnionym w odniesieniu do celu badania. Nie zakładamy niezależnego doboru, gdy opis go nie potwierdza.

Wyobraźmy sobie, że nieodczytane karty Q są przechowywane w odrębnej części katalogu. Z samej treści zadania nie wynika kierunek różnicy udziału w tej części. Nie dopisujemy, że nieodczytane karty wszystkie spełniają albo nie spełniają warunku, jeśli nie określono ich liczby. Można natomiast odnotować sposób doboru i ograniczyć wniosek do opisanej części. Raport powinien zawierać zdanie „W P pełny spis wykazał udział 40%; w Q ten sam udział dotyczy dogodnego podzbioru 100 odczytanych kart. Brakuje przesłanek do estymacji odsetka dla całej kolekcji Q”. Właściwe pytanie do dalszego planowania dotyczy projektu próby, nie magicznego wyboru innego wzoru. Większy n nie rozwiązuje samodzielnie problemu niereprezentatywnego doboru.

**Stanowisko IV. Dwa przedziały i różnica odsetków.** W dwóch niezależnych abstrakcyjnych próbach D i E zebrano po 50 kart, z których odpowiednio 20 i 30 spełnia warunek. Przyjmujemy ten sam sposób doboru i tę samą definicję. Odsetki wynoszą 40% i 60%; różnica E−D wynosi 20 punktów procentowych. D ma nominalny przedział Wilsona 27,61–53,82%, E 46,18–72,39%. Zakresy częściowo się nakładają. Pytanie redaktora: czy to oznacza, że parametry są na pewno równe?

**Rozwiązanie.** Nie. Każdy przedział dotyczy odrębnego parametru proporcji. Samo stwierdzenie, że przedziały się nakładają, nie jest formalnym testem równości i nie jest przedziałem dla różnicy. Ich proste odejmowanie nie jest automatycznie prawidłowym przedziałem różnicy z określonym poziomem ufności. Chcąc oszacować precyzję różnicy, trzeba dobrać metodę odpowiadającą strukturze danych i pytaniu. Jeżeli próby byłyby sparowane, konieczna byłaby wiedza o zależności porównywanych wyników. Konstrukcja przedziału dla różnicy jest więc innym zadaniem niż odczyt dwóch przedziałów marginalnych.

W naszym ćwiczeniu nie wykonujemy pełnego wnioskowania porównawczego. Właściwy wynik to „W próbach D i E odnotowano 40% i 60%; różnica obserwowana wynosi 20 punktów procentowych. Odrębne przedziały Wilsona częściowo się pokrywają. Nie obliczono przedziału dla samej różnicy”. Nie twierdzimy, że brak odrębnego wnioskowania oznacza brak różnicy, ani że obserwowane 20 punktów procentowych dowodzi przyczyny. Zestawienie ma charakter statystyczny i dokumentacyjny. Wnioski o skutkach realnych programów wymagałyby odpowiedniego projektu oraz kwalifikacji badawczych, których nie zastępuje niniejsze ćwiczenie.

#### 3. Zadania samodzielne, klucz i rubryka

1. Próby F i G zawierają 16/40 oraz 160/400 kart z cechą umowną. Oblicz odsetki i porównaj przedziały Wilsona. Czy węższy przedział dowodzi braku błędów doboru?
2. W 20 kartach nie znaleziono żadnej cechy. Rozróżnij odsetek zaobserwowany i zakres w modelu Wilsona. Wyjaśnij, dlaczego w modelu nie przyjmujemy dwóch zer jako przedziału ufności.
3. Porównaj pełny spis 100 kart z wygodnym podzbiorem 100 kart. W obu 40 spełnia warunek. Sformułuj dwa wnioski o odpowiednich zbiorach oraz jedno ograniczenie.
4. Dwa przedziały oszacowań częściowo się pokrywają. Czy jest to test równości? Wskaż potrzebne dodatkowe pytanie o strukturę danych.

**Klucz:** 1. 40% w obu; F 26,35–55,40%, G 35,32–44,87%. Przy tym samym modelu G ma węższy przedział; nie dowodzi to braku błędów doboru. 2. Zaobserwowano 0%; przy modelu próby nominalny Wilson 0–16,11%. Skrajny odsetek ma niepewność oszacowania mimo zerowej liczby zaobserwowanych kart. 3. Dla pełnego spisu 40% w całej zamkniętej kolekcji, dla wygodnego podzbioru 40% w odczytanej części. Nie ma podstaw do przeniesienia wyniku podzbioru na całość. 4. Nie; należy sprecyzować, czy pytanie dotyczy różnicy parametrów oraz czy próby są niezależne, sparowane czy jeszcze inaczej powiązane.

Rubryka: 3 pkt za każde zadanie (poprawna jednostka, obliczenie lub interpretacja, granica wnioskowania), maksymalnie 12. Nie ocenia się osób ani rzeczywistych populacji. Wymaga korekty mylenie precyzji z reprezentatywnością, interpretowanie zakresu jako rozkładu wyników osób albo twierdzenie o zerowym ryzyku na podstawie modelowej próby z zerowym licznikiem.

#### 4. Interaktywna pracownia H5P

[Mapa niepewności odsetków](h5p/88_1_mapa_niepewnosci_odsetkow.h5p) — pakiet do pilotażu, cztery punkty odkrywania, cztery ręcznie przełączane plansze: próby 20 i 200, zero obserwacji, pełny spis i wygoda, dwa przedziały. Autorski dodatkowy GIF czterostanowy bez pętli. Trzy pytania z feedbackiem oraz pełna alternatywa tekstowa. Animacja nie jest potrzebna do zaliczenia; można korzystać z tabel i rozwiązań powyżej. Nie potwierdzono importu lub działania w Moodle.

#### 5. Źródła i materiały międzynarodowe

- NIST, [Confidence intervals for a binomial proportion](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm), EN – metoda Wilsona, ograniczenia prostych przybliżeń.
- CDC, [Principles of Epidemiology, Lesson 2 Section 7](https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson2/section7.html), EN – oszacowania punktowe i przedziałowe.
- NCHS/CDC, [NHANES Reliability of Estimates](https://wwwn.cdc.gov/nchs/NHANES/tutorials/ReliabilityOfEstimates.aspx), EN – uwarunkowania złożonych prób, nie instrukcja stosowania realnych progów.

| Publiczny materiał | Autor, data i język | Pytanie |
|---|---|---|
| [Estatística – Aula 24](https://www.youtube.com/watch?v=08wNJSnUx4o) | UNIVESP, André Leme Fleury, 30.03.2015, opis PT, Brazylia | Jak rozpoznać proporcję próby i parametr? |
| [AP Statistics: Confidence Intervals for Proportions](https://www.youtube.com/watch?v=Vwv5M-CV3C8) | Michael Porinchak, 03.02.2016, opis EN | Sprawdź jawność modelu i metody. |
| [Intervalo de confianza para la proporción](https://www.youtube.com/watch?v=pJnR4tETl0M) | Universitaty, 30.12.2023, opis ES, region niepotwierdzony | Porównaj sposób opisu oszacowania oraz przedziału. |

Sprawdzono publicznie dostępne opisy 26.12.2026, bez odtwarzania i bez potwierdzania licencji do kopiowania. Nie kopiujemy filmów ani grafik, pakiet zawiera własne schematy kart. Materiał do recenzji statystycznej i dydaktycznej; brak importu Moodle.


## 3. Pracownia B: nierówności i interpretacja porównań

W fikcyjnych osiedlach przeprowadzono identyczne badanie pod kątem udziału w programie. Wyniki rozdzielono według wieku, aby sprawdzić, czy porównanie surowych odsetków jest wystarczające.

| Grupa | Osiedle A uczestnicy/uprawnieni | Osiedle B uczestnicy/uprawnieni |
|---|---:|---:|
| Młodsi | 80/100 = 80% | 40/50 = 80% |
| Starsi | 40/100 = 40% | 60/150 = 40% |
| Razem | 120/200 = 60% | 100/200 = 50% |

Surowa różnica wynosi 10 punktów procentowych. W każdej z grup wieku udział jest jednak identyczny. Wspólna umowna populacja standardowa z równym udziałem młodszych i starszych daje obu osiedlom wynik 0,5 × 80% + 0,5 × 40% = 60%.

To ilustracja, jak struktura wieku wpływa na porównanie. Nie oznacza, że wiek wyjaśnia wszystkie nierówności w rzeczywistym świecie. Potrzebne są dane o dostępności komunikacji, godzinach otwarcia, kosztach, barierach językowych i innych okolicznościach. Nie opisuj mniejszego udziału jako braku odpowiedzialności mieszkańców.

| Bariera | Możliwa odpowiedź organizacyjna | Miernik realizacji |
|---|---|---|
| Odległość | Punkt edukacyjny dostępny bliżej domu | Liczba miejsc i dostępnych terminów |
| Praca zmianowa | Terminy w różnych godzinach | Udział w każdej puli godzinowej |
| Bariera wzroku lub słuchu | Dostępne formaty i dostosowania | Ocena dostępności materiałów |
| Brak Internetu | Równoważna forma papierowa lub telefoniczna | Dostępność form alternatywnych |

## 4. Pracownia C: lokalny program zdrowia publicznego

Zaprojektuj fikcyjne działanie zwiększające dostęp do informacji o profilaktyce chorób przewlekłych, kierowane do dorosłych. Nie proponuj samodzielnego rozpoznawania chorób ani wykonywania badań. Ustal populację, uzgodnionych wykonawców, dostępność materiału i sposób oceny. Zgodnie z zasadami epidemiologii najpierw określa się przypadek/zdarzenie, a dopiero potem liczy i porównuje dane [3].

```mermaid
flowchart TD
 A["Określenie populacji i potrzeby"] --> B["Dane i ich ograniczenia"]
 B --> C["Bariery oraz konsultacja z właściwymi podmiotami"]
 C --> D["Plan dostępnego działania edukacyjnego"]
 D --> E["Mierniki realizacji i bezpieczeństwa"]
 E --> F["Ocena i poprawa programu"]
```

Opis alternatywny: od określenia populacji i wiarygodnych danych przechodzi się do odpowiedzi na bariery, następnie do oceny działania i wprowadzenia poprawek.

Karta programu: cel, populacja, definicja udziału, metoda rekrutacji, dostępność, wykonawca, termin oceny, wskaźnik procesu, wskaźnik efektu, ograniczenia. Wskaźniki procesu (liczba spotkań, zasięg) nie są równoznaczne ze wskaźnikami rezultatu zdrowotnego. Ocena efektu zdrowotnego wymaga odpowiedniego projektu badania, okresu obserwacji i uwzględnienia czynników zakłócających.

## 5. Sześć scenariuszy

| Przypadek | Problem | Oczekiwana odpowiedź |
|---|---|---|
| A | Ośrodek liczy 80 wizyt jako 80 osób | Zweryfikować unikatowe osoby, nie utożsamiać wizyt z uczestnikami. |
| B | Dwie miejscowości mają po 20 przypadków, populacje 2000 i 8000 | Uwzględnić mianownik: 1% i 0,25% przy zgodnym okresie i definicji. |
| C | Wskaźnik rośnie po zwiększeniu liczby badań | Rozważyć zmianę wykrywalności, nie uznawać automatycznie wzrostu ryzyka. |
| D | Program dociera głównie do osób z dostępem do Internetu | Wprowadzić równoważne alternatywy i mierzyć bariery. |
| E | Raport przedstawia korelację między udziałem w programie a zdrowiem | Nie wnioskować o przyczynowości bez odpowiedniej kontroli zakłóceń. |
| F | Tabela zawiera jedną osobę w małej grupie i dokładny adres | Wstrzymać udostępnianie, zastosować właściwe reguły poufności i agregacji. |

Przy nadzorze zakażeń korzystaj z oficjalnych źródeł takich jak ECDC i NIZP PZH–PIB [4,5]. Nie rozpowszechniaj informacji o konkretnych osobach ani nie twórz nieautoryzowanego rejestru. Dane z różnych okresów i systemów raportowania mogą być nieporównywalne.

## 6. Kontrola kompetencji

Kluczowe pytania: czy chorobowość obejmuje istniejące przypadki? **Tak.** Czy zapadalność skumulowana uwzględnia osoby już chore jako osoby narażone na pierwsze zachorowanie? **Nie.** Czy 5 na 100 osobolat bez dalszych założeń to 5% ryzyka? **Nie.** Czy różnica surowych wskaźników zawsze wynika z działania programu? **Nie.** Czy zasięg programu dowodzi jego skuteczności klinicznej? **Nie.**

Ocena: poprawność definicji 4 pkt, obliczenia 4 pkt, porównywalność 4 pkt, plan programu 4 pkt, poufność i interpretacja 4 pkt. Zaliczenie 16/20, bez błędu krytycznego (ujawnienie wrażliwych danych, błędne przedstawienie fikcyjnej statystyki jako rzeczywistej, wnioskowanie o diagnozie indywidualnej z danych populacyjnych). Wynik dotyczy edukacji, nie kompetencji organu zdrowia publicznego.

## 6.1. Pracownia D: ocena jakości rekrutacji i rejestru programu

W fikcyjnym przedsięwzięciu Błękitne Osiedle zorganizowano warsztaty dostępności informacji zdrowotnej. Celem nie jest pomiar indywidualnego stanu zdrowia ani diagnozowanie mieszkańców. Zadaniem kursanta jest analiza, czy dane pozwalają opisać dostęp do programu i jego realizację. W ocenie programów CDC [6] podkreśla potrzebę wcześniejszego określania pytań, źródeł informacji i zasad oceny. Na tej podstawie przygotowujemy kartę audytu, która nie wymaga danych osobowych ani kontaktu z rzeczywistymi uczestnikami.

### Rozróżnij jednostkę obserwacji

| Rodzaj wpisu | Co policzono? | Możliwe zastosowanie |
|---|---|---|
| 240 zaproszeń | Wysłane zaproszenia | Praca organizacyjna; nie liczba unikatowych zaproszonych osób bez deduplikacji |
| 180 identyfikatorów w modelowym rejestrze zaproszonych | Unikatowe fikcyjne osoby według przyjętej definicji | Mianownik dla udziału wśród zaproszonych |
| 144 obecności | Odnotowane wizyty na warsztatach | Obciążenie organizacyjne; nie liczba osób |
| 96 uczestników | Unikatowe fikcyjne osoby obecne co najmniej raz | Licznik zasięgu wśród zaproszonych |
| 72 ankiety | Otrzymane formularze, jeden na uczestnika | Podzbiór uczestników, jeżeli powiązanie jest poprawne |

Oblicz udział wśród zaproszonych: 96/180 = 53,3% w przybliżeniu. Średnia liczba obecności na osobę uczestniczącą to 144/96 = 1,5. Nie dodawaj liczby zaproszeń i obecności jako liczby osób. Jeżeli populacja docelowa liczy 300 mieszkańców, a wszystkie 96 osób należy do tej populacji, jej osiągnięty zasięg wynosi 96/300 = 32%, czyli odpowiada innemu pytaniu niż udział wśród zaproszonych. Zapisz warunki, które muszą być spełnione, aby liczniki i mianowniki odpowiadały tej interpretacji. Jeżeli identyfikatory nie są porównywalne między rejestrami, obliczenie za pomocą tych liczb może być arytmetycznie wykonalne, lecz nie jest jeszcze wiarygodnym wskaźnikiem.

### Zmiana procesu a zmiana wyniku

Prowadzący przekazuje drugi raport. W poprzednim miesiącu dostępnych było 10 terminów, a w obecnym 20. Liczba unikatowych uczestników wzrosła z 48 do 72, czyli o 24 osoby (50% względem 48). Jednocześnie liczba uprawnionych wzrosła z 120 do 240. W każdym miesiącu zasięg wyniósł odpowiednio 40% i 30%. Zwiększenie liczby terminów i osób nie jest więc równoznaczne ze zwiększeniem odsetka populacji objętej programem. Wyjaśnij różnicę między wzrostem liczby a zmianą odsetka. Nie wnioskuj, że samo zwiększenie liczby terminów było przyczyną spadku odsetka: zmieniła się też liczebność populacji. Możliwe jest ponadto, że skład grup, sposób zaproszenia lub definicja uczestnictwa różniły się między miesiącami. Wymaga to odrębnego sprawdzenia.

W notatce do fikcyjnego kierownika programu użyj trzech zdań: pierwsze o wykonaniu działania, drugie o wynikach, trzecie o ograniczeniu. Przykład: „Zwiększono liczbę dostępnych terminów. Liczba uczestników wzrosła, ale zasięg względem większej populacji uprawnionych spadł o 10 punktów procentowych. Porównywalność grup i przyczyny zmiany pozostają do ustalenia.” Nie przedstawiaj wniosku jako dowodu wpływu na zachorowalność lub śmiertelność.

## 6.2. Pracownia E: sześć niezależnych kontroli przed publikacją tabeli

| Karta | Problem modelowy | Oczekiwana korekta |
|---|---|---|
| E1 | Uczestnika zapisano dwukrotnie pod różną formą identyfikatora | Ustalić definicję jednostki i poprawność powiązania; nie usuwać arbitralnie danych. |
| E2 | Mianownik łączy dwie populacje z różnych okresów | Uzgodnić okres i definicję uprawnionego. |
| E3 | Zliczono wyłącznie formularze wrócone z Internetu | Ustalić dostępność innych formatów i wpływ braku odpowiedzi. |
| E4 | Program dociera głównie do osób już korzystających ze wsparcia | Zauważyć selekcję, nie przedstawiać grupy jako reprezentatywnej. |
| E5 | Dwa miejsca raportują definicje udziału niejednakowo | Ujednolicić definicje albo przedstawić wyniki w odrębnych tabelach. |
| E6 | Wiersz ma tak małą liczebność, że możliwa jest identyfikacja osoby | Wstrzymać publikację; zastosować uzgodnione zasady poufności i oceny ryzyka identyfikacji. |

W E1 kursant nie pracuje na rzeczywistych identyfikatorach. Dwa podobne wpisy mogą należeć do dwóch różnych osób; automatyczna deduplikacja wymaga wcześniejszej walidacji. W E6 nie stosujemy jednego wymyślonego progu liczebności jako uniwersalnej gwarancji anonimowości. Nawet większa grupa może pozwolić na identyfikację przez połączenie z innymi danymi, dlatego decyzja o udostępnieniu wymaga kompetentnej oceny i zgodności z regułami ochrony danych.

**Weryfikacja źródła:** zapoznaj się z [CDC Framework: Gather Credible Evidence](https://www.cdc.gov/evaluation/php/evaluation-framework-action-guide/step-4-gather-credible-evidence.html), EN, i wskazówkami dotyczącymi doboru źródeł odpowiednich do pytań ewaluacyjnych. Narzędzie służy analizie konstrukcji badania, nie zastępuje wymogów prawnych ani lokalnych zasad. Wybierz jedno pytanie z E1–E6 i zapisz, jaka odpowiedź mogłaby wpłynąć na organizację programu. W ocenie kursanta liczy się rozróżnienie liczników, ograniczeń i ostrożności w komunikowaniu wyników.

[H5P: mapa wskaźników programu](h5p/88_1_mapa_wskaznikow.h5p) łączy klikalną infografikę, cztery etapy i trzy pytania wraz z informacją zwrotną. Alternatywa tekstowa: jednostka, licznik, mianownik, wniosek. Autorska animacja przedstawia porządek analizy, nie dane rzeczywiste. Pakiet wymaga testu działania w Moodle.

## 6.3. Pracownia F: różnica między raportem nadzoru a rzeczywistą częstością zdarzenia

W publicznej informacji o zdrowiu można spotkać liczbę zgłoszeń za okres, liczbę osób z rozpoznaniem, liczbę wykonanych badań i liczbę zdarzeń odnotowanych w systemie. To różne wielkości. [CDC, Field Epidemiology Manual – Describing Epidemiologic Data](https://www.cdc.gov/field-epi-manual/php/chapters/describing-epi-data.html) [7] omawia opis danych według czasu, miejsca i osób, a także porównywanie obserwowanych wzorców z odpowiednim odniesieniem. Warto zauważyć, że zmiana liczby zgłoszeń może wynikać z różnych mechanizmów: rzeczywistej zmiany liczby zdarzeń, dostępności badań, kryteriów rozpoznania, szybkości zgłaszania albo zmian organizacyjnych. Żaden z tych mechanizmów nie jest automatycznie potwierdzony samą zmianą liczby w tabeli.

### Fikcyjne dane z dwóch okresów

| Wielkość | Okres A | Okres B |
|---|---:|---:|
| Unikatowe osoby, u których wykonano badanie | 200 | 400 |
| Osoby z odnotowanym wynikiem dodatnim | 20 | 30 |
| Populacja docelowa | 1000 | 1000 |

Zakładamy wyłącznie na potrzeby rachunku, że w każdym okresie liczniki należą do odpowiadających im mianowników i wynik dodatni dotyczy tej samej definicji. Odsetek wyników dodatnich wśród zbadanych wyniósł 20/200 = 10% oraz 30/400 = 7,5%. Liczba osób z dodatnim wynikiem wzrosła o dziesięć, czyli 50% względem okresu A. Udział zbadanych w populacji docelowej wzrósł z 20% do 40%. Nie znamy częstości danego zdarzenia wśród wszystkich mieszkańców, ponieważ nie ma wyników dla niezbadanych. Nie nazywamy proporcji 30/1000 pełną chorobowością ani zapadalnością bez dodatkowych informacji.

Porównanie wskaźników wymaga też określenia, czy chodzi o pierwsze rozpoznania, wszystkie wyniki w danym okresie czy osoby z już wcześniej rozpoznanym stanem. Do zapadalności skumulowanej potrzebujemy właściwej populacji narażonej na nowe zdarzenie, a nie liczby wszystkich badań. W modelu pewne liczby mogą być arytmetycznie obliczalne, choć pytanie epidemiologiczne nie zostało jeszcze rozstrzygnięte. Prowadzący prosi o dwa zdania: jedno opisuje to, co naprawdę widać w danych, drugie wskazuje, czego nie wiadomo.

### Karty opóźnionych i skorygowanych zgłoszeń

1. **N1:** raport tygodniowy sporządzono w poniedziałek, następnie otrzymano zaległe zgłoszenie dotyczące wcześniejszego tygodnia. Odróżnij datę zdarzenia, datę zgłoszenia i datę aktualizacji wykresu.
2. **N2:** dwa źródła dotyczą tej samej fikcyjnej osoby, lecz jedno zawiera wynik potwierdzony, drugie status wstępny. Nie zliczaj automatycznie dwóch osób; wyjaśnij zgodność rejestrów i aktualny status.
3. **N3:** w raporcie jednej jednostki pojawia się brak danych. Nie wpisuj zera i nie informuj, że nie było zdarzeń.
4. **N4:** zmieniono definicję przypadku w połowie okresu. Przed porównaniem sprawdź, czy da się zastosować zgodną definicję dla obu części; jeśli nie, oznacz zmianę.
5. **N5:** liczba zgłoszeń rośnie, ale wzrosła również liczba badań. Opisz oba fakty i brak podstaw do jednoznacznego wyjaśnienia.
6. **N6:** karta zawiera małą podgrupę z szczegółowymi informacjami. Nie publikuj tabeli bez właściwej oceny ryzyka identyfikacji i odpowiedniej podstawy.

Uczestnik może wykonać zadanie bez dostępu do realnego rejestru. W każdej karcie zapisuje jednostkę obserwacji, daty wymagające ustalenia, stan potwierdzenia oraz granicę wniosku. Nie tworzy rejestru przypadków choroby ani nie rekomenduje działań administracyjnych wobec osób. Zgłoszenie rzeczywistego zagrożenia podlega odpowiednim procedurom właściwych organów.

## 6.4. Pracownia G: porównanie wyniku przed i po programie

[CDC Framework, krok 3](https://www.cdc.gov/evaluation/php/evaluation-framework-action-guide/step-3-focus-the-evaluation-questions-and-design.html) [8] rozdziela pytanie o osiągnięcie oczekiwanego wyniku od pytania o wpływ programu na ten wynik. W drugim przypadku należy rozważyć, co mogłoby się wydarzyć bez działania. Bez odpowiedniego porównania trudno odróżnić wkład programu od trendów, zmian warunków społecznych i innych działań. W pracowni nie projektuje się rzeczywistych badań na mieszkańcach i nie ogranicza dostępu do usług. Analiza dotyczy syntetycznej tabeli, a nie rekomendacji prowadzenia programu w określonym mieście.

W dwóch fikcyjnych obszarach badano udział w określonej aktywności edukacyjnej. Definicja uczestnictwa i liczba uprawnionych osób są w tym ćwiczeniu identyczne w obu terminach. Przyjmujemy, że obliczamy odsetki w dwóch przekrojach populacji, nie śledzimy indywidualnie tych samych uczestników.

| Obszar | Przed | Po | Zmiana |
|---|---:|---:|---:|
| A, gdzie rozpoczęto program | 40/100 = 40% | 60/100 = 60% | +20 p.p. |
| B, bez programu w okresie modelowym | 30/100 = 30% | 45/100 = 45% | +15 p.p. |

Zmiana odsetka w A wynosi 20 punktów procentowych. W B wynosi 15 punktów procentowych. Różnica tych zmian wynosi +5 punktów procentowych. Nie wystarczy jednak wykonać odejmowania, aby otrzymać wiarygodne oszacowanie efektu przyczynowego. Trzeba sprawdzić, czy obszary przed rozpoczęciem działania miały porównywalne tendencje, czy w ich składzie nie zaszły inne zmiany, czy nie zmieniły się sposoby zbierania danych oraz czy program nie wpływał także na obszar porównawczy. W modelu nie ma wcześniejszych serii pozwalających to ocenić. Wynik jest więc opisem różnicy zmian, a nie dowodem, że program spowodował wzrost o pięć punktów procentowych.

### Projekt krótkiej informacji dla odbiorcy

Kursant pisze trzy zdania przeznaczone dla fikcyjnego organizatora. Pierwsze zawiera obie zmiany wraz z mianownikami. Drugie wskazuje różnicę zmian. Trzecie rozdziela wniosek opisowy od pytania o przyczynę i podaje jedno potrzebne dodatkowe źródło. Nie posługuje się miarą uczestnictwa jako zastępczym dowodem poprawy zdrowia. W razie braku porównywalnych danych zamiast pozornej pewności zapisuje potrzebę dalszej ewaluacji. Nie etykietuje społeczności, która uzyskała niższy wskaźnik.

Na zakończenie uczestnik wybiera dwa działania organizacyjne z wcześniejszych pracowni i przyporządkowuje im odrębne, mierzalne rezultaty procesu. Może to być dostępność informacji w dwóch formatach i liczba potwierdzonych terminów. Następnie określa, jakie pytanie wykracza poza dane procesowe, na przykład czy nastąpiła rzeczywista zmiana częstości choroby. Prowadzący ocenia zgodność definicji, arytmetykę, poszanowanie prywatności oraz ostrożność wnioskowania. Nie ocenia populacji na podstawie fikcyjnego wyniku.

W projekcie notatki odnotuj również, czy zmienił się sposób dostępu do programu, na przykład czy dodano alternatywną formę dla osób bez Internetu. Zmiana taka może mieć znaczenie dla zasięgu, ale sama nie określa skuteczności zdrowotnej. Jeśli nie znasz przyczyn nieudziału, nie przypisuj wszystkim jednego motywu. Zaproponuj przyszłe, dostępne i dobrowolne badanie potrzeb prowadzone przez właściwe osoby, bez zbierania rzeczywistych danych w ramach kursu.

## 7. Bibliografia

1. World Health Organization. World report on social determinants of health equity. Geneva: WHO; 2025. [Raport](https://www.who.int/publications/i/item/9789240107588).
2. CDC. Principles of Epidemiology in Public Health Practice. Lesson 3, section 2. [Miary częstości](https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson3/section2.html).
3. CDC. Principles of Epidemiology in Public Health Practice. Lesson 1, section 5. [Podejście epidemiologiczne](https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson1/section5.html).
4. European Centre for Disease Prevention and Control. What we do. [Nadzór i zdrowie publiczne](https://www.ecdc.europa.eu/en/about-us/what-we-do).
5. NIZP PZH–PIB. Gdzie można sprawdzić dane epidemiologiczne o chorobach zakaźnych? [Źródła danych](https://szczepienia.pzh.gov.pl/faq/gdzie-mozna-sprawdzic-dane-epidemiologiczne-o-chorobach-zakaznych/).

6. Centers for Disease Control and Prevention. [CDC Program Evaluation Framework, 2024](https://www.cdc.gov/mmwr/volumes/73/rr/rr7306a1.htm), MMWR 2024;73(RR-6). EN, sprawdzono 26.12.2026.

7. CDC. Field Epidemiology Manual: Describing Epidemiologic Data. https://www.cdc.gov/field-epi-manual/php/chapters/describing-epi-data.html, EN.
8. CDC. Step 3 – Focus the Evaluation Questions and Design. https://www.cdc.gov/evaluation/php/evaluation-framework-action-guide/step-3-focus-the-evaluation-questions-and-design.html, EN. Źródła 7–8 odczytano 26.12.2026.

Źródła 1–5 sprawdzono 24.12.2026. Przed publikacją wymagana recenzja merytoryczna i próba importu Moodle. Następny moduł: 89. Medycyna duchowa, antropologia chrześcijańska i duszpasterstwo zdrowia.

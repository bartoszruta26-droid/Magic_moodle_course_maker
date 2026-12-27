# 93.1 – Czas trwania i pozostały czas: od średniej do rozkładu fikcyjnych kart

⏳ **Nieoceniane ćwiczenie formujące**, semestr VII czteroletniego kursu. Cel: rozumienie różnicy pomiędzy średnim czasem trwania, medianą, odsetkiem elementów nadal obecnych i dalszym czasem trwania przy określonym warunku. Jest to arytmetyczny warsztat na wymyślonych kartach archiwum, bez danych osób, zdrowia, zgonów, wieku, badań, progów, procedur, terapii lub zaleceń stylu życia. Jednostka K jest umownym krokiem tabeli, a nie rokiem, dniem, długością życia ani przewidywaniem biologicznym. Nie używamy tablic do ustalania długości życia ani rokowania konkretnej osoby.

## Teoria: średnia zależy od tego, kogo obejmuje

Główny Urząd Statystyczny w [słowniku pojęć – przeciętne dalsze trwanie życia osób w wieku x lat](https://stat.gov.pl/metainformacje/slownik-pojec/pojecia-stosowane-w-statystyce-publicznej/375%2Cpojecie.html) opisuje ten wskaźnik jako średnią liczbę lat pozostałych przy założeniu umieralności z okresu, dla którego opracowano tablice. W [Baza Demografia: Trwanie życia](https://demografia.stat.gov.pl/bazademografia/TrwanieZycia.aspx) GUS wyjaśnia, że w tablicach występuje wiele powiązanych funkcji, m.in. liczby dożywających oraz warunkowe prawdopodobieństwa. W [CDC/NCHS Life Expectancy](https://www.cdc.gov/nchs/nvss/life-expectancy.htm) rozróżnia się tablice okresowe i inne perspektywy demograficzne. Wskaźniki populacyjne nie są obietnicami długości życia jednostki ani wynikiem pomiaru konkretnego człowieka.

W poprzednim zakresie kursu porównywano różne miary długości życia i jego jakości. Tutaj odrębny cel to uchwycenie mechanizmu warunkowania w prostym modelu: liczba elementów dostępnych w danym kroku określa, które elementy wchodzą do średniej pozostałego czasu. Nie obliczamy rzeczywistej tablicy trwania życia. 

Na potrzeby ćwiczenia każda fikcyjna karta ma zapisany ostatni krok T, w którym pozostaje aktywna. Przyjmujemy jednoznacznie, że karta z T=4 jest aktywna na końcu kroków 1, 2, 3 i 4. Po kroku 4 nie jest aktywna. Nie modelujemy przyczyn ani biologicznych zdarzeń. Dla dowolnego całkowitego kroku k liczymy L_k, liczbę kart z T co najmniej k. N oznacza liczbę kart początkowych. Odsetek L_k/N jest bezwarunkowym udziałem aktywnych na końcu k względem pierwotnego zbioru. Spośród kart aktywnych w kroku k pozostały czas po tym kroku wynosi T−k dla każdej, a średnia odnosi się do L_k, nie N. Wszystkie przykłady są dokładnie zdefiniowanymi zbiorami, a nie oszacowaniem ryzyka.

| Wielkość | Pytanie | Jednostka |
|---|---|---|
| T | ostatni krok aktywności danej karty | K |
| L_k | ile kart pozostaje na końcu k? | karty |
| L_k/N | udział kart względem początku | ułamek |
| E_k | średni pozostały czas aktywnych po k | K |

Jeśli L_k=0, średni pozostały czas aktywnych po k jest niezdefiniowany, ponieważ nie istnieje zbiór, po którym można uśredniać. Jeżeli nie znamy części czasów T, nie wolno utożsamiać braku pełnej historii z zakończoną aktywnością. Pamiętaj, że w rzeczywistych badaniach stosuje się odrębne metody, definicje i założenia; nie odtwarzamy klinicznych procedur ani tablic oficjalnych.

## Przykład rozwiązany: średnia początkowa i warunkowa

Cztery karty A, B, C, D mają końcowe T: 1, 2, 4, 5. Średnia początkowa wynosi (1+2+4+5)/4=3 K. Mediana to (2+4)/2=3 K. Po końcu kroku 2 nadal aktywne są B, C i D, bo przyjęliśmy T≥k. L_2=3, aktywność względem pierwotnego zbioru wynosi 3/4. Pozostałe czasy po kroku 2 to odpowiednio 0, 2 i 3. Średnia E_2=(0+2+3)/3=5/3 K. Nie wynosi 3−2=1, ponieważ średnia początkowa obejmowała również A, której nie ma w warunkowym zbiorze. Na końcu kroku 4 aktywne są C i D, z pozostałymi 0 i 1, więc E_4=1/2 K.

W tym modelu obecność w ostatnim kroku nie oznacza aktywności w kolejnym. Gdyby definicja aktywności mówiła T>k, a nie T≥k, w kroku 2 zbiór byłby inny. Dlatego jawnie podajemy konwencję. Nie przenosimy tej definicji na realną medycynę lub tablice demograficzne.

[Autorska infografika SVG](93_1_praktyka_dalszy_czas.svg) przedstawia cztery fikcyjne karty oraz obliczenie średniej początkowej i warunkowej po kroku 2. 

```mermaid
flowchart LR
 A["T: 1,2,4,5"] --> B["Początek: średnia 3"]
 A --> C["Na końcu k2: B,C,D"]
 C --> D["Pozostałe 0,2,3"]
 D --> E["E2 = 5/3"]
```
Alternatywa: w początkowej średniej są cztery karty; w średniej pozostałego czasu po kroku 2 są tylko trzy, z dalszymi czasami 0,2,3.

## 📝 Sześć stacji papierowych

Rozwiązuj zadania na podstawie ustalonych fikcyjnych kart. W każdym podaj rachunek, mianownik lub kryterium grupy i ograniczenie interpretacji. Nie zapisuj danych osobowych, realnego wieku czy rzeczywistego wyniku zdrowotnego.

### A. Liczba pozostałych kart

Pięć kart ma T: 1, 3, 3, 4, 6. Oblicz średnią początkową, medianę, L_1, L_3, L_4 i L_6, a także ich udziały względem całej listy. Następnie dla L_3 oblicz E_3, uwzględniając wszystkie karty z T≥3, także te kończące aktywność dokładnie w kroku 3. Dla L_6 oblicz E_6. Jak interpretujesz zero w E_6 w świetle definicji karty? 

W kolejnym kroku 7 nie ma już aktywnych kart. Czy E_7 wynosi zero? Odróżnij przypadek jednej aktywnej karty z dalszym czasem 0 od przypadku pustego zbioru. Nie stosuj tych pojęć jako progów dotyczących człowieka.

### B. Taka sama średnia, odmienne rozkłady

Zbiór B1 ma T=2,2,6,6; zbiór B2 ma T=4,4,4,4. Oblicz średnią i medianę obu zbiorów. Porównaj L_3, L_4 i L_5. Dla aktywnych w kroku 4 oblicz średni dalszy czas E_4 w obu zbiorach. Czy z identycznej średniej wnioskować można, że każdy element ma tę samą historię? Czy średnia i mediana razem wystarczą do ustalenia rozkładu?

Narysuj dwa tekstowe szeregi obecności: pod każdym krokiem 1–6 wpisz liczbę kart aktywnych na jego końcu. Obserwacja różnic w szeregu nie jest oceną korzystności lub jakości. Nie traktujemy fikcyjnych czasów jako celów życiowych, a porównanie rozkładów nie jest prognozą zdrowotną.

### C. Dwa mianowniki i warunek

Karty C mają T=1,2,3,5,7,8. Oblicz L_2, L_5 i ich udziały względem początkowej listy. Następnie oblicz udział kart aktywnych na końcu kroku 5 **wśród aktywnych na końcu kroku 2**. Wskaż różnicę między tym udziałem i L_5/N. 

W modelu ta sama lista kart jest śledzona od początku, bez powrotów i bez zmian definicji. Przy takich zasadach L_5 stanowi podzbiór L_2. Pokaż, że iloczyn (L_2/N)×(L_5/L_2) daje L_5/N. Następnie opisz, dlaczego przy dwóch niezależnych listach bez potwierdzonego wspólnego zakresu nie można automatycznie wykonać takiego rachunku. Nie przenoś tych wzorów na ryzyko, prognozowanie długości życia czy leczenie.

### D. Nieznany dalszy przebieg

Fikcyjna karta dokumentu D podaje cztery T: 2,4,?,6. Wiadomo tylko, że trzecia karta pozostawała aktywna do końca kroku 3; jej dokładnego T nie ustalono. Policz minimalną możliwą średnią początkową przy założeniu, że nieznana T może wynosić dowolną liczbę całkowitą co najmniej 3. Czy z danych wynika górna granica średniej? Następnie podaj dwa dopuszczalne uzupełnienia, jedno z T=3 i drugie T=7, i wylicz odpowiednie L_5 oraz E_5.

Odróżnij „ostatni potwierdzony krok” od „ostatniego kroku aktywności”. Jeżeli wpisano potwierdzenie do 3, nie oznacza to, że karta przestała być aktywna natychmiast po kroku 3. Nie jest to metoda analizy danych rzeczywistych ani cenzorowania obserwacji w badaniach zdrowotnych; wyznaczamy tylko możliwości w skończonym zadaniu.

### E. Średnia z części i z całości

Zbiór E1 zawiera trzy karty T=2,4,6. Zbiór E2 zawiera jedną kartę T=10. Karty są rozłączne, wszystkie pełne. Oblicz średnią obu zbiorów oraz średnią czterech kart łącznie. Porównaj z prostą średnią wartości dwóch zbiorów. Wskaż, dlaczego trzeba uwzględnić liczbę kart w każdym zbiorze. 

Następnie na końcu kroku 4 porównaj dalszy czas aktywnych w E1 i E2 i wyznacz E_4 w połączonym zbiorze. Zwróć uwagę, że wagi zmieniają się: aktywne są dwie karty z E1 i jedna z E2, a wcześniej grupy miały odpowiednio trzy i jedną kartę. W zadaniu nie oceniamy grup ludzi ani nie wprowadzamy rzeczywistych wag demograficznych, tylko uczymy się zasady zachowania właściwego mianownika.

### F. Notatka końcowa

Popraw cztery zdania z fikcyjnego skryptu: „Średnia początkowa minus k zawsze daje średni dalszy czas”, „Dwa zbiory o tej samej średniej muszą mieć identyczny rozkład”, „Ostatni potwierdzony krok jest końcem aktywności”, „Brak aktywnych kart oznacza średni dalszy czas zero”. Dla każdego podaj przykład z poprzednich stacji. Zapisz dwa zdania do notatki z metodologii długowieczności: wskaźnik warunkowy wymaga określenia zbioru i jednostki, a wskaźnik grupowy nie ustala jednostkowej historii. 

Porównaj z [osobnym kluczem](93_1_praktyka_dalszy_czas_klucz.md) i [12 pytaniami samosprawdzenia](93_1_praktyka_dalszy_czas_samosprawdzenie.gift) z informacją zwrotną. Nie jest to bank egzaminacyjny.

### Dodatkowa kontrola w ramach stacji F

W fikcyjnym modelu H mamy T=1,3,5,7. Druga kopia archiwum przedstawia tabelę L-k, a nie listę T: L1=4, L2=3, L3=3, L4=2, L5=2, L6=1, L7=1, L8=0. Sprawdź, czy obie reprezentacje są zgodne z definicją aktywności T co najmniej k. Wylicz sumę L od kroku 1 do kroku 7 i porównaj ją z sumą T. Wyjaśnij, dlaczego te sumy są równe w naszym modelu. Następnie skreśl L4. Czy nadal można obliczyć sumę z samej niepełnej tabeli L? Podaj możliwe wartości L4 przy założeniu nierosnącego szeregu, jeśli pozostawimy wyłącznie tabelę, bez listy T. Nie dopisuj dowolnego wiersza jako potwierdzonego odczytu. Wszystko to dotyczy kart archiwum, a nie rzeczywistych tablic trwania życia.

## 🎞️ Interakcja

[H5P: mapa czasu trwania](../h5p/93_1_praktyka_dalszy_czas.h5p) – cztery hotspoty, cztery nieruchome etapy, jednorazowa czterosekundowa animacja, dwa pytania z feedbackiem. Dostępny odpowiednik tekstowy pod diagramem. Nie potwierdzono renderu ani importu Moodle. 

## Źródła i materiały ilustracyjne

- GUS, [Baza Demografia: Trwanie życia](https://demografia.stat.gov.pl/bazademografia/TrwanieZycia.aspx), PL, publiczna informacja metodologiczna.
- GUS, [Przeciętne dalsze trwanie życia osób w wieku x](https://stat.gov.pl/metainformacje/slownik-pojec/pojecia-stosowane-w-statystyce-publicznej/375%2Cpojecie.html), PL, definicja statystyczna.
- CDC/NCHS, [Life Expectancy](https://www.cdc.gov/nchs/nvss/life-expectancy.htm), EN, opis miar populacyjnych.
- James R. Carey, Biodemography, [Basic life tables](https://www.youtube.com/watch?v=J0_5u_1U6FE), 23.02.2022, EN, opis wykładu, wyraźnie zastrzeżona reprodukcja wydawcy; tylko odsyłacz.
- Our World in Data, [Life expectancy at birth including UN projections](https://www.youtube.com/watch?v=CpN71UO3lC8), 27.04.2020, EN, publiczny opis historycznej ilustracji i prognoz, nie wykorzystujemy odczytów ani projekcji w ćwiczeniu.
- Urząd Statystyczny w Lublinie, [Demografia – prezentacja](https://lublin.stat.gov.pl/files/gfx/lublin/pl/defaultstronaopisowa/1244/1/1/demografia-sigma_2024.pdf), PL, 2024 według tytułu pliku, prezentacja metodologiczna jako odsyłacz.

Sprawdzono publiczne opisy i adresy, nie oglądano nagrań. Licencje poszczególnych materiałów niepotwierdzone dla reprodukcji, tylko linki. Nie kopiowano grafik, audio lub filmu. Nie znaleziono potwierdzonych materiałów CZ/SK/RU/ZH w tym wąskim celu; nie wymyślamy odsyłaczy. Autorskie grafiki zawierają wyłącznie fikcyjne karty. Materiał do recenzji dydaktycznej; nie jest poradą zdrowotną ani prognozą dotyczącą osoby.

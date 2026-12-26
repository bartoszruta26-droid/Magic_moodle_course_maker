# 3.6 | Klucz formujący — próbka i okres

Ten klucz pozwala samodzielnie porównać rozumowanie, nie służy punktacji ani ocenie. Wszystkie odpowiedzi odnoszą się wyłącznie do fikcyjnych taśm z [ćwiczenia](3_6_praktyka_probka_i_okres.md). Dopuszczalne są inne modele, jeśli spełniają podane warunki. Nie próbujemy odtwarzać sygnału klinicznego.

## A. Zgodność nie jest identycznością

**A1.** Dla modelu A zapis trzech motywów to 1,4,2,4,3,4 | 1,4,2,4,3,4 | 1,4,2,4,3,4. B zmienia każde 4 na 9. C zmienia każdą 2 na 8. Granice są między 5 i 6 oraz 11 i 12. Wszystkie modele mają okres sześciu pozycji. Nie liczymy separatora i nie dodajemy próbki w miejscu kreski.

**A2.** Dla A i B wspólny szereg to 1,2,3,1,2,3; dla C 1,8,3,1,8,3. Numery próbek 0,1,2,3,4,5 odpowiadają oryginalnym 0,2,4,6,8,10. Rozbieżność C występuje po raz pierwszy przy numerze próbki 1 i pozycji oryginału 2. Własny wykres powinien mieć osobne podpisy tych dwóch liczb. Nie należy mówić „punkt drugi” bez wskazania, czy numeracja zaczyna się od zera i która oś jest użyta.

**A3.** Wzór sześciu próbek składa się z dwóch wystąpień motywu [1,2,3]. Przy kontynuacji reguły okres podstawowy wynikowego szeregu ma długość 3 numery próbek, czyli 6 miejsc taśmy. Wartość 3 jest etykietą wielkości; nie koduje liczby miejsc ani okresu. Okres zależy od zgodności przesuniętych wzorców, nie od najwyższej liczby.

**A4.** D może mieć motyw [1,5,2,6,3,8]. Każda jego parzysta pozycja odpowiada A i B. Pozycje nieparzyste różnią się od obu. Można tworzyć kolejne modele, ponieważ podane próbki nie dają ograniczeń dla trzech pozostałych wartości w motywie, poza założonym modelem liczbowym. Nie trzeba wykazywać pełnej liczby możliwości, by wykazać niejednoznaczność; wystarczy skonstruować dwa zgodne kontrprzykłady. Nie wolno jednak mylić kontrprzykładu z dowodem kompletnej listy.

**A5.** Po dodaniu karty E, A pasuje. B nie pasuje, bo w pozycji 1 ma 9 zamiast 4. C pasuje do E, ale nie do pierwszej karty, gdyż pozycja 2 ma wartość 8. A jest jedyną zgodną *spośród A, B, C*. Inne, nieprzedstawione motywy mogą spełniać wszystkie warunki, np. [1,4,2,6,3,7]. Obserwacja zawęża zbiór możliwości, a niekoniecznie zamyka go do jednego elementu. Zaznacz ten drugi przykład, jeśli pierwotnie użyłeś słowa „udowodniono”.

**A6.** Przykładowa notatka: „Obserwacja: sześć parzystych pozycji zawiera dwa wystąpienia 1,2,3. Hipotezy A oraz B różnią się w nieodsłoniętych pozycjach i obie pasują do tej obserwacji. Brakuje informacji o nieparzystych miejscach; sama karta nie rozróżnia A i B”. Dobry zapis nie opisuje prawdopodobieństwa żadnej hipotezy, gdy nie przedstawiono informacji o ich prawdopodobieństwach.

## B. Cykl wyboru i cykl taśmy

| Karta | Pozycje oryginału | Wartości | Okres próbek | Odstęp taśmy |
|---|---|---|---:|---:|
| P | 0,2,4,6,8,10,12,14 | 0,2,4,6,0,2,4,6 | 4 | 8 |
| Q | 1,3,5,7,9,11,13,15 | 1,3,5,7,1,3,5,7 | 4 | 8 |
| R | 0,3,6,9,12,15,18,21 | 0,3,6,1,4,7,2,5 | 8 | 24 |
| S | 0,4,8,12,16,20,24,28 | 0,4,0,4,0,4,0,4 | 2 | 8 |

**B1–B2.** Szczególnie istotny jest R. Przy powtarzaniu wyboru co trzy następna pozycja po 21 ma numer 24, wartość 0. To pozwala zobaczyć, że osiągnięcie tego samego miejsca motywu wymaga ośmiu kroków wyboru, czyli 24 miejsc taśmy. Sam oryginał nadal ma okres 8. Odstęp 24 to trzy pełne motywy, nie nowy najkrótszy okres źródła. Nie obliczamy okresu R na podstawie samego sortowania wartości; śledzimy kolejność według reguły.

**B3.** P i Q mają tyle samo próbek oraz okres cztery na osi próbek. Ich zakresy wartości są rozłączne: P obejmuje 0,2,4,6, Q obejmuje 1,3,5,7. Różnica to początek wyboru, nie odstęp. W zdefiniowanym modelu identyfikatory źródłowych pozycji ujawniają to bez zgadywania. Gdyby nie było identyfikatorów, sama liczba i okres nie wystarczyłyby do opisu takiej zmiany.

**B4.** Kolejność R jest 0,3,6,1,4,7,2,5. W kolejności motywu lista jest 0,1,2,3,4,5,6,7. Posortowanie nie zachowuje relacji następstwa: po 0 w R następuje 3, nie 1. Dwie te tabele zawierają ten sam zbiór wartości, ale opisują inne sekwencje. Zamiast niejawnie sortować, należy zachować obie role tabeli, jeśli porównuje się pokrycie i następstwo.

**B5.** Uwaga na pułapkę: karta P ma osiem próbek z pozycji do 14. Można uzyskać jej podciąg 0,4,0,4 z pozycji 0,4,8,12. Jest on zgodny z pierwszymi czterema elementami S. Nie można natomiast uzyskać wszystkich ośmiu *różnych* pozycji S z P, bo cztery późniejsze (16,20,24,28) nie należą do P. Jeśli ktoś zaproponował skopiowanie tego podciągu dwa razy, utworzył model kontynuacji, a nie nowe obserwacje. Otrzymane cztery powtórne pola nie są niezależnymi danymi.

**B6.** P i Q obejmują po cztery różne wartości w różnych fazach. R obejmuje wszystkie osiem, ale kolejność odpowiada krokowi trzy. S obejmuje dwie i wraca do pierwszej po dwóch krokach. Wspólna długość ośmiu próbek nie oznacza wspólnego pokrycia. Nie odpowiada też na pytanie o fizyczne jednostki czasu, których w tym zadaniu nie określono. Właściwy opis mówi o zdefiniowanym modelu i danej regule wyboru, a nie o uniwersalnej jakości narzędzia.

## C. Odróżnij pominięcie od obserwacji

**C1.** Pięć znanych punktów to pozycje 0,2,4,6,8. W trzech miejscach znajduje się jawne zero, w dwóch wartość 4. Pozostałe cztery miejsca są nieznane. Symbol ? nie jest zerem i nie jest osobnym zdarzeniem obserwowanym. Wartości znane sumują się do 8.

| Tabela | Wartości w pozycjach 0–8 | Suma | Średnia |
|---|---|---:|---:|
| Zapis M | 0,?,4,?,0,?,4,?,0 | 8 ze znanych | 8/5 |
| L | 0,2,4,2,0,2,4,2,0 | 16 | 16/9 |
| K | 0,0,4,4,0,0,4,4,0 | 16 | 16/9 |
| U, przykład | 0,10,4,1,0,6,4,3,0 | 28 | 28/9 |

**C2–C4.** L i K dają tu tę samą średnią pomimo różnych wartości pośrednich. U pasuje do każdego jawnego punktu i daje inną średnią. Nie jest to dowód, że jedna średnia jest prawdziwa dla nieznanego oryginału. Model L narzuca liniowe przejścia, K stałe zachowanie do następnego punktu, U nie narzuca żadnej gładkości. Wszystkie mogą mieć poprawny wynik w swoich założeniach. Średnia z pięciu znanych wartości odpowiada innemu zakresowi niż średnia z dziewięciu pól. Nie wolno dzielić sumy znanych przez dziewięć bez jawnego założenia o niewiadomych.

**C5.** Propozycja zapisu: „Źródło M, wersja obserwacji v1: pięć wybranych pozycji; pochodna L-v1: te same pięć znanych pozycji oraz cztery pola interpolowane według liniowego modelu”. Jeden zapis źródłowy, pięć znanych pól, cztery pochodne; nie dwa niezależne zdarzenia i nie czternaście znanych punktów. Kopia może pomocniczo ułatwiać wizualizację, lecz służy innej funkcji niż źródło.

**C6.** Znane punkty są zgodne z czteropozycyjnym przesunięciem, o ile porównujemy tylko nakładające się pozycje jawne. Brak danych z nieparzystych miejsc i spoza zakresu 0–8 nie pozwala obronić twierdzenia o pełnym okresie wszystkich wartości. Model L, jeśli przyjmiemy jego kontynuację, zachowuje tę okresowość; przykładowy model U nie. Można uzyskać tę samą obserwację z różnymi pełnymi taśmami. To jest rzeczywiste ograniczenie, a nie wyłącznie kwestia dokładniejszego podpisu.

## D. Opis bez nadinterpretacji

**D1.** „Oś kolejnych próbek: wzór 6,1 powtarza się co dwa numery próbek w dostępnej tabeli”. „Oś oryginału: wybór co trzy miejsca; zgodne pary obserwacji oddalone są o sześć miejsc”. Nie używamy słowa „częstotliwość” w jednostkach fizycznych, ponieważ nie ma żadnego czasu. Dane obejmują wyłącznie pozycje od 2 do 17.

**D2.** Przykład modelu o okresie 6: [0,4,6,3,5,1]. Pozycje 2,8,14 dają 6, pozycje 5,11,17 dają 1. Model o okresie 12: [0,4,6,3,5,1,9,7,6,8,2,1]. Oba zgadzają się na odsłoniętych pozycjach; drugi różni się od pierwszego w pozycji 6 (9 zamiast 0). Najmniejszy okres drugiego nie może wynosić sześć, bo odpowiadające sobie pozycje 0 i 6 są różne. Nie może też wynosić 1,2,3 ani 4, co można sprawdzić porównując elementy pierwszego motywu. Nie potrzebujemy fizycznych przykładów.

**D3.** Wszystkie pozycje z dodatkowej karty należą do pierwszej. Jeśli jest to ponowna prezentacja tych samych pól, liczba różnych obserwowanych pozycji nadal wynosi sześć. Oba modele dają te same trzy szóstki. Samo zdobycie nowej kopii tabeli nie poszerza zbioru różnicujących informacji.

**D4–D6.** Dobry podpis ma trzy części: „W sześciu wybranych miejscach co trzy pozycje obserwujemy 6,1,6,1,6,1. Okres naprzemiennej reprezentacji wynosi dwa numery próbek, co odpowiada sześciu miejscom oryginału. Inne wartości i pełna taśma nie są znane, a podane modele o okresach 6 i 12 są zgodne”. Pytanie do autora: „Czy tabela dokumentuje jedynie wybrane pozycje, czy zdefiniowano pełny powtarzalny model?” Odpowiedź może zmienić zakres uzasadnionych twierdzeń. Alternatywa tekstowa powinna zawierać te same liczby, zakres osi i brakujące informacje; samo stwierdzenie „niebieska linia ma inny przebieg” jest niedostępne bez legendy i wartości.

## 🧭 Rubryka własnej refleksji

| Umiejętność | Wyjaśniam samodzielnie | Potrzebuję przykładu | Wracam do teorii |
|---|---|---|---|
| Oś i okres | Rozróżniam obie osie oraz potrafię podać przeliczenie w modelu | Mylę pozycje z wartościami | Podpisuję tabelę według przykładu |
| Niejednoznaczność | Tworzę dwa konkretne zgodne modele | Rozpoznaję zgodność, lecz nie buduję modelu | Wracam do A2/A4 |
| Brak danych | Rozdzielam ?, zero, wartość modelową | Wiem, że brakuje, ale mieszam średnie | Powtarzam C1–C4 |
| Opis i dostępność | Notatka zachowuje zakres, oś i pochodzenie | Brakuje identyfikatorów lub ograniczenia | Korzystam z D4–D6 |

Nie sumuj kategorii i nie wystawiaj sobie stopnia. Wybierz jeden element wymagający powtórki, powróć do właściwej stacji i napisz samodzielnie nowy przykład o innych liczbach. Porównaj dopiero po wykonaniu. 

# 4.4. Monitorowanie szczytowego przepływu wydechowego

**Status:** szkic dydaktyczny do niezależnego przeglądu klinicznego i pilotażu w Moodle. Ćwiczenie uczy odczytu fikcyjnego dzienniczka u dorosłych. Nie służy do ustalania sposobu samobadania, rozpoznania ani samodzielnej zmiany leczenia.

## 1. Co oznacza zapis PEF?

Szczytowy przepływ wydechowy (PEF) opisuje maksymalny przepływ podczas wydechu, a nie objętość wydmuchanego powietrza. PEF nie jest tym samym co FEV₁ ani FVC. Na wynik wpływają między innymi sposób wykonania i urządzenie, dlatego etykieta „pomiar dostępny” jeszcze nie zapewnia porównywalności. GINA [1] opisuje dzienniczek wykonywany na tym samym mierniku; traktuje PEF jako mniej wiarygodny niż spirometria. Przed ćwiczeniem rozpoznaj, czy pole podaje wartość, jednostkę, sesję i identyfikator miernika, czy jest tylko miejscem przewidzianym na wpis.

## 2. Zmienność dobowa a różnica pomiędzy dniami

W modelu obliczeniowym GINA [1, tab. 1, przyp. c] amplitudę dobową odnosi się do średniej z dwóch porównywalnych wartości danego dnia. W arkuszu ćwiczeniowym licz ją jako 100 × (większa wartość − mniejsza wartość) ÷ średnia obydwu wartości. Dopiero potem można obliczyć średnią z obliczonych wartości dobowych, zachowując informację o kompletności serii. Rozstęp między największą i najmniejszą liczbą z różnych dni nie zastępuje tego działania. Dwa poprawne wiersze z ćwiczenia nie zastępują pełnej serii klinicznej.

Wytyczne BTS/NICE/SIGN [2] opisują użycie zapisu PEF w określonym miejscu brytyjskiej ścieżki diagnostycznej, gdy nie można wykonać spirometrii albo trzeba na nią czekać. W raporcie nazwij dokument i cel, zamiast przenosić sposób interpretacji między wytycznymi. Osobisty najlepszy wynik służący indywidualnemu planowi i dzienna średnia używana tu jako mianownik to różne wartości. Nie wyznaczamy z próbki stref kontroli ani decyzji o leczeniu.

```mermaid
flowchart TD
    A["Ustal cel zapisu i źródło pomiaru"] --> B{"Dwie porównywalne wartości z tego dnia?"}
    B -->|Nie| C["Zapisz brak i jego powód"]
    B -->|Tak| D["Oblicz rozstęp i średnią tej pary"]
    D --> E["Opisz kompletność całej serii i granicę wniosku"]
    C --> E
```

**Tekstowy odpowiednik schematu:** sprawdź źródło i obie wartości. Jeśli jednej brakuje lub nie są porównywalne, zachowaj tę informację zamiast wymyślać wynik. Dla pary porównywalnej oblicz amplitudę; na końcu odnotuj, ile dni można porównać.

## 3. Fikcyjna karta dzienniczka

| Wiersz | Rano / wieczór, l/min | Miernik | Wniosek w ćwiczeniu |
| --- | --- | --- | --- |
| PD1 | 380 / 420 | A / A | 40 ÷ 400 = 10%. |
| PD2 | 420 / 420 | A / A | 0 ÷ 420 = 0% dla tej pary, nie rozpoznanie. |
| PD3 | 390 / brak wpisu | A / brak | Bez drugiej wartości nie obliczaj; zero byłoby innym wynikiem. |
| PD4 | 390 / 425 | A / B | Zaznacz zmianę miernika; nie łącz liczb automatycznie. |

Użyj [karty dzienniczka PEF](materialy/4_4_karta_dzienniczka_pef.csv) albo przepisz cztery kolumny. Dla PD1–PD2 średnia dwóch **ćwiczeniowych** wartości dobowych wynosi 5%. Raport powinien zawierać „2 z 4 wierszy porównywalne” oraz przyczyny wyłączenia PD3 i PD4. Nie oznaczaj takiej próbki jako prawidłowej lub nieprawidłowej klinicznie. Prowadzący może wykorzystać [pięć pytań GIFT](question-bank/4_4.gift); to plik źródłowy z kluczem, nie quiz uczestnika.

### 3.1. Ten sam odczyt, trzy różne odniesienia

Nie zapisuj samego „PEF 80%”, jeśli notatka nie pozwala ustalić, do czego odniesiono liczbę. W raporcie rozdziel wynik w l/min, rodzaj odniesienia i jego źródło. Średnia z porannego i wieczornego odczytu jest mianownikiem w obliczeniu amplitudy dobowej [1, tab. 1]. Najlepszy wynik osobisty to inny punkt odniesienia używany w niektórych planach indywidualnych. Wartość należna pochodzi z normy odniesienia, nie z historii tej osoby. Takie odsetki nie są wymienne; zmienia się także pytanie, na które mają odpowiadać. W brytyjskim NG245 regularnego użycia PEF do oceny kontroli nie przyjmuje się automatycznie; może ono mieć uzasadnienie u konkretnej osoby, np. w jej indywidualnym planie [2].

| Notatka z fikcyjnego arkusza | Co pozwala ustalić? |
| --- | --- |
| 360 i 440 l/min tego dnia, jeden miernik | Średnia pary to 400 l/min; amplituda dobowa to 20%. Nie klasyfikujemy jej klinicznie. |
| 360 l/min, udokumentowany najlepszy wynik osobisty: 450 l/min | Liczba stanowi 80% tego konkretnego odniesienia. Nie jest to amplituda dobowa. |
| 360 l/min, podana w scenariuszu wartość należna: 480 l/min | Liczba stanowi 75% wartości należnej. Ćwiczenie nie ustala normy dla rzeczywistej osoby. |
| 360 l/min i notatka „80%”, bez nazwy mianownika | Odnotuj nieokreślone odniesienie; nie odtwarzaj jego typu przez zgadywanie. |

**Zadanie:** w [karcie rozróżniania odniesień CSV](materialy/4_4_karta_rozrozniania_odniesien_pef.csv) zasłoń odpowiedzi i nazwij zarówno mianownik, jak i pytanie, na które można odpowiedzieć. W przykładzie OR4 poprawna odpowiedź to „brak podstaw do interpretacji odsetka”, a nie nowa strefa ani wniosek o kontroli. Liczby są wyłącznie ilustracją rachunku; nie wyznaczamy z nich stref ani decyzji o leczeniu. Źródła: [GINA 2026, część o indywidualnym planie, s. 34](https://ginasthma.org/wp-content/uploads/2026/07/GINA-Summary-Guide-2026-WEB-WMS.pdf#page=34) oraz [BTS/NICE/SIGN NG245, zalecenia](https://www.nice.org.uk/guidance/ng245/chapter/Recommendations).

### 3.2. Najwyższy wynik z sesji a najwyższy wynik znaleziony w pliku

**Cel:** sprawdzić, czy liczba w dzienniczku rzeczywiście reprezentuje sesję, do której ją przypisano. W sposobie zapisu GINA [1, tab. 1, przyp. c] z danej sesji zapisuje się najwyższy z trzech odczytów. To nie jest średnia trzech, ostatni wpis ani największa liczba z całego dnia. Poranną i wieczorną wartość wybiera się osobno; dopiero potem tworzy się parę z §2. Kursant opracowuje istniejące fikcyjne zapisy, nie prowadzi samodzielnych pomiarów ani nie interpretuje ich klinicznie.

| Wiersz | Fikcyjna dokumentacja z jednego miernika | Wniosek |
| --- | --- | --- |
| WS1 | Rano 390, 400, 385; wieczorem 410, 405, 420 l/min. Wpisano 400 i 420. | Zapis odpowiada najwyższym wynikom obu sesji. Para daje w ćwiczeniu 20 ÷ 410, czyli około 4,88%. |
| WS2 | Rano 400, 410, 390; wpisano 390. Wieczorem 400, 405, 420; wpisano 420. Datę, sesje i przypisanie raportu potwierdzono. | Poranny wpis odpowiada ostatniej próbie, nie maksimum. W ćwiczeniu udokumentuj zmianę 390 na 410 i zachowaj pierwotny zapis; po korekcie 10 ÷ 415 to około 2,41%. |
| WS3 | W eksporcie jest sześć liczb, ale bez dat i etykiet sesji. | Nie grupuj według pozycji w pliku i nie twórz pary z dwóch największych liczb. Przynależność do sesji jest nieustalona. |
| WS4 | Rano widoczne są dwa odczyty, trzeci wpis nieczytelny. Nie ma podsumowania sesji. Wieczorna sesja udokumentowana oddzielnie. | Najwyższa z dwóch widocznych liczb nie potwierdza wartości z trzech. Nie obliczaj dobowej zmienności z tej pary w ćwiczeniu; zanotuj powód braku. |

**Ćwiczenie:** [karta wyboru wartości sesyjnej PEF (CSV)](materialy/4_4_karta_wartosci_sesyjnej_pef.csv). Najpierw zatrzymaj się na kolumnach z dokumentacją: zaznacz, gdzie wolno odtworzyć wynik, a gdzie brakuje informacji. W WS2 podaj w notatce osobno wartość pierwotną, poprawioną i podstawę korekty. W WS3 odróżnij sześć dostępnych liczb od dwóch dostępnych wyników sesyjnych, których w tym zapisie nie da się ustalić. W WS4 nie zastępuj nieczytelnej informacji zerem ani nie opisuj jej jako „nie wykonano”: plik nie odpowiada na pytanie, czy próba się odbyła. Dane i obliczenia są wyłącznie dydaktyczne. [GINA, tab. 1, przyp. c](https://ginasthma.org/wp-content/uploads/2026/07/GINA-Summary-Guide-2026-WEB-WMS.pdf#page=8), odczyt 7 XII 2026.

<a id="procent-pef-i-kontekst"></a>

### 3.3. Gdzie w raporcie pojawiło się „20%”?

**Cel:** rozpoznaj procent różnicy pomiędzy zapisami, procent zmiany od wyniku wyjściowego oraz procent dobowy odnoszony do średniej pary. [GINA 2026](https://ginasthma.org/wp-content/uploads/2026/05/GINA-2026-Strategy-Report-WMS.pdf#page=30) odróżnia pomiar przed i po leku od dzienniczka. Zaleca używanie tego samego miernika, bo różne urządzenia mogą dawać różne wyniki. Opis różnicy między miernikami nie jest instrukcją kalibracji. [BTS/NICE/SIGN NG245](https://www.nice.org.uk/guidance/ng245/chapter/Recommendations) umieszcza dwutygodniowy dzienniczek w części brytyjskiej ścieżki diagnostycznej, gdy spirometria jest niedostępna lub opóźniona. Nie przenoś kryterium jednego dokumentu na inny protokół ani na pojedynczy dzień.

| Karta | Fikcyjna dokumentacja | Zapis i granica wniosku |
|---|---|---|
| PKT1 | W dwóch osobnych sesjach PEF wyniósł 400 i 480 l/min. Użyto różnych urządzeń. | Procent różnicy między zapisami nie określa odpowiedzi na lek. Zmiana urządzenia ogranicza porównywalność; nie koryguj jej stałym mnożnikiem. |
| PKT2 | Opis badania podaje wynik przed i po leku, z tej samej sesji; raport zapisuje wzrost PEF o 20% względem wartości przed próbą. | To zmiana względem wartości wyjściowej, a nie zmienność dobowa. Zachowaj typ próby, mianownik i zastrzeżenia raportu; nie orzekaj rozpoznania. |
| PKT3 | W jednym dniu zapisano 360 i 440 l/min z tego samego miernika. Uczestnik chce opisać «dwa tygodnie zmienności 20%». | Dla tej pary wynik rachunku wynosi 20%. Nie podano pozostałych dni, więc nie ma średniej dla pełnej serii. |
| PKT4 | Dzienniczek opisano jako dwutygodniowy, ale podsumowanie «PEF 20%» nie wskazuje mianownika ani liczby par w obliczeniu. | Nazwa okresu nie wystarcza do ustalenia miary. Wróć do tabeli pomiarów albo poproś o opis sposobu obliczenia. |

**Ćwiczenie:** [karta PKT (CSV)](materialy/4_4_karta_kontekstow_procentu_pef.csv) i [bank GIFT](question-bank/4_4.gift). W PKT2 zapisz kategorię zmiany bez kopiowania wzoru z §2. W PKT3 sprawdź rachunek: 100 × 80 ÷ 400 = 20% dla jednej pary, a nie dla dwóch tygodni. Dopisz, czym różni się wynik tej pary od nieopisanego procentu w PKT4. Wartości są fikcyjne. Nie stosuje się ich do samodzielnej interpretacji pomiarów lub modyfikacji leczenia. Źródła sprawdzono 8 XII 2026.


### 3.4. 🧮 Warsztat pogłębiony: zmiana skali jednostki a przesunięcie wskazań urządzenia

**Cel:** uczestnik potrafi odróżnić prawidłowe przeliczenie jednej wielkości na inną jednostkę od zmiany sposobu wskazywania instrumentu i wyjaśnić, dlaczego identyczna bezwzględna różnica dwóch wartości nie gwarantuje identycznego procentu amplitudy. Rozpoznaje, kiedy można rachunkowo zestawić dwie liczby, a kiedy należy zachować nieporównywalność danych. Czas przewidywany: 45–60 minut. Potrzebujesz kartki, ołówka oraz podanych fikcyjnych danych. Nie korzystamy z rzeczywistych przepływomierzy, nie wykonujemy wydechów ani prób oddechowych, nie kalibrujemy żadnego urządzenia i nie zmieniamy leczenia. Wartości modelowe opisują papierowe skale z umownymi jednostkami.

#### 📚 Podstawy: liczba, jednostka i punkt odniesienia

PEF opisuje przepływ, a nie samą objętość. Różne jednostki przepływu mogą odnosić się do tej samej wielkości fizycznej. Jeśli zmiana zapisu jest dokładnym przeliczeniem jednostki, wartość liczbowa zmienia się zgodnie ze stałą proporcją, ale przedstawiona wielkość fizyczna pozostaje ta sama. Przykład: litry na minutę i litry na sekundę różnią się jednostką czasu; 60 l/min odpowiada dokładnie 1 l/s. Nie ma tu znaczenia rozpoznanie choroby ani właściwości konkretnego instrumentu.

Zmiana urządzenia jest inną sytuacją. Nawet przy tej samej deklarowanej jednostce jego wskazanie może różnić się od wskazania innego przyrządu. GINA w raporcie z 2026 r. zwraca uwagę na różnice odczytów między miernikami PEF i potrzebę zachowania spójności zastosowanego urządzenia [3]. Nie jest to podstawa do przypisania jednego uniwersalnego współczynnika przeliczeniowego wszystkim urządzeniom. Proste przeliczenie jednostki ma znaną definicję i zachowuje wielkość fizyczną, natomiast usuwanie różnicy między instrumentami wymagałoby odrębnych, odpowiednio potwierdzonych danych. Nasz kurs nie dostarcza protokołu porównania ani kalibracji sprzętu; wszystkie poniższe zależności są własnymi abstrakcyjnymi modelami na kartce.

W rozdziale 2 wprowadzono amplitudę dobową odnoszoną do średniej pary wartości, zgodnie z kontekstem określonej miary w GINA. BTS/NICE/SIGN opisuje PEF w brytyjskiej ścieżce diagnostycznej, a także rozróżnia cele monitorowania [4]. Ponieważ definicja wskaźnika ma znaczenie, przed porównaniem dwóch procentów trzeba znać zarówno sposób obliczenia, jak i źródło wartości. Matematyczny rachunek nie jest równoważny ocenie klinicznej i nie zastępuje odpowiedniej jakości ani właściwego okresu obserwacji.

#### 🧩 Papierowy model dwóch dodatnich wartości

Przyjmijmy wartości A oraz B, każdą dodatnią i opisaną na tej samej papierowej skali. Zdefiniujmy rozstęp D jako różnicę większej i mniejszej wartości, a M jako ich średnią. Umowną amplitudę procentową W liczymy jako:

**W = 100 × D / M.**

Jeżeli obie liczby pomnożymy przez ten sam dodatni współczynnik k, nowy rozstęp wynosi k razy D, nowa średnia k razy M, a zatem wskaźnik procentowy pozostanie taki sam. Czynnik k skraca się w ilorazie. Nie oznacza to, że każda zamiana etykiety liczb na inne jednostki jest poprawna: wymaga znanego znaczenia wielkości, poprawnej jednostki i zastosowania tego samego dokładnego przeliczenia dla obu odczytów.

Jeżeli do obu liczb dodamy tę samą stałą c, rozstęp nie zmieni się, natomiast średnia zwiększy się o c. Wtedy wskaźnik wynosi 100 × D / (M + c), o ile wartości pozostają dodatnie i mianownik nie jest zerem. Przy dodatnim c i dodatnim D procent maleje, mimo zachowania identycznej różnicy. Gdy D wynosi zero, także procent wynosi zero dla dodatniej średniej. To twierdzenie o arytmetyce, nie przewidywanie zachowania mierników medycznych. Nie wolno odejmować c od realnych danych, jeżeli nie ustalono odpowiedniej metody przez właściwy zespół.

Trzecią sytuacją jest przekształcenie tylko jednej liczby. Możemy wtedy otrzymać zmianę rozstępu i średniej nawet wtedy, gdy pierwotna para była identyczna. Właśnie dlatego rejestrowanie numeru lub innego zatwierdzonego identyfikatora urządzenia, jednostki i okresu ma znaczenie dla uczciwego opisu dokumentacji.

#### 🔎 Przykład rozwiązany krok po kroku

Narysuj w zeszycie trzy papierowe skale X, Y i Z. Na X zapisano dwie wartości 30 i 50 jednostek modelowych. Na kolejnych skalach przekształcenia zdefiniowano jawnie wyłącznie dla potrzeb matematycznego ćwiczenia.

| Skala | Definicja modelowa | Dwie wartości | Rozstęp | Średnia |
| --- | --- | --- | ---: | ---: |
| X | Pierwotne wartości | 30 i 50 | 20 | 40 |
| Y | Każdy punkt X pomnożony przez 3 | 90 i 150 | 60 | 120 |
| Z | Do każdego punktu X dodano 20 | 50 i 70 | 20 | 60 |

Na X amplituda wynosi 100 × 20/40 = 50%. Na Y wynosi 100 × 60/120 = 50%. Na Z wynosi 100 × 20/60 ≈ 33,33%. W pierwszym przypadku przeskalowania procent nie zmienił się pomimo zwiększenia rozstępu. W drugim rozstęp pozostał ten sam, a procent zmalał. Wynika to wyłącznie ze zmiany mianownika.

Teraz wyobraź sobie czwartą parę: 30 ze skali X i 70 ze skali Z. Bez odpowiedniego kontekstu takie liczby nie tworzą uczciwej pary; mimo że można mechanicznie obliczyć różnicę 40 i średnią 50, wynik 80% nie opisuje amplitudy w jednej spójnej skali. Jest poprawny wyłącznie jako działanie na dwóch dowolnych liczbach i błędny jako odpowiedź na pytanie o spójny wskaźnik modelowy.

Nie traktuj ćwiczenia jako instrukcji naprawy urządzenia. W rzeczywistej dokumentacji nie znamy wielkości i charakteru różnicy między miernikami jedynie na podstawie jednej pary zapisów. Zmiana numeru urządzenia jest ważną metadaną wymagającą sprawdzenia, a nie automatycznym dowodem, że to urządzenie jest błędne. Nie pomijaj też informacji o ewentualnej zmianie warunków pomiaru lub innych ograniczeniach.

```mermaid
flowchart TD
 A["Odczytaj obie wartości i ich metadane"] --> B{"Ta sama wielkość i znane jednostki?"}
 B -->|"Nie"| C["Zachowaj brak informacji; nie łącz danych"]
 B -->|"Tak"| D{"Jednostki wymagają dokładnego przeliczenia?"}
 D -->|"Tak"| E["Przelicz obie według jawnej definicji"]
 D -->|"Nie"| F["Zachowaj oryginalną jednostkę"]
 E --> G{"Spójność urządzenia i kontekstu ustalona?"}
 F --> G
 G -->|"Nie"| H["Zgłoś ograniczenie porównywalności"]
 G -->|"Tak"| I["Wykonaj wyłącznie rachunek opisowy"]
 C --> J["Przekaż źródło i ograniczenia"]
 H --> J
 I --> J
```

**Opis alternatywny:** sprawdź, czy obie liczby opisują tę samą wielkość i czy znasz jednostki. Jeśli istnieje dokładna definicja przeliczenia jednostek, zastosuj ją jawnie. Następnie ustal, czy dane pochodzą ze spójnych urządzeń i warunków. Gdy tego nie ustalono, zachowaj ograniczenie; nie zastępuj nieznanej różnicy instrumentów prostym wzorem.

#### 📋 Przykład z papierową kartą zapisu przepływu

W następnej fikcyjnej karcie zapisano dwie wartości modelowe podsumowane jako 360 l/min oraz 7 l/s w odrębnych momentach tego samego dnia, z tego samego oznaczonego miernika. Przyjmujemy, że metadane obu wartości i ich przyporządkowanie są potwierdzone. Przelicz drugą wartość na l/min: 7 × 60 = 420 l/min. Obie liczby wyrażone w spójnej jednostce wynoszą 360 i 420, rozstęp 60, średnia 390. Amplituda opisowa to 100 × 60/390 ≈ 15,38%.

Można również przeliczyć pierwszą wartość na l/s: 360/60 = 6 l/s, po czym liczyć na parze 6 i 7. Rozstęp wynosi 1 l/s, średnia 6,5 l/s, amplituda 100 × 1/6,5 ≈ 15,38%. Wynik jest ten sam, ponieważ przekształciliśmy obie liczby zgodnie z definicją jednostki. Nie wynika z tego żadna klasyfikacja kliniczna, bo mamy wyłącznie jedną fikcyjną parę, a ćwiczenie nie określa statusu osoby, jakości rzeczywistego badania ani pozostałych dni obserwacji.

Jeżeli na kopii nie podano jednostki przy liczbie 7, nie możemy założyć, że chodzi o l/s. Liczba ta może oznaczać inny parametr, inną miarę lub być niepełna. Jeżeli druga wartość pochodzi z innego miernika, przeliczenie jednostki nadal może być arytmetycznie poprawne, ale nie rozstrzyga porównywalności instrumentów. Należy odnotować obie kwestie osobno. Nie wyznaczamy progu działania, nie zalecamy próby powtórzenia oddechu i nie modyfikujemy realnego planu medycznego.

#### ✍️ Praktyka samodzielna na bazie fikcyjnych kart

1. **Wspólny dodatni mnożnik.** Papierowa para P ma wartości 40 i 60. Na skali Q każdą pomnożono przez 2. Oblicz rozstęp, średnią i procent dla P oraz Q. Wyjaśnij, które wielkości liczbowe zmieniły się, a co pozostało takie samo.
2. **Wspólne przesunięcie.** Do obu liczb z P dodano 30, uzyskując R. Oblicz wszystkie trzy wielkości i porównaj z P. Czy zachowanie tej samej różnicy wystarcza do zachowania wskaźnika? Nie interpretuj przesunięcia jako charakterystyki rzeczywistego urządzenia.
3. **Przeliczenie jednostki.** Fikcyjna karta S zawiera wartości 300 l/min i 6 l/s, metadane potwierdzają spójną wielkość, ten sam miernik, właściwe sesje i jakość w modelu. Przelicz na wspólną jednostkę i podaj wynik procentowy. Następnie wyjaśnij, co zmieniłoby się w opisie, gdyby przy drugiej wartości podano inną metodę lub nieznany identyfikator miernika.
4. **Niepełny zapis i komunikacja.** Fikcyjny dzienniczek T zawiera zapis „rano 350, wieczorem 430”, przy czym brak jednostki drugiej wartości, a pierwszy i drugi wpis oznaczono różnymi numerami instrumentów. Ktoś proponuje odjąć od drugiej wartości 30, ponieważ innym razem urządzenia różniły się o tyle. Napisz krótki neutralny komunikat, który rozdziela brak jednostki i niespójny identyfikator, odrzuca nieuzasadnione przeliczenie i proponuje wyjaśnienie danych przez właściwą pracownię. Nie formułuj rozpoznania ani zmiany terapii.

#### ✅ Odpowiedzi i uzasadnienie

1. P: rozstęp 20, średnia 50, wskaźnik 40%. Q: 80 i 120, rozstęp 40, średnia 100, wskaźnik 40%. Obie liczby skali, rozstęp i średnia zostały pomnożone przez 2. Iloraz pozostał taki sam.
2. R: 70 i 90, rozstęp 20, średnia 80, wskaźnik 25%. Rozstęp zachowany, procent nie, ponieważ średnia wzrosła z 50 do 80. To przykład działania wzoru na papierowe liczby, nie ocena przyrządu.
3. 6 l/s to 360 l/min. Rozstęp 60 l/min, średnia 330 l/min, procent około 18,18%. Gdyby zmieniono metodę lub nie znano identyfikatora przyrządu, sam rachunek konwersji jednostek nie rozstrzygałby porównywalności. Należy zachować informację o ograniczeniu i poprosić odpowiedzialną osobę o ocenę.
4. „Zapis nie określa jednostki drugiej wartości i wskazuje dwa różne przyrządy, dlatego nie wiadomo, czy liczby można zestawić. Różnica z innej sytuacji nie jest potwierdzonym współczynnikiem dla tych danych. Zachowuję obie wartości, proszę właściwą pracownię o wyjaśnienie jednostki, metody i urządzenia. Nie zmieniam leczenia ani nie zalecam powtórzenia pomiaru samodzielnie”. W rzeczywistym bezpośrednim zagrożeniu życia konieczna jest natychmiastowa pomoc, w Polsce pod 112 albo 999 [5], bez czekania na wyjaśnienie dzienniczka.

#### 📊 Kryteria samooceny (12 punktów)

Po dwa punkty przyznaj za: właściwe rozróżnienie wielkości i jednostki; poprawne obliczenia przeskalowania; poprawne rozpoznanie wpływu przesunięcia i mianownika; konwersję l/min i l/s; identyfikację braków oraz ograniczenia zmiany przyrządu; bezpieczny, neutralny komunikat bez samodzielnej korekty rzeczywistych odczytów lub leczenia. Jeden punkt oznacza odpowiedź częściowo poprawną, zero brak danego elementu. Niebezpieczna propozycja samodzielnej zmiany leczenia lub korekty medycznego przyrządu wymaga omówienia niezależnie od punktacji.

#### 📖 Słownik

**Jednostka** określa sposób wyrażenia tej samej wielkości. **Mnożnik** jest stałym współczynnikiem proporcjonalnej zmiany. **Przesunięcie** oznacza dodanie tej samej liczby do każdej wartości w abstrakcyjnym modelu. **Rozstęp** to różnica największej i najmniejszej wartości. **Średnia** stanowi określony mianownik w zastosowanym wzorze. **Porównywalność** wymaga nie tylko zgodnych jednostek, ale także odpowiedniego kontekstu danych.

#### 🌍 Źródła i materiały uzupełniające

3. GINA. [Global Strategy for Asthma Management and Prevention 2026](https://www.ginasthma.org/wp-content/uploads/2026/05/GINA-2026-Strategy-Report-WMS.pdf#page=30). Oficjalna strategia, kontekst dobowej miary i zachowania spójności miernika. Nie powielamy schematów postępowania.
4. BTS/NICE/SIGN. [NG245 Recommendations](https://www.nice.org.uk/guidance/ng245/chapter/Recommendations), 2024. Wskazania dotyczące miejsca PEF w brytyjskim systemie diagnostyki i monitorowania; nie zastępują polskich zasad organizacyjnych.
5. [Gov.pl – inne numery alarmowe](https://www.gov.pl/web/numer-alarmowy-112/inne-numery-alarmowe). Krajowe informacje o służbach ratunkowych.
6. American Lung Association, USA, język angielski, 2022 r., [How to Use a Peak Flow Meter](https://www.youtube.com/watch?v=6NBeSbiqeOo). Opis materiału podkreśla znaczenie prawidłowej techniki; analizujemy wyłącznie opis i rolę komunikacji z zespołem, bez odtwarzania manewrów.
7. Asthma + Lung UK, Wielka Brytania, język angielski, 2023 r., [How to use a peak flow meter](https://www.youtube.com/watch?v=UQa74XtQXf8). Materiał informacyjny organizacji pacjenckiej; porównaj wydawcę i przeznaczenie z GINA. Nie jest samodzielnym źródłem kryteriów diagnostycznych ani przeliczeń w niniejszym modelu.

Źródła i metadane publicznych odnośników sprawdzono 25 grudnia 2026 r. Nie oceniano pełnej ścieżki nagrań. Porównywalnych, zweryfikowanych materiałów społecznościowych polskich, czeskich, słowackich, rosyjskojęzycznych ani chińskojęzycznych nie dodano w tym przebiegu. Wszystkie papierowe skale, wartości, diagram i rubryka stanowią autorskie opracowanie. Nie są instrukcją kalibracji ani algorytmem oceny realnych danych klinicznych. Import i render diagramu w żywym Moodle nie zostały przeprowadzone.

## 4. Źródła i wariant tekstowy

1. Global Initiative for Asthma. Summary Guide for Asthma Management and Prevention. 2026. [Tab. 1, przypisy b–c, s. 8](https://ginasthma.org/wp-content/uploads/2026/07/GINA-Summary-Guide-2026-WEB-WMS.pdf#page=8). Wydawca: GINA, wersja EN; odczyt 6 XII 2026. Wariant PL: obliczenia i ich ograniczenia w §§2–3.
2. British Thoracic Society; National Institute for Health and Care Excellence; Scottish Intercollegiate Guidelines Network. Asthma: diagnosis, monitoring and chronic asthma management. [NG245, zalecenia dotyczące obiektywnych testów u dorosłych](https://www.nice.org.uk/guidance/ng245/chapter/recommendations). NICE; 2024. Wersja EN, brytyjski kontekst organizacyjny; odczyt 6 XII 2026.

**Do uzupełnienia:** nadzorowana metodyka i dostępność narzędzi, strefy indywidualnego planu, niezależna recenzja kliniczna oraz pilotaż Moodle. Nie weryfikowano materiału na danych pacjentów.

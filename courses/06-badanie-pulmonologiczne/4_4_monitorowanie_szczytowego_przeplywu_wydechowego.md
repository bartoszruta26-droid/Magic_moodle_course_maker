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


### 3.4. Pracownia rachunkowa: średnia z odsetków a odsetek z zagregowanych liczb

GINA 2026 [1] opisuje średnią z wartości obliczanych osobno dla kolejnych dni. To nie jest automatycznie iloraz sumy wszystkich rozstępów i sumy wszystkich średnich dziennych. Oba sposoby mogą dawać różne rezultaty, ponieważ poszczególne dni mają inne wartości mianownika. W tej stacji wykonujemy wyłącznie rachunki na fikcyjnych danych, nie wykorzystujemy pomiarów uczestników ani nie próbujemy diagnozować astmy.

| Dzień | Dwie wartości, l/min | Rozstęp | Średnia pary | Amplituda względem średniej |
|---|---:|---:|---:|---:|
| A | 180 i 220 | 40 | 200 | 20% |
| B | 380 i 420 | 40 | 400 | 10% |
| C | 500 i brak | nieobliczalny | nieobliczalna | brak |
| D | 310 i 350, różne urządzenia | nie obliczamy wspólnej miary | — | nieporównywalne |

Średnia z dwóch prawidłowo przypisanych odsetków wynosi (20 + 10)/2 = 15%. Jeżeli ktoś zsumował rozstępy i średnie par, otrzymałby 100 × (40 + 40)/(200 + 400) ≈ 13,33%. Nie są to identyczne procedury rachunkowe: w drugim przypadku większe mianowniki mają większy wpływ na wynik. Nauczyciel nie porównuje żadnej z wartości z klinicznym progiem. To tylko dwa porównywalne dni z czterech przykładowych, nie pełen dzienniczek potrzebny do decyzji klinicznej.

Wariant z wyjaśnieniem dla ucznia: jeżeli oblicza się najpierw miarę dla każdego dnia, a następnie średnią arytmetyczną tych miar, każdy ocenialny dzień ma taki sam udział w średniej. Nie wolno zastąpić tego wyniku ilorazem sum bez sprawdzenia, czy jest to miara opisana w danym dokumencie. W [GINA Strategy Report 2026](https://www.ginasthma.org/wp-content/uploads/2026/05/GINA-2026-Strategy-Report-WMS.pdf#page=30) [3] oraz skróconym przewodniku [1] odczytaj opis wzoru i zakresu serii. Porównaj to z celem zapisu w NG245 [2]; nie utożsamiaj dwóch ścieżek oceny tylko dlatego, że oba dokumenty używają słowa „zmienność”.

#### Karty kontroli arkusza

| Karta | Błąd w syntetycznym eksporcie | Wzorcowy zakres naprawy |
|---|---|---|
| AR1 | Liczba 20 wpisana w arkuszu bez jednostki lub znaku procentu | Ustalić definicję kolumny. Nie przyjmować automatycznie procentu. |
| AR2 | Średnia z dwóch odsetków zastąpiona przez iloraz sum | Przeliczyć zgodnie z opisem wybranej miary; podać oba rachunki jako niezamienne. |
| AR3 | Dzień bez odczytu wieczornego oznaczono jako 0% | Zastąpić nieprawidłowy status informacją o braku drugiego wyniku. |
| AR4 | Dwa wyniki pochodzą z różnych urządzeń | Oznaczyć ograniczenie porównywalności, nie stosować wymyślonej korekty. |
| AR5 | W raporcie zamieniono PEF w l/min na objętość w litrach | Ustalić rzeczywistą wielkość fizyczną i jednostkę. |
| AR6 | Nagłe pogorszenie stanu, a formularz jest niekompletny | Nie opóźniać właściwej pomocy dla wypełnienia obliczeń. |

Uczestnik otrzymuje wydruk tabeli, kalkulator i pustą kartę kontroli. Najpierw przepisuje liczby bez zaokrąglania, następnie zaznacza kolumny potrzebne do ustalenia porównywalności. Oblicza dzienną miarę tylko dla dostępnych, porównywalnych par. W ostatniej kolumnie zapisuje status: ocenialna, niepełna lub porównywalność do ustalenia. W syntetycznej serii celowo nie uzupełniamy brakujących liczb. Przed przekazaniem wyniku sprawdzamy, czy obliczono średnią z tych miar, które zostały wcześniej prawidłowo określone, oraz jawnie podajemy liczbę par.

### 3.5. Pracownia korekty po przekazaniu błędnej miary

Na fikcyjnej karcie zapisano, że przekazano wynik 13,33% jako średnią dobowej zmienności. Dalsza kontrola ukazuje, że był to iloraz sum, a nie średnia odsetków. Kursant zapisuje źródło poprzedniego wyniku, rodzaj błędu i skorygowany opis. Nie usuwa mechanicznie informacji o wcześniejszym przekazie ani nie przypisuje osobie celowego fałszowania. Odpowiedzialny odbiorca powinien wiedzieć, którego wyniku dotyczy korekta; na zajęciach nie wysyła się rzeczywistych wiadomości.

Notatka wzorcowa: „W próbce czterech fikcyjnych dni ocenialne są dwie pary. Dzienna amplituda wyniosła 20% oraz 10%, a ich średnia 15%. Wartość 13,33% wynikała z innej procedury agregacji i nie powinna być opisana jako średnia dobowych odsetków. Brak podstaw do wnioskowania o całej serii klinicznej.” Zapis zawiera zarówno wynik, jak i mianownik oraz ograniczenia. Nauczyciel ocenia poprawność obliczenia, rzetelną korektę i umiejętność wyjaśnienia różnicy prostym językiem.


### 3.6. Interaktywna mapa rachunku do pilotażu

[Pakiet H5P – Pary, miara, średnia, brak](h5p/4_4_mapa_pef.h5p) (639489 B) zawiera mapę z czterema hotspotami, cztery graficzne etapy wybierane przez użytkownika, autorską animację GIF (4 klatki, 3,2 sekundy, bez pętli) oraz trzy pytania obliczeniowe z objaśnieniami. Alternatywa tekstowa: sprawdź parę, oblicz odsetek względem właściwego mianownika, uśrednij wartości dobowe i oznacz braki. Nie jest to narzędzie diagnostyczne ani plan leczenia. Pakiet content-only wymaga zgodnych bibliotek wskazanych w manifeście. Struktura ZIP, sumy kontrolne i klatki GIF zostały sprawdzone programowo; odtwarzanie, dostępność, animacje przejścia i import Moodle pozostają do pilotażu.

### 3.7. Pracownia kontroli pełnej serii: identyfikatory, sesje i zaokrąglenia

W dokumentacji modelowej jeden dzień może mieć kilka wpisów pochodzących z różnych wersji eksportu. GINA [1,3] rozróżnia zapis wartości sesyjnej od dziennej zmienności oraz średniej dobowych wartości w okresie obserwacji. Zanim kalkulator połączy liczby, należy sprawdzić, czy wiersze odpowiadają rzeczywistym, odrębnym sesjom. Fikcyjna tabela nie wymaga pomiaru u uczestnika ani stosowania leków; nie służy wyznaczaniu progów diagnostycznych.

| Karta | Dane w fikcyjnym pliku | Decyzja o jakości danych |
|---|---|---|
| Q1 | Tę samą sesję zapisano dwa razy pod identycznym identyfikatorem i z identyczną liczbą | Po potwierdzeniu tożsamości traktuj jako jeden zapis sesji. |
| Q2 | Dwa wiersze z tym samym identyfikatorem zawierają różne wartości i brak informacji o wersji | Nie wybieraj większej wartości; odnotuj rozbieżność do sprawdzenia. |
| Q3 | Wiersze są z dwóch kolejnych dni, ale oba mają etykietę „wieczór” | Nie twórz z nich jednej pary dziennej. |
| Q4 | Plik podaje czas eksportu zamiast czasu sesji | Nie przypisuj wyniku do pory dnia na podstawie eksportu. |
| Q5 | Pierwszy zapis z miernika A, drugi z miernika B, dwie różne wersje raportu | Oznacz ograniczenie porównywalności, nie stosuj stałego współczynnika. |
| Q6 | Ten sam odczyt podano w l/min i opisano drugi raz jako l/s | Ustal źródło i jednostkę; nie przeliczaj na podstawie domysłu o pomyłce. |

Celem Q1 nie jest automatyczne usuwanie z rejestru każdego identycznego odczytu. Wartość PEF może się powtarzać w różnych sesjach. Dopiero zgodność identyfikatora, daty, kategorii i pochodzenia pozwala odróżnić duplikat danych od odrębnego wyniku. W Q2 dwie wersje tego samego pomiaru wymagają wyjaśnienia, nie konstruujemy nowego maksimum z wierszy wersji. Zapis o korekcie powinien zachować informację o pierwotnej wartości, rzeczywistym źródle sprostowania i tym, czy odbiorca otrzymał aktualny raport.

#### Rachunek na dwóch parach bez przedwczesnego zaokrąglania

Dwie fikcyjne pary pochodzą z tego samego modelowego urządzenia. Pierwsza zawiera wartości 385 i 420 l/min, druga 400 i 425 l/min. Dla pierwszej średnia pary to 402,5 l/min, rozstęp wynosi 35 l/min, a odsetek to 100 × 35/402,5 ≈ 8,696%. Dla drugiej średnia to 412,5 l/min, rozstęp 25 l/min, więc odsetek wynosi 100 × 25/412,5 ≈ 6,061%. Średnia z niezagregowanych odsetków ≈ 7,378% (7,38% po zaokrągleniu). Gdyby najpierw zaokrąglić odsetki do pełnych procentów, uzyskalibyśmy 9% i 6%, a następnie 7,5%. Nie są to identyczne wyniki. W ćwiczeniu zachowaj precyzję pośrednią i podaj uzgodnioną liczbę miejsc po przecinku w podsumowaniu. Nie jest to wskazanie klinicznego poziomu dokładności ani klasyfikacja.

Kursant sprawdza poprawność arytmetyczną i niezależnie ocenia tożsamość obu par. Jeżeli jeden wynik sesyjny okaże się nieustalony, nie można włączyć danej pary do rachunku tylko dlatego, że wcześniej wykonano działanie matematyczne. Wówczas zachowujemy dostępną wartość, lecz odnotowujemy przyczynę braku miary dziennej.

### 3.8. Przygotowanie krótkiego raportu o kompletności

Załóżmy, że spośród czternastu planowanych fikcyjnych dni dwanaście ma oba pola sesyjne wypełnione, lecz w dwóch spośród tych dwunastu użyto różnych urządzeń bez wyjaśnionej porównywalności. Wtedy dziesięć dni jest ocenialnych według modelowych warunków ćwiczenia. Liczymy 12/14 ≈ 85,7% dni z wypełnionymi polami i 10/14 ≈ 71,4% dni z ocenialnymi parami. Wskaźniki odnoszą się do tej samej planowanej liczby dni, ale mierzą różne cechy jakości. Wynik obliczony z dziesięciu par nie powinien zostać opisany jako pełna czternastodniowa seria. Nie przyjmujemy uniwersalnej zasady, że określony procent brakujących dni klinicznie zawsze dopuszcza interpretację.

Porównaj zapis z [GINA Strategy Report 2026, przypisy do ramki 1-2](https://www.ginasthma.org/wp-content/uploads/2026/05/GINA-2026-Strategy-Report-WMS.pdf#page=30), EN, oraz [NG245, zalecenia](https://www.nice.org.uk/guidance/ng245/chapter/Recommendations), EN. Wskaż nazwę miary, jej cel i okres, bez przenoszenia progów pomiędzy dokumentami. Przed przekazaniem zapisu nauczyciel sprawdza, czy uczestnik nie pominął mianownika i brakujących danych. W stanie nagłego zagrożenia nie wolno uzależniać pomocy od wcześniejszego uzupełnienia dzienniczka.

## 4. Źródła i wariant tekstowy

1. Global Initiative for Asthma. Summary Guide for Asthma Management and Prevention. 2026. [Tab. 1, przypisy b–c, s. 8](https://ginasthma.org/wp-content/uploads/2026/07/GINA-Summary-Guide-2026-WEB-WMS.pdf#page=8). Wydawca: GINA, wersja EN; odczyt 6 XII 2026. Wariant PL: obliczenia i ich ograniczenia w §§2–3.
2. British Thoracic Society; National Institute for Health and Care Excellence; Scottish Intercollegiate Guidelines Network. Asthma: diagnosis, monitoring and chronic asthma management. [NG245, zalecenia dotyczące obiektywnych testów u dorosłych](https://www.nice.org.uk/guidance/ng245/chapter/recommendations). NICE; 2024. Wersja EN, brytyjski kontekst organizacyjny; odczyt 6 XII 2026.

3. GINA. Strategy Report 2026, odsyłacz w §3.4; EN, odczyt 26 XII 2026.

**Do uzupełnienia:** nadzorowana metodyka i dostępność narzędzi, strefy indywidualnego planu, niezależna recenzja kliniczna oraz pilotaż Moodle. Nie weryfikowano materiału na danych pacjentów.

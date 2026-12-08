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

## 4. Źródła i wariant tekstowy

1. Global Initiative for Asthma. Summary Guide for Asthma Management and Prevention. 2026. [Tab. 1, przypisy b–c, s. 8](https://ginasthma.org/wp-content/uploads/2026/07/GINA-Summary-Guide-2026-WEB-WMS.pdf#page=8). Wydawca: GINA, wersja EN; odczyt 6 XII 2026. Wariant PL: obliczenia i ich ograniczenia w §§2–3.
2. British Thoracic Society; National Institute for Health and Care Excellence; Scottish Intercollegiate Guidelines Network. Asthma: diagnosis, monitoring and chronic asthma management. [NG245, zalecenia dotyczące obiektywnych testów u dorosłych](https://www.nice.org.uk/guidance/ng245/chapter/recommendations). NICE; 2024. Wersja EN, brytyjski kontekst organizacyjny; odczyt 6 XII 2026.

**Do uzupełnienia:** nadzorowana metodyka i dostępność narzędzi, strefy indywidualnego planu, niezależna recenzja kliniczna oraz pilotaż Moodle. Nie weryfikowano materiału na danych pacjentów.

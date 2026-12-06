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

Użyj [karty dzienniczka PEF](materialy/4_4_karta_dzienniczka_pef.csv) albo przepisz cztery kolumny. Dla PD1–PD2 średnia dwóch **ćwiczeniowych** wartości dobowych wynosi 5%. Raport powinien zawierać „2 z 4 wierszy porównywalne” oraz przyczyny wyłączenia PD3 i PD4. Nie oznaczaj takiej próbki jako prawidłowej lub nieprawidłowej klinicznie. Prowadzący może wykorzystać [trzy pytania GIFT](question-bank/4_4.gift); to plik źródłowy z kluczem, nie quiz uczestnika.

## 4. Źródła i wariant tekstowy

1. Global Initiative for Asthma. Summary Guide for Asthma Management and Prevention. 2026. [Tab. 1, przypisy b–c, s. 8](https://ginasthma.org/wp-content/uploads/2026/07/GINA-Summary-Guide-2026-WEB-WMS.pdf#page=8). Wydawca: GINA, wersja EN; odczyt 6 XII 2026. Wariant PL: obliczenia i ich ograniczenia w §§2–3.
2. British Thoracic Society; National Institute for Health and Care Excellence; Scottish Intercollegiate Guidelines Network. Asthma: diagnosis, monitoring and chronic asthma management. [NG245, zalecenia dotyczące obiektywnych testów u dorosłych](https://www.nice.org.uk/guidance/ng245/chapter/recommendations). NICE; 2024. Wersja EN, brytyjski kontekst organizacyjny; odczyt 6 XII 2026.

**Do uzupełnienia:** nadzorowana metodyka i dostępność narzędzi, strefy indywidualnego planu, niezależna recenzja kliniczna oraz pilotaż Moodle. Nie weryfikowano materiału na danych pacjentów.

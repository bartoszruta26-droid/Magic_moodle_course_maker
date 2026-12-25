# 6.6. Zadanie uczestnika – dwie konwencje bilansu i pochodzenie składników

**Pakiet dydaktyczny modułu 6: diagnostyka różnicowa zaburzeń metabolicznych, powiązany z [rozdziałem 6.6, szczególnie § 13.2](../../6_6_diagnostyka_roznicowa_zaburzen_metabolicznych.md).** Czas: 80 minut. Maksymalnie 12 pkt za sześć zadań, osobno 12 pytań GIFT służących utrwaleniu wiedzy. Nie jest to egzamin potwierdzający umiejętności kliniczne lub uprawnienia do interpretacji rzeczywistych badań.

Przedmiotem zadania jest czytanie konwencji matematycznej wyniku pochodnego. Wszystkie liczby w tabelach są umownymi znacznikami na kartach papierowych. Nie są wynikami elektrolitów, gazometrii, wartościami referencyjnymi ani parametrami pacjentów. Nie wykonujemy badań, nie pobieramy materiału, nie stosujemy dawek, korekt laboratoryjnych ani progów klinicznych. Nie proponujemy diagnozy ani planu leczenia. W przypadku rzeczywistego nagłego zagrożenia zdrowia lub życia pomoc należy uruchomić natychmiast, nie oczekując na ukończenie obliczeń.

## 1. Teoria, cele i przygotowanie 📚

W endokrynologii ocena równowagi kwasowo-zasadowej może obejmować wielkości mierzone bezpośrednio i wartości wyprowadzane z kilku oznaczeń. Jednym z przykładów jest luka anionowa. W piśmiennictwie fachowym występują konwencje obejmujące oraz pomijające oznaczenie potasu. Przy różnych konwencjach wartość liczbowa i stosowne zakresy referencyjne mogą być odmienne. Potwierdza to badanie dotyczące harmonizacji wybranych parametrów obliczanych w chemii klinicznej [1] oraz podręcznik Royal College of Pathologists of Australasia [2]. Nie oznacza to jednak, że obliczony wynik jest bezpośrednim pomiarem określonej substancji lub że można go interpretować bez danych o laboratorium, metodzie i pacjencie.

Konsensus dotyczący ostrych stanów hiperglikemicznych u dorosłych z 2024 r. [3] przedstawia znaczenie różnorodnych danych w ocenie kwasicy ketonowej i ograniczenia luki anionowej w tym zastosowaniu. Nie jest ona uniwersalnym samodzielnym kryterium klinicznym. Z tego względu potrzeby pilnej profesjonalnej oceny nie wolno wykluczać na podstawie pojedynczej wartości pochodnej. Źródła służą tu zrozumieniu ograniczeń raportu, nie odtwarzaniu sposobów rozpoznawania, pobierania próbek i leczenia.

Cele ćwiczenia:

- ustalić definicję pozornie identycznie nazwanych wyników obliczanych w dwóch konwencjach;
- obliczyć modelowe Q0 i Q1 i zachować ich składowe;
- pokazać, że różnica wyników po zmianie konwencji może wystąpić bez zmiany wejściowych danych;
- zidentyfikować niespójny moment, niezgodną skalę i brak składnika bez samodzielnego uzupełniania;
- odróżnić korektę raportu od nowej obserwacji;
- przekazać ograniczenie i rozpoznać priorytet alarmu niezależnie od wyniku.

Potrzebne są wydrukowane tabele, kartka na rachunki i prosty kalkulator. Pracuj wyłącznie na podanych danych. Jeśli wynik jest ujemny, zachowaj znak: w arytmetycznej grze nie określa on stanu zdrowia. Jeśli wyniku nie można ustalić, zapisz U (nieustalone). Nie zastępuj nieznanej wartości zerem i nie korzystaj z informacji o rzeczywistych pacjentach.

## 2. Model i przykład rozwiązany 🧮

W sztucznym modelu każda z czterech liczb ma tę samą umowną skalę żetonów. Wprowadzamy dwie jawnie ustalone konwencje: Q0 = A − (B + C), Q1 = (A + D) − (B + C). Dodatkowy składnik D jest wymagany tylko dla Q1. Nie odwzorowuje się skali medycznych oznaczeń, a oznaczenia literowe nie odpowiadają konkretnej substancji. Są to dwa różne działania na tych samych wejściach. Zależność Q1 − Q0 = D wynika z algebry wtedy, gdy wszystkie wykorzystane liczby są zgodne, pochodzą z tego samego modelu, momentu i wersji.

| Model | A | B | C | D | Q0 | Q1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| R, T0 | 30 | 13 | 8 | 4 | 9 | 13 |
| R, T1 | 30 | 13 | 8 | 7 | 9 | 16 |
| S, T0 | 30 | 13 | 8 | U | 9 | U |

W R/T0 Q0 = 30 − 21 = 9, a Q1 = 34 − 21 = 13. Ich różnica to 4, dokładnie wartość D z tej samej karty. Nie są to dwa pomiary, lecz dwa działania. W R/T1 wartości A, B i C nie zmieniły się, natomiast D wzrosło do 7. Q0 nadal wynosi 9, Q1 wzrasta do 16. Z samego Q0 nie można odtworzyć D. Z samego Q1 nie można wyciągnąć wniosku, że A wzrosło.

W S/T0 brak D, a zatem możemy podać Q0 = 9, ale Q1 pozostaje U. Nie wolno przypisać Q1 wyniku 9 z powodu braku D, bo to zastąpienie nieznanej wartości zerem. Nie wolno też przenieść D = 4 z R/T0, mimo że pozostałe liczby są identyczne. Modele R i S są odrębne.

Po zmianie konwencji odbiorca raportu powinien widzieć, jak zdefiniowano wynik oraz jakie wejścia wykorzystano. Sama zmiana nazwy lub konwencji nie jest nową obserwacją. W prawdziwych badaniach sposób wyznaczania zakresu referencyjnego i ewentualnego wpływu zmian metody należy do specjalistów, dlatego w zadaniu nie stosujemy żadnych rzeczywistych wartości progowych.

```mermaid
flowchart TD
    A["Karta wartości i definicja Q"] --> B["Sprawdź model, moment, skalę i wersję"]
    B --> C{"Czy znane potrzebne składniki?"}
    C -->|Nie| D["Oznacz wynik U i brak"]
    C -->|Tak| E["Policz według wskazanej konwencji"]
    E --> F["Zachowaj wejścia i nazwę konwencji"]
    D --> G["Przekaż ograniczenie bez rozpoznania"]
    F --> G
    H["Odrębny komunikat o nagłym zagrożeniu"] --> I["Przerwij obliczenia i zgłoś alarm"]
```

**Odpowiednik tekstowy:** ustal definicję i źródło danych oraz sprawdź potrzebne składniki. Brak danych oznacza U, a przy zgodnych danych liczymy wyłącznie wybrany model. Zachowujemy wszystkie wejścia, nazwę i ograniczenia wyniku. Osobny komunikat o zagrożeniu ma pierwszeństwo; przerywamy ćwiczenie bez czekania na obliczenia.

## 3. Materiały do wykonania zadania

Kolejne fikcyjne karty:

| Karta | Moment i wersja | A | B | C | D | Uwaga |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| M1 | T0-v1 | 42 | 20 | 12 | 6 | zgodna |
| M2 | T1-v1 | 42 | 20 | 12 | 8 | zgodna |
| M3 | T2-v1 | 42 | 21 | 11 | 8 | zgodna |
| N1 | T0-v1 | 42 | 20 | 12 | U | brak D |
| N2 | T0-v2 | 42 | 20 | 12 | 6 | D odnaleziono z T0 |
| N3 | T1-v1 | 42 | 21 | 13 | 6 | D pochodzi z T0 |
| N4 | T2-v1 | 42 | 21 | 11 | 8 | C z innej, niezdefiniowanej skali |

Modele M i N są odrębne. Karta N2 zastępuje dla N wcześniejszy zapis N1; moment T0 pozostaje ten sam. N3 nie ma potwierdzonego D dla swojego T1. W N4 skala C nie jest porównywalna i brak przeliczenia zatwierdzonego dla gry. W żadnym z tych przypadków nie wolno tworzyć dodatkowych danych.

Wykonuj zadania w następującym porządku. Przeznacz 15 min na teorię i przykład, 25 min na zadania 1–3, 25 min na zadania 4–5, 15 min na zadanie 6 i sprawdzenie własnych odpowiedzi. Jeśli prowadzący w dowolnym momencie odczyta komunikat alarmowy, przerwij obliczenia i przekaż informację w symulacji. Nie wykonuj rzeczywistego połączenia ani czynności medycznych.

### Zadanie 1. Dwie konwencje (2 pkt)

Oblicz Q0 i Q1 na M1 i M2, podaj różnice Q1 − Q0 dla obu kart oraz określ, która składowa wyjaśnia zmianę Q1 między nimi. Czy stała wartość Q0 potwierdza stałość wszystkich czterech danych?

### Zadanie 2. Taki sam bilans, odmienny skład (2 pkt)

Oblicz Q0 i Q1 dla M3. Porównaj składowe M2 i M3. Czy identyczne wartości dwóch bilansów pozwalają odtworzyć wejściowe B i C? Pokaż, jakie zmiany się znoszą w obu obliczeniach.

### Zadanie 3. Brak składnika i wersja (2 pkt)

Dla N1 i N2 podaj, które wyniki są obliczalne. Odnotuj Q0, Q1 i wersję. Czy wzrost liczby zweryfikowanych wyników pomiędzy zapisami oznacza zmianę stanu w dodatkowym momencie?

### Zadanie 4. Niespójność danych (2 pkt)

Podaj status Q0 i Q1 dla N3 oraz N4. Wskaż, której niezgodności dotyczy każda karta, i wyjaśnij dlaczego nie wolno zastąpić składnika wynikiem z innego modelu. Nie twórz konwersji skali dla N4.

### Zadanie 5. Granice wniosku oraz źródła (2 pkt)

Kolega przedstawia M1 jako wynik Q0 = 10, a tę samą kartę według Q1 = 16 i twierdzi, że jest to pogorszenie o 60%. Napisz, dlaczego jego wniosek jest nieuprawniony nawet przy poprawnym procencie 6/10. Wskaż jedno źródło dotyczące konwencji laboratoryjnej oraz jedno dotyczące ograniczeń używania pojedynczego wskaźnika w ostrym stanie metabolicznym. Podaj ich rodzaj, tytuł i zakres.

### Zadanie 6. Komunikat alarmowy (2 pkt)

Prowadzący odczytuje kartę: „W chwili 8 scenariusza wystąpiło nagłe pogorszenie kontaktu i oddychania; jeden wynik pochodny jest niekompletny”. Inny uczestnik chce najpierw uzupełnić Q1. Zapisz krótki neutralny meldunek oraz właściwy priorytet. W rzeczywistej sytuacji nagłego bezpośredniego zagrożenia zdrowia lub życia w Polsce należy wezwać pomoc (112 lub 999) [4]. Na zajęciach nie wykonujemy faktycznego telefonu.

## 4. Źródła i materiały medialne 🌍

Sprawdzono publiczne opisy i adresy 25.12.2026. Nie odtwarzano materiałów wideo, nie kopiowano treści ani nie wykonuje się procedur omawianych przez źródła kliniczne.

1. [Harmonising Reference Intervals for Three Calculated Parameters used in Clinical Chemistry](https://pmc.ncbi.nlm.nih.gov/articles/PMC5111242/), 2016, EN, pierwotna praca dotycząca metod i zakresów parametrów pochodnych.
2. Australia, RCPA, [Anion gap](https://www.rcpa.edu.au/pathology-resources/rcpa-manual/pathology-tests/a/anion-gap), EN, podręcznik towarzystwa; dla prowadzącego, nie do stosowania klinicznych wartości.
3. ADA/EASD/JBDS/AACE/DTS, [Hyperglycemic Crises in Adults With Diabetes: A Consensus Report](https://pmc.ncbi.nlm.nih.gov/articles/PMC11272983/), 2024, EN, konsensus specjalistyczny o ocenie ostrych stanów i ograniczeniach wskaźników.
4. PL, Centrum e-Zdrowia, [Pogotowie i numer alarmowy](https://pacjent.gov.pl/pogotowie-i-numer-alarmowy), PL. Sytuacja nagłego zagrożenia.
5. PL, Polskie Towarzystwo Diabetologiczne, [Zalecenia kliniczne 2026](https://ptdiab.pl/zalecenia-ptd/zalecenia-kliniczne-dotyczace-postepowania-u-osob-z-cukrzyca-2026), PL, bieżący dokument wydawcy – szerszy niż zadanie.
6. CZ, MEFANET, [Ketoacidóza – Úvod](https://games.mefanet.cz/index.php?id=1729&pg=home), CS, publiczny wstęp akademickiego materiału; porównaj grupę adresatów, nie korzystaj z części proceduralnej.
7. SK, Ministerstwo Zdrowia, [Štandardný postup DIA DM2T](https://mzsr.sk/Zdroje?%2FSources%2Fdokumenty%2FSDTP%2Fstandardy%2F15-11-2023%2FDIA_DM2T.pdf=), SK, 2023, dokument dotyczący innego, szerszego problemu. Rozpoznaj ograniczenie zakresu.
8. WHO, [Диабет](https://www.who.int/ru/news-room/fact-sheets/detail/diabetes) i [糖尿病](https://www.who.int/zh/news-room/fact-sheets/detail/diabetes), 2026, RU i ZH, dwie wersje językowe jednego źródła. Nie są niezależnymi badaniami.
9. USA, American Diabetes Association, [Management of Hyperglycemic Crises in Adults with Diabetes – YouTube](https://www.youtube.com/watch?v=0Ak8kV10FJg), 2026 według publicznej metryki, EN. Materiał społecznościowy towarzystwa; porównaj wydawcę i rodzaj materiału z konsensusem [3]. Nie wykonujemy przedstawianych działań.

Materiał do niezależnej recenzji klinicznej i dydaktycznej; próbnego importu Moodle nie wykonywano.

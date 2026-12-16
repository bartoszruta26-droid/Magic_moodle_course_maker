# Moodle: wykonalny przydział a kolejność wybierania pytań

**Cel:** w fikcyjnym quizie endokrynologicznym odróżnić dowód, że można dobrać różne pytania, od dowodu, że każdy dopuszczalny pierwszy wybór pozostawi takie rozwiązanie. Obsadzamy jedną pozycję A i jedną B, bez powtórzeń. To model papierowy, nie opis algorytmu Moodle.

| Pule pytań | Przykład | Wniosek |
| --- | --- | --- |
| A: Q1, Q2. B: Q2. | A = Q1, B = Q2. | Istnieje poprawne przypisanie obu pozycji. |
| Te same pule, w papierowej symulacji A wybiera jako pierwsza i bierze Q2; nie cofamy wyboru. | B nie ma wtedy innego pytania. | Nie każdy pierwszy wybór się powiedzie w tym modelu. Nie wynika z tego, jak zachowa się Moodle. |
| A: Q1, Q2. B: Q3, Q4. | Każdy wybór z A pozostawia obie opcje B. | Pule są rozłączne, więc w tym przykładzie problem konfliktu między A i B nie występuje. |

**Klucz (4 pkt):** 1 pkt za każdy przypadek i 1 pkt za wskazanie różnicy między dowodem arytmetycznym a testem rzeczywistej konfiguracji. W kopii testowej odnotuj filtry i identyfikatory, sprawdź różne warianty prób i nie traktuj jednego udanego uruchomienia jako gwarancji wszystkich konfiguracji.

**Źródło:** [MoodleDocs: losowanie pytań bez powtórzeń w próbie](https://docs.moodle.org/503/en/mod/quiz/edit#Adding_a_random_question). Przebieg z wyborem kolejno A i B jest umowną symulacją.

**Materiał poprzedzający:** [Nakładające się pule a liczba pozycji](moodle-nakladanie-pul-a-liczba-pozycji.md).

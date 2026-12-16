# Moodle: pusta pula a za mało pytań na wszystkie losowania

**Cel:** w fikcyjnym quizie endokrynologicznym rozpoznać, czy filtr nie pozostawia żadnego pytania, czy pula nie wystarcza do obsadzenia wszystkich pozycji. Trzy pozycje losowe korzystają z tej samej kategorii i tego samego tagu. Pytanie dodane na stałe nie może pojawić się ponownie w losowaniu w tej próbie.

| Fikcyjna konfiguracja | Pytania dostępne do losowania | Wniosek |
| --- | ---: | --- |
| Po zastosowaniu filtra nie ma żadnego pasującego pytania. | 0 | Pula pusta. Należy sprawdzić zakres kategorii i tag. |
| Pasują Q1, Q2 i Q3, ale Q2 jest już ustawione na stałe w quizie. | 2 | Pula niepusta, lecz za mała: Q1 i Q3 nie obsadzą trzech pozycji. |
| Pasują Q1, Q2, Q3 i Q4; Q2 jest ustawione na stałe. | 3 | Przy tych założeniach wystarcza. Obsada to Q1, Q3 i Q4 w zmiennej kolejności, bez dodatkowego wyboru pytań. |

**Klucz (4 pkt):** 1 pkt za liczebność w każdym wierszu, dodatkowy punkt za wyjaśnienie, dlaczego w ostatnim wierszu próby mogą różnić się układem, ale nie zestawem wylosowanych pytań. Przed użyciem quizu sprawdź konfigurację na koncie testowym; nie poszerzaj filtra tylko po to, aby pozbyć się błędu, jeśli nowe pytania obejmują inny zakres.

**Źródło:** [MoodleDocs: pytania losowe i brak powtórzeń w próbie](https://docs.moodle.org/503/en/mod/quiz/edit#Adding_a_random_question). Liczebności i wnioski w tabeli są wynikami zastosowania tej reguły do fikcyjnego banku.

**Materiał poprzedzający:** [Pusta pula a pusta kategoria](moodle-pusta-pula-a-pusta-kategoria.md).

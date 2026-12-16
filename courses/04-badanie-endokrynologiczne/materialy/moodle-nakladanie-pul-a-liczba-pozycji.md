# Moodle: dwie wystarczające pule osobno mogą nie wystarczyć razem

**Cel:** sprawdzić, czy można obsadzić cztery pozycje w fikcyjnym quizie endokrynologicznym: dwie z filtra A i dwie z filtra B, bez powtórzenia tej samej pozycji banku w próbie. Identyfikatory Q są umowne; ćwiczenie nie opisuje algorytmu kolejności losowania w Moodle.

| Wariant | Pula A | Pula B | Ocena konfiguracji |
| --- | --- | --- | --- |
| 1 | Q1, Q2 | Q2, Q3 | Każdy filtr osobno daje dwa pytania, ale łącznie są tylko trzy różne. Nie można obsadzić czterech pozycji bez powtórzenia. |
| 2 | Q1, Q2 | Q2, Q3, Q4 | Można wskazać przypisanie: A bierze Q1 i Q2, B bierze Q3 i Q4. Sam przykład nie potwierdza wszystkich zachowań rzeczywistej instancji. |
| 3 | Q1, Q2 | Q1, Q2, Q3, Q4 | Q1 jest dodatkowo obecne w quizie jako pytanie stałe. Po pozostawieniu go na stałej pozycji filtr A ma tylko Q2 dostępne do losowania i nie obsadzi dwóch pozycji. |

**Klucz (4 pkt):** 1 pkt za każdy wariant; dodatkowy punkt za opis metody kontroli: odnotuj identyfikatory wspólne dla filtrów i pytania stałe, a następnie sprawdź kilka prób w testowej kopii quizu. Nie licz sumy rozmiarów pul jako puli różnych pytań.

**Źródło:** [MoodleDocs: pytania losowe i brak powtórzeń](https://docs.moodle.org/503/en/mod/quiz/edit#Adding_a_random_question). Rozpiski Q są fikcyjnymi przykładami wynikającymi z tej reguły.

**Materiał poprzedzający:** [Pusta pula a za mało pytań na losowanie](moodle-pusta-pula-a-za-malo-pytan-na-losowanie.md).

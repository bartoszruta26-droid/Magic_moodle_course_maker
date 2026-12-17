# Moodle: ostatnia ukończona próba a otwarta próba

**Cel:** sprawdzić, czy wybór metody „Ostatnia ocena” działa odrębnie od rozpoczęcia kolejnej próby. To fikcyjny quiz pulmonologiczny z trzema dopuszczonymi próbami i wyłącznie pytaniami ocenianymi automatycznie. Przed pierwszym odczytem limit czasu nie został osiągnięty.

| Moment sprawdzenia | Próba 1 | Próba 2 | Próba 3 | Oczekiwana ocena przy metodzie „Ostatnia ocena” |
| --- | --- | --- | --- | ---: |
| Przed oddaniem trzeciej próby | Ukończona: 8/10 | Ukończona: 6/10 | W toku, bez oddania | 6/10 |
| Po oddaniu i automatycznym ocenieniu | Ukończona: 8/10 | Ukończona: 6/10 | Ukończona: 7/10 | 7/10 |

**Zadanie:** wyjaśnij, dlaczego samo otwarcie trzeciej próby nie oznacza zastąpienia 6/10 przez zero. Następnie odróżnij zmianę oceny po oddaniu od działania reguł upływu czasu.

**Klucz (4 pkt):** 1 pkt za 6/10 przed oddaniem; 1 pkt za odróżnienie stanu „w toku” od ukończonej próby z oceną 0; 1 pkt za 7/10 po ukończeniu; 1 pkt za wskazanie, że automatyczne oddanie lub nieuwzględnienie po upływie czasu zależy od konfiguracji. Na instancji testowej zanotuj osobno stan próby i ocenę kursanta; nie traktuj podglądu nauczyciela jako rzeczywistej próby uczestnika.

**Źródła:** [MoodleDocs: metoda oceny i zachowanie po upływie czasu](https://docs.moodle.org/503/en/Quiz_settings) oraz [kod kalkulatora Moodle 5.3: wybór ostatniej zakończonej próby](https://github.com/moodle/moodle/blob/MOODLE_503_STABLE/public/mod/quiz/classes/grade_calculator.php#L236-L265).

**Materiał poprzedzający:** [Przenoszenie odpowiedzi a ocena końcowa](moodle-przenoszenie-odpowiedzi-a-ocena-koncowa.md).

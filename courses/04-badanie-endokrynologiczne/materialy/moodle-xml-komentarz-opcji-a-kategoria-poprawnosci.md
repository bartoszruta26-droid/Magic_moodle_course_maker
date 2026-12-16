# Moodle XML: komentarz wybranej opcji a komentarz według poprawności

**Cel:** w dwóch fikcyjnych eksportach pytania wielokrotnego wyboru rozpoznać, czy zmieniła się uwaga dotycząca konkretnej odpowiedzi, czy wspólny komentarz do oceny próby. Punktacja pozostaje w przykładach identyczna.

| Zmiana w eksporcie | Wniosek |
| --- | --- |
| Zmieniono tylko `answer/feedback` opcji B. | Zmieniła się informacja przypisana do opcji B. Nie należy oznaczać jako zmienionych komentarzy dla wszystkich błędnych prób. |
| Zmieniono tylko `incorrectfeedback` na poziomie pytania. | Zmienił się komentarz przeznaczony dla niepoprawnego wyniku pytania. Nie wynika z tego zmiana tekstu przypisanego do opcji B. |
| Zmieniono `partiallycorrectfeedback`, ale nie zmieniono żadnego `answer/@fraction`. | Zmienił się komentarz dla częściowej poprawności, nie sposób przyznawania punktów. |

**Klucz (3 punkty):** po 1 punkcie za rozpoznanie zakresu i właściwy wniosek o punktacji. W kopii testowej wybierz po jednej kombinacji odpowiedzi dającej wynik poprawny, częściowy i błędny, a następnie odnotuj rodzaj widocznego komentarza w tym samym okresie przeglądu. Sama obecność tekstu w pliku nie dowodzi jego widoczności.

Źródła: [MoodleDocs: Moodle XML](https://docs.moodle.org/401/en/Moodle_XML_format#Multiple_choice) i [MoodleDocs: Combined feedback](https://docs.moodle.org/401/en/Multiple_Choice_question_type#Combined_feedback). Porównano pola z dokumentacją; nie importowano pytań.

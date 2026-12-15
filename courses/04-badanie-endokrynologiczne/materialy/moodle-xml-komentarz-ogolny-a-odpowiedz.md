# Moodle XML: komentarz ogólny a komentarz do odpowiedzi

**Cel:** przy porównaniu dwóch eksportów jednego fikcyjnego pytania odróżnić informację zwrotną pytania od informacji przypisanej do wybranej odpowiedzi. Treść pytania, punktacja i ustawienia losowania pozostają bez zmian.

| Zmiana w eksporcie | Co zapisać w przeglądzie |
| --- | --- |
| Zmieniono tylko tekst w `generalfeedback` bezpośrednio pod `question`. | Zmieniło się ogólne omówienie pytania. Nie stwierdzono zmiany komentarza przypisanego do odpowiedzi. |
| Zmieniono tylko `answer/feedback` przy odpowiedzi „Zapis B”. | Zmiana dotyczy odpowiedzi „Zapis B”. Porównaj ją według treści, nie litery wyświetlanej przy losowaniu. |
| Usunięto komentarz przy „Zapis B” i ten sam tekst wpisano w `generalfeedback`. | Tekst ocalał, ale zmienił się jego zakres. Porównanie całego pliku wyłącznie po obecności zdania przeoczyłoby zmianę. |

**Klucz (3 punkty):** po 1 punkcie za rozpoznanie zakresu w każdym wierszu. Nie utożsamiaj tych dwóch pól z komentarzami dla odpowiedzi poprawnych, częściowo poprawnych lub błędnych na poziomie całego pytania. Nie przewiduj widoczności na ekranie wyłącznie na podstawie eksportu banku; odrębnie sprawdź opcje przeglądu konkretnego quizu.

Źródła: [MoodleDocs: Moodle XML](https://docs.moodle.org/401/en/Moodle_XML_format) i [MoodleDocs: Review options](https://docs.moodle.org/401/en/Quiz_settings#Review_options). Zweryfikowano zakres pól według dokumentacji, nie importowano żadnych pytań.

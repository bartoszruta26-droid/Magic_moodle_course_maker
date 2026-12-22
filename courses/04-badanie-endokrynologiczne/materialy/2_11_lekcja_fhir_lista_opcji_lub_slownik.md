# 2.11. Odpowiedzi wpisane do pytania albo pobierane ze słownika

## Cel
Po tej lekcji wskażesz, kiedy w fikcyjnym formularzu FHIR użyć listy zapisanej w pytaniu, a kiedy odwołania do wspólnego słownika odpowiedzi.

## Teoria
FHIR R5 pozwala określić dostępne opcje pytania bezpośrednio w `Questionnaire.item.answerOption` albo wskazać zbiór kodów za pomocą `Questionnaire.item.answerValueSet`. Reguła **que-4** wyklucza ustawienie obu sposobów w tym samym pytaniu. Nie oznacza to, że każdy formularz musi mieć dokładnie jedno z tych pól: pytanie otwarte może nie potrzebować listy. Zbiór odpowiedzi w definicji formularza nie jest odpowiedzią już wybraną przez osobę wypełniającą.

## Przykład rozwiązany
W ćwiczeniu formularz ma pytanie „Forma przekazania informacji?” typu kodowanego. Trzy fikcyjne opcje zespół chce utrzymywać we wspólnym słowniku używanym w kilku formularzach. W pytaniu wskazuje ten słownik przez `answerValueSet`; nie dopisuje jego trzech pozycji również jako `answerOption`. Samo dostępne pole „rozmowa” w zbiorze nie dowodzi, że rozmowę wybrano.

## Zadanie
Fikcyjne pytanie ma zawierać tylko dwie lokalne opcje: „notatka podczas spotkania” i „notatka po spotkaniu”. Projekt zawiera zarówno te dwie opcje w `answerOption`, jak i odwołanie do innego wspólnego słownika w `answerValueSet`. Drugie pytanie to otwarte „Dopisz uwagę”, bez listy. Które pole usuniesz w pierwszym pytaniu? Czy w drugim trzeba dodawać jedno z tych pól tylko po to, aby spełnić que-4? Czy obecność opcji „po spotkaniu” jest dowodem, że ją wybrano?

## Odpowiedź i uzasadnienie
W pierwszym pytaniu usuwamy `answerValueSet`, bo w tym scenariuszu źródłem opcji jest lokalna lista. W drugim pytaniu oba pola mogą być puste: que-4 zabrania ich łączenia, nie narzuca listy pytaniu otwartemu. Opcja „po spotkaniu” oznacza możliwość wyboru, nie zanotowaną odpowiedź. Użyj osobnego zapisu odpowiedzi, jeżeli wybór naprawdę nastąpił.

Źródło: [HL7 FHIR R5: Questionnaire.item, w tym reguła que-4](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item).

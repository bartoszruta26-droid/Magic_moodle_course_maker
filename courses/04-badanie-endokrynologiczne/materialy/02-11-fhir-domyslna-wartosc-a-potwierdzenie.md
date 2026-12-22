# 2.11. Odpowiedź w formularzu może pochodzić z ustawienia domyślnego

**Cel:** rozpoznasz, czego dowodzi zapisana wartość i czego nie dowodzi bez osobnego potwierdzenia.

## Teoria

HL7 FHIR R5 pozwala użyć `Questionnaire.item.initial` do początkowego wypełnienia odpowiedzi. Jeśli użytkownik jej nie zmieni, wartość początkowa może znaleźć się w utworzonej odpowiedzi. Z samej zgodności z wartością początkową nie wynika, że użytkownik ją zaznaczył, przeczytał pytanie albo potwierdził fakt. Zapisana wartość i historia potwierdzenia odpowiadają na różne pytania.

## Rozwiązany przykład

W fikcyjnym formularzu szkoleniowym pole „Preferowana pora rozmowy” początkowo pokazuje „rano”. W zapisanej odpowiedzi jest „rano”, ale brak informacji o działaniu uczestnika. Można powiedzieć „formularz zawiera wartość rano”. Nie można powiedzieć „uczestnik potwierdził rano”. Gdy potwierdzenie jest potrzebne, należy przewidzieć sposób jego jawnego odnotowania w danym obiegu.

## Zadanie

Karta A ma wartość początkową „po południu” i zawiera dokładnie ten tekst, bez zapisu potwierdzenia. Karta B ma ten sam tekst, lecz zawiera osobną notatkę, że rozmówca wyraźnie potwierdził tę porę. Karta C nie ma odpowiedzi. Zapisz krótki wniosek dla każdej karty. Czy A i B dają taki sam dowód?

## Odpowiedź i uzasadnienie

A: „W formularzu zapisano po południu; brak dowodu osobnego potwierdzenia”. B: „Zapisano po południu; notatka dokumentuje wyraźne potwierdzenie”. C: „Nie ma zapisanej odpowiedzi”; nie należy uzupełniać jej domysłem. A i B zawierają tę samą wartość, lecz różnią się dostępnym dowodem. Sam wpis nie pozwala wnioskować o zachowaniu osoby.

Źródło: [HL7 FHIR R5, Questionnaire.item.initial](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.initial). Wszystkie karty są fikcyjne.

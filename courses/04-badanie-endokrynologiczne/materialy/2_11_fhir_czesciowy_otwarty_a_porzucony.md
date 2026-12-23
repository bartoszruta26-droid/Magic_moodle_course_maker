# 2.11. Formularz częściowy: nadal otwarty czy porzucony?

**Cel:** Rozpoznasz stan częściowego formularza wywiadu na podstawie udokumentowanego przebiegu, zamiast wnioskować z wieku wpisu lub liczby odpowiedzi.

## Teoria

W HL7 FHIR R5 `in-progress` oznacza częściowo wypełniony formularz, w którym nadal oczekuje się zmian lub uzupełnień. `stopped` oznacza porzucony formularz częściowy, którego nie uzupełnia się dalej. W obu przypadkach mogą być zapisane te same odpowiedzi i pozostać te same puste pola. Sam znacznik ostatniego zapisu nie mówi, czy praca jest nadal oczekiwana. Jeżeli w wyciągu brakuje statusu i opisu zdarzeń, zgłoś brak podstaw do ustalenia stanu z tego wyciągu.

## Rozwiązany przykład

Dwa fikcyjne formularze mają po dwie odpowiedzi z czterech. Starszy S ma notatkę, że rozmowę podjęto ponownie i oczekuje się dopisania odpowiedzi do tego formularza. Nowszy T został formalnie porzucony, bez dalszej edycji. S odpowiada `in-progress`, T — `stopped`. Nie sortujemy ich na „otwarte” i „porzucone” na podstawie samej daty.

## Ćwiczenie samodzielne

W szkolnym wyciągu formularze A, B i C zawierają po trzy odpowiedzi z pięciu. Przyjmij następujące dane o ich bieżącym stanie:

| Formularz | Ostatni zapis treści | Dodatkowa informacja |
| --- | --- | --- |
| A | 08:15 | Zapisano, że wywiad ma być dokończony w tym formularzu. |
| B | 10:20 | Zapisano decyzję o porzuceniu tego formularza; nie będzie zmieniany. |
| C | 08:15 | Brak odczytanego statusu oraz informacji, czy przewidziano dalsze wpisy. |

Przypisz `in-progress` lub `stopped` tam, gdzie jest do tego podstawa. Dla pozostałego przypadku zapisz krótki komunikat do zespołu. Czy dwa puste pola w B można przepisać jako dwie odpowiedzi „nie”?

## Odpowiedź i uzasadnienie

- **A — `in-progress`:** oczekuje się dalszego uzupełnienia w tym formularzu.
- **B — `stopped`:** istnieje jawna informacja o zakończeniu bez dalszego uzupełniania. Puste pola nie stają się odpowiedziami „nie”.
- **C — stan nieustalony z wyciągu:** „Dostępne są trzy odpowiedzi z pięciu. Nie odczytano bieżącego statusu; sprawdź stan w źródłowym formularzu”. Nie wpisuj fikcyjnej wartości statusu ani nie rozstrzygaj na podstawie godziny 08:15.

Źródło: [HL7 FHIR R5, cykl formularza odpowiedzi](https://hl7.org/fhir/R5/codesystem-questionnaire-answers-status.html). Przykłady są fikcyjne i nie są instrukcją postępowania klinicznego.

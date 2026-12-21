# 2.11. Opcja domyślna a wartość początkowa

**Cel:** w fikcyjnym formularzu wywiadu wybierzesz poprawne miejsce zapisu domyślnej opcji i rozpoznasz konflikt dwóch sposobów zadania wartości początkowej. Ćwiczenie dotyczy fragmentów HL7 FHIR R5, nie oceny klinicznej ani całego profilu wdrożeniowego.

## Teoria

Jeżeli pytanie ma jawne opcje w `Questionnaire.item.answerOption`, ustawienie domyślne należy do tej opcji, która ma być wybrana przy otwarciu: `answerOption.initialSelected: true`. Opcja bez tej flagi nie jest domyślnie zaznaczona. Reguła **que-11** nie pozwala dodać obok jawnych opcji pola `item.initial`, nawet gdy powtarza ono tę samą wartość. W pytaniu otwartym bez listy opcji można użyć `item.initial` z wartością pasującą do typu pytania. To nadal konfiguracja formularza, nie dowód odpowiedzi rozmówcy.

## Rozwiązany przykład

W ćwiczebnym pytaniu typu `string` „W jakiej postaci wolisz otrzymać podsumowanie?” dostępne są „krótkie” i „szczegółowe”. Jeżeli domyślne ma być „krótkie”, przy tej opcji zapisujemy `initialSelected: true`, a przy „szczegółowe” pomijamy flagę. Usuwamy ewentualne `item.initial` na poziomie pytania. Jeśli oglądamy wyłącznie szablon, nie wiadomo, co wybrał rozmówca.

## Zadanie

Porównaj trzy fikcyjne ustawienia pola typu `string` „Forma dalszego kontaktu”. Przyjmij, że oceniasz wyłącznie ustawienia wartości początkowej.

1. A: brak jawnych opcji; `initial.valueString` to „portal”.
2. B: opcje „portal” i „telefon”; „portal” ma `initialSelected: true`, a na poziomie pytania jest też `initial.valueString` = „portal”.
3. C: te same opcje; tylko „telefon” ma `initialSelected: true`, a na poziomie pytania nie ma `initial`.

Który zapis narusza que-11? Jak zmienić go najmniejszą zmianą bez zmiany wartości domyślnej? Co można powiedzieć o wyborze rozmówcy na podstawie samych szablonów?

## Odpowiedź i uzasadnienie

- **A:** nie ma konfliktu z que-11; startowy tekst „portal” znajduje się na poziomie otwartego pytania.
- **B:** naruszenie que-11. Usuń `item.initial`, nie flagę opcji. „Portal” nadal będzie domyślnie zaznaczony. Ta sama wartość w obu miejscach nie znosi reguły.
- **C:** nie ma konfliktu z que-11; domyślnie zaznacza się „telefon”. W żadnym z trzech przypadków szablon nie ustala rzeczywistej odpowiedzi rozmówcy.

Źródło: [HL7 FHIR R5, Questionnaire: reguła que-11 i definicja initialSelected](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.answerOption.initialSelected).

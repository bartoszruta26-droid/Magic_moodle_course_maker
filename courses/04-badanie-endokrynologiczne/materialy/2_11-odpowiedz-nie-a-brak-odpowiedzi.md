# 2.11. Odpowiedź „nie” to też odpowiedź

**Cel:** dobrać warunek formularza, który rozróżnia pominięcie pytania od zapisanej odpowiedzi „nie”.

## Teoria
FHIR R5 pozwala uzależnić dostępność pola od odpowiedzi na pytanie o określonym `linkId`. Operator `exists` sprawdza samą obecność odpowiedzi. Jego parametr musi być wartością logiczną: `true` znaczy „odpowiedź istnieje”, `false` znaczy „odpowiedzi nie ma”. Operator `=` pyta natomiast, czy co najmniej jedna odpowiedź ma podaną wartość. W pytaniu jednokrotnego wyboru o typie logicznym `= false` oznacza więc zapisane „nie”, nie brak zapisu.

## Przykład rozwiązany
W fikcyjnym formularzu jest pytanie „Czy uzupełniono dziennik?” o identyfikatorze `dziennik`. Przy wartości „nie” pole potwierdzenia odpowiedzi może być dostępne za pomocą `exists true`; odpowiedź jest obecna. Jeśli pytanie pominięto, to pole nie jest włączone przez ten warunek. Osobną notatkę o nieuzupełnieniu należy uzależnić od `= false`, jeżeli ma być dostępna tylko po zapisanym „nie”. Puste pole nie powinno być przekształcane w odpowiedź ujemną.

## Zadanie
Trzeba udostępnić pole „Czy chcesz uzupełnić pytanie?” tylko wtedy, gdy nadal brak odpowiedzi na `dziennik`. Uczestnik formularza najpierw pomija pytanie, później wraca i zaznacza „nie”. Wybierz operator i parametr. Wyjaśnij wynik reguły w obu stanach.

## Odpowiedź i uzasadnienie
Wybieram `exists` z parametrem logicznym `false`. Po pominięciu odpowiedzi nie ma, więc warunek jest spełniony. Gdy uczestnik zaznaczy „nie”, odpowiedź istnieje, więc warunek nie jest spełniony. Użycie `= false` dałoby wynik przeciwny w tych dwóch przypadkach. Sam warunek opisuje udostępnienie pola, nie rozstrzyga, dlaczego ktoś wcześniej nie odpowiedział.

Ćwiczenie o dokumentacji na fikcyjnych danych, bez wnioskowania klinicznego. [HL7 FHIR R5: operatory udostępniania pytań](https://hl7.org/fhir/R5/valueset-questionnaire-enable-operator.html), [reguła que-7](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.enableWhen.operator).

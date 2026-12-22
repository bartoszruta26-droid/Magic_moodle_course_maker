# 2.11. Formularz wywiadu: wszystkie warunki czy dowolny?

**Cel:** przewidzisz, kiedy pole fikcyjnego formularza FHIR jest aktywne przy dwóch warunkach i poprawisz niepełną definicję.

## Teoria

W HL7 FHIR R5 `Questionnaire.item.enableWhen` opisuje warunek włączenia pozycji formularza. Gdy warunków jest więcej niż jeden, reguła `que-12` wymaga pola `enableBehavior`. Wartość `all` oznacza, że wszystkie warunki mają być spełnione, a `any`, że wystarczy co najmniej jeden. To instrukcja dla formularza, nie wniosek o stanie osoby. Gdy brakuje wymaganego pola, nie należy po cichu zgadywać logiki.

## Rozwiązany przykład

W szkoleniowym formularzu niech pole „Opisz sposób przekazania instrukcji” zależy od dwóch warunków: A „instrukcję odczytano na głos”, B „instrukcję przekazano na piśmie”. Jeśli A jest spełniony, a B nie, `any` włącza pole, a `all` nie. Jeśli oba są spełnione, obie reguły włączają pole.

## Zadanie

W fikcyjnym formularzu pole „Porównaj zapisy z dwóch dzienniczków” ma być aktywne tylko po potwierdzeniu A „jest dzienniczek poranny” i B „jest dzienniczek wieczorny”. W definicji są dwa `enableWhen`, lecz nie ma `enableBehavior`. Wybierz poprawkę. Podaj, co stanie się, gdy potwierdzono tylko B, gdy potwierdzono oba i gdy żaden warunek nie jest spełniony.

## Odpowiedź i uzasadnienie

Dodaj `enableBehavior: all`. Przy samym B pole jest nieaktywne; przy obu jest aktywne; bez spełnionych warunków jest nieaktywne. `any` błędnie włączyłoby pole już przy samym B. Dwa warunki bez pola łączącego nie spełniają `que-12`. Nieaktywność pola nie jest odpowiedzią „nie” na pytanie o treść dzienniczków.

Źródło: [HL7 FHIR R5, Questionnaire.enableWhen i enableBehavior](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.enableBehavior). Dane i przebiegi są fikcyjne.

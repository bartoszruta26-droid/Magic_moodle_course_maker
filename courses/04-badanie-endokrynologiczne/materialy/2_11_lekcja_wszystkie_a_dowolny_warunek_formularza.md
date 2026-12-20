# 2.11. Formularz wywiadu: wszystkie warunki czy co najmniej jeden?

**Cel:** ustal, kiedy pytanie warunkowe powinno się włączyć, a kiedy konfiguracja formularza nie określa tego poprawnie.

## Teoria

W FHIR R5 `Questionnaire.item.enableWhen` opisuje warunek aktywacji pytania. Gdy jedno pytanie ma więcej niż jeden taki warunek, `Questionnaire.item.enableBehavior` musi określać ich łączenie:

- `all`: każdy warunek ma być spełniony;
- `any`: wystarczy co najmniej jeden, również wtedy, gdy spełnione są wszystkie.

Brak `enableBehavior` przy dwóch warunkach nie oznacza domyślnego „i” ani „lub”. To niespełnienie reguły `que-12`; nie należy dopowiadać, jak formularz miał działać.

## Rozwiązany przykład

W fikcyjnym formularzu pytanie „Kiedy nastąpiła zmiana?” jest aktywowane w zależności od dwóch odpowiedzi: „Czy zmieniła się pora pracy?” i „Czy zmieniła się pora snu?”. Każdy warunek sprawdza odpowiedź „tak” w jednym polu. Gdy pora pracy się zmieniła, ale pora snu nie, reguła `any` włącza pytanie, a `all` je wyłącza. Formularz ma ustalić datę każdej zgłoszonej zmiany, więc w tym przykładzie przewidziano `any`.

## Zadanie samodzielne

Porównaj oba ustawienia dla odpowiedzi: (A) „nie” o pracy i „tak” o śnie, (B) dwa razy „tak”, (C) dwa razy „nie”. We wszystkich wersjach pytanie o termin ma `required = true`. Wskaż, kiedy brak odpowiedzi o terminie powoduje niespełnienie tego warunku kompletności. Co należy sprawdzić, gdy są dwie reguły, lecz brak `enableBehavior`?

## Odpowiedź i uzasadnienie

| Zapis | Aktywne przy `all`? | Aktywne przy `any`? |
| --- | --- | --- |
| A | Nie | Tak |
| B | Tak | Tak |
| C | Nie | Nie |

Brak odpowiedzi narusza ten wymóg tylko tam, gdzie pytanie jest aktywne: w A dla `any`, w B dla obu ustawień. W C pole jest wyłączone. Jeśli brakuje `enableBehavior`, zweryfikuj definicję formularza z jej autorem i nie interpretuj nieobecnej odpowiedzi jako braku zmiany. Odpowiedzi o pracy i śnie są osobnymi informacjami od daty.

## Źródło i zakres

[HL7 FHIR R5: `Questionnaire.item.enableBehavior` i reguła `que-12`](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.enableBehavior) oraz [`Questionnaire.item.required`](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.required). To fikcyjne ćwiczenie z dokumentacji, nie interpretacja kliniczna.

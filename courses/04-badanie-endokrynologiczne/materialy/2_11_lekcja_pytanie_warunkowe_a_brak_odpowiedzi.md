# 2.11. Pytanie wyłączone a brak wymaganej odpowiedzi

**Cel:** rozpoznaj, czy puste pole z datą w elektronicznym wywiadzie wynika z reguły formularza, czy z braku odpowiedzi na aktywne pytanie.

## Teoria

Nie każde puste pole oznacza to samo. W FHIR R5 reguła `Questionnaire.item.enableWhen` określa, kiedy pytanie ma być aktywne. Znacznik `Questionnaire.item.required` oznacza, że aktywne, wymagane pytanie musi mieć własną odpowiedź, aby formularz można było uznać za kompletny. Gdy warunek jest fałszywy, pytanie jest wyłączone, a obowiązek odpowiedzi na nie nie działa. Brak zapisu w takim polu nie jest zapisaną odpowiedzią „nie”.

## Rozwiązany przykład

W fikcyjnym formularzu wywiadu są dwa pola:

1. „Czy w ciągu ostatniego miesiąca zmieniła się pora Pani/Pana pracy?” — odpowiedź tak lub nie.
2. „Od kiedy obowiązuje nowa pora pracy?” — odpowiedź tekstowa, wymagana tylko po odpowiedzi „tak” w pytaniu 1.

Osoba A odpowiada „nie” na pierwsze pytanie. Drugie jest wyłączone. Brak tekstu w drugim polu nie jest brakiem wymaganej odpowiedzi. Samo „nie” jest odpowiedzią na pytanie o zmianę, nie osobnym zapisem daty ani dowodem, że dopytano o jej szczegóły.

## Zadanie samodzielne

Oceń wyłącznie powyższą regułę, nie całą zgodność dokumentu z FHIR:

| Fikcyjny zapis | Odpowiedź o zmianie pory pracy | Pole „Od kiedy?” |
| --- | --- | --- |
| B | Tak | Puste |
| C | Tak | „Około tygodnia temu” |
| D | Nie | Puste |

W którym zapisie brak odpowiedzi uniemożliwia uznanie formularza za kompletny według tej reguły? Czy odpowiedź C uzasadnia wpisanie konkretnego dnia?

## Odpowiedź i uzasadnienie

- **B:** drugie pytanie jest aktywne i wymagane, więc brakuje odpowiedzi. Nie wiemy, czy nie zadano pytania, czy nie zapisano odpowiedzi. Sprawdź zapis lub dopytaj, zamiast wpisywać „nie”.
- **C:** odpowiedź istnieje i spełnia tę regułę. Zapis pozostaje przybliżony; nie dopisuj konkretnej daty jako pewnej.
- **D:** drugie pytanie nie jest aktywne. Jego pominięcie nie narusza reguły.

## Źródło i zakres

[HL7 FHIR R5: `Questionnaire.item.enableWhen`](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.enableWhen) oraz [`Questionnaire.item.required`](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.required). To ćwiczenie z dokumentowania fikcyjnych odpowiedzi, nie interpretacja wyniku badania ani zalecenie kliniczne.

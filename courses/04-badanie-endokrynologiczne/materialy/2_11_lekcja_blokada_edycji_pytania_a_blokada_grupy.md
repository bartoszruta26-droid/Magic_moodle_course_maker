# 2.11. Tylko do odczytu: jedna odpowiedź czy cała grupa?

**Cel:** rozpoznać, które odpowiedzi może zmienić człowiek w fikcyjnym formularzu HL7 FHIR R5.

## Teoria

`Questionnaire.item.readOnly: true` blokuje edycję odpowiedzi przez wypełniającego, ale nie oznacza, że pole jest ukryte. Wartość może być pokazana i może pochodzić np. z automatycznego uzupełnienia. Zakres blokady zależy od typu elementu:

- na **grupie** ustawienie obejmuje elementy znajdujące się poniżej tej grupy;
- na **pytaniu** chroni jego własną odpowiedź, ale samo z siebie nie blokuje pytań potomnych.

To inna właściwość niż `enableWhen`, która może sprawić, że element w danej sytuacji nie jest włączony. Dla elementu typu `display`, który wyświetla tekst zamiast zbierać odpowiedź, nie należy dodawać `readOnly` (reguła `que-9`).

## Przykład rozwiązany

Fikcyjny formularz ma wypełnione z góry pytanie „Kod wizyty ćwiczeniowej” z `readOnly: true`. Pod nim zagnieżdżono osobne pytanie „Dopisz uwagę”, bez blokady. Uczestnik nie może zmienić kodu, ale może edytować uwagę, o ile pytanie jest włączone i nie podlega blokadzie grupy. Gdyby `readOnly: true` było na grupie otaczającej oba pytania, obie odpowiedzi byłyby tylko do odczytu.

## Zadanie samodzielne

Wszystkie pytania niżej są włączone; nie ma innych reguł ani blokad poza wymienionymi.

| Fragment | Ustawienie |
|---|---|
| A. Grupa „Dane demonstracyjne”, wewnątrz pytania „Kod ćwiczenia” i „Komentarz” | `readOnly: true` na grupie |
| B. Pytanie „Kod urządzenia”, pod nim pytanie „Uwagi uczestnika” | `readOnly: true` tylko na pytaniu o kod |
| C. Tekst instrukcji bez pola odpowiedzi | typ `display` z wpisanym `readOnly: true` |

1. Czy w A uczestnik może zmienić Komentarz?
2. Czy w B może zmienić Uwagi uczestnika? A kod urządzenia?
3. Co poprawić w C i dlaczego?

### Odpowiedź i uzasadnienie

1. **Nie.** Komentarz należy do grupy, na której ustawiono blokadę edycji.
2. **Uwagi: tak. Kod: nie.** Blokada pytania nie przechodzi sama na jego pytania potomne.
3. **Usuń `readOnly`.** Element `display` nie przyjmuje odpowiedzi, a reguła `que-9` nie pozwala ustawiać dla niego tej właściwości.

Ćwiczenie dotyczy praw edycji w formularzu, nie bezpieczeństwa dostępu do danych. Pole tylko do odczytu nie potwierdza prawdziwości wyświetlanej wartości.

**Źródło:** [HL7 FHIR R5: Questionnaire.item.readOnly i reguła que-9](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.readOnly).

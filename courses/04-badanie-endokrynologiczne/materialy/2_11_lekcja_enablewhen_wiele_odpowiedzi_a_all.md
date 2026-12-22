# 2.11. Jedna pasująca odpowiedź a wszystkie warunki formularza

**Cel:** wyznaczysz stan pola w formularzu wywiadu, gdy pytanie źródłowe ma wiele odpowiedzi, ale formularz wymaga spełnienia dwóch odrębnych warunków.

## Teoria

FHIR R5 rozdziela dwa poziomy. Przy testowaniu pojedynczego `enableWhen` dla pytania z wieloma odpowiedziami dopasowanie jednej z odpowiedzi wystarcza do spełnienia warunku. Następnie `enableBehavior = all` łączy wyniki **odrębnych warunków**: każdy warunek ma być prawdziwy. Nie oznacza to, że każda odpowiedź na jedno pytanie musi pasować do porównania. [HL7: enableWhen.answer[x]](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.enableWhen.answer_x_) · [HL7: enableBehavior](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.enableBehavior).

## Przykład rozwiązany

Fikcyjna ankieta prosi o wybór miejsc, w których zapisano notatki: „telefon”, „papier” lub oba. Pole „Przepisz tytuł notatki” włącza się, gdy **wybrano papier** oraz **czytelność potwierdzono = tak**. Osoba wybrała telefon i papier, a czytelność potwierdziła. Pierwszy warunek jest prawdziwy dzięki odpowiedzi „papier”; odpowiedź „telefon” go nie unieważnia. Drugi też jest prawdziwy, więc pole jest aktywne.

## Ćwiczenie samodzielne

Zmień pierwszy warunek na **wybrano telefon**, pozostawiając drugi i `enableBehavior = all`. Oceń następujące fikcyjne przypadki. Dla każdego podaj osobno wynik obu warunków i stan pola.

| Zapis | Wybrane miejsca | Czytelność potwierdzona |
| --- | --- | --- |
| A | papier i telefon | tak |
| B | papier | tak |
| C | telefon | nie |

Czy reguła „pole aktywne, gdy wszystkie wybrane miejsca to telefon” jest równoważna takiej konfiguracji?

## Odpowiedź i uzasadnienie

- **A:** prawda i prawda; pole aktywne. Telefon występuje wśród odpowiedzi.
- **B:** fałsz i prawda; pole nieaktywne. Nie zaznaczono telefonu.
- **C:** prawda i fałsz; pole nieaktywne. Sam telefon nie zastępuje potwierdzenia.
- Proponowana reguła **nie jest równoważna**. Odrzuciłaby A mimo spełnienia obydwu warunków. W dokumentacji nie zamieniaj „wybrano także telefon” na „wybrano wyłącznie telefon”.

To ćwiczenie o logice formularza, nie o interpretacji objawu i nie test implementacji klienta. [Program kursu](../course.md).

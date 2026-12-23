# 2.11. Ostatnia odpowiedź, przerwanie i zapis zdarzenia

**Cel:** rozdzielić trzy znaczniki czasu i nie przypisywać godziny przerwania wtedy, gdy dziennik podaje jedynie zapis zdarzenia.

## Teoria

Godzina ostatniej odpowiedzi opisuje aktywność w wypełnianiu formularza. Czas oznaczenia formularza jako przerwany to czas innego zdarzenia; nie musi być momentem, w którym osoba faktycznie przestała odpowiadać. Godzina zapisania tego zdarzenia w rejestrze może być jeszcze inna. FHIR R5 wyróżnia czas zdarzenia w `Provenance.occurred[x]` oraz moment zapisania informacji o nim w `Provenance.recorded`. Samo `QuestionnaireResponse.authored` odnosi się do zebrania zestawu odpowiedzi, nie dokumentuje czasu oznaczenia jako przerwane.

## Przykład rozwiązany

Fikcyjna karta X: odpowiedź zapisana o 09:00, oznaczenie formularza jako przerwanego o 09:12, wpis o tym zdarzeniu w rejestrze o 09:20. Od zapisu ostatniej odpowiedzi do oznaczenia upłynęło 12 minut; od oznaczenia do zarejestrowania 8 minut. Nie wynika z tego, co uczestnik robił pomiędzy tymi chwilami.

## Ćwiczenie samodzielne

Wszystkie godziny są tego samego dnia i w tej samej strefie:

| Karta | Ostatnia odpowiedź | Udokumentowany czas oznaczenia jako przerwana | Zapis zdarzenia „oznaczono jako przerwana” w rejestrze |
|---|---:|---:|---:|
| A | 13:06 | 13:16 | 13:24 |
| B | 13:06 | brak danych | 13:24 |

1. Podaj dwa odstępy czasu dla A: od odpowiedzi do oznaczenia i od oznaczenia do zapisu.
2. Co można obliczyć dla B? Czy godzina zapisu rozstrzyga, czy B oznaczono jako przerwaną przed A, razem z A, czy później?
3. Napisz jedno zdanie o B, które odróżnia czas udokumentowania od czasu zdarzenia.

## Odpowiedź i uzasadnienie

A: 10 minut do oznaczenia i 8 minut od oznaczenia do zapisu. B: wiadomo, że od ostatniej odpowiedzi do zarejestrowania zdarzenia minęło 18 minut. Nie znamy odstępów od oznaczenia B ani kolejności oznaczenia A i B; jednakowa godzina rejestracji nie dowodzi jednakowej godziny zdarzenia. Przykład zapisu: „Zdarzenie przerwania formularza B zarejestrowano o 13:24; czas samego oznaczenia nie jest podany”.

Źródła: [HL7 FHIR R5, Provenance](https://hl7.org/fhir/R5/provenance-definitions.html#Provenance.occurred_x_) oraz [QuestionnaireResponse.authored](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.authored). Dziennik w ćwiczeniu jest fikcyjny, nie opisuje rzeczywistej platformy ani pacjentów.

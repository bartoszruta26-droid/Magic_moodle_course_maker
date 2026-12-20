# 2.11. Odpowiedź „nie” to nie brak odpowiedzi

**Cel:** w fikcyjnym formularzu wywiadu odróżnić warunek o istnieniu odpowiedzi od warunku o jej treści.

## Teoria

W HL7 FHIR R5 reguła `Questionnaire.item.enableWhen` może wskazywać pytanie za pomocą jego `linkId`. Operator `exists` sprawdza **czy odpowiedź jest**, a nie **co zawiera**. W zapisie `operator: "exists"` i `answerBoolean: false` słowo `false` dotyczy istnienia odpowiedzi: ten warunek jest prawdziwy, gdy odpowiedzi brak. Żeby pytać o treść „nie” w pytaniu logicznym, trzeba użyć warunku porównania, np. `operator: "="`, `answerBoolean: false`.

## Przykład rozwiązany

Fikcyjny formularz ma pytanie `posilek`: „Czy przed zapisem obserwacji odnotowano posiłek?”. Pole „Doprecyzuj brak wpisu” ma warunek `exists false` dla `posilek`.

- Przy odpowiedzi **„tak”** pole nie jest włączone: wpis istnieje.
- Przy odpowiedzi **„nie”** pole też nie jest włączone: wpis istnieje, choć jest przeczący.
- Gdy nikt nie odpowiedział na pytanie, pole jest włączone, bo właśnie tej sytuacji dotyczy reguła.

## Zadanie samodzielne

W drugim formularzu pytanie `dziennik` brzmi „Czy odnotowano dziennik obserwacji?”. Zaprojektuj dwa warunki:

1. Pole A powinno się włączać po udzieleniu dowolnej odpowiedzi, niezależnie od treści.
2. Pole B powinno się włączać tylko przy braku odpowiedzi.
3. Oceń pola A i B dla przypadku „nie” oraz dla pustego pytania. Co z pytaniem `dziennik`, gdy wyłączono je inną regułą, choć formularz tymczasowo przechowuje dawną wartość?

### Odpowiedź i uzasadnienie

1. **A:** `question: "dziennik"`, `operator: "exists"`, `answerBoolean: true`.
2. **B:** `question: "dziennik"`, `operator: "exists"`, `answerBoolean: false`.
3. Dla **„nie”** A jest włączone, B wyłączone. Dla **braku odpowiedzi** A jest wyłączone, B włączone. Gdy pytanie źródłowe jest wyłączone, logika traktuje je jak pytanie bez wartości, nawet jeśli dawny wpis pozostał w pamięci. Zakładamy, że A i B są odrębnymi polami i nie znajdują się wewnątrz wyłączonej sekcji. W formularzu produkcyjnym nie wyciągaj wniosków klinicznych z samego ukrycia pola.

**Źródła:** [HL7 FHIR R5, operator `exists`](https://hl7.org/fhir/R5/codesystem-questionnaire-enable-operator.html#questionnaire-enable-operator-exists) i [reguły `Questionnaire.item.enableWhen`](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.enableWhen).

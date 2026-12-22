# 2.11. Istniejący kod nie musi być dopuszczalną odpowiedzią

**Cel:** sprawdzisz osobno, czy kod istnieje w słowniku i czy był dopuszczony dla konkretnego pytania w danej wersji formularza.

## Teoria

Słownik kodów definiuje pojęcia. `ValueSet` określa zbiór kodów używanych w konkretnym kontekście i może mieć własną wersję. Pytanie formularza FHIR może wskazać taki zbiór w `answerValueSet`. Gdy reguła pytania to `answerConstraint = optionsOnly`, dozwolone są wyłącznie odpowiedzi z określonych opcji lub z rozwinięcia wskazanego zbioru. Odpowiedź może więc mieć prawidłowy kod słownika, a mimo to nie pasować do danego pytania. Nie rozszerzaj tej reguły na formularze z innymi ograniczeniami.

## Rozwiązany przykład

W fikcyjnym formularzu dzienniczka słownik 2026-01 zawiera kody A, B i C. Pytanie z `optionsOnly` wskazuje zbiór `czestosc|1`, którego rozwinięcie zawiera tylko A i B. Kod C istnieje w słowniku, lecz nie należy do zbioru dozwolonych odpowiedzi dla tej wersji pytania. Gdy zbiór `czestosc|2` doda C, nie zmienia to wstecz reguły wersji 1.

## Ćwiczenie samodzielne

Dwa pytania formularza odwołują się do tego samego słownika 2026-01 i mają regułę `optionsOnly`. P1 wskazuje zbiór v1 z kodami A i B. P2 wskazuje zbiór v2 z kodami A, B i C. W obu odpowiedziach zapisano C. W trzecim, skróconym eksporcie widzisz kod C i wersję słownika, ale nie wersję formularza ani rozwinięcie zbioru.

1. Gdzie odpowiedź C spełnia sprawdzany warunek członkostwa?
2. Czy w skróconym eksporcie da się to rozstrzygnąć? Co trzeba odzyskać?
3. Czy wniosek o członkostwie potwierdza zgodność całego formularza lub prawdziwość odpowiedzi?

## Odpowiedź i uzasadnienie

1. C nie spełnia warunku P1, lecz spełnia go w P2, bo należy do v2.
2. Nie. Sprawdź wersję formularza, odwołanie pytania do zbioru oraz właściwe rozwinięcie, zamiast używać automatycznie najnowszego zbioru.
3. Nie. Potwierdzasz tylko, że dany kod jest w dopuszczonym zbiorze. Nie potwierdza to jakości wywiadu, prawdziwości odpowiedzi ani stanu zdrowia.

**Źródła:** [FHIR R5: answerValueSet](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.answerValueSet), [FHIR R5: reguły wyboru odpowiedzi](https://hl7.org/fhir/R5/codesystem-questionnaire-answer-constraint.html). Wszystkie dane są fikcyjne.

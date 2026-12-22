# 12.1. Wynik zmiany a jej źródło w zapisie Provenance

**Cel:** wskażesz, co zmieniono, co było materiałem wejściowym i kto uczestniczył w czynności.

## Teoria

FHIR `Provenance.target` wskazuje zasób, który powstał lub został zmieniony. `Provenance.entity` opisuje to, z czego skorzystano w trakcie czynności: rola `revision` wskazuje wcześniejszą wersję używaną do utworzenia kolejnej, a `source` oznacza materiał źródłowy. `agent` opisuje osobę, organizację lub inny podmiot uczestniczący w czynności.

## Rozwiązany przykład

W fikcyjnym zapisie zmiany planu opieki cel to `CarePlan/proba/_history/8`. Wersja 7 jest użyta jako `revision`, odrębna notatka N jako `source`, a O1 widnieje jako agent. Wynikowa jest wersja 8. Sam wpis O1 nie dowodzi, że O1 napisała notatkę N lub zatwierdziła zalecenia kliniczne.

## Ćwiczenie samodzielne

W przypadku X cel to wersja 12 planu, jako `revision` widnieje wersja 11, a jako `source` formularz F. W przypadku Y z eksportu pozostała tylko pozycja `entity: F, role: source`. Jak wskażesz wynik X, czy samo użycie F dowodzi jego zmiany, i co da się potwierdzić w Y?

## Odpowiedź i uzasadnienie

Rezultatem X jest wersja **12**. Wersja 11 była wejściem do rewizji, a F materiałem źródłowym. Użycie F nie dowodzi jego zmiany; nie został wskazany jako rezultat tej czynności. W Y fragment wskazuje wykorzystanie F, lecz nie pozwala ustalić wersji wynikowej ani agenta. Tych informacji nie uzupełniamy przez analogię. Wszystkie dane są fikcyjne; ćwiczenie nie dotyczy weryfikacji podpisu ani diagnozy.

**Źródła:** [FHIR R5: definicje Provenance](https://hl7.org/fhir/R5/provenance-definitions.html), [FHIR R5: role zasobów wejściowych](https://hl7.org/fhir/R5/codesystem-provenance-entity-role.html).

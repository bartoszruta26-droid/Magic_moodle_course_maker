# Moduł 2.11 — Ten sam kod w dwóch rejestrach

**Fikcyjna karta wywiadu.** Rejestr A nadał kod E2 zdarzeniu, którego data w wywiadzie jest sporna: poniedziałek lub wtorek. Niezależny rejestr B ma pozycję E2 z wtorkową datą zdarzenia. Oba rejestry przydzielają kody lokalnie. Wiemy, że obie daty oznaczają datę zdarzenia, a nie datę wpisu.

| Co później ustalono o wpisie B:E2? | Co wolno zapisać o A:E2? |
|---|---|
| Tabela powiązań wskazuje A:E2 → B:E2. | Wtorek ma niezależne wsparcie. Samo powiązanie nie wycofuje poniedziałkowej relacji. |
| Tabela wskazuje A:E3 → B:E2. | Dokument B dotyczy A:E3 i nie rozstrzyga daty A:E2. |
| Brak tabeli powiązań; zgadza się jedynie lokalny kod E2. | Nie można połączyć wpisów. Zachowujemy osobno obie relacje dotyczące A:E2 oraz nieprzypisany wpis B:E2. |

**Pytanie.** Jak oznaczyć wpisy przed porównaniem, żeby identyczny kod lokalny nie doprowadził do przypadkowego połączenia?

**Klucz:** zachowaj parę (rejestr, kod), np. A:E2 i B:E2. Oddzielny dowód może połączyć te pary, ale nazwa kodu i zgodność daty same tego nie robią. Karta ćwiczy dokumentowanie źródeł, nie rozpoznanie ani leczenie.

Zobacz też: [Niezależny ślad nie zawsze wskazuje właściwe zdarzenie](2_11_niepewne_przypisanie_zdarzenia.md).

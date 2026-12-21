# 12.1. Lekcja: sprostowanie, dopisek i kopia w innym formacie

**Cel:** dobrać relację między dwoma fikcyjnymi dokumentami i wskazać prawidłowy kierunek odsyłacza.

## Teoria

W HL7 FHIR R5 rekord **DocumentReference** może zawierać zero lub więcej relacji **relatesTo**. Każda zapisana relacja ma element **code** określający rodzaj powiązania oraz **target** wskazujący drugi DocumentReference. Relację czytamy od bieżącego dokumentu do celu. **replaces** oznacza, że bieżący dokument zastępuje wskazany; **appends** oznacza, że dodaje do niego informacje; **transforms** oznacza, że powstał w wyniku przekształcenia wskazanego dokumentu, na przykład zmiany formatu. Data nie zastępuje tych oznaczeń. Sam odsyłacz nie jest potwierdzeniem, że odbiorca go odczytał albo że poprzedni plik został usunięty.

## Przykład rozwiązany

Fikcyjna karta **A** to pierwotna notatka instruktażowa, **B** uzupełnia ją o jedno wyjaśnienie i nie zastępuje jej treści. Relację zapisujemy na B: **appends → A**. Jeśli zamiast tego B byłaby nową pełną wersją wyraźnie zastępującą A, relacja brzmiałaby **replaces → A**, nadal w B, nie w A.

## Zadanie do samodzielnego wykonania

**P** to pierwotna karta organizacyjna. **Q** to jej pełna poprawiona wersja, przeznaczona do zastąpienia P. **R** powstała przez zmianę formatu Q na PDF, bez zmiany treści. **S** to oddzielny dopisek do Q. Podaj dla Q, R i S rodzaj relacji oraz cel. Czy na podstawie samej daty R można uznać, że R zastępuje Q?

## Odpowiedź i uzasadnienie

- Q: **replaces → P**, ponieważ Q przejmuje rolę P.
- R: **transforms → Q**, ponieważ R zmienia format Q.
- S: **appends → Q**, ponieważ S dodaje informację do Q; aby zrozumieć pełny kontekst dopisku, należy uwzględnić wskazaną kartę.
- **Nie.** Późniejszy format nie jest sam przez się nową wersją treści.

Źródła: [HL7 FHIR R5, DocumentReference.relatesTo](https://hl7.org/fhir/R5/documentreference-definitions.html#DocumentReference.relatesTo) oraz [kody relacji dokumentów](https://hl7.org/fhir/R5/codesystem-document-relationship-type.html). Ćwiczenie dotyczy metadanych, nie dokumentacji rzeczywistej osoby.

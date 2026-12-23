# 3.10. Brak relacji w pełnej obserwacji a brak w wyciągu

**Cel:** opisać, co wynika z nieobecności pola w częściowym i pełnym odczycie dokumentacji.

## Teoria

`Observation.triggeredBy` w FHIR R5 może dokumentować obserwację inicjującą. Pole może być nieobecne w pełnym zasobie. Wtedy wiadomo, że w odczytanej wersji go nie zapisano; nie wynika z tego, że w rzeczywistym przebiegu nie było związku. W wyciągu nieobecność pola nie przesądza nawet o pełnym zapisie. FHIR zaleca znacznik `SUBSETTED` dla częściowo zwracanego zasobu, ale brak znacznika nie potwierdza sam przez się kompletności.

## Przykład rozwiązany

Fikcyjny wyciąg P pokazuje nazwę próby i godzinę, jest oznaczony `SUBSETTED` i nie pokazuje `triggeredBy`. Późniejszy odczyt pełnej wersji **tego samego P** zawiera relację do karty K. Obie obserwacje są zgodne: relacji nie było w wyciągu, a była w pełnym zapisie. Sprawdzono postać dokumentacji, nie przyczyny faktycznych zdarzeń.

## Ćwiczenie samodzielne

- A: pełna wersja v3 karty z potwierdzonego źródła, bez pola `triggeredBy`.
- B: wyciąg wersji v3, oznaczony `SUBSETTED`, bez pola `triggeredBy`.
- C: plik bez znacznika i bez pola `triggeredBy`, ale nie wiadomo, w jaki sposób go wyeksportowano.

Dla każdej karty zapisz jedno zdanie, które może trafić do protokołu weryfikacji. Wskaż, jak rozstrzygnąć B i C bez uzupełniania pól na podstawie pamięci lub godzin innych prób.

## Odpowiedź i uzasadnienie

A: „W pełnej odczytanej wersji v3 nie zapisano relacji `triggeredBy`”. B: „Wyciąg jej nie pokazuje; stan pełnej wersji v3 jest nieustalony”. C: „Nie potwierdzono kompletności eksportu; nie można ocenić obecności pola w źródle”. Dla B i C sprawdź pełny zapis we właściwym źródle oraz upewnij się, że porównujesz ten sam identyfikator i wersję. Jeżeli pełna wersja jest niedostępna, zachowaj oznaczenie niepewności. Nie traktuj częściowego pliku jako zastępstwa pełnego zasobu.

Źródła: [HL7 FHIR R5, Observation](https://hl7.org/fhir/R5/observation-definitions.html) oraz [HL7 FHIR R5, wybór elementów i oznaczanie częściowych zasobów](https://hl7.org/fhir/R5/search.html#elements). Karty są fikcyjne; nie opisują pacjentów ani konkretnych wskazań do badań.

# 3.10. Późniejszy odczyt nie określa rodzaju powtórki

**Cel:** rozpoznać, kiedy można odczytać z dokumentacji rodzaj powtórki i kiedy same godziny nie pozwalają go ustalić.

## Teoria

W HL7 FHIR R5 relacja `Observation.triggeredBy` wiąże wykonaną obserwację z tą, która ją zainicjowała. Typ `repeat` oznacza ponowne wykonanie tej samej próby z tymi samymi ustawieniami, a `re-run` ponowne wykonanie tej samej próby przy zmienionych ustawieniach. Późniejsza godzina nie dowodzi ani powiązania, ani zgodności ustawień. W skróconym dzienniku brak informacji o relacji to brak dowodu, nie dowód braku relacji.

## Przykład rozwiązany

Fikcyjna makieta dydaktyczna zapisała obserwację X o 09:00 i Y o 09:02. W karcie Y zapisano wprost „zainicjowana przez X, ta sama próba, te same ustawienia”. Pasuje `repeat`. Gdyby dziennik pokazywał tylko 09:00 i 09:02, można byłoby opisać porządek zapisów, lecz nie klasyfikować powtórki.

## Ćwiczenie samodzielne

Trzy fikcyjne karty opisują odczyty po karcie K z 10:00. Nie są to dane pacjentów ani zalecenia dotyczące powtarzania badań.

| Karta | Czas | Co stwierdza pełny wpis lub wyciąg? |
|---|---:|---|
| A | 10:03 | K zainicjowała ponowne wykonanie tej samej próby z tymi samymi ustawieniami. |
| B | 10:03 | K zainicjowała ponowne wykonanie tej samej próby przy zmienionych ustawieniach. |
| C | 10:04 | Dostępny jest tylko wyciąg z godziną i nazwą próby. |

Wskaż typ dla A i B, a dla C zapisz, co jest ustalone i jakiej informacji potrzebujesz. Czy identyczna godzina A i B pozwala traktować ich wpisy jako jeden typ?

## Odpowiedź i uzasadnienie

A: `repeat`, bo udokumentowano tę samą próbę i te same ustawienia. B: `re-run`, bo ustawienia zmieniono mimo tej samej próby. C: późniejsza godzina jest udokumentowana, ale typ i odsyłacz do obserwacji inicjującej są nieustalone w tym wyciągu. Sprawdź pełną kartę C pod kątem relacji `triggeredBy` i jej typu; nie dopisuj typu z pamięci ani z kolejności wierszy. Równa godzina A i B nie sprawia, że ich udokumentowane ustawienia są takie same.

Źródło: [HL7 FHIR R5, rodzaje relacji Observation.triggeredBy](https://hl7.org/fhir/R5/codesystem-observation-triggeredbytype.html).

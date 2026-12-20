# 12.1. Długość klipu a okres opieki w dokumentacji

**Cel:** rozróżnić długość pliku audio lub wideo od okresu dokumentowanego świadczenia i nie wyliczać jednej wartości z drugiej.

## Teoria

W HL7 FHIR R5 pole `DocumentReference.period` określa okres dokumentowanej opieki. W załączniku `DocumentReference.content.attachment.duration` można zapisać długość nagrania **w sekundach**. Przebieg zajęć i ciągłość rejestracji nie wynikają z samej długości filmu. Oba pola są opcjonalne w standardzie bazowym; brak wartości nie oznacza zera. W ćwiczeniu posługujemy się wyłącznie fikcyjną demonstracją techniczną bez danych pacjenta.

## Przykład rozwiązany

Fikcyjna sesja instruktażowa trwała od 09:00 do 09:12. Do rekordu dołączono klip o długości 38 sekund. Okres opieki to **09:00–09:12**, czyli **720 sekund** czasu zegarowego. Długość nagrania to osobno **38 sekund**. Różnica 682 sekund nie jest dowodem przerwy w opiece ani opisem czasu poza kamerą: plik mógł zawierać tylko wybrany fragment albo być zmontowany.

## Zadanie samodzielne

Zespół odczytuje trzy niezależne rekordy z ćwiczenia. Wszystkie podane godziny mają tę samą datę i strefę.

| Rekord | `DocumentReference.period` | `Attachment.duration` |
|---|---|---|
| A | 14:02–14:07 | 42 |
| B | 14:08–14:10 | brak |
| C | brak | 12,5 |

Dla każdego rekordu przygotuj dwa zdania do przekazania współpracownikowi: jedno o czasie dokumentowanej opieki, drugie o długości odtwarzania. Czy z A da się ustalić, ile trwała pauza kamery?

### Odpowiedź i uzasadnienie

- **A:** udokumentowany przedział obejmuje **5 minut (300 sekund)**. Nagranie trwa **42 sekundy**. Nie wyliczamy z tego pauzy, bo nie wiemy, czy plik jest pełnym, ciągłym zapisem.
- **B:** dokumentowany przedział to **2 minuty (120 sekund)**. Z metadanych nie znamy długości odtwarzania; nie podstawiamy 120 ani zera.
- **C:** z metadanych nie znamy okresu opieki. Zapisana długość klipu to **12,5 sekundy**; nie zastępuje ona brakującego okresu.

Jeśli dokładny okres jest potrzebny, sprawdź źródłową dokumentację. Jeśli potrzebna jest długość klipu, sprawdź odtwarzacz lub sprawdzone metadane pliku. To są odrębne czynności.

**Źródła:** [HL7 FHIR R5: DocumentReference.period](https://hl7.org/fhir/R5/documentreference-definitions.html#DocumentReference.period) i [Attachment.duration](https://hl7.org/fhir/R5/datatypes-definitions.html#Attachment.duration).

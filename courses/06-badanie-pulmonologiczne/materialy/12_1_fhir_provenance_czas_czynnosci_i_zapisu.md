# 12.1. Kiedy wykonano czynność, a kiedy zapisano informację o niej?

**Cel:** odczytasz czas czynności i czas jej zarejestrowania jako dwie odrębne informacje.

## Teoria

FHIR `Provenance.occurred[x]` opisuje, kiedy miała miejsce czynność, np. przygotowanie lub korekta zapisu. Może zawierać czas albo przedział. `Provenance.recorded` określa chwilę zarejestrowania informacji o tej czynności. Różnica pomiędzy nimi nie jest automatycznie spóźnieniem opieki ani czasem wykonania badania. Numer wersji zasobu i data modyfikacji pliku nie zastępują żadnego z tych pól.

## Rozwiązany przykład

W fikcyjnej dokumentacji opieki wpis `occurredPeriod` opisuje korektę podsumowania od 10:10 do 10:25. `recorded` ma wartość 11:00 tego samego dnia w tej samej strefie. Czynność trwała według wpisu 15 minut, a informację o niej zarejestrowano 35 minut po jej zakończeniu. W tych polach nie podano godziny badania, któremu poświęcono podsumowanie.

## Ćwiczenie samodzielne

- A: `occurredPeriod` wskazuje 14:05–14:20; `recorded` wskazuje 14:50 tego samego dnia i w tej samej strefie.
- B: fragment ma tylko `recorded = 14:50`.

Podaj dla A czas trwania czynności i odstęp od jej końca do zarejestrowania. W B zaproponuj zdanie do dokumentacji, które nie zgaduje godziny wykonania. Czy z A albo B wynika, o której pacjent został zbadany?

## Odpowiedź i uzasadnienie

A: czynność zajęła **15 minut**, a jej zapis zarejestrowano **30 minut** po jej końcu. B: „Informację zarejestrowano o 14:50. W dostępnym fragmencie nie podano czasu czynności”. Z żadnego przykładu nie wynika godzina badania, bo pola opisują czynność dokumentacyjną, nie wcześniejsze badanie.

**Źródło:** [HL7 FHIR R5: definicje Provenance](https://hl7.org/fhir/R5/provenance-definitions.html). Ćwiczenie wykorzystuje fikcyjne czasy i nie ocenia opieki klinicznej.

# 12.1. Ramy czasowe kontaktu a długość po odliczeniu nieobecności

**Cel:** rozdzielisz w fikcyjnym zapisie FHIR czas od początku do końca kontaktu od długości, która pomija odnotowane okresy nieobecności.

## Teoria

W HL7 FHIR R5 `Encounter.actualPeriod` opisuje faktyczny początek i koniec kontaktu. `Encounter.length` jest czasem trwania po odliczeniu okresów nieobecności. Nie jest sumą czasu pracy członków zespołu. Zgodnie z definicją FHIR, gdy długości nie podano, przyjmuje się odstęp między początkiem a końcem; nie jest to dowód, że personel sprawdził obecność w każdej minucie. Luki w opisie nie wolno samodzielnie przeliczać na okres nieobecności.

## Rozwiązany przykład

W fikcyjnym rejestrze kontakt trwał od 09:00 do 09:50. Zapisano 12 minut potwierdzonej nieobecności. `actualPeriod` nadal obejmuje 09:00–09:50. `length` wynosi 38 minut. Nie przesuwamy końca na 09:38: byłaby to zmiana rzeczywistej godziny zakończenia, a nie odliczenie nieobecności.

## Zadanie

Drugi fikcyjny kontakt trwał od 10:05 do 10:50. Znane jest wyjście od 10:18 do 10:26. W zapisie dwóch czynności istnieje jeszcze czterominutowa luka, lecz nie odnotowano drugiego wyjścia.
1. Podaj ramy czasowe i długość obliczoną przy **jednej potwierdzonej** nieobecności.
2. Czy można z samej luki uzyskać wynik 33 minut? Co napisać, gdy zapisu nieobecności nie można potwierdzić?

## Odpowiedź i uzasadnienie

1. Ramy to 10:05–10:50, czyli 45 minut. Jedyna potwierdzona nieobecność trwała 8 minut. Na podstawie tych danych długość wynosi 37 minut.
2. 33 minuty wymagałyby odjęcia dodatkowych czterech minut. Luka między wpisami nie daje podstaw do takiego odjęcia. Zapisz: „Brak danych o obecności w tym przedziale; nie zaliczono go jako potwierdzonej nieobecności” i wskaż, że 37 minut wynika z dostępnego zapisu.

Źródło: [HL7 FHIR R5, Encounter.length i actualPeriod](https://hl7.org/fhir/R5/encounter-definitions.html#Encounter.length). Scenariusz służy ćwiczeniu dokumentacji, nie ocenie opieki ani rozliczeń.

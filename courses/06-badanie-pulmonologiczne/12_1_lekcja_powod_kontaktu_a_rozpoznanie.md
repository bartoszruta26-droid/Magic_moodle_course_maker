# 12.1. Z czym zgłoszono się na wizytę, a co odnotowano jako rozpoznanie?

**Cel:** na podstawie krótkiej fikcyjnej notatki odróżnisz powód kontaktu od rozpoznania związanego z wizytą i nie uzupełnisz jednej rubryki treścią drugiej na podstawie domysłu.

## Teoria

W HL7 FHIR R5 rekord `Encounter` opisuje kontakt z opieką. `Encounter.reason` odpowiada na pytanie, czym w ramach kontaktu zamierzano się zająć. Może to być zgłoszona dolegliwość, wcześniejsze wskazanie lub planowa kontrola. `Encounter.diagnosis` przechowuje rozpoznania istotne dla kontaktu. Może obejmować rozpoznanie już wcześniej udokumentowane, a nie tylko nowo ustalone. Jeśli ten sam stan został udokumentowany w obu rolach, wpisy mogą wskazywać ten sam stan; nie trzeba wymyślać dwóch różnych rozpoznań. Samo wystąpienie tekstu w powodzie kontaktu nie potwierdza rozpoznania. Brak wpisu w rubryce rozpoznań nie oznacza, że wykluczono chorobę.

## Przykład rozwiązany

Fikcyjna karta A: „Powód kontaktu: kaszel zgłoszony przez uczestnika. W rubryce rozpoznań brak wpisu”. W `reason` zachowujesz zgłoszenie kaszlu. Nie dopisujesz samodzielnie przyczyny ani nie kopiujesz zgłoszenia do `diagnosis`. Bezpieczne podsumowanie dokumentacji: „Kontakt dotyczył zgłoszonego kaszlu; w tej karcie nie zapisano rozpoznania”.

## Zadanie samodzielne

- Karta B: „Planowa kontrola wcześniej rozpoznanej astmy. W rubryce rozpoznań lekarz odnotował tę samą astmę jako istotną dla kontaktu”.
- Karta C: „Powód kontaktu: zgłoszone świsty. W karcie nie wypełniono rubryki rozpoznań”.

Dla obu kart zapisz powód i rozpoznanie w dwóch osobnych kolumnach. Czy wpis z karty B potwierdza, że chorobę rozpoznano podczas tej wizyty? Czy karta C pozwala stwierdzić, że chorobę wykluczono?

## Odpowiedź i uzasadnienie

| Karta | Powód kontaktu | Rozpoznanie odnotowane jako istotne dla kontaktu |
| --- | --- | --- |
| B | Planowa kontrola wcześniej rozpoznanej astmy | Astma już wcześniej rozpoznana |
| C | Zgłoszone świsty | Brak wpisu w tej karcie |

W B ten sam stan występuje w dwóch rolach; karta nie dokumentuje nowego rozpoznania. W C zapisano powód, natomiast brak rubryki nie jest ujemnym wynikiem oceny. To ćwiczenie z odczytu dokumentacji, nie z rozpoznawania przyczyn objawów.

Źródło: [HL7 FHIR R5 – definicje pól Encounter](https://hl7.org/fhir/R5/encounter-definitions.html#Encounter.reason).

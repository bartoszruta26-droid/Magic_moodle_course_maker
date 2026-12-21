# 12.1. FHIR R5: plan wizyty, faktyczny przedział i czas bez przerw

**Cel:** rozróżnić czas zarezerwowany, odcinek między faktycznym początkiem i końcem oraz zaraportowany czas spotkania bez okresów nieobecności.

## Teoria

W zasobie Encounter pola `plannedStartDate` i `plannedEndDate` dotyczą planu. `actualPeriod` opisuje faktyczny początek i koniec, o ile je zapisano. Pole `length` opisuje rzeczywisty czas trwania z wyłączeniem okresów nieobecności. FHIR R5 wskazuje, że jeśli nie podano `length`, czas wynika z różnicy pomiędzy początkiem a końcem. To nie jest niezależny dowód, że nie było przerw.

## Rozwiązany przykład

Fikcyjna wizyta była zaplanowana na 09:00–09:30. Faktycznie trwała od 09:08 do 09:46, a pole `length` ma wartość 32 min. Plan obejmuje 30 min, faktyczny przedział 38 min, a zgłoszony czas bez okresów nieobecności to 32 min. Z samej różnicy 6 min nie da się ustalić, o której nastąpiła przerwa, ani co zrobiono podczas spotkania.

## Zadanie samodzielne

Plan: 13:15–13:45. Fikcyjny zapis `actualPeriod`: 13:22–13:56, `length`: 29 min. Wylicz trzy czasy. Co możesz powiedzieć, jeśli w drugim pliku o tym samym faktycznym przedziale nie ma `length`? Czy wolno przepisać 29 min z pierwszego pliku, jeśli nie ustalono zgodności obu dokumentów?

## Odpowiedź i uzasadnienie

Plan to 30 min, faktyczny przedział to 34 min, a raportowany czas spotkania to 29 min. W drugim pliku z samych godzin wyliczymy 34 min; nie wiemy jednak niezależnie, czy wystąpiły przerwy. Nie uzupełniamy 29 min z innego zapisu bez sprawdzenia, czy opisuje to samo spotkanie i ten sam stan dokumentacji. Czas spotkania nie potwierdza wykonania któregokolwiek badania.

Źródło: [HL7 FHIR R5, definicje Encounter](https://hl7.org/fhir/R5/encounter-definitions.html#Encounter.actualPeriod). Dane są fikcyjne.

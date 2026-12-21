# 2.11. Czas czynności a czas zapisu jej pochodzenia

**Cel:** rozdzielisz w dokumentacji wywiadu czas wykonania czynności od czasu zapisania informacji o tym, jak powstał wpis.

## Teoria

W HL7 FHIR R5 pole `Provenance.occurred[x]` opisuje, kiedy miała miejsce udokumentowana czynność. Dla przedziału w zapisie JSON używa się `occurredPeriod`, a dla pojedynczej daty i godziny `occurredDateTime`. Pole `Provenance.recorded` określa chwilę zapisania informacji o pochodzeniu. To dwa różne pytania: „kiedy wykonano czynność?” i „kiedy odnotowano tę czynność?”. Żadna z tych wartości nie oznacza automatycznie początku objawu.

## Rozwiązany przykład

W symulacji notatkę z wywiadu uzupełniano od 09:20 do 09:25. Zapis pochodzenia zmian utworzono o 09:35. Jeśli opisywaną czynnością jest uzupełnianie notatki, przedział 09:20–09:25 należy do `occurredPeriod`, a 09:35 do `recorded`. Od końca czynności minęło 10 minut. Nie wiemy, o której pacjent udzielił pierwotnej odpowiedzi. Wszystkie godziny w przykładzie pochodzą z tego samego dnia i strefy.

## Zadanie

W fikcyjnym formularzu uzgodniono korektę notatki o 10:52, a informację o pochodzeniu korekty zapisano o 11:16. Istnieje też drugi zapis, w którym podano jedynie `recorded` = 11:16. Przyjmij, że interesuje Cię czynność uzgodnienia korekty, nie czas wywiadu.
1. Do których pól należy wpisać obie godziny w pierwszym zapisie? Ile minut upłynęło?
2. Czy w drugim zapisie 11:16 można wpisać jako potwierdzony czas czynności? Uzasadnij.

## Odpowiedź i uzasadnienie

1. `occurredDateTime` odpowiada 10:52, a `recorded` odpowiada 11:16. Minęły 24 minuty. Godziny w zadaniu są skrótem dydaktycznym, nie pełnymi wartościami FHIR.
2. Nie. Drugi zapis potwierdza tylko czas odnotowania informacji o pochodzeniu. Wniosek o czasie czynności wymaga niezależnego źródła; brak wartości nie oznacza, że oba czasy były równe.

Źródło: [HL7 FHIR R5, definicje zasobu Provenance](https://hl7.org/fhir/R5/provenance-definitions.html#Provenance.occurred_x_). Dane są fikcyjne. Lekcja dotyczy dokumentacji, nie interpretacji klinicznej.

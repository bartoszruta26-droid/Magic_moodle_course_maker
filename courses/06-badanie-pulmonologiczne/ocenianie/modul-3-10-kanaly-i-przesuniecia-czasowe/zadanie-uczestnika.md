# 3.10. Zadanie: dwa kanały i nieregularne momenty pomiaru (8 pkt)

**Cel:** przypiszesz próbki do właściwych kanałów i momentów oraz wykryjesz, gdy liczba próbek nie pasuje do opisu.

## Teoria i przykład

W FHIR R5 pole `dimensions` podaje liczbę próbek przypadających na jeden moment. Dla dwóch kanałów wartości przeplatają się: A i B dla pierwszej chwili, potem A i B dla kolejnej. Jeżeli użyto `offsets`, liczba wartości w `data` powinna odpowiadać liczbie przesunięć pomnożonej przez `dimensions`. Źródło: [HL7 FHIR R5, SampledData](https://hl7.org/fhir/R5/datatypes-definitions.html#SampledData.offsets).

Przykład: przy dwóch kanałach i przesunięciach 0 oraz 70 ms ciąg `1 6 2 7` opisuje pary (1, 6) i (2, 7). Nie opisuje pierwszych dwóch liczb jako całego kanału A.

## Zadanie

W fikcyjnym pliku P opis wskazuje kolejność kanałów A, B i trzy przesunięcia względem początku: 0, 40 i 110 ms. Pole `data` zawiera `5 19 6 18 7 20`, a `dimensions=2`. Plik Q ma ten sam opis, ale jego `data` to `5 19 6 18 7`. Nie ma informacji, gdzie utracono próbkę.

1. Rozpisz pary A, B dla P i podaj odstępy między zapisanymi momentami.
2. Oblicz oczekiwany licznik wartości dla P i Q. Oceń Q i wskaż, co zgłosisz.
3. Oceń propozycję: „Dopisz zero na końcu Q i zapisz równolegle stały `interval=40`”.

To ćwiczenie o dokumentacji syntetycznej, nie interpretacja medyczna.

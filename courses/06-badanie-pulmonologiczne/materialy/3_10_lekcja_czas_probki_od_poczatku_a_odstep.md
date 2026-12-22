# 3.10. Zapis serii: przesunięcie od początku to nie odstęp od poprzedniej próbki

**Cel:** odtworzysz momenty trzech fikcyjnych próbek zapisanych w FHIR R5 i zauważysz, kiedy nie wolno zastąpić ich jednym równomiernym krokiem.

## Teoria

`SampledData.interval` oznacza stały odstęp między kolejnymi momentami próbkowania. `SampledData.offsets` podaje osobno przesunięcie każdego momentu względem początku serii. Jednostkę określa `intervalUnit`. Dla jednej serii wybiera się jedno z tych pól, nie oba jednocześnie. Początek w czasie bezwzględnym należy zapisać osobno, np. w `Observation.effectiveDateTime`; sam ciąg przesunięć nie podaje godziny.

Źródło: [HL7 FHIR R5, SampledData.offsets i reguła sdd-1](https://hl7.org/fhir/R5/datatypes-definitions.html#SampledData.offsets).

## Rozwiązany przykład

W fikcyjnej serii jednokanałowej początek to 09:00:00.000, `intervalUnit=ms`, a `offsets` zawiera `0 30 110`. Momenty próbek to 09:00:00.000, 09:00:00.030 i 09:00:00.110. Przerwy wynoszą 30 i 80 ms. Wartość 110 to przesunięcie od początku, nie dodatkowe 110 ms po drugiej próbce.

## Zadanie samodzielne

Stanowisko ćwiczebne zapisuje początek 14:20:00.000, `intervalUnit=ms`, `offsets="0 50 130"`, jeden kanał i fikcyjne wartości `6 8 7`. Powiąż każdą wartość z momentem, oblicz dwie przerwy i zdecyduj, czy eksport może zamiast tego zapisać `interval=50`. Co pozostanie do ustalenia, jeśli w kopii zabraknie godziny początku?

## Odpowiedź i uzasadnienie

Wartość 6 odpowiada 14:20:00.000, 8 odpowiada 14:20:00.050, a 7 odpowiada 14:20:00.130. Przerwy wynoszą 50 i 80 ms. Stały krok 50 ms dałby trzecią próbkę po 100 ms, czyli o 30 ms za wcześnie. Zachowaj zatem przesunięcia, bez dodawania równoległego pola stałego kroku. Jeśli brak godziny początku, można nadal podać położenie próbek w serii, ale nie ich godzinę.

To ćwiczenie z zapisu danych, bez wniosków klinicznych.

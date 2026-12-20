# 3.11. Lekcja: co spowodowało pomiar, a z czego powstał wynik?

**Cel:** rozróżnić odczyt, który skłonił do wykonania nowego pomiaru, od odczytów wykorzystanych do obliczenia nowej wartości.

## Teoria

W FHIR R5 `Observation.triggeredBy` odsyła do wcześniejszej obserwacji, która spowodowała wykonanie kolejnej. Pole odpowiada na pytanie **„co było powodem wykonania?”**. `Observation.derivedFrom` wskazuje dane wykorzystane do uzyskania wartości, na przykład dwa odczyty użyte do obliczenia średniej. Odpowiada na pytanie **„z czego wynik powstał?”**. Sama kolejność w czasie nie wystarcza do ustalenia żadnej z tych relacji.

## Przykład rozwiązany

W fikcyjnym rejestrze ćwiczeniowym próba A jest opisana jako niestabilna. Z tego powodu wykonano niezależny odczyt B. Wartość A nie jest składnikiem B. B może wskazać A przez `triggeredBy`, ale nie używamy `derivedFrom`, by sugerować, że B obliczono z A. Później ocenę ćwiczenia D wyliczono jako średnią odczytów B i C. D wskazuje B i C przez `derivedFrom`, bo ich wartości weszły do obliczenia.

## Zadanie do samodzielnego wykonania

Wszystkie rekordy pochodzą z fikcyjnego stanowiska ćwiczeniowego:

1. Odczyt R skłonił do powtórki S. Wynik S odczytano od nowa i nie użyto liczby R do wyliczenia S. Jaką relację zapisać z S do R?
2. Wynik U to średnia dwóch gotowych odczytów T = 12 i V = 18. Oblicz U i wskaż, które rekordy zapisać jako jego dane źródłowe.
3. Zapis W powstał po R, ale nie wiadomo dlaczego ani z jakich danych. Czy wolno automatycznie połączyć W z R którymś z tych pól?

## Odpowiedź i uzasadnienie

1. **`triggeredBy` z S do R.** R spowodował powtórkę, ale nie posłużył do obliczenia S.
2. **U = (12 + 18)/2 = 15.** U wskazuje **T i V przez `derivedFrom`**. Obie liczby były potrzebne do obliczenia.
3. **Nie.** Odnotowana kolejność mówi, co nastąpiło później. Nie potwierdza ani przyczyny, ani wykorzystania danych.

Przykład dotyczy dokumentacji i nie określa wskazań do powtarzania badań klinicznych.

**Źródło:** HL7 FHIR R5, [Observation.triggeredBy](https://hl7.org/fhir/R5/observation-definitions.html#Observation.triggeredBy) i [Observation.derivedFrom](https://hl7.org/fhir/R5/observation-definitions.html#Observation.derivedFrom).

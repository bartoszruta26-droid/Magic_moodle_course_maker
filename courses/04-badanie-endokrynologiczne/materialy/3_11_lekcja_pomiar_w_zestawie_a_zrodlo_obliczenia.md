# 3.11. Pomiar w zestawie a źródło obliczonego wyniku

**Cel:** w uproszczonej dokumentacji odróżnisz pomiar dołączony do zestawu od pomiaru, którego użyto do obliczenia liczby. Dane pochodzą z fikcyjnego stanowiska ćwiczeniowego i nie opisują pacjenta.

## Teoria

To, że dwa odczyty zapisano razem, nie znaczy jeszcze, że wzięto je do obliczenia. W HL7 FHIR R5 pole `Observation.hasMember` łączy obserwację grupującą z jej elementami. Pole `Observation.derivedFrom` wskazuje źródło wartości pochodnej. W pierwszym przypadku pytamy „co należy do zestawu?”, w drugim „z czego powstał wynik?”.

## Rozwiązany przykład

W zestawie **G1** są dwa odczyty długości modelu: **O1 = 14 cm** i **O2 = 17 cm**, oraz odczyt temperatury **T1**. W osobnym rekordzie **R1** zapisano zmianę długości, `17 − 14 = 3 cm`.

- **G1** ma trzy elementy: `hasMember → O1, O2, T1`.
- **R1** otrzymuje `derivedFrom → O1, O2`. Temperatura należy do zestawu, ale nie jest składnikiem rachunku.

## Samodzielna praktyka

W fikcyjnym zestawie **G2** są trzy odczyty tej samej linijki przy tej samej makiecie: **O3 = 8 mm**, **O4 = 10 mm**, **O5 = 13 mm**. Reguła ćwiczenia mówi, że **R2** to różnica między ostatnim a pierwszym odczytem. W dodatkowym zestawie **G3** znajdują się te same trzy odczyty, ale dla widocznego wyniku **R3** nie ma zapisu użytych źródeł.

1. Oblicz R2 i przypisz obu rodzajom relacji odpowiednie rekordy.
2. Czy możesz odtworzyć źródła R3 wyłącznie dlatego, że widzisz członków G3?

### Odpowiedź i uzasadnienie

R2 wynosi `13 − 8 = 5 mm`. **G2** ma `hasMember → O3, O4, O5`, a **R2** ma `derivedFrom → O3, O5`. O4 nadal należy do zestawu, ale nie jest użyty do obliczenia. W G3 członkostwo nie wystarcza do ustalenia źródeł R3. Zapisz „źródła obliczenia nieudokumentowane”, zamiast zgadywać albo dopisywać zero.

Źródło: [HL7 FHIR R5, szczegółowe definicje pól Observation](https://hl7.org/fhir/R5/observation-definitions.html#Observation.hasMember).

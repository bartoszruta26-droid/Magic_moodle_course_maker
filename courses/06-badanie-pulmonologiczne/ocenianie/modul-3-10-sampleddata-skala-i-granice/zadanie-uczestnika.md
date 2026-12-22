# 3.10. Zadanie: liczba w serii a granica wykrywania (8 pkt)

**Cel:** przeliczysz liczbowe próbki w zapisie FHIR R5 i odróżnisz od nich zakodowane informacje o granicach i błędzie.

## Teoria i przykład

Dla liczby zapisanej w `SampledData.data` odczyt otrzymasz przez pomnożenie próbki przez `factor` i dodanie `origin.value`. Jednostkę określa `origin`. Kody `L` (poniżej granicy wykrywania), `U` (powyżej granicy) oraz `E` (błąd) nie są liczbami do przeliczenia. Zob. [HL7 FHIR R5, SampledData](https://hl7.org/fhir/R5/datatypes-definitions.html#SampledData).

Przykład: przy `origin.value=5` i `factor=2` token `3` oznacza 11 jednostek, a token `0` oznacza 5. To nie są progi kliniczne.

## Do wykonania

To fikcyjna seria testowa urządzenia szkoleniowego, nie pomiar osoby. Przyjmij jeden wymiar. Początek pierwszej próbki oznacz jako 0 ms.

| Pole | Wartość |
|---|---|
| `origin.value` | 10 jednostek ćwiczebnych |
| `factor` | 0,5 |
| `interval`, `intervalUnit` | 50 ms |
| `lowerLimit`, `upperLimit` | 8 i 14 jednostek ćwiczebnych |
| `data` | `0 6 L E U` |

1. Rozpisz czasy pięciu pozycji i odczyty dwóch pozycji liczbowych.
2. Przy trzech pozostałych pozycjach zapisz, co da się stwierdzić i czego nie da się ustalić.
3. Oceń tabelę eksportu, w której program zamienił `L` na 8, `E` na 0, a `U` na 14. Zaproponuj, jak przedstawić te pozycje bez udawania pomiaru liczbowego.

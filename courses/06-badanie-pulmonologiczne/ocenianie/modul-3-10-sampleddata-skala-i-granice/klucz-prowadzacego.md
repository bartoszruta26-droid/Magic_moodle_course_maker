# 3.10. Klucz: skala i kody jakości w SampledData

| Czas | Token | Poprawny odczyt |
|---|---|---|
| 0 ms | 0 | 10 jednostek (10 + 0,5 × 0) |
| 50 ms | 6 | 13 jednostek (10 + 0,5 × 6) |
| 100 ms | L | poniżej 8, dokładna wartość nieznana |
| 150 ms | E | błąd, brak podstawy do odczytu liczbowego |
| 200 ms | U | powyżej 14, dokładna wartość nieznana |

Raport może pokazać oddzielną kolumnę z kodem i osobne pole na granicę albo jawny zapis „<8”, „błąd” i „>14”. Zastąpienie kodów liczbami ukrywa różnicę między granicą, błędem i odczytem. Nie stosuje się mnożnika i przesunięcia do samych kodów.

## Rubryka (8 pkt)

- 1 pkt: poprawne pięć czasów i jednostka ms.
- 2 pkt: po 1 pkt za prawidłowe przeliczenie jednej z dwóch próbek liczbowych.
- 3 pkt: po 1 pkt za prawidłowy opis L, E i U bez przypisywania im dokładnych wartości.
- 2 pkt: 1 pkt za rozpoznanie błędu zamiany kodów na liczby i 1 pkt za czytelną propozycję zachowania informacji o granicach i błędzie.

Źródło: [HL7 FHIR R5, SampledData.factor, lowerLimit, upperLimit i data](https://hl7.org/fhir/R5/datatypes-definitions.html#SampledData.factor).

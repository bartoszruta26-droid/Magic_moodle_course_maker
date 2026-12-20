# Endokrynologia 5.11. Znacznik klatki a przesunięcie względem UTC

**Cel:** sprowadzić fikcyjne czasy do wspólnego odniesienia i porównywać pola o tym samym znaczeniu.

## Teoria

Początek akwizycji klatki i chwila referencyjna klatki w DICOM nie są synonimami. Pierwszy znacznik dotyczy rozpoczęcia zbierania danych, drugi reprezentatywnego momentu tej klatki. Zanim porównasz czasy z różnych zapisów, ustal ich odniesienie do UTC oraz podstawę porównania zegarów. Porównuj początek z początkiem albo chwilę referencyjną z chwilą referencyjną.

## Przykład rozwiązany

`11:00:05 +01:00` i `10:00:05 +00:00` oznaczają tę samą godzinę w UTC: **10:00:05**. Jeśli pierwsza liczba opisuje początek jednej klatki, a druga chwilę referencyjną innej, zgodny czas nie dowodzi zgodnego początku obu klatek. W ćwiczeniu przesunięcia zapisano w czytelnej formie, nie jako surowe pola DICOM.

## Zadanie (8 punktów)

Fikcyjne karty pochodzą z tego samego dnia. Zegary A i B dla potrzeb ćwiczenia są zsynchronizowane; dla C brak informacji o odniesieniu do UTC.

| Klatka | Początek | Chwila referencyjna | Przesunięcie |
|---|---|---|---|
| A | 10:00:02 | 10:00:07 | +01:00 |
| B | 09:00:04 | 09:00:06 | +00:00 |
| C | 09:00:03 | 09:00:08 | nieznane |

1. Przelicz na UTC oba znaczniki A i zapisz wspólne odniesienie dla A i B. **(3 pkt)**
2. Podaj kolejność A i B według początku i według chwili referencyjnej. Oblicz odstęp między ich początkami. **(3 pkt)**
3. Czy można wstawić C między A i B według początku? Czy odstęp od początku do chwili referencyjnej A jest pełnym czasem zbierania danych? Uzasadnij. **(2 pkt)**

Źródło: [DICOM PS3.3, parametry czasowe klatki](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.2.html#sect_C.7.6.16.2.2).

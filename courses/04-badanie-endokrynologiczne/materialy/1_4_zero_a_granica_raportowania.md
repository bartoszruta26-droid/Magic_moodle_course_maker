# 1.4. Zero, wynik poniżej granicy raportowania i brak odczytu

**Cel:** rozróżnić trzy zapisy w papierowej symulacji obserwacji sygnału hormonalnego. Dane są fikcyjne, w jednostkach umownych, nie dotyczą pomiaru laboratoryjnego. Załóż, że wartości sygnału nie są ujemne.

| Przykład | Odczyt przed → po | Co wolno zapisać |
| --- | --- | --- |
| A | 0 → 5 | Początkowa wartość modelu wynosi 0; zmiana bezwzględna to +5. Zmiana procentowa od zera nie jest określona. |
| B | <2 → 5 | Początkowa wartość jest w przedziale od 0 włącznie do 2 bez 2; wzrost jest większy niż 3 i nie większy niż 5. Dokładnej różnicy nie znamy. |
| C | brak odczytu → 5 | Nie ma wartości ani granicy początkowej. Nie można ustalić kierunku ani wielkości zmiany z tych zapisów. |

**Klucz (3 punkty):** po 1 punkcie za opis każdego przypadku. Nie zamieniaj `<2` ani braku odczytu na zero. W B znak `<` wyklucza 2, stąd wykluczona jest też zmiana równa 3. W A zero jest podane jako dokładna wartość modelu, a nie interpretowane z raportu.

**Dla prowadzącego:** [dokumentacja CDC/NCHS opisuje flagę wartości poniżej granicy wykrywania](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/PBCD_L.htm). To przykład odrębnego kodowania statusu od wartości liczbowej, a nie instrukcja interpretacji oznaczeń hormonalnych. Granica wykrywania w dokumentacji i fikcyjna granica raportowania w tym zadaniu nie są utożsamiane.

# Moduł 1.4. Ta sama stała Kd, inny czas odłączania ligandu

**Cel:** odróżnić powinowactwo opisane w równowadze od szybkości utraty związanych cząsteczek po usunięciu wolnego ligandu.

## Teoria

W prostym modelu jednej klasy niezależnych miejsc wiążących stała równowagowa `Kd = k_off / k_on` jest stosunkiem dwóch szybkości: odłączania i przyłączania. Jeżeli obie stałe zmienimy w tym samym stosunku, Kd pozostanie takie samo, ale układ może wiązać i uwalniać ligand w innym tempie. Przy ustalonym wolnym stężeniu C odsetek zajętych miejsc w równowadze to `C/(C + Kd)`.

Po usunięciu wolnego ligandu i przy założeniu, że nie wiąże się on ponownie, w modelu tym czas połowicznego zaniku kompleksów wynosi `ln(2)/k_off`. Liczymy zanik względem tego, co było związane na początku, a nie względem wszystkich miejsc.

## Rozwiązany przykład

W dwóch fikcyjnych modelach otrzymano stałe:

| Model | k_on (1/(nM·min)) | k_off (1/min) | Kd (nM) |
| --- | ---: | ---: | ---: |
| A | ln(2)/8 | ln(2)/2 | 4 |
| B | ln(2)/16 | ln(2)/4 | 4 |

Przy C = 4 nM oba modele w równowadze zajmują **50% miejsc**. Po usunięciu wolnego ligandu połowa początkowych kompleksów zanika w A po **2 min**, w B po **4 min**. Równa zajętość w równowadze nie daje zatem tej samej krzywej zaniku.

## Zadanie samodzielne

Zmień początkowe wolne stężenie w obu modelach na 12 nM i poczekaj w modelu do równowagi. Następnie usuń wolny ligand. Ile procent **wszystkich miejsc** jest zajęte na początku i ile po 8 minutach w obu modelach? Dlaczego nie można wyliczyć drugiej odpowiedzi z samego Kd?

## Odpowiedź i uzasadnienie

Na początku w obu modelach zajęte jest 12/(12 + 4) = **75% wszystkich miejsc**. Po 8 minutach w A minęły cztery czasy połowiczne, pozostaje 1/16 początkowych kompleksów, czyli **4,6875% wszystkich miejsc**. W B minęły dwa czasy, pozostaje 1/4, czyli **18,75% wszystkich miejsc**. To k_off, a nie sam stosunek k_off/k_on, wyznacza tempo zaniku przy braku ponownego wiązania.

Źródło modelu: [Assay Guidance Manual, Analyzing Kinetic Binding Data](https://www.ncbi.nlm.nih.gov/books/NBK569501/). Przykłady to modele matematyczne bez danych człowieka; nie przewidują działania leku, odpowiedzi hormonalnej ani czasu występowania objawów.

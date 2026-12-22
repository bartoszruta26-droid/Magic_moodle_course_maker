# 7.3. Tyle samo litrów na minutę, inna wentylacja pęcherzykowa

**Cel:** obliczysz w modelu całkowitą wentylację minutową i tę jej część, która przypada na wentylację pęcherzykową.

## Teoria

Całkowita wentylacja minutowa to objętość jednego oddechu pomnożona przez liczbę oddechów w minucie. W uproszczonym modelu część każdej objętości przypada na przestrzeń martwą i nie uczestniczy w wymianie gazowej. Odejmij tę część **w każdym oddechu**, zanim pomnożysz przez częstość. Dla zapisu modelowego: wentylacja pęcherzykowa = (objętość oddechu − objętość przestrzeni martwej na oddech) × częstość. Nie jest to pomiar ilości tlenu, która trafiła do krwi.

Źródło metodologiczne: [O’Connor i wsp., Journal of Applied Physiology, dodatek o parametrach modelu](https://journals.physiology.org/doi/full/10.1152/japplphysiol.00274.2016). To wyłącznie symulacja liczbowa, bez zmieniania własnego oddychania.

## Rozwiązany przykład

W fikcyjnym modelu A każdy oddech to 0,40 l, częstość 15/min, a przestrzeń martwa 0,10 l na oddech. Całość to 6,0 l/min, a wentylacja pęcherzykowa 4,5 l/min. W B przy 0,30 l, 20/min i tej samej przestrzeni martwej całość nadal wynosi 6,0 l/min, ale wentylacja pęcherzykowa wynosi 4,0 l/min. W B część nieuczestnicząca w wymianie jest odejmowana więcej razy.

## Zadanie samodzielne

| Model | Objętość oddechu | Częstość | Przestrzeń martwa na oddech |
|---|---:|---:|---:|
| C | 0,45 l | 12/min | 0,15 l |
| D | 0,30 l | 18/min | 0,15 l |
| E | 0,30 l | 18/min | brak danych |

Oblicz całkowitą i pęcherzykową wentylację minutową tam, gdzie można. Wyjaśnij różnicę między C i D oraz dlaczego nie wolno w E automatycznie wpisać wartości z D.

## Odpowiedź i uzasadnienie

- C: 0,45 × 12 = 5,4 l/min całkowitej, a (0,45 − 0,15) × 12 = 3,6 l/min pęcherzykowej.
- D: 0,30 × 18 = 5,4 l/min całkowitej, a (0,30 − 0,15) × 18 = 2,7 l/min pęcherzykowej.
- E: 5,4 l/min całkowitej. Wentylacji pęcherzykowej nie można obliczyć z tych danych. Zgodność całkowitej wentylacji nie ustala brakującej objętości przestrzeni martwej.

To model bez danych pacjentów i bez rozpoznania ani zaleceń klinicznych.

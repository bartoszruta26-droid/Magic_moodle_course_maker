# 4.12. Kolejność czasowa a sortowanie odczytów według wartości

**Cel:** sprawdzić, które wnioski wymagają zachowania kolejności odczytów. W papierowym modelu tej samej wielkości zapisano 14 o 09:00, 10 o 09:05 i 12 o 09:10. Jednostki są umowne.

| Pytanie | Co pokazują dane? |
| --- | --- |
| Jak wartości zmieniały się w kolejnych chwilach? | 14 → 10 → 12. Najpierw spadek o 4, później wzrost o 2. |
| Jaka jest mediana odczytów? | Po sortowaniu 10, 12, 14 środkowa wartość to 12. Sortowanie służy obliczeniu mediany. |
| Co wiadomo, jeśli pozostawiono tylko posortowane wartości? | Można odtworzyć medianę i rozstęp 4. Nie można odtworzyć kierunku kolejnych zmian bez powiązania z czasem. |

**Klucz (4 punkty):** po 1 punkcie za każdy wiersz. Dodatkowy punkt: wyjaśnij, dlaczego lista posortowana 10 → 12 → 14 nie jest dowodem wzrostu wskazania w czasie. Na podstawie trzech fikcyjnych wartości nie rozpoznajemy przyczyny zmiany.

Źródło pojęciowe: [NIST/SEMATECH, jak rozpoznawać dryf w procesie pomiaru](https://itl.nist.gov/div898/handbook/pmd/section4/pmd443.htm). Ćwiczenie nie dotyczy prawdziwego oznaczenia, kalibracji ani decyzji klinicznej.
